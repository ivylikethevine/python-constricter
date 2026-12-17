"""List the names a cut of a module would carry across: what a line range uses and what uses it.

    local/.venv/bin/python -m scripts.scratch.split_deps FILE START-END [START-END ...]

Reads FILE's top-level statements; those whose lines (decorators and the comments just above them
included) fall inside the ranges are the part to move. Prints three lists: the module-level names
the part reads from the rest (definitions and imports apart), the imported names it reads, and the
part's names the rest reads, each with how often. Names only a string annotation holds are missed.
"""

import argparse
import ast
from collections import Counter
from pathlib import Path


def _span(stmt: ast.stmt) -> tuple[int, int]:
    first = min([stmt.lineno, *(d.lineno for d in getattr(stmt, "decorator_list", []))])
    return first, stmt.end_lineno or stmt.lineno


def _bound(stmt: ast.stmt) -> list[str]:
    match stmt:
        case ast.FunctionDef() | ast.AsyncFunctionDef() | ast.ClassDef():
            return [stmt.name]
        case ast.Assign(targets=targets):
            return [n.id for t in targets for n in ast.walk(t) if isinstance(n, ast.Name)]
        case ast.AnnAssign(target=ast.Name(id=name)) | ast.TypeAlias(name=ast.Name(id=name)):
            return [name]
        case ast.Import(names=names) | ast.ImportFrom(names=names):
            return [(a.asname or a.name).split(".")[0] for a in names]
        case _:
            return []


def _reads(stmt: ast.stmt) -> Counter[str]:
    return Counter(n.id for n in ast.walk(stmt) if isinstance(n, ast.Name))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    parser.add_argument("ranges", nargs="+")
    args = parser.parse_args()
    spans = [tuple(int(x) for x in r.split("-")) for r in args.ranges]
    tree = ast.parse(args.file.read_text())
    inside: list[ast.stmt] = []
    outside: list[ast.stmt] = []
    for stmt in tree.body:
        first, last = _span(stmt)
        (inside if any(a <= first and last <= b for a, b in spans) else outside).append(stmt)
    imported = {n for s in outside if isinstance(s, ast.Import | ast.ImportFrom) for n in _bound(s)}
    defined_out = {n for s in outside for n in _bound(s)} - imported
    defined_in = {n for s in inside for n in _bound(s)}
    read_in = sum((_reads(s) for s in inside), Counter[str]())
    read_out = sum((_reads(s) for s in outside), Counter[str]())
    print("part reads from the rest:", sorted(n for n in read_in if n in defined_out))
    print("part reads imports:      ", sorted(n for n in read_in if n in imported))
    print("rest reads from the part:", sorted(f"{n}x{read_out[n]}" for n in read_out if n in defined_in))
    print("part lines:", sum(_span(s)[1] - _span(s)[0] + 1 for s in inside))


if __name__ == "__main__":
    main()
