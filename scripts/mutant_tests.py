"""Run tests against named mutants in the kept mutation tree, each in a process of its own.

  local/.venv/bin/python -m scripts.mutant_tests [--tests TEST ...] [--names FILE] [--at-once N] [NAME ...]

`scripts/mutation.py NAME --keep` leaves `local/mutation/tree`, whose `mutants/` folder holds
every mutant of the package behind mutmut's trampolines: the one `MUTANT_UNDER_TEST` names runs.
This copies the checkout's `tests/` over that folder's, so a test not yet committed counts, and
runs pytest there once a mutant, on `local/.venv`'s Python with mutmut beside it (`uv run --with`'s
environment, made first), each in a sandbox of its own (`scripts/contained.py`: a PID and network
namespace, `mutants/` the one writable folder), so a mutant that kills by reach reaches only its run.
With `--tests` (files or test ids) those run, once unmutated first: they must pass, or no kill is
believed. Without, the tests mutmut's own run mapped to the mutant's function do
(`mutmut-stats.json`): a survivor of mutmut's run killed here is one its forked workers couldn't
kill, since they start from a process that ran the whole suite and kept what it cached.

Each mutant's outcome goes to `local/mutation/tests-<date>.txt` as it ends: `killed`, `survived`,
`timeout`, `error N` for pytest's other exits, or `unsound` where the tests that fail with it fail
without it too, run alone in that order (each set of tests is run unmutated once, when it first
kills). It exits 1 unless all are killed. One mutant at once unless `--at-once`; about 18 seconds a
mutant with its mapped tests, under a second with a test or two (16CPU/60GB), before the sandbox.
Run it from a shell: inside a session's sandbox its own can't start, and the `--jobs` tests fail on
the sockets that one denies, every mutant they're mapped to ending `unsound`.
"""

import argparse
import concurrent.futures
import dataclasses
import json
import shutil
import subprocess
import sys
import threading
from datetime import UTC, datetime
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

from constricter.source.words import UTF8
from scripts import contained
from scripts.mutation import TASKS, WORKER_GIB, mutmut_prefix, named, reads

_AT_ONCE: Final = "--at-once"
_CORPUS: Final = "corpus"
_FILE: Final = "file"
_FILE_METAVAR: Final = "FILE"
_MAPPED: Final = "tests_by_mangled_function_name"
_MUTANT: Final = "__mutmut_"
_NAMES: Final = "names"
_NAMES_OPTION: Final = "--names"
_NAME_METAVAR: Final = "NAME"
_NO_TESTS: Final = "no tests"
_TESTS_OPTION: Final = "--tests"
_TEST_ID: Final = "::"
_TIMEOUT: Final = "timeout"

if TYPE_CHECKING:
    from concurrent.futures import ThreadPoolExecutor
    from io import TextIOWrapper

ROOT: Final = Path(__file__).resolve().parents[1]
OUT: Final = ROOT / "local" / "mutation"
MUTANTS: Final = OUT / "tree" / "mutants"
ACTIVE: Final = "MUTANT_UNDER_TEST"
LIMIT: Final = 180  # seconds a mutant's tests may take: the whole suite takes about a minute in one process
PYTEST: Final = ("-p", "no:randomly", "-q", "-x", "--no-header", "--tb=line")
SURVIVED: Final = "survived"
KILLED: Final = "killed"
UNSOUND: Final = "unsound"
ENDS: Final = {0: SURVIVED, 1: KILLED}
_TAIL: Final = 2000  # characters of a failed run's output shown
_EVERY: Final = 50  # mutants between two progress lines


def mapped(name: str, stats: dict[str, list[str]], mutants: Path = MUTANTS) -> list[str]:
    """Give the tests mutmut's run mapped to a mutant's function, those still in the copy.

    Returns:
      Their ids.

    """
    function: str = name.rpartition(_MUTANT)[0]
    return [test for test in stats.get(function, []) if (mutants / test.partition(_TEST_ID)[0]).exists()]


def tested(name: str, tests: list[str], label: str, prefix: Path) -> str:
    """Run `tests` with a mutant active (none for an empty name), in a sandbox of its own.

    On the Python of mutmut's environment at `prefix` (`mutation.mutmut_prefix`), inside
    `scripts.contained`'s sandbox: its PID and network namespace, `mutants/` its one writable folder,
    given only the mutant's name. A timeout kills the sandbox, and every process in it with it.

    Returns:
      How it ended.

    """
    if not tests:
        return _NO_TESTS
    listed: Path = OUT / f"tests-{label}.args"
    _ = listed.write_text("".join(f"{test}\n" for test in tests), encoding=UTF8)
    command: list[str] = contained.wrapped(
        [str(prefix / "bin" / "python"), "-m", "pytest", *PYTEST, f"@{listed}"],
        cwd=MUTANTS,
        places=([*reads(prefix), listed], [MUTANTS]),
        environment={ACTIVE: name},
        caps=(2 * WORKER_GIB, TASKS),
    )
    try:
        ended: subprocess.CompletedProcess[str] = subprocess.run(
            command,
            check=False,
            capture_output=True,
            text=True,
            timeout=LIMIT,
        )
    except subprocess.TimeoutExpired:
        return _TIMEOUT
    finally:
        listed.unlink(missing_ok=True)
    if ended.returncode not in ENDS or (ended.returncode and not name):  # or failing unmutated
        print(ended.stdout[-_TAIL:], ended.stderr[-_TAIL:], sep="\n", flush=True)
    return ENDS.get(ended.returncode, f"error {ended.returncode}")


@dataclasses.dataclass
class Unmutated:
    """How each set of tests ends with no mutant active, run once: a kill is theirs only if they pass.

    `prefix`: mutmut's environment, the tests' Python (see `tested`).
    """

    prefix: Path
    lock: threading.Lock = dataclasses.field(default_factory=threading.Lock)
    ends: dict[tuple[str, ...], concurrent.futures.Future[str]] = dataclasses.field(
        default_factory=dict[tuple[str, ...], concurrent.futures.Future[str]],
    )

    def end(self, tests: list[str]) -> str:
        """Run the tests with no mutant active, the first time they're asked about.

        Returns:
          How they ended.

        """
        key: tuple[str, ...] = tuple(tests)
        with self.lock:
            mine: bool
            if mine := key not in self.ends:
                self.ends[key] = concurrent.futures.Future()
            found: concurrent.futures.Future[str] = self.ends[key]
        if mine:
            found.set_result(tested("", tests, f"unmutated-{len(self.ends)}", self.prefix))
        return found.result()


def judged(name: str, tests: list[str], unmutated: Unmutated) -> str:
    """Run a mutant's tests, and those that kill it again without it.

    Returns:
      How they ended: `unsound` where they fail without it too.

    """
    end: str = tested(name, tests, name, unmutated.prefix)
    return UNSOUND if end == KILLED and unmutated.end(tests) != SURVIVED else end


def judge_all(names: list[str], tests: list[str], at_once: int, unmutated: Unmutated) -> dict[str, str]:
    """Judge each mutant, `at_once` at a time, each outcome written as it ends: a stopped run keeps its own.

    Returns:
      Each mutant's outcome, by its name.

    """
    stats: dict[str, list[str]] = cast(
        "dict[str, dict[str, list[str]]]",
        json.loads((MUTANTS / "mutmut-stats.json").read_text(encoding="utf-8")),
    )[_MAPPED]
    started: datetime = datetime.now(UTC).astimezone()
    out: Path = OUT / f"tests-{started:%Y-%m-%d-%H%M%S}.txt"
    ends: dict[str, str] = {}
    written: TextIOWrapper
    pool: ThreadPoolExecutor
    with (
        out.open("w", encoding=UTF8) as written,
        concurrent.futures.ThreadPoolExecutor(max(1, at_once)) as pool,
    ):
        running: dict[concurrent.futures.Future[str], str] = {
            pool.submit(judged, name, tests or mapped(name, stats), unmutated): name for name in names
        }
        done: concurrent.futures.Future[str]
        for done in concurrent.futures.as_completed(running):
            ends[running[done]] = done.result()
            _ = written.write(f"{running[done]}: {done.result()}\n")
            written.flush()
            if len(ends) % _EVERY == 0 or len(ends) == len(names):
                print(f"{len(ends)}/{len(names)}, {datetime.now(UTC).astimezone() - started}", flush=True)
    counts: dict[str, int] = {end: list(ends.values()).count(end) for end in sorted(set(ends.values()))}
    print(
        f"{len(names)} mutants in {out}, {datetime.now(UTC).astimezone() - started}:",
        ", ".join(f"{count} {end}" for end, count in counts.items()),
    )
    return ends


def main(argv: list[str]) -> int:
    """Run the tests against each mutant named.

    Returns:
      0 where all are killed, else 1.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument(_NAMES, nargs="*", metavar=_NAME_METAVAR)
    _ = parser.add_argument(_NAMES_OPTION, dest=_FILE, type=Path, metavar=_FILE_METAVAR)
    _ = parser.add_argument(_TESTS_OPTION, nargs="*", default=[])
    _ = parser.add_argument(_AT_ONCE, type=int, default=1)
    args: argparse.Namespace = parser.parse_args(argv)
    names: list[str] = named(cast("list[str]", args.names), cast("Path | None", args.file))
    tests: list[str] = cast("list[str]", args.tests)
    if not MUTANTS.is_dir():
        print(f"no {MUTANTS}: make it with `scripts/mutation.py NAME --keep`")
        return 1
    _ = shutil.copytree(
        ROOT / "tests",
        MUTANTS / "tests",
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns(_CORPUS, "__pycache__"),
    )
    unmutated: Unmutated = Unmutated(mutmut_prefix())
    plain: str
    if tests and (plain := unmutated.end(tests)) != SURVIVED:
        print(f"unmutated, the tests end {plain}: no kill is theirs")
        return 1
    ends: dict[str, str] = judge_all(names, tests, cast("int", args.at_once), unmutated)
    return int(set(ends.values()) != {KILLED})


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
