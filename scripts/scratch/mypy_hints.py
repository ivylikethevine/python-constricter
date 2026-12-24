"""Measure what `--infer-with=mypy` adds to `--fix` on a corpus's checkout, with its own mypy settings.

  local/.venv/bin/python -u -m scripts.scratch.mypy_hints CHECKOUT SOURCE WORK [--checker NAME ...]

CHECKOUT: a corpus's checkout with its environment (`local/corpus-suites/healthchecks-v5.1`, whose
`.venv` has mypy and the plugins its settings name); SOURCE: its package's folder there (`hc`);
WORK: a folder under `local/` to write in. Copies the checkout into WORK twice (not its environment
or `.git`), the corpus runner's copy having none of the project's settings, and fixes SOURCE in
each at `suffocate` with `--unsafe-fixes` in one process, in the checkout's environment
(`VIRTUAL_ENV`): once with each `--checker`'s hints, once with mypy's after them. Prints each run's
fixes and seconds, the fixes resting on mypy's hint by type, those only the second run makes, and
the errors the checkout's own mypy then finds in each copy, with those the second alone has; the
listings are kept in WORK (`without.txt`, `with.txt`). A minute or two, one process.
"""

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

FIXED = re.compile(r"^(?P<where>\S+:\d+:\d+): fixed '(?P<name>[^']+)': `(?P<type>[^`]*)`, (?P<why>.*)$")
SKIPPED = shutil.ignore_patterns(".venv", ".git", "node_modules", "__pycache__", "*.sqlite3", "local")
MYPY = "from mypy's inferred type"
ERROR = re.compile(r"^(?P<path>[^:]+):\d+: error: (?P<message>.*)$")


def fixed(checkout: Path, work: Path, source: str, checkers: list[str]) -> tuple[dict[str, str], float]:
    """Fix a fresh copy with `checkers`' hints: each fix's line by where it is, and the seconds."""
    shutil.rmtree(work, ignore_errors=True)
    shutil.copytree(checkout, work, ignore=SKIPPED)
    start = time.perf_counter()
    ran = subprocess.run(
        [
            sys.executable,
            "-m",
            "constricter",
            "--fix",
            "--show-fixes",
            "--unsafe-fixes",
            "--all-scopes",
            "--level=suffocate",
            "--jobs=1",
            "--infer-fresh",
            f"--infer-with={','.join(checkers)}",
            source,
        ],
        cwd=work,
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "VIRTUAL_ENV": str((checkout / ".venv").absolute())},
    )
    seconds = time.perf_counter() - start
    work.with_suffix(".txt").write_text(ran.stdout + ran.stderr, encoding="utf-8")
    if ran.returncode not in (0, 1):
        print(ran.stderr.strip() or ran.stdout.strip()[-2000:])
    found = {}
    for line in ran.stdout.splitlines():
        if match := FIXED.match(line):
            found[f"{match['where']} {match['name']}"] = f"`{match['type']}`, {match['why']}"
    return found, seconds


def errors(checkout: Path, work: Path, source: str) -> Counter[str]:
    """Check a fixed copy with the checkout's own mypy: its errors, by file and message, lines left out."""
    ran = subprocess.run(
        [str((checkout / ".venv" / "bin" / "python").absolute()), "-m", "mypy", "--no-incremental", source],
        cwd=work,
        capture_output=True,
        text=True,
        check=False,
    )
    found: Counter[str] = Counter()
    for line in ran.stdout.splitlines():
        if match := ERROR.match(line):
            found[f"{match['path']}: {match['message']}"] += 1
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkout", type=Path)
    parser.add_argument("source")
    parser.add_argument("work", type=Path)
    parser.add_argument("--checker", action="append", default=[])
    given = parser.parse_args()
    without, first = fixed(given.checkout, given.work / "without", given.source, given.checker)
    print(f"{', '.join(given.checker) or 'no checker'}: {len(without)} fixes, {first:.0f}s")
    added, second = fixed(given.checkout, given.work / "with", given.source, [*given.checker, "mypy"])
    print(f"and mypy: {len(added)} fixes, {second:.0f}s")
    resting = [text for text in added.values() if MYPY in text]
    print(f"resting on mypy's hint: {len(resting)}")
    for kind, count in Counter(text.split("`")[1] for text in resting).most_common(25):
        print(f"  {count:5}  {kind}")
    only = sorted(added.keys() - without.keys())
    print(f"only with mypy: {len(only)}; only without: {len(without.keys() - added.keys())}")
    for key in only[:40]:
        print(f"  {key}: {added[key]}")
    before = errors(given.checkout, given.work / "without", given.source)
    after = errors(given.checkout, given.work / "with", given.source)
    new = after - before
    print(f"the checkout's mypy: {before.total()} errors without, {after.total()} with, {new.total()} new")
    for message, count in new.most_common(20):
        print(f"  {count:3}  {message}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
