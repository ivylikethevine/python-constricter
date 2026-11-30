"""Mutation-test `constricter/` with mutmut, on a worktree of HEAD, and keep the mutants its tests survive.

  python3 scripts/scratch/mutation.py [--children N] [--only PATTERN ...] [--keep]

Line coverage is held at 100%, so it no longer says which lines run untested; a mutant (an operator
flipped, a constant changed) the unit tests survive does. mutmut 3.8 (`uv run --with`, on
`local/.venv`'s Python) mutates a copy of the checkout at HEAD made under `local/mutation/tree`,
with the tables the build generates copied in, and runs the unit tests (not `tests/corpus`, whose
suites are the corpus runs') for each mutant, `--children` processes at once (default: every CPU
but two). `--only` mutates the files matching each pattern (`constricter/fix/values/*`), for a
first pass. Its forked workers need what the sandbox denies: run it from a shell, or outside the
sandbox. It writes `local/mutation/survivors-<date>.txt` (`mutmut results`); the copy is removed
after unless `--keep`. A full pass is hours of every CPU: no corpus run beside it.
"""

import argparse
import datetime
import os
import shutil
import subprocess
import sys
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--children", type=int, default=max(1, (os.cpu_count() or 1) - 2))
    parser.add_argument("--only", nargs="*", default=[])
    parser.add_argument("--keep", action="store_true")
    args = parser.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    if TREE.exists():
        print(f"{TREE} is there already: remove it (`git worktree remove --force {TREE}`) first")
        return 1
    added = run(["git", "worktree", "add", "--detach", str(TREE), "HEAD"], ROOT)
    if added.returncode:
        print(added.stderr)
        return added.returncode
    try:
        for each in GENERATED:
            source, target = ROOT / each, TREE / each
            if source.is_dir():
                shutil.copytree(source, target, dirs_exist_ok=True)
            else:
                shutil.copy2(source, target)
        (TREE / "setup.cfg").write_text(config(args.only), encoding="utf-8")
        uv = ["uv", "run", "--no-project", "--python", str(PYTHON), "--with", MUTMUT, "mutmut"]
        started = datetime.datetime.now()
        mutated = subprocess.run([*uv, "run", "--max-children", str(args.children)], cwd=TREE, check=False)
        print(f"mutmut run: exit {mutated.returncode}, {datetime.datetime.now() - started}")
        results = run([*uv, "results"], TREE)
        out = OUT / f"survivors-{started:%Y-%m-%d-%H%M}.txt"
        out.write_text(results.stdout + results.stderr, encoding="utf-8")
        print(f"{len(results.stdout.splitlines())} lines in {out}")
    finally:
        if not args.keep:
            removed = run(["git", "worktree", "remove", "--force", str(TREE)], ROOT)
            if removed.returncode:
                print(removed.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
