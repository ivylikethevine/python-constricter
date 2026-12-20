"""Mutation-test the two modules mutmut can't wrap, each mutant written whole into a copy of the checkout.

  uv run --no-project --python local/.venv/bin/python --with mutmut==3.8.0 \
      python -u -m scripts.scratch.flat_mutants [--at-once N] [--list] [--keep] [NAME ...]

`scripts/mutation.py` leaves out `constricter/cli/lsp/guard.py`, run on the interpreter a venv is
made from, which has no mutmut to import, and `constricter/trace.py`, whose `sys.monitoring`
callbacks read the frame one up from theirs, where mutmut's trampolines put frames. This takes
mutmut 3.8's own mutations of each (`create_mutations`, with `scripts/mutation.py`'s unmutated
lines), names them as mutmut would (`constricter.trace.x_main__mutmut_3`), and writes each in turn
into a copy of the package and its tests under `local/mutation/flat.XXXXXXXX/`: no trampoline, so
the module runs as it does unmutated. The tests in `TESTS` run there on `local/.venv`'s Python, the
copy first on `PYTHONPATH`, so what they start (pytest-xdist's workers, a forked child, the guard
by its path) runs the mutant too: `test_trace.py`'s two tests `scripts/mutation.py` deselects
included. Each run is in a sandbox of its own (`scripts/contained.py`: a PID and network namespace,
the copy the one writable folder, capped): the guard's mutants turn its kill's target into -1 or 0,
which reaches only the run there. Each module's tests run once unmutated first, and must pass.

Each mutant's outcome (`killed`, with pytest's exit where it isn't 1, `survived`, `timeout`,
`invalid` where it doesn't compile) goes to `local/mutation/flat-<date>.txt` as it ends, and each
survivor's diff to `flat-<date>.diff`. With names (or patterns with `*`), or `--names FILE` of
them a line (`flat-<date>.txt` as it is), only those run. `--list`
writes every mutant's diff to `flat-<date>.diff` and runs nothing. `--at-once` copies, each running
one mutant (default 2). The copies are removed after unless `--keep`.
"""

import argparse
import concurrent.futures
import dataclasses
import difflib
import fnmatch
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import UTC, datetime
from pathlib import Path

import libcst as cst
from mutmut import configuration
from mutmut.mutation.file_mutation import create_mutations, deep_replace
from mutmut.mutation.trampoline_templates import mangle_function_name

from scripts import contained
from scripts.mutation import UNMUTATED, named

ROOT: Path = Path(__file__).resolve().parents[2]
OUT: Path = ROOT / "local" / "mutation"
PYTHON: Path = ROOT / "local" / ".venv" / "bin" / "python"
COPY_PREFIX: str = "flat."
COPY_NAME: re.Pattern[str] = re.compile(r"flat\.[A-Za-z0-9_]{8}")
# What a copy holds: the package with what the build generates, the tests but the corpus's, and what
# the tests read beside them.
COPIED_DIRS: tuple[str, ...] = ("constricter", "tests", "stdlib_tables")
COPIED_FILES: tuple[str, ...] = ("pyproject.toml", ".pre-commit-hooks.yaml")
SKIPPED: tuple[str, ...] = ("__pycache__", "*.so", "corpus", ".pytest_cache")
# Each module and the tests that cover it.
TESTS: dict[str, tuple[str, ...]] = {
    "constricter/cli/lsp/guard.py": ("tests/cli/lsp/test_guard.py",),
    "constricter/trace.py": (
        "tests/test_trace.py",
        "tests/test_trace_hooks.py",
        "tests/test_witness.py",
        "tests/test_traced.py",
    ),
}
PYTEST: tuple[str, ...] = (
    "-p",
    "no:randomly",
    "-q",
    "-x",
    "--no-header",
    "--tb=line",
)
SLACK: float = 3.0  # a mutant's tests may take this many times the unmutated run's, and a minute more
MEMORY_GIB: float = 2.0  # the most a mutant's tests and what they start may hold
TASKS: int = 512  # the most processes and threads they may hold
KILLED: str = "killed"
SURVIVED: str = "survived"
TIMEOUT: str = "timeout"


@dataclasses.dataclass
class _Config:
    """The one setting of mutmut's that `create_mutations` reads."""

    do_not_mutate_patterns: list[str]


@dataclasses.dataclass
class Mutant:
    """One mutation of a module: its mutmut name, its file and its whole mutated source."""

    name: str
    path: str
    code: str
    diff: str


def mutants_of(path: str) -> list[Mutant]:
    """Make mutmut's mutants of a module, each a whole mutated source, numbered as mutmut numbers them.

    Returns:
      Them, in mutmut's order.

    """
    configuration._config = _Config(list(UNMUTATED))  # noqa: SLF001  # what `get_ignored_lines` reads
    source: str = (ROOT / path).read_text(encoding="utf-8")
    module, mutations, _, _ = create_mutations(path, source)
    classes: dict[cst.CSTNode, str] = {
        method: statement.name.value
        for statement in module.body
        if isinstance(statement, cst.ClassDef) and isinstance(statement.body, cst.IndentedBlock)
        for method in statement.body.body
    }
    dotted: str = path.removesuffix(".py").replace("/", ".")
    counts: dict[str, int] = {}
    found: list[Mutant] = []
    for mutation in mutations:
        function: cst.CSTNode | None = mutation.contained_by_top_level_function
        # mutmut keeps only what's inside a function or a method: a class attribute's mutation (its
        # provider marks every statement of a class's body) gets no trampoline.
        if not isinstance(function, cst.FunctionDef):
            continue
        mangled: str = mangle_function_name(name=function.name.value, class_name=classes.get(function))
        counts[mangled] = counts.get(mangled, 0) + 1
        mutated = deep_replace(module, mutation.original_node, mutation.mutated_node)
        code: str = mutated.code if isinstance(mutated, cst.Module) else source
        diff: str = "".join(
            difflib.unified_diff(source.splitlines(True), code.splitlines(True), path, path, n=1)
        )
        found.append(Mutant(f"{dotted}.{mangled}__mutmut_{counts[mangled]}", path, code, diff))
    return found


def copied(into: Path) -> Path:
    """Make a copy of the package and its tests under `into`.

    Returns:
      Its folder.

    """
    copy: Path = Path(tempfile.mkdtemp(prefix=COPY_PREFIX, dir=into))
    ignore = shutil.ignore_patterns(*SKIPPED)
    for each in COPIED_DIRS:
        shutil.copytree(ROOT / each, copy / each, ignore=ignore)
    for each in COPIED_FILES:
        shutil.copy2(ROOT / each, copy / each)
    return copy


def removed(copy: Path) -> None:
    """Remove a copy this made, and nothing else."""
    if copy.parent == OUT and COPY_NAME.fullmatch(copy.name):
        shutil.rmtree(copy)
    else:
        print(f"not removed, not a copy of this script's: {copy}")


def unbytecoded(copy: Path, path: str) -> None:
    """Remove the module's compiled bytecode in the copy, which a rewrite in the same second may not stale."""
    target: Path = copy / path
    for each in (target.parent / "__pycache__").glob(f"{target.stem}.*.pyc"):
        each.unlink(missing_ok=True)


def tested(copy: Path, path: str, limit: float | None) -> tuple[str, float, str]:
    """Run the module's tests in a copy, as it now is.

    Returns:
      How they ended, their seconds, and the tail of their output.

    """
    started: float = time.monotonic()
    # In a sandbox of its own (`scripts.contained`): a mutant killing by reach reaches only the run,
    # and a timeout kills the sandbox, its PID namespace and every process in it with it.
    with subprocess.Popen(
        contained.wrapped(
            [str(PYTHON), "-m", "pytest", *PYTEST, *TESTS[path]],
            cwd=copy,
            places=([PYTHON.parents[1], contained.base(PYTHON.parents[1]), ROOT / ".git"], [copy]),
            environment={"PYTHONPATH": str(copy)},
            caps=(MEMORY_GIB, TASKS),
        ),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    ) as process:
        try:
            output: str = process.communicate(timeout=limit)[0]
        except subprocess.TimeoutExpired:
            process.kill()  # the sandbox, this process's own child
            process.communicate()
            return TIMEOUT, time.monotonic() - started, ""
    status: int = process.returncode
    # mutmut's reading: any failing exit is a kill; pytest's own failure (1) is the usual one.
    end: str = SURVIVED if status == 0 else KILLED if status == 1 else f"{KILLED} (exit {status})"
    return end, time.monotonic() - started, output[-2000:]


def judged(mutant: Mutant, copies: "queue.Queue[Path]", limits: dict[str, float]) -> str:
    """Write a mutant into a free copy, run its module's tests there, and put the module back.

    Returns:
      How the tests ended.

    """
    try:
        compile(mutant.code, mutant.path, "exec")
    except SyntaxError:
        return "invalid"
    copy: Path = copies.get()
    target: Path = copy / mutant.path
    original: str = target.read_text(encoding="utf-8")
    try:
        target.write_text(mutant.code, encoding="utf-8")
        unbytecoded(copy, mutant.path)
        return tested(copy, mutant.path, limits[mutant.path])[0]
    finally:
        target.write_text(original, encoding="utf-8")
        unbytecoded(copy, mutant.path)
        copies.put(copy)


def asked(name: str, names: list[str]) -> bool:
    """Say whether a mutant is among those named, by name or pattern.

    Returns:
      Whether it is, or True where none are named.

    """
    return not names or any(fnmatch.fnmatch(name, each) for each in names)


def main(argv: list[str]) -> int:
    """Make the mutants, test them in copies, and record what each came to.

    Returns:
      0 where every mutant run was killed or none ran, else 1.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("names", nargs="*")
    parser.add_argument("--at-once", type=int, default=2)
    parser.add_argument("--list", action="store_true")
    parser.add_argument("--keep", action="store_true")
    parser.add_argument("--names", dest="file", type=Path)
    args: argparse.Namespace = parser.parse_args(argv)
    args.names = named(args.names, args.file)
    OUT.mkdir(parents=True, exist_ok=True)
    started: datetime = datetime.now(UTC).astimezone()
    stamp: str = f"{started:%Y-%m-%d-%H%M}"
    mutants: list[Mutant] = [
        mutant for path in TESTS for mutant in mutants_of(path) if asked(mutant.name, args.names)
    ]
    by_path: dict[str, int] = {path: sum(mutant.path == path for mutant in mutants) for path in TESTS}
    print(
        f"{len(mutants)} mutants:",
        ", ".join(f"{path} {count}" for path, count in by_path.items()),
        flush=True,
    )
    diffs: Path = OUT / f"flat-{stamp}.diff"
    if args.list:
        diffs.write_text("".join(f"# {mutant.name}\n{mutant.diff}\n" for mutant in mutants), encoding="utf-8")
        print(f"diffs in {diffs}")
        return 0
    copies: queue.Queue[Path] = queue.Queue()
    made: list[Path] = [copied(OUT) for _ in range(max(1, args.at_once))]
    try:
        limits: dict[str, float] = {}
        for path in (path for path, count in by_path.items() if count):
            end, seconds, tail = tested(made[0], path, None)
            print(f"{path} unmutated: {end}, {seconds:.1f}s", flush=True)
            if end != SURVIVED:
                print(tail)
                return 1
            limits[path] = seconds * SLACK + 60
        for copy in made:
            copies.put(copy)
        results: Path = OUT / f"flat-{stamp}.txt"
        ends: dict[str, str] = {}
        with (
            results.open("w", encoding="utf-8") as written,
            diffs.open("w", encoding="utf-8") as survivors,
            concurrent.futures.ThreadPoolExecutor(len(made)) as pool,
        ):
            running: dict[concurrent.futures.Future[str], Mutant] = {
                pool.submit(judged, mutant, copies, limits): mutant for mutant in mutants
            }
            for done in concurrent.futures.as_completed(running):
                mutant: Mutant = running[done]
                ends[mutant.name] = done.result()
                written.write(f"{mutant.name}: {ends[mutant.name]}\n")
                written.flush()
                if not ends[mutant.name].startswith(KILLED):
                    survivors.write(f"# {mutant.name}: {ends[mutant.name]}\n{mutant.diff}\n")
                    survivors.flush()
                if len(ends) % 25 == 0 or len(ends) == len(mutants):
                    print(
                        f"{len(ends)}/{len(mutants)}, {datetime.now(UTC).astimezone() - started}", flush=True
                    )
        counts: dict[str, int] = {end: list(ends.values()).count(end) for end in sorted(set(ends.values()))}
        print(
            f"{len(ends)} mutants in {results}:", ", ".join(f"{count} {end}" for end, count in counts.items())
        )
        print(f"the ones not killed, with their diffs, in {diffs}")
        return int(any(not end.startswith(KILLED) for end in ends.values()))
    finally:
        for copy in made:
            if args.keep:
                print(f"kept {copy}")
            else:
                removed(copy)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
