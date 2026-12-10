"""Compare two corpus runs' fixes and new test failures, corpus by corpus, from their kept records.

  local/.venv/bin/python -m scripts.run_fixes_diff OLD_RUN NEW_RUN [--step STEP] [--rows N] [--failures]

Reads each run's `records/<corpus>/<version>/<step>.fixes.jsonl` and keys a fix by its path, name,
annotation and tier, the line left out since it moves with the fixes above it. Prints each corpus's
count withdrawn and added for `--step` (every fix step by default) with the first `--rows` of each.
`--failures` also lists, per corpus and step, the tests failing in the new run's suite and not the
old one's, and those the other way round, from `tests-<step>.tests.jsonl`.
"""

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Final, TypeAlias, cast

from constricter.source.words import UTF8
from tests.corpus.archive import Record

_ANNOTATION: Final = "annotation"
_APPEND: Final = "append"
_FAILURES: Final = "--failures"
_ID: Final = "id"
_NAME: Final = "name"
_NEW: Final = "new"
_OLD: Final = "old"
_OUTCOME: Final = "outcome"
_PATH: Final = "path"
_ROWS: Final = "--rows"
_STEP: Final = "--step"
_STORE_TRUE: Final = "store_true"
_TIER: Final = "tier"

STEPS: Final = (
    "fix-certain",
    "fix-likely",
    "fix-unsafe",
    "infer-basedpyright",
    "infer-pyrefly",
    "infer-ty",
    "infer-union",
    "infer-trace",
)
_FAILED: Final = frozenset({"failed", "error"})
_RECORDS: Final = "records"

Fix: TypeAlias = tuple[str, str, str, str]


def lines(path: Path) -> list[Record]:
    """Read a JSON-lines record, or nothing where the step wrote none.

    Returns:
      Its lines, each an object.

    """
    if not path.exists():
        return []
    text: str = path.read_text(encoding=UTF8)
    return [cast("Record", json.loads(line)) for line in text.splitlines() if line]


def fixes(run: Path, corpus: str, step: str) -> Counter[Fix]:
    """Count `step`'s fixes on `corpus` in `run`, keyed without their line.

    Returns:
      Each fix's count, by its path, name, annotation and tier.

    """
    found: Counter[Fix] = Counter()
    version: Path
    fix: Record
    for version in sorted((run / _RECORDS / corpus).glob("*")):
        for fix in lines(version / f"{step}.fixes.jsonl"):
            found[str(fix[_PATH]), str(fix[_NAME]), str(fix[_ANNOTATION]), str(fix[_TIER])] += 1
    return found


def failing(run: Path, corpus: str, step: str) -> set[str]:
    """List the tests `step`'s suite failed or errored on `corpus` in `run`.

    Returns:
      Their ids.

    """
    return {
        str(test[_ID])
        for version in sorted((run / _RECORDS / corpus).glob("*"))
        for test in lines(version / f"tests-{step}.tests.jsonl")
        if test[_OUTCOME] in _FAILED
    }


def compared(old: Path, new: Path, steps: list[str], rows: int) -> list[str]:
    """Say, by step and corpus, the fixes `new` withdrew from `old` and added.

    Returns:
      The lines to print.

    """
    corpora: list[str] = sorted({each.name for run in (old, new) for each in (run / _RECORDS).iterdir()})
    said: list[str] = []
    step: str
    for step in steps:
        said.append(f"-- {step}: corpus, withdrawn, added")
        corpus: str
        for corpus in corpora:
            before: Counter[Fix] = fixes(old, corpus, step)
            after: Counter[Fix] = fixes(new, corpus, step)
            withdrawn: Counter[Fix] = before - after
            added: Counter[Fix] = after - before
            if not (withdrawn or added):
                continue
            said.append(f"{corpus:<22}{withdrawn.total():>6}{added.total():>6}")
            mark: str
            side: Counter[Fix]
            for mark, side in (("-", withdrawn), ("+", added)):
                said += [f"  {mark} {fix[0]}: {fix[1]}: {fix[2]} ({fix[3]})" for fix in sorted(side)[:rows]]
    return said


def failures(old: Path, new: Path, steps: list[str]) -> list[str]:
    """Say, by step and corpus, the tests failing in `new` and not `old` (`+`), and the other way (`-`).

    Returns:
      The lines to print.

    """
    corpora: list[str] = sorted({each.name for run in (old, new) for each in (run / _RECORDS).iterdir()})
    said: list[str] = []
    step: str
    for step in steps:
        corpus: str
        for corpus in corpora:
            before: set[str] = failing(old, corpus, step)
            after: set[str] = failing(new, corpus, step)
            mark: str
            side: set[str]
            for mark, side in (("+", after - before), ("-", before - after)):
                said += [f"{step} {corpus} {mark} {test}" for test in sorted(side)]
    return said


def main(argv: list[str]) -> int:
    """Print what the new run withdrew, added and failed against the old one.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument(_OLD, type=Path)
    _ = parser.add_argument(_NEW, type=Path)
    _ = parser.add_argument(_STEP, action=_APPEND, default=[])
    _ = parser.add_argument(_ROWS, type=int, default=0)
    _ = parser.add_argument(_FAILURES, action=_STORE_TRUE)
    given: argparse.Namespace = parser.parse_args(argv)
    old: Path = cast("Path", given.old)
    new: Path = cast("Path", given.new)
    steps: list[str] = cast("list[str]", given.step) or list(STEPS)
    said: list[str] = compared(old, new, steps, cast("int", given.rows))
    if cast("bool", given.failures):
        said += failures(old, new, steps)
    line: str
    for line in said:
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
