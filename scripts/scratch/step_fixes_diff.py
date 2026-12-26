"""Compare one step's fixes across two corpus runs, from their records: what each run alone fixes.

  local/.venv/bin/python scripts/scratch/step_fixes_diff.py OLD_RUN NEW_RUN [--step NAME] [--corpus NAME ...] [--rows]

Reads each corpus's `records/<corpus>/<constricter>/<step>.fixes.jsonl` in both run folders
(`infer-mypy` by default) and keys a fix by its path, line and name: a record's line is the file's
as the run checked it, the same in two runs of one source. A name fixed in both with another
annotation is `changed`; one the old run alone fixes is `lost`, the new run alone `gained`. Prints
each corpus's counts where they differ and the totals; `--rows` lists each fix under its corpus,
with its kinds and both annotations where it changed. `--source CORPUS=DIR` (the folder its records'
paths start from, as the run checked it: `--source click=local/corpus-suites/click-8.5.0/src/click`)
adds under each lost row of that corpus the lines of its scope that bind the name. Reads only;
seconds.
"""

import argparse
import ast
import json
from collections import Counter
from pathlib import Path
from typing import NamedTuple


class Fix(NamedTuple):
    """One fix of a step's record."""

    path: str
    name: str
    annotation: str
    line: int
    kinds: str


def fixes(record: Path) -> list[Fix]:
    """The fixes one step's record lists, in its order."""
    found: list[Fix] = []
    text: str
    for text in record.read_text(encoding="utf-8").splitlines():
        row: dict[str, object] = json.loads(text)
        kinds: object = row.get("kinds", [])
        line: object = row["line"]
        found.append(
            Fix(
                str(row["path"]),
                str(row["name"]),
                str(row["annotation"]),
                line if isinstance(line, int) else 0,
                "+".join(str(kind) for kind in kinds) if isinstance(kinds, list) else str(kinds),
            )
        )
    return found


def records(run: Path, step: str) -> dict[str, Path]:
    """Each corpus's record of `step` in a run folder, by corpus."""
    return {
        record.parents[1].name: record for record in sorted((run / "records").glob(f"*/*/{step}.fixes.jsonl"))
    }


class Difference(NamedTuple):
    """What two records of one corpus's step differ by."""

    lost: list[Fix]
    gained: list[Fix]
    changed: list[tuple[Fix, Fix]]


def difference(old: list[Fix], new: list[Fix]) -> Difference:
    """The fixes only one side has, those of one path and name on both sides paired as changed."""
    before: dict[tuple[str, int, str], Fix] = {(fix.path, fix.line, fix.name): fix for fix in old}
    after: dict[tuple[str, int, str], Fix] = {(fix.path, fix.line, fix.name): fix for fix in new}
    lost: list[Fix] = [fix for key, fix in before.items() if key not in after]
    gained: list[Fix] = [fix for key, fix in after.items() if key not in before]
    changed: list[tuple[Fix, Fix]] = [
        (fix, after[key])
        for key, fix in before.items()
        if key in after and after[key].annotation != fix.annotation
    ]
    return Difference(lost, gained, changed)


_SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)


def bindings(source: Path, fix: Fix) -> list[str]:
    """The lines of a fix's scope that bind its name, in the file as the run checked it."""
    try:
        text: str = source.read_text(encoding="utf-8")
        tree: ast.Module = ast.parse(text)
    except (OSError, SyntaxError, UnicodeDecodeError) as error:
        return [f"can't read {source}: {error}"]
    stored: dict[int, set[int]] = {}  # by scope, the lines storing the name
    waiting: list[tuple[int, ast.AST]] = [(0, tree)]
    while waiting:
        scope: int
        node: ast.AST
        scope, node = waiting.pop()
        named: bool = isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and node.id == fix.name
        if named or (isinstance(node, ast.arg) and node.arg == fix.name):
            stored.setdefault(scope, set()).add(getattr(node, "lineno", 0))
        inner: int = id(node) if isinstance(node, _SCOPES) else scope
        waiting += [(inner, child) for child in ast.iter_child_nodes(node)]
    lines: list[str] = text.splitlines()
    found: set[int] = next((each for each in stored.values() if fix.line in each), set())
    return [f"{line}: {lines[line - 1].strip()}" for line in sorted(found)]


def main() -> None:
    """Print the step's fixes each run alone has, by corpus."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=main.__doc__)
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    parser.add_argument("--step", default="infer-mypy")
    parser.add_argument("--corpus", action="append", default=[])
    parser.add_argument("--rows", action="store_true")
    parser.add_argument("--source", action="append", default=[], metavar="CORPUS=DIR")
    options: argparse.Namespace = parser.parse_args()
    sources: dict[str, Path] = {
        given.partition("=")[0]: Path(given.partition("=")[2]) for given in options.source
    }
    old: dict[str, Path] = records(options.old, options.step)
    new: dict[str, Path] = records(options.new, options.step)
    totals: Counter[str] = Counter()
    print(f"{'corpus':<22}{'old':>8}{'new':>8}{'lost':>7}{'gained':>8}{'changed':>9}")
    corpus: str
    for corpus in sorted(old.keys() | new.keys()):
        if options.corpus and corpus not in options.corpus:
            continue
        if corpus not in old or corpus not in new:
            print(f"{corpus:<22}{'only in ' + ('old' if corpus in old else 'new'):>40}")
            continue
        before: list[Fix] = fixes(old[corpus])
        after: list[Fix] = fixes(new[corpus])
        found: Difference = difference(before, after)
        totals.update(
            old=len(before),
            new=len(after),
            lost=len(found.lost),
            gained=len(found.gained),
            changed=len(found.changed),
        )
        if not (found.lost or found.gained or found.changed):
            continue
        print(
            f"{corpus:<22}{len(before):>8}{len(after):>8}{len(found.lost):>7}{len(found.gained):>8}"
            f"{len(found.changed):>9}"
        )
        if options.rows:
            fix: Fix
            for fix in found.lost:
                print(f"  lost    {fix.path}:{fix.line} {fix.name}: {fix.annotation}  [{fix.kinds}]")
                if corpus in sources:
                    bound: str
                    for bound in bindings(sources[corpus] / fix.path, fix):
                        print(f"            {bound}")
            for fix in found.gained:
                print(f"  gained  {fix.path}:{fix.line} {fix.name}: {fix.annotation}  [{fix.kinds}]")
            other: Fix
            for fix, other in found.changed:
                print(
                    f"  changed {fix.path}:{fix.line} {fix.name}: {fix.annotation}  [{fix.kinds}]"
                    f" -> {other.annotation}  [{other.kinds}]"
                )
    print(
        f"{'total':<22}{totals['old']:>8}{totals['new']:>8}{totals['lost']:>7}{totals['gained']:>8}"
        f"{totals['changed']:>9}"
    )


if __name__ == "__main__":
    main()
