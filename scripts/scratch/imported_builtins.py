"""Count a run's fixes whose annotation names a builtin its module imports from another module.

  local/.venv/bin/python -u scripts/scratch/imported_builtins.py RUN_FOLDER [--step NAME ...] [--rows]

In a module with `from compat import bytes, str` (requests's Python 2 arm has `bytes = str`), the
name isn't the builtin to a type checker, and an annotation written with it means what that
module binds. For each corpus of the run's records with a checkout under `local/corpus-suites/` or
`local/corpus-sources/`, reads each step's `*.fixes.jsonl` (`fix-unsafe`, `infer-mypy` and
`infer-union` by default), finds each fix's file by its path's tail, and counts the fixes whose
annotation is written with a builtin class's name that the file's top level (its `if` and `try`
arms too) binds by a `from ... import`, other than from `builtins`. A fix several steps make is
counted once. Prints each corpus's count and the total, the corpora with no checkout named;
`--rows` lists each fix. Reads only; a minute or two.
"""

import argparse
import ast
import builtins
import json
import re
import warnings
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CHECKOUTS = (ROOT / "local/corpus-suites", ROOT / "local/corpus-sources")
STEPS = ("fix-unsafe", "infer-mypy", "infer-union")
BUILTINS = frozenset(name for name, value in vars(builtins).items() if isinstance(value, type))
WORD = re.compile(r"[A-Za-z_][A-Za-z_0-9]*")


def imported(path: Path) -> frozenset[str]:
    """The builtin classes' names a file's top level binds by importing them from another module."""
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("ignore", SyntaxWarning)  # an old file's escapes
            tree = ast.parse(path.read_bytes())
    except (SyntaxError, ValueError, OSError):
        return frozenset()
    found: set[str] = set()
    waiting: list[ast.stmt] = list(tree.body)
    while waiting:
        stmt = waiting.pop()
        if isinstance(stmt, ast.ImportFrom) and stmt.module != "builtins":
            found.update((alias.asname or alias.name) for alias in stmt.names)
        elif isinstance(stmt, ast.If | ast.Try):
            waiting += [child for child in ast.iter_child_nodes(stmt) if isinstance(child, ast.stmt)]
            waiting += [each for handler in getattr(stmt, "handlers", []) for each in handler.body]
    return frozenset(found & BUILTINS)


def files(corpus: str) -> dict[str, list[Path]]:
    """A corpus's Python files, by name, from each of its checkouts on disk (not a suite's copies)."""
    found: dict[str, list[Path]] = {}
    for base in CHECKOUTS:
        for folder in sorted(base.glob(f"{corpus}-*")):
            if folder.is_dir() and not re.search(r"-(run\d+|traced|types)$", folder.name):
                for path in folder.rglob("*.py"):
                    if ".venv" not in path.parts and "site-packages" not in path.parts:
                        found.setdefault(path.name, []).append(path)
    return found


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--step", action="append")
    parser.add_argument("--rows", action="store_true")
    args = parser.parse_args()
    steps = args.step or STEPS
    counts: Counter[str] = Counter()
    missing: list[str] = []
    for corpus in sorted(each.name for each in (args.run / "records").iterdir() if each.is_dir()):
        known = files(corpus)
        if not known:
            missing.append(corpus)
            continue
        names: dict[Path, frozenset[str]] = {}
        seen: set[tuple[str, int, str]] = set()
        for step in steps:
            for record in sorted((args.run / "records" / corpus).glob(f"*/{step}.fixes.jsonl")):
                for text in record.read_text(encoding="utf-8").splitlines():
                    row = json.loads(text)
                    tail = Path(row["path"])
                    match = [
                        each for each in known.get(tail.name, []) if each.as_posix().endswith(tail.as_posix())
                    ]
                    key = (row["path"], row["line"], row["name"])
                    if not match or key in seen:
                        continue
                    if match[0] not in names:
                        names[match[0]] = imported(match[0])
                    named = names[match[0]] & set(WORD.findall(row["annotation"]))
                    if named:
                        seen.add(key)
                        if args.rows:
                            print(
                                f"  {corpus} {row['path']}:{row['line']} {row['name']}: {row['annotation']}  {sorted(named)}"
                            )
        if seen:
            counts[corpus] = len(seen)
    for corpus, count in sorted(counts.items()):
        print(f"{corpus:<24} {count:>5}")
    print(f"{'total':<24} {sum(counts.values()):>5}")
    if missing:
        print(f"no checkout on disk: {', '.join(missing)}")


if __name__ == "__main__":
    main()
