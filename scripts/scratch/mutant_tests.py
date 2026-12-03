"""Run tests against named mutants in the kept mutation tree, each in a process of its own.

  python3 scripts/scratch/mutant_tests.py [--tests TEST ...] [--names FILE] [--at-once N] [NAME ...]

`scripts/scratch/mutation.py NAME --keep` leaves `local/mutation/tree`, whose `mutants/` folder holds
every mutant of the package behind mutmut's trampolines: the one `MUTANT_UNDER_TEST` names runs.
This copies the checkout's `tests/` over that folder's, so a test not yet committed counts, and
runs pytest there once a mutant, on `local/.venv`'s Python with mutmut beside it (`uv run --with`).
With `--tests` (files or test ids) those run, once unmutated first: they must pass, or no kill is
believed. Without, the tests mutmut's own run mapped to the mutant's function do
(`mutmut-stats.json`): a survivor of mutmut's run killed here is one its forked workers couldn't
kill, since they start from a process that ran the whole suite and kept what it cached.

Each mutant's outcome goes to `local/mutation/tests-<date>.txt` as it ends: `killed`, `survived`,
`timeout`, `error N` for pytest's other exits, or `unsound` where the tests that fail with it fail
without it too, run alone in that order (each set of tests is run unmutated once, when it first
kills). It exits 1 unless all are killed. One mutant at once unless `--at-once`; about 18 seconds a
mutant with its mapped tests, under a second with a test or two (16CPU/60GB). Run it outside a
sandbox: inside one the `--jobs` tests fail on the sockets it denies, and every mutant they're
mapped to ends `unsound`.
"""

import argparse
import concurrent.futures
import datetime
import json
import os
import shutil
import subprocess
import sys
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local" / "mutation"
MUTANTS = OUT / "tree" / "mutants"
PYTHON = ROOT / "local" / ".venv" / "bin" / "python"
MUTMUT = "mutmut==3.8.0"  # as `mutation.py`'s
ACTIVE = "MUTANT_UNDER_TEST"
LIMIT = 180  # seconds a mutant's tests may take: the whole suite takes about a minute in one process
PYTEST = ("-p", "no:randomly", "-q", "-x", "--no-header", "--tb=line")
ENDS: dict[int, str] = {0: "survived", 1: "killed"}


def names_of(given: list[str], file: Path | None) -> list[str]:
    """List the mutants asked for: the command's, then a file's, an ending `: survived` dropped."""
    listed: list[str] = list(given)
    if file:
        for line in file.read_text(encoding="utf-8").splitlines():
            if name := line.partition(":")[0].strip():
                listed.append(name)
    return listed


def mapped(name: str, stats: dict[str, list[str]]) -> list[str]:
    """Give the tests mutmut's run mapped to a mutant's function, those still in the copy."""
    function: str = name.rpartition("__mutmut_")[0]
    return [test for test in stats.get(function, []) if (MUTANTS / test.partition("::")[0]).exists()]


class Unmutated:
    """How each set of tests ends with no mutant active, run once: a kill is theirs only if they pass."""

    def __init__(self) -> None:
        self.lock = threading.Lock()
        self.ends: dict[tuple[str, ...], concurrent.futures.Future[str]] = {}

    def end(self, tests: list[str]) -> str:
        key: tuple[str, ...] = tuple(tests)
        with self.lock:
            mine: bool = key not in self.ends
            if mine:
                self.ends[key] = concurrent.futures.Future()
            found: concurrent.futures.Future[str] = self.ends[key]
        if mine:
            found.set_result(tested("", tests, f"unmutated-{len(self.ends)}"))
        return found.result()


def judged(name: str, tests: list[str], unmutated: Unmutated) -> str:
    """Run a mutant's tests, and those that kill it again without it: `unsound` if they fail so too."""
    end: str = tested(name, tests, name)
    return "unsound" if end == "killed" and unmutated.end(tests) != "survived" else end


def tested(name: str, tests: list[str], label: str) -> str:
    """Run `tests` with a mutant active (none for an empty name), and say how it ended."""
    if not tests:
        return "no tests"
    listed: Path = OUT / f"tests-{label}.args"
    listed.write_text("".join(f"{test}\n" for test in tests), encoding="utf-8")
    command: list[str] = ["uv", "run", "--no-project", "--python", str(PYTHON), "--with", MUTMUT]
    command += ["python", "-m", "pytest", *PYTEST, f"@{listed}"]
    environment: dict[str, str] = {**os.environ, ACTIVE: name}
    try:
        ended = subprocess.run(
            command, cwd=MUTANTS, env=environment, check=False, capture_output=True, text=True, timeout=LIMIT
        )
    except subprocess.TimeoutExpired:
        return "timeout"
    finally:
        listed.unlink(missing_ok=True)
    if ended.returncode not in ENDS or (ended.returncode and not name):  # or failing unmutated
        print(ended.stdout[-2000:], ended.stderr[-2000:], sep="\n", flush=True)
    return ENDS.get(ended.returncode, f"error {ended.returncode}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*", metavar="NAME")
    parser.add_argument("--names", dest="file", type=Path, metavar="FILE")
    parser.add_argument("--tests", nargs="*", default=[])
    parser.add_argument("--at-once", type=int, default=1)
    args = parser.parse_args()
    names: list[str] = names_of(args.names, args.file)
    if not MUTANTS.is_dir():
        print(f"no {MUTANTS}: make it with `scripts/scratch/mutation.py NAME --keep`")
        return 1
    shutil.copytree(
        ROOT / "tests",
        MUTANTS / "tests",
        dirs_exist_ok=True,
        ignore=shutil.ignore_patterns("corpus", "__pycache__"),
    )
    stats: dict[str, list[str]] = json.loads((MUTANTS / "mutmut-stats.json").read_text(encoding="utf-8"))[
        "tests_by_mangled_function_name"
    ]
    unmutated = Unmutated()
    if args.tests and (plain := unmutated.end(args.tests)) != "survived":
        print(f"unmutated, the tests end {plain}: no kill is theirs")
        return 1
    started = datetime.datetime.now()
    out: Path = OUT / f"tests-{started:%Y-%m-%d-%H%M%S}.txt"
    ends: dict[str, str] = {}
    with (
        out.open("w", encoding="utf-8") as written,
        concurrent.futures.ThreadPoolExecutor(max(1, args.at_once)) as pool,
    ):
        running = {
            pool.submit(judged, name, args.tests or mapped(name, stats), unmutated): name for name in names
        }
        for done in concurrent.futures.as_completed(running):
            ends[running[done]] = done.result()
            _ = written.write(
                f"{running[done]}: {done.result()}\n"
            )  # as each ends: a stopped run keeps its own
            written.flush()
            if len(ends) % 50 == 0 or len(ends) == len(names):
                print(f"{len(ends)}/{len(names)}, {datetime.datetime.now() - started}", flush=True)
    counts: dict[str, int] = {end: list(ends.values()).count(end) for end in sorted(set(ends.values()))}
    print(
        f"{len(names)} mutants in {out}, {datetime.datetime.now() - started}:",
        ", ".join(f"{count} {end}" for end, count in counts.items()),
    )
    return int(set(ends.values()) != {"killed"})


if __name__ == "__main__":
    sys.exit(main())
