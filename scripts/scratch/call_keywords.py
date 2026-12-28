"""Count the keywords of the calls behind a listing's fixes of one annotation, by the keywords' set.

  local/.venv/bin/python -m scripts.scratch.call_keywords LISTING ROOT ANNOTATION [KEYWORDS]

LISTING: a `--show-fixes` listing (`fix_diff.py`'s `local/scratch/fix-diff/HEAD.txt`); ROOT: the
directory its paths are relative to; ANNOTATION: the fixes' annotation (`Response`). Each fix's
binding is found by its line and column, and the call it's bound to read: prints how many pass each
set of keywords, `**` for a mapping unpacked, `-` for a value that isn't a call. KEYWORDS: one set
as printed (`"headers params"`, `"(none)"`), whose fixes are printed too.
"""

import ast
import sys
from collections import Counter
from pathlib import Path


def _call(tree: ast.Module, line: int, column: int) -> ast.expr | None:
    node: ast.AST
    for node in ast.walk(tree):
        if (
            isinstance(node, (ast.Assign, ast.AnnAssign))
            and node.lineno == line
            and node.col_offset == column - 1
        ):
            return node.value
    return None


def main(argv: list[str]) -> int:
    listing: Path = Path(argv[0])
    root: Path = Path(argv[1])
    marker: str = f"': `{argv[2]}`, from"
    counts: Counter[str] = Counter()
    trees: dict[str, ast.Module] = {}
    each: str
    for each in listing.read_text(encoding="utf-8").splitlines():
        if marker not in each:
            continue
        path, line, column = each.split(":", 3)[:3]
        if path not in trees:
            trees[path] = ast.parse((root / path).read_text(encoding="utf-8"))
        value: ast.expr | None = _call(trees[path], int(line), int(column))
        if isinstance(value, ast.Await):
            value = value.value
        if not isinstance(value, ast.Call):
            counts["-"] += 1
            continue
        keywords: str = " ".join(sorted(keyword.arg or "**" for keyword in value.keywords)) or "(none)"
        counts[keywords] += 1
        if argv[3:] == [keywords]:
            print(each)
    named: str
    count: int
    for named, count in counts.most_common():
        print(f"{count:5}  {named}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
