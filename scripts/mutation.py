"""Mutation-test `constricter/` with mutmut, on a worktree of HEAD, and keep the mutants its tests survive.

  local/.venv/bin/python -m scripts.mutation [NAME ...] [--names FILE] [--children N]
      [--only PATTERN ...] [--keep]

Line coverage is held at 100%, so it no longer says which lines run untested; a mutant (an operator
flipped, a constant changed) the unit tests survive does. mutmut 3.8 (`uv run --with`, on
`local/.venv`'s Python) mutates a copy of the checkout at HEAD made under `local/mutation/tree`,
with the tables the build generates copied in, and runs the unit tests (not `tests/corpus`, whose
suites are the corpus runs') for each mutant, `--children` processes at once. `--only` mutates the
files matching each pattern (`constricter/fix/values/*`), for a first pass. mutmut and every mutant
run inside a sandbox of their own (`scripts/contained.py`: a PID and network namespace, the tree the
one writable folder, memory and tasks capped), so a mutant that kills by reach (a group of -1 or 0:
`guard.kill`'s, `connection`'s), deletes (the installed packages' cache sweep, under the sandbox's
own `/tmp`) or connects reaches only the run. Its forked workers and the sandbox need what a
session's sandbox denies: run it from a shell. It writes
`local/mutation/survivors-<date>.txt` (`mutmut results`); the copy is removed after unless `--keep`.
A full pass is hours of every CPU: no corpus run beside it.

With names (`constricter.trace.x_f__mutmut_3`, or a pattern with `*`) or `--names` FILE (a name a
line, with or without the ending `mutmut results` gives it: `docs/runs/mutation-*.txt` as it is),
only those mutants run: the tree is made afresh all the same (its mutants in about 40 seconds), so
the tests killing them are those at HEAD (commit new ones first). Each named mutant's outcome goes
to `local/mutation/rerun-<date>.txt`, and it exits 1 when one isn't killed. With a name or two and
`--keep`, it's the tree to read a mutant's change in, by the `mutmut show NAME` it prints.

By default `--children` is the fewer of the CPUs less two and the memory available over
`WORKER_GIB`, a tenth of the machine's kept free. mutmut's output goes to the log, less its
progress redraws (one line a minute is kept) and the tests' tracebacks, each shown once by its last
frame and line and counted at the end; while it tests mutants, the heaviest worker's memory, the
whole run's and the least the machine had free are sampled every two seconds and printed too.
"""

import argparse
import collections
import contextlib
import fnmatch
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from datetime import UTC, datetime
from pathlib import Path
from typing import Final, cast

from constricter.overrides import override
from constricter.source.words import UTF8
from scripts import contained

_ADDRESS: Final = "0x..."
_ADDRESSES: Final = "0x[0-9a-f]+"
_ALSO_COPY: Final = "also_copy"
_CHILDREN: Final = "--children"
_DO_NOT_MUTATE: Final = "do_not_mutate"
_DO_NOT_MUTATE_PATTERNS: Final = "do_not_mutate_patterns"
_FILE: Final = "file"
_FILE_METAVAR: Final = "FILE"
_FRAME: Final = "  File "
_IGNORED: Final = "Exception ignored"
_KEEP: Final = "--keep"
_LINE_ENDS: Final = "[\\r\\n]"
_NAMES: Final = "names"
_NAMES_OPTION: Final = "--names"
_NAME_METAVAR: Final = "NAME"
_ONLY: Final = "--only"
_ONLY_MUTATE: Final = "only_mutate"
_PROCESSES: Final = "[0-9]*"
_PSS: Final = "^Pss:\\s+(\\d+) kB"
_PYTEST_ARGS: Final = "pytest_add_cli_args"
_REPLACE: Final = "replace"
_STORE_TRUE: Final = "store_true"
_TOTAL: Final = "MemTotal"
_TO_READ: Final = "to read a mutant's change:"

ROOT: Final = Path(__file__).resolve().parents[1]
OUT: Final = ROOT / "local" / "mutation"
TREE: Final = OUT / "tree"
PYTHON: Final = ROOT / "local" / ".venv" / "bin" / "python"
MUTMUT: Final = "mutmut==3.8.0"  # released 2026-09-12
# What the build writes, untracked (`.gitignore`'s generated files).
GENERATED: Final = ("constricter/_version.py", "constricter/fix/tables", "stdlib_tables/partial.json")
# What the unit tests read beside `constricter/` and `tests/`, which mutmut copies into `mutants/`
# (a file at the top: it makes no folder for one). The SARIF schema the CLI's tests read from
# `local/` they fetch into `mutants/local/` themselves.
ALSO_COPY: Final = ("stdlib_tables/", ".pre-commit-hooks.yaml")
# The tests that read the package's source as text, which mutmut rewrites in its copy (every
# function a trampoline): they'd fail with no mutant active.
READ_SOURCE: Final = (
    "tests/rules/test_checker.py::test_its_own_source_follows_the_rule",
    "tests/fix/libraries/test_stdlib_tables.py::test_tables_current",
)
# The tests whose subprocesses import `constricter` from a temporary directory: mutmut's code there
# reads its `setup.cfg` from the working directory, which has none.
ELSEWHERE: Final = (
    "tests/test_trace.py::test_pytest_xdists_workers_are_recorded",
    "tests/test_trace.py::test_a_runs_forked_children_are_recorded",
)
# The lines mutmut 3.8 mutates into invalid Python, each a regular expression: a `case` pattern's
# negative number (`conversion=-1`), whose `+1` no pattern takes.
# And the lines coverage leaves out, which no test runs: line coverage is held at 100%, so
# `mutate_only_covered_lines` would leave the same mutants, and its coverage run takes the
# `sys.monitoring` hooks `constricter.trace`'s tests trace with.
UNMUTATED: Final = (r"^\s*case .*-\d", r"pragma: no cover")
# The modules mutmut can't wrap: one run on the interpreter a venv is made from, which has no mutmut
# to import (the language servers' guard, `connection._GUARD_PYTHON`), and the tracer, whose
# `sys.monitoring` callbacks read the traced code's frame one up from their own, where mutmut's
# trampolines put frames of theirs.
UNMUTATED_FILES: Final = ("constricter/cli/lsp/guard.py", "constricter/trace.py")
# The most memory one worker, with what its tests start, is taken to hold: 0.66 GiB at most, sampled
# on 90 of `cli/lsp`'s and `fix/index`'s survivors (2026-11-29, 14 workers on 16CPU/60GB), and half
# as much again. Set it from a run's "heaviest worker" line, should a heavier one be seen.
WORKER_GIB: Final = 1.0
TASKS: Final = 512  # the processes and threads one worker may hold, with what its tests start
_PREFIX: Final = "import sys; print(sys.prefix)"  # an environment's folder, as its Python prints it
GIB: Final = 1024**3
KIB: Final = 1024
EVERY: Final = 2.0  # seconds between two samples of the memory
KEPT: Final = 60.0  # seconds between two of mutmut's counts kept in the log
SPINNER: Final = re.compile(r"[⠁-⣿] ")  # what begins each of mutmut's progress redraws
COUNTS: Final = re.compile(r"\d+/\d+ ")  # a progress redraw's counts
TESTING: Final = "Running mutation testing"  # printed as the first mutant is about to run
TRACEBACK: Final = "Traceback (most recent call last):"
_FREE: Final = 10  # the machine's memory kept free: a tenth
_SPARE_CPUS: Final = 2
_READ: Final = 65536  # bytes of mutmut's output read at once
_MEMINFO: Final = Path("/proc/meminfo")
_PROC: Final = Path("/proc")
_AVAILABLE: Final = "MemAvailable"
_KILLED: Final = "killed"
_OVER: Final = True  # what the sampler's wait gives once the run is over
_PATTERN: Final = "*"  # in a mutant's name: a pattern of names
_ENDED: Final = ": "  # between a mutant's name and how it ended, in mutmut's results


def memory(field: str, meminfo: Path = _MEMINFO) -> int:
    """Read a field of `/proc/meminfo`, in bytes.

    Returns:
      It; 0 where there's none.

    """
    try:
        text: str = meminfo.read_text(encoding=UTF8)
    except OSError:
        return 0
    found: re.Match[str] | None = re.search(rf"^{field}:\s+(\d+) kB", text, re.MULTILINE)
    return int(found[1]) * KIB if found else 0


def children(cpus: int | None, total: int, available: int) -> int:
    """Size the workers: by the CPUs, and by the memory free beyond a tenth of the machine's.

    Returns:
      The fewer, at least 1; by the CPUs alone where the memory isn't known.

    """
    by_cpu: int = max(1, (cpus or 1) - _SPARE_CPUS)
    if not total:
        return by_cpu
    by_memory: int = int((available - total / _FREE) / (WORKER_GIB * GIB))
    return max(1, min(by_cpu, by_memory))


def parents(proc: Path = _PROC) -> dict[int, list[int]]:
    """Map each running process to its children, from `/proc`.

    Returns:
      Each parent's children's ids.

    """
    found: dict[int, list[int]] = collections.defaultdict(list)
    each: Path
    for each in proc.glob(_PROCESSES):
        try:
            # `pid (name) state ppid ...`: the name may hold spaces and parentheses
            parent: int = int((each / "stat").read_text(encoding=UTF8).rpartition(")")[2].split()[1])
        except (OSError, ValueError, IndexError):
            continue
        found[parent].append(int(each.name))
    return found


def held(pid: int, children_of: dict[int, list[int]], proc: Path = _PROC) -> int:
    """Sum the proportional set sizes of a process and all it started: shared pages count in part in each.

    Returns:
      The bytes.

    """
    text: str = ""
    with contextlib.suppress(OSError):  # gone, or not ours
        text = (proc / str(pid) / "smaps_rollup").read_text(encoding=UTF8)
    found: re.Match[str] | None = re.search(_PSS, text, re.MULTILINE)
    own: int = int(found[1]) * KIB if found else 0
    return own + sum(held(child, children_of, proc) for child in children_of.get(pid, []))


class Sampler(threading.Thread):
    """Sample a run's memory once `testing` is set: its workers', its own and what the machine has free.

    A worker is a child of mutmut's process (the one `uv run` starts), with all it starts itself.
    """

    def __init__(self, uv: int) -> None:
        """Watch the run `uv run` started as process `uv`."""
        super().__init__(daemon=True)
        self.uv: int = uv
        self.testing: threading.Event = threading.Event()
        self.over: threading.Event = threading.Event()
        self.worker: int = 0
        self.whole: int = 0
        self.free: int = memory(_AVAILABLE)

    @override
    def run(self) -> None:
        """Sample every two seconds, once testing, until the run is over."""
        _: bool
        for _ in iter(lambda: self.over.wait(EVERY), _OVER):
            if self.testing.is_set():
                self.sample()

    def sample(self) -> None:
        """Take the heaviest worker's memory, the whole run's, and the least free, so far."""
        children_of: dict[int, list[int]] = parents()
        workers: list[int] = [
            held(worker, children_of)
            for main in children_of.get(self.uv, [])
            for worker in children_of.get(main, [])
        ]
        self.worker = max([self.worker, *workers])
        self.whole = max(self.whole, held(self.uv, children_of))
        self.free = min(self.free, memory(_AVAILABLE))

    def told(self) -> str:
        """Say what was sampled.

        Returns:
          A line.

        """
        total: int = memory(_TOTAL) or 1
        return (
            f"memory: heaviest worker {self.worker / GIB:.2f} GiB, the whole run {self.whole / GIB:.1f},"
            f" least free {self.free / GIB:.1f} of {total / GIB:.0f} ({self.free / total:.0%})"
        )


class Log:
    """Pass mutmut's output on to the log, less its progress redraws and the tracebacks already shown."""

    def __init__(self) -> None:
        """Start with nothing seen."""
        self.title: str = ""
        self.counts: str = ""
        self.told: float = 0.0
        self.block: list[str] = []
        self.seen: collections.Counter[str] = collections.Counter()

    def part(self, text: str) -> None:
        """Take what was written up to a carriage return or a newline."""
        text = text.rstrip()
        if SPINNER.match(text):
            self.progress(text[2:].strip())
        elif text.startswith(TRACEBACK):
            self.flush()
            self.block = [text]
        elif self.block and (text.startswith(" ") or not text):
            self.block.append(text)
        elif self.block:
            self.block.append(text)
            self.flush()
        elif text.startswith(_IGNORED):
            self.once(re.sub(_ADDRESSES, _ADDRESS, text), text)
        else:
            print(text, flush=True)

    def progress(self, text: str) -> None:
        """Take a progress redraw: its counts once a minute, a new title each time."""
        if not COUNTS.match(text):
            self.retitled(text)
            return
        self.counts = text
        if time.monotonic() - self.told >= KEPT:
            self.tell_counts()

    def retitled(self, text: str) -> None:
        """Print a redraw's title where it's new."""
        if text != self.title:
            self.title = text
            print(text, flush=True)

    def tell_counts(self) -> None:
        """Print the latest counts not yet printed."""
        if self.counts:
            print(self.counts, flush=True)
            self.counts, self.told = "", time.monotonic()

    def flush(self) -> None:
        """End a traceback: shown whole the first time its last frame and line are seen."""
        if not self.block:
            return
        frames: list[str] = [line.strip() for line in self.block if line.startswith(_FRAME)]
        self.once(f"{self.block[-1]} | {frames[-1] if frames else ''}", "\n".join(self.block))
        self.block = []

    def once(self, key: str, text: str) -> None:
        """Print `text` the first time `key` is seen, and count it each time."""
        self.seen[key] += 1
        if self.seen[key] == 1:
            print(text, flush=True)

    def end(self) -> None:
        """End the log: the last traceback, the last counts, and each line seen more than once."""
        self.flush()
        self.tell_counts()
        key: str
        count: int
        for key, count in self.seen.most_common():
            if count > 1:
                print(f"{count} times: {key}", flush=True)


def _listed(key: str, values: list[str]) -> list[str]:
    """Give a `setup.cfg` list, which mutmut reads one item a line.

    Returns:
      Its lines.

    """
    return [f"{key}=", *(f"    {value}" for value in values)]


def config(only: list[str], root: Path = ROOT) -> str:
    """Write mutmut's `setup.cfg` section for the copy.

    Returns:
      Its text.

    """
    arguments: list[str] = ["--ignore=tests/corpus", "-p", "no:randomly", "-q"]
    arguments += [f"--deselect={test}" for test in READ_SOURCE + ELSEWHERE]
    lines: list[str] = [
        "[mutmut]",
        "source_paths=constricter/",
        "pytest_add_cli_args_test_selection=tests/",
        *_listed(_PYTEST_ARGS, arguments),
        *_listed(_ALSO_COPY, [path for path in ALSO_COPY if (root / path).exists()]),
        *_listed(_DO_NOT_MUTATE_PATTERNS, list(UNMUTATED)),
        *_listed(_DO_NOT_MUTATE, list(UNMUTATED_FILES)),
    ]
    if only:
        lines += _listed(_ONLY_MUTATE, only)
    return "\n".join(lines) + "\n"


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    """Run a command, echoing it first.

    Returns:
      What it did, its output kept.

    """
    print("+", " ".join(command), flush=True)
    return subprocess.run(command, cwd=cwd, check=False, text=True, capture_output=True)


def relay(output: int, sampler: Sampler) -> None:
    """Pass mutmut's output, until it closes, through `Log`, and start the sampler once testing."""
    log: Log = Log()
    rest: str = ""
    data: bytes
    for data in iter(lambda: os.read(output, _READ), b""):
        parts: list[str]
        *parts, rest = re.split(_LINE_ENDS, rest + data.decode(errors=_REPLACE))
        part: str
        for part in parts:
            if part.startswith(TESTING):
                sampler.testing.set()
            log.part(part)
    log.part(rest)
    log.end()


def mutate(command: list[str], cwd: Path) -> int:
    """Run mutmut, its output through `Log`, its memory sampled.

    Returns:
      Its status.

    Raises:
      RuntimeError: its output wasn't piped.

    """
    process: subprocess.Popen[bytes]
    with subprocess.Popen(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT) as process:
        sampler: Sampler = Sampler(process.pid)
        sampler.start()
        if process.stdout is None:
            message: str = "mutmut's output isn't piped"
            raise RuntimeError(message)
        relay(process.stdout.fileno(), sampler)
        status: int = process.wait()
    sampler.over.set()
    sampler.join()
    print(sampler.told() if sampler.testing.is_set() else "memory: no mutant ran", flush=True)
    return status


def named(names: list[str], file: Path | None) -> list[str]:
    """List the mutants asked for: the command's, then a file's, an ending `: survived` dropped.

    Returns:
      Their names.

    """
    lines: list[str] = file.read_text(encoding=UTF8).splitlines() if file else []
    read: list[str] = [line.partition(":")[0].strip() for line in lines]
    return [*names, *(name for name in read if name)]


def rerun(results: str, names: list[str], out: Path) -> bool:
    """Write each named mutant's outcome to `out`, and say what they came to.

    Returns:
      Whether all were found and killed.

    """
    exact: set[str] = set(names)
    patterns: list[str] = [name for name in names if _PATTERN in name]

    def asked(line: str) -> bool:
        name: str = line.partition(_ENDED)[0]
        return name in exact or any(fnmatch.fnmatch(name, pattern) for pattern in patterns)

    kept: list[str] = [
        line.strip() for line in results.splitlines() if _ENDED in line and asked(line.strip())
    ]
    _ = out.write_text("".join(f"{line}\n" for line in kept), encoding=UTF8)
    ends: collections.Counter[str] = collections.Counter(line.partition(_ENDED)[2] for line in kept)
    print(f"{len(kept)} mutants in {out}:", ", ".join(f"{count} {end}" for end, count in ends.most_common()))
    missing: set[str] = exact - {line.partition(_ENDED)[0] for line in kept} - set(patterns)
    name: str
    for name in sorted(missing):
        print(f"no such mutant: {name}")
    return bool(kept) and not missing and set(ends) == {_KILLED}


def _copied(tree: Path) -> None:
    """Copy into the tree what the build generates, which git doesn't track."""
    each: str
    for each in GENERATED:
        source: Path = ROOT / each
        target: Path = tree / each
        _ = (
            shutil.copytree(source, target, dirs_exist_ok=True)
            if source.is_dir()
            else shutil.copy2(source, target)
        )


def mutmut_prefix() -> Path:
    """Find the environment `uv run --with mutmut` runs in, made outside any sandbox: it runs no mutant.

    Returns:
      Its folder, whose `bin/python` has mutmut and `local/.venv`'s packages.

    """
    found: subprocess.CompletedProcess[str] = subprocess.run(
        ["uv", "run", "--no-project", "--python", str(PYTHON), "--with", MUTMUT, "python", "-c", _PREFIX],
        check=True,
        capture_output=True,
        text=True,
    )
    return Path(found.stdout.strip())


def reads(prefix: Path) -> list[Path]:
    """List what a sandboxed run of the tests reads beside its copy: never a folder with a live socket.

    Returns:
      The venv, the interpreter it's made from, mutmut's environment at `prefix`, and the
      checkout's git folder (a worktree's link to it).

    """
    return [PYTHON.parents[1], contained.base(PYTHON.parents[1]), prefix, ROOT / ".git"]


def tested(names: list[str], args: argparse.Namespace) -> int:
    """Mutate the tree and run the tests on its mutants, then record what survived.

    mutmut runs in a sandbox of its own (`scripts.contained`): its PID and network namespace, the
    tree its one writable folder, its memory capped at its workers' `WORKER_GIB` and one more.

    Returns:
      1 where named mutants aren't all killed, else 0.

    """
    _copied(TREE)
    _ = (TREE / "setup.cfg").write_text(config(cast("list[str]", args.only)), encoding=UTF8)
    uv: list[str] = ["uv", "run", "--no-project", "--python", str(PYTHON), "--with", MUTMUT, "mutmut"]
    workers: int = cast("int", args.children) or children(
        os.cpu_count(),
        memory(_TOTAL),
        memory(_AVAILABLE),
    )
    print(f"{workers} workers")
    prefix: Path = mutmut_prefix()
    started: datetime = datetime.now(UTC).astimezone()
    mutated: int = mutate(
        contained.wrapped(
            [str(prefix / "bin" / "python"), "-m", "mutmut", "run", "--max-children", str(workers), *names],
            cwd=TREE,
            places=(reads(prefix), [TREE]),
            environment={},
            caps=(workers * WORKER_GIB + 1, workers * TASKS),
        ),
        TREE,
    )
    print(f"mutmut run: exit {mutated}, {datetime.now(UTC).astimezone() - started}")
    results: subprocess.CompletedProcess[str] = run(
        [*uv, "results", *(["--all=true"] if names else [])],
        TREE,
    )
    status: int = 0
    if names:
        status = int(not rerun(results.stdout, names, OUT / f"rerun-{started:%Y-%m-%d-%H%M}.txt"))
    else:
        out: Path = OUT / f"survivors-{started:%Y-%m-%d-%H%M}.txt"
        _ = out.write_text(results.stdout + results.stderr, encoding=UTF8)
        print(f"{len(results.stdout.splitlines())} lines in {out}")
    if cast("bool", args.keep):
        print(_TO_READ, " ".join([*uv, "show", "NAME"]), f"(in {TREE})")
    return status


def main(argv: list[str]) -> int:
    """Make the tree, test its mutants, and remove it unless `--keep`.

    Returns:
      1 where the tree can't be made or named mutants aren't all killed, else 0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument(_NAMES, nargs="*", metavar=_NAME_METAVAR)
    _ = parser.add_argument(_NAMES_OPTION, dest=_FILE, type=Path, metavar=_FILE_METAVAR)
    _ = parser.add_argument(_CHILDREN, type=int, default=0)
    _ = parser.add_argument(_ONLY, nargs="*", default=[])
    _ = parser.add_argument(_KEEP, action=_STORE_TRUE)
    args: argparse.Namespace = parser.parse_args(argv)
    file: Path | None = cast("Path | None", args.file)
    names: list[str] = named(cast("list[str]", args.names), file)
    if file and not names:
        print(f"no name in {file}")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    if TREE.exists():
        print(f"{TREE} is there already: remove it (`git worktree remove --force {TREE}`) first")
        return 1
    added: subprocess.CompletedProcess[str] = run(
        ["git", "worktree", "add", "--detach", str(TREE), "HEAD"],
        ROOT,
    )
    if added.returncode:
        print(added.stderr)
        return added.returncode
    try:
        return tested(names, args)
    finally:
        if not cast("bool", args.keep):
            removed: subprocess.CompletedProcess[str] = run(
                ["git", "worktree", "remove", "--force", str(TREE)],
                ROOT,
            )
            if removed.returncode:
                print(removed.stderr)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
