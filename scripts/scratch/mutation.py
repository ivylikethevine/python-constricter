"""Mutation-test `constricter/` with mutmut, on a worktree of HEAD, and keep the mutants its tests survive.

  python3 scripts/scratch/mutation.py [NAME ...] [--names FILE] [--children N] [--only PATTERN ...] [--keep]

Line coverage is held at 100%, so it no longer says which lines run untested; a mutant (an operator
flipped, a constant changed) the unit tests survive does. mutmut 3.8 (`uv run --with`, on
`local/.venv`'s Python) mutates a copy of the checkout at HEAD made under `local/mutation/tree`,
with the tables the build generates copied in, and runs the unit tests (not `tests/corpus`, whose
suites are the corpus runs') for each mutant, `--children` processes at once. `--only` mutates the
files matching each pattern (`constricter/fix/values/*`), for a first pass. Its forked workers need
what the sandbox denies: run it from a shell, or outside the sandbox. It writes
`local/mutation/survivors-<date>.txt` (`mutmut results`); the copy is removed after unless `--keep`.
A full pass is hours of every CPU: no corpus run beside it.

With names (`constricter.trace.x_f__mutmut_3`, or a pattern with `*`) or `--names` FILE (a name a
line, with or without the ending `mutmut results` gives it: `docs/runs/mutation-*.txt` as it is), only those mutants
run: the tree is made afresh all the same (its mutants in about 40 seconds), so the tests killing
them are those at HEAD (commit new ones first). Each named mutant's outcome goes to
`local/mutation/rerun-<date>.txt`, and it exits 1 when one isn't killed. With a name or two and
`--keep`, it's the tree to read a mutant's change in, by the `mutmut show NAME` it prints.

By default `--children` is the fewer of the CPUs less two and the memory available over
`WORKER_GIB`, a tenth of the machine's kept free. mutmut's output goes to the log, less its
progress redraws (one line a minute is kept) and the tests' tracebacks, each shown once by its last
frame and line and counted at the end; while it tests mutants, the heaviest worker's memory, the
whole run's and the least the machine had free are sampled every two seconds and printed too.
"""

import argparse
import collections
import datetime
import fnmatch
import os
import re
import shutil
import subprocess
import sys
import threading
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local" / "mutation"
TREE = OUT / "tree"
PYTHON = ROOT / "local" / ".venv" / "bin" / "python"
MUTMUT = "mutmut==3.8.0"  # released 2026-09-12
# What the build writes, untracked (`.gitignore`'s generated files).
GENERATED = ("constricter/_version.py", "constricter/fix/tables", "stdlib_tables/partial.json")
# What the unit tests read beside `constricter/` and `tests/`, which mutmut copies into `mutants/`
# (a file at the top: it makes no folder for one). The SARIF schema the CLI's tests read from
# `local/` they fetch into `mutants/local/` themselves.
ALSO_COPY = ("stdlib_tables/", ".pre-commit-hooks.yaml")
# The tests that read the package's source as text, which mutmut rewrites in its copy (every
# function a trampoline): they'd fail with no mutant active.
READ_SOURCE = (
    "tests/rules/test_checker.py::test_its_own_source_follows_the_rule",
    "tests/fix/libraries/test_stdlib_tables.py::test_tables_current",
)
# The tests whose subprocesses import `constricter` from a temporary directory: mutmut's code there
# reads its `setup.cfg` from the working directory, which has none.
ELSEWHERE = (
    "tests/test_trace.py::test_pytest_xdists_workers_are_recorded",
    "tests/test_trace.py::test_a_runs_forked_children_are_recorded",
)

# The lines mutmut 3.8 mutates into invalid Python, each a regular expression: a `case` pattern's
# negative number (`conversion=-1`), whose `+1` no pattern takes.
# And the lines coverage leaves out, which no test runs: line coverage is held at 100%, so
# `mutate_only_covered_lines` would leave the same mutants, and its coverage run takes the
# `sys.monitoring` hooks `constricter.trace`'s tests trace with.
UNMUTATED = (r"^\s*case .*-\d", r"pragma: no cover")
# The modules mutmut can't wrap: one run on the interpreter a venv is made from, which has no mutmut
# to import (the language servers' guard, `connection._GUARD_PYTHON`), and the tracer, whose
# `sys.monitoring` callbacks read the traced code's frame one up from their own, where mutmut's
# trampolines put frames of theirs.
UNMUTATED_FILES = ("constricter/cli/lsp/guard.py", "constricter/trace.py")
# The most memory one worker, with what its tests start, is taken to hold: 0.66 GiB at most, sampled
# on 90 of `cli/lsp`'s and `fix/index`'s survivors (2026-11-29, 14 workers on 16CPU/60GB), and half
# as much again. Set it from a run's "heaviest worker" line, should a heavier one be seen.
WORKER_GIB = 1.0
GIB = 1024**3
EVERY = 2.0  # seconds between two samples of the memory
KEPT = 60.0  # seconds between two of mutmut's counts kept in the log
SPINNER = re.compile(r"[⠁-⣿] ")  # what begins each of mutmut's progress redraws
TESTING = "Running mutation testing"  # printed as the first mutant is about to run


def memory(field: str) -> int:
    """Read a field of `/proc/meminfo`, in bytes: 0 where there's none."""
    try:
        text = Path("/proc/meminfo").read_text(encoding="utf-8")
    except OSError:
        return 0
    found = re.search(rf"^{field}:\s+(\d+) kB", text, re.MULTILINE)
    return int(found[1]) * 1024 if found else 0


def children() -> int:
    """Size the workers: by the CPUs, and by the memory free beyond a tenth of the machine's."""
    by_cpu = max(1, (os.cpu_count() or 1) - 2)
    total = memory("MemTotal")
    if not total:
        return by_cpu
    by_memory = int((memory("MemAvailable") - total / 10) / (WORKER_GIB * GIB))
    return max(1, min(by_cpu, by_memory))


class Sampler(threading.Thread):
    """Sample a run's memory once `testing` is set: its workers', its own and what the machine has free.

    A worker is a child of mutmut's process (the one `uv run` starts), with all it starts itself. Its
    memory is its processes' proportional set sizes: pages shared by several count in part in each.
    """

    def __init__(self, uv: int) -> None:
        super().__init__(daemon=True)
        self.uv = uv
        self.testing = threading.Event()
        self.over = threading.Event()
        self.worker = 0
        self.whole = 0
        self.free = memory("MemAvailable")

    def run(self) -> None:
        while not self.over.wait(EVERY):
            if self.testing.is_set():
                self.sample()

    def sample(self) -> None:
        parents: dict[int, list[int]] = collections.defaultdict(list)
        for each in Path("/proc").glob("[0-9]*"):
            try:
                # `pid (name) state ppid ...`: the name may hold spaces and parentheses
                parent = int((each / "stat").read_text(encoding="utf-8").rpartition(")")[2].split()[1])
            except (OSError, ValueError, IndexError):
                continue
            parents[parent].append(int(each.name))

        def held(pid: int) -> int:
            try:
                text = Path(f"/proc/{pid}/smaps_rollup").read_text(encoding="utf-8")
                found = re.search(r"^Pss:\s+(\d+) kB", text, re.MULTILINE)
                own = int(found[1]) * 1024 if found else 0
            except OSError:  # gone, or not ours
                own = 0
            return own + sum(held(child) for child in parents[pid])

        mains = parents[self.uv]
        workers = [held(worker) for main in mains for worker in parents[main]]
        self.worker = max([self.worker, *workers])
        self.whole = max(self.whole, held(self.uv))
        self.free = min(self.free, memory("MemAvailable"))

    def told(self) -> str:
        total = memory("MemTotal") or 1
        return (
            f"memory: heaviest worker {self.worker / GIB:.2f} GiB, the whole run {self.whole / GIB:.1f},"
            f" least free {self.free / GIB:.1f} of {total / GIB:.0f} ({self.free / total:.0%})"
        )


class Log:
    """Pass mutmut's output on to the log, less its progress redraws and the tracebacks already shown."""

    def __init__(self) -> None:
        self.title = ""
        self.counts = ""
        self.told = 0.0
        self.block: list[str] = []
        self.seen: collections.Counter[str] = collections.Counter()

    def part(self, text: str) -> None:
        """Take what was written up to a carriage return or a newline."""
        text = text.rstrip()
        if SPINNER.match(text):
            self.progress(text[2:].strip())
        elif text.startswith("Traceback (most recent call last):"):
            self.flush()
            self.block = [text]
        elif self.block and (text.startswith(" ") or not text):
            self.block.append(text)
        elif self.block:
            self.block.append(text)
            self.flush()
        elif text.startswith("Exception ignored"):
            self.once(re.sub(r"0x[0-9a-f]+", "0x...", text), text)
        else:
            print(text, flush=True)

    def progress(self, text: str) -> None:
        if re.match(r"\d+/\d+ ", text):
            self.counts = text
            if time.monotonic() - self.told >= KEPT:
                self.tell_counts()
        elif text != self.title:
            self.title = text
            print(text, flush=True)

    def tell_counts(self) -> None:
        if self.counts:
            print(self.counts, flush=True)
            self.counts, self.told = "", time.monotonic()

    def flush(self) -> None:
        """End a traceback: shown whole the first time its last frame and line are seen."""
        if not self.block:
            return
        frames = [line.strip() for line in self.block if line.startswith("  File ")]
        self.once(f"{self.block[-1]} | {frames[-1] if frames else ''}", "\n".join(self.block))
        self.block = []

    def once(self, key: str, text: str) -> None:
        self.seen[key] += 1
        if self.seen[key] == 1:
            print(text, flush=True)

    def end(self) -> None:
        self.flush()
        self.tell_counts()
        for key, count in self.seen.most_common():
            if count > 1:
                print(f"{count} times: {key}", flush=True)


def _listed(key: str, values: list[str]) -> list[str]:
    """Give a `setup.cfg` list, which mutmut reads one item a line."""
    return [f"{key}=", *(f"    {value}" for value in values)]


def config(only: list[str]) -> str:
    """Write mutmut's `setup.cfg` section for the copy."""
    arguments: list[str] = ["--ignore=tests/corpus", "-p", "no:randomly", "-q"]
    arguments += [f"--deselect={test}" for test in READ_SOURCE + ELSEWHERE]
    lines = [
        "[mutmut]",
        "source_paths=constricter/",
        "pytest_add_cli_args_test_selection=tests/",
        *_listed("pytest_add_cli_args", arguments),
        *_listed("also_copy", [path for path in ALSO_COPY if (ROOT / path).exists()]),
        *_listed("do_not_mutate_patterns", list(UNMUTATED)),
        *_listed("do_not_mutate", list(UNMUTATED_FILES)),
    ]
    if only:
        lines += _listed("only_mutate", only)
    return "\n".join(lines) + "\n"


def run(command: list[str], cwd: Path) -> subprocess.CompletedProcess[str]:
    print("+", " ".join(command), flush=True)
    return subprocess.run(command, cwd=cwd, check=False, text=True, capture_output=True)


def mutate(command: list[str], cwd: Path) -> int:
    """Run mutmut, its output through `Log`, its memory sampled."""
    process = subprocess.Popen(command, cwd=cwd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    sampler, log = Sampler(process.pid), Log()
    sampler.start()
    assert process.stdout is not None
    rest = ""
    while data := os.read(process.stdout.fileno(), 65536):
        *parts, rest = re.split(r"[\r\n]", rest + data.decode(errors="replace"))
        for part in parts:
            if part.startswith(TESTING):
                sampler.testing.set()
            log.part(part)
    log.part(rest)
    log.end()
    status = process.wait()
    sampler.over.set()
    sampler.join()
    print(sampler.told() if sampler.testing.is_set() else "memory: no mutant ran", flush=True)
    return status


def named(names: list[str], file: Path | None) -> list[str]:
    """List the mutants asked for: the command's, then a file's, an ending `: survived` dropped."""
    listed = list(names)
    if file:
        for line in file.read_text(encoding="utf-8").splitlines():
            if name := line.partition(":")[0].strip():
                listed.append(name)
    return listed


def rerun(results: str, names: list[str], out: Path) -> bool:
    """Write each named mutant's outcome to `out`; say whether all were killed."""
    exact, patterns = set(names), [name for name in names if "*" in name]
    kept = [
        line.strip()
        for line in results.splitlines()
        if ": " in line
        and (
            (name := line.strip().partition(": ")[0]) in exact
            or any(fnmatch.fnmatch(name, p) for p in patterns)
        )
    ]
    out.write_text("".join(f"{line}\n" for line in kept), encoding="utf-8")
    ends = collections.Counter(line.partition(": ")[2] for line in kept)
    print(f"{len(kept)} mutants in {out}:", ", ".join(f"{count} {end}" for end, count in ends.most_common()))
    missing = exact - {line.partition(": ")[0] for line in kept} - set(patterns)
    for name in sorted(missing):
        print(f"no such mutant: {name}")
    return bool(kept) and not missing and set(ends) == {"killed"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*", metavar="NAME")
    parser.add_argument("--names", dest="file", type=Path, metavar="FILE")
    parser.add_argument("--children", type=int, default=0)
    parser.add_argument("--only", nargs="*", default=[])
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()
    names = named(args.names, args.file)
    if args.file and not names:
        print(f"no name in {args.file}")
        return 1
    OUT.mkdir(parents=True, exist_ok=True)
    if TREE.exists():
        print(f"{TREE} is there already: remove it (`git worktree remove --force {TREE}`) first")
        return 1
    added = run(["git", "worktree", "add", "--detach", str(TREE), "HEAD"], ROOT)
    if added.returncode:
        print(added.stderr)
        return added.returncode
    status = 0
    try:
        for each in GENERATED:
            source, target = ROOT / each, TREE / each
            if source.is_dir():
                shutil.copytree(source, target, dirs_exist_ok=True)
            else:
                shutil.copy2(source, target)
        (TREE / "setup.cfg").write_text(config(args.only), encoding="utf-8")
        uv = ["uv", "run", "--no-project", "--python", str(PYTHON), "--with", MUTMUT, "mutmut"]
        workers = args.children or children()
        print(f"{workers} workers")
        started = datetime.datetime.now()
        mutated = mutate([*uv, "run", "--max-children", str(workers), *names], TREE)
        print(f"mutmut run: exit {mutated}, {datetime.datetime.now() - started}")
        results = run([*uv, "results", *(["--all=true"] if names else [])], TREE)
        if names:
            killed = rerun(results.stdout, names, OUT / f"rerun-{started:%Y-%m-%d-%H%M}.txt")
            status = int(not killed)
        else:
            out = OUT / f"survivors-{started:%Y-%m-%d-%H%M}.txt"
            out.write_text(results.stdout + results.stderr, encoding="utf-8")
            print(f"{len(results.stdout.splitlines())} lines in {out}")
        if args.keep:
            print("to read a mutant's change:", " ".join([*uv, "show", "NAME"]), f"(in {TREE})")
    finally:
        if not args.keep:
            removed = run(["git", "worktree", "remove", "--force", str(TREE)], ROOT)
            if removed.returncode:
                print(removed.stderr)
    return status


if __name__ == "__main__":
    sys.exit(main())
