"""Size item 27: unfixed calls to a checked function whose `return`s rest on its parameters.

  local/.venv/bin/python -u -m scripts.scratch.returns_by_arguments corpus-runs/mega-12-19-2026-0325 pydantic pandas

Reads each named corpus's `census.rows.jsonl` (the bindings with no fix) and the run's union fixes.
For each binding whose value is a call and whose reason is `member`, `receiver`, `untyped` or
`local`, it finds the callee among the checkout's own definitions (`local/corpus-suites/<corpus>-
<tag>/<path>`): a function the call names, through the census's `dotted`; a method `self.m()` or
`x.m()` calls, by the method's name alone where the checkout defines one function of that name
(else in the call's own file, where it defines one). Its `return`s (not a nested function's) are
then read: `param` where each returns a parameter as given, `rests` where each names a parameter
(`return a + b`, `return self._wrap(x)`) or is a literal, `other` where one names neither, `none`
with no `return` of a value. Output: bindings per reason and category, and how many of each a
checker's hint types on the union step (the bound reading a call's arguments could reach).
"""

import argparse
import ast
import json
import sys
from collections import Counter, defaultdict
from collections.abc import Iterator
from pathlib import Path
from typing import Final

ROOT: Final = Path(__file__).resolve().parents[2]
SUITES: Final = ROOT / "local" / "corpus-suites"
REASONS: Final = frozenset({"member", "receiver", "untyped", "local"})
_COPIES: Final = ("-run", "-traced", "-types")
_SKIPPED: Final = frozenset({"self", "cls"})
_Function = ast.FunctionDef | ast.AsyncFunctionDef


def checkout(corpus: str) -> Path | None:
    """Find a corpus's suite checkout: `<corpus>-<tag>`, not a copy of it."""
    found: list[Path] = [
        path
        for path in SUITES.glob(f"{corpus}-*")
        if path.is_dir() and not any(copy in path.name[len(corpus) :] for copy in _COPIES)
    ]
    return found[0] if len(found) == 1 else None


def own_returns(function: ast.AST) -> Iterator[ast.Return]:
    """Walk a function's `return`s, not a nested function's or class's."""
    waiting: list[ast.AST] = list(ast.iter_child_nodes(function))
    while waiting:
        node: ast.AST = waiting.pop()
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda | ast.ClassDef):
            continue
        if isinstance(node, ast.Return):
            yield node
        waiting.extend(ast.iter_child_nodes(node))


def category(function: _Function) -> str:
    """Say what a function's `return`s rest on (see the module docstring)."""
    params: set[str] = {
        arg.arg
        for arg in (*function.args.posonlyargs, *function.args.args, *function.args.kwonlyargs)
        if arg.arg not in _SKIPPED
    } | {arg.arg for arg in (function.args.vararg, function.args.kwarg) if arg is not None}
    values: list[ast.expr] = [node.value for node in own_returns(function) if node.value is not None]
    if not values or not params:
        return "none" if not values else "other"
    if all(isinstance(value, ast.Name) and value.id in params for value in values):
        return "param"
    resting: bool = all(
        isinstance(value, ast.Constant)
        or any(isinstance(node, ast.Name) and node.id in params for node in ast.walk(value))
        for value in values
    )
    return "rests" if resting else "other"


def definitions(root: Path) -> tuple[dict[str, list[_Function]], dict[str, dict[str, list[_Function]]]]:
    """Read every function the checkout defines, by name, and by file and name.

    Returns:
      Them by name; by the file's path from `root`, then name.
    """
    by_name: dict[str, list[_Function]] = defaultdict(list)
    by_file: dict[str, dict[str, list[_Function]]] = defaultdict(lambda: defaultdict(list))
    path: Path
    for path in root.rglob("*.py"):
        if ".venv" in path.parts:
            continue
        try:
            tree: ast.Module = ast.parse(path.read_text(encoding="utf-8"))
        except (OSError, SyntaxError, ValueError):
            continue
        relative: str = str(path.relative_to(root))
        node: ast.AST
        for node in ast.walk(tree):
            if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef):
                by_name[node.name].append(node)
                by_file[relative][node.name].append(node)
    return by_name, by_file


def callee(
    row: dict[str, object],
    by_name: dict[str, list[_Function]],
    by_file: dict[str, dict[str, list[_Function]]],
) -> _Function | None:
    """Find the one definition a binding's call is to, by its name (see the module docstring)."""
    try:
        value: ast.expr = ast.parse(str(row["source"]), mode="eval").body
    except SyntaxError:
        return None
    if isinstance(value, ast.Await):
        value = value.value
    if not isinstance(value, ast.Call):
        return None
    name: str
    match value.func:
        case ast.Name(id=name) | ast.Attribute(attr=name):
            pass
        case _:
            return None
    found: list[_Function] = by_name.get(name, [])
    if len(found) == 1:
        return found[0]
    own: list[_Function] = by_file.get(str(row["path"]), {}).get(name, [])
    return own[0] if len(own) == 1 else None


def main(argv: list[str]) -> int:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("run", type=Path)
    _ = parser.add_argument("corpora", nargs="+")
    said: argparse.Namespace = parser.parse_args(argv)
    counted: Counter[tuple[str, str, str, bool]] = Counter()
    corpus: str
    for corpus in said.corpora:
        root: Path | None = checkout(corpus)
        records: Path = said.run / "records" / corpus / "mega+dev"
        if root is None or not records.is_dir():
            print(f"{corpus}: no checkout or records", file=sys.stderr)
            continue
        hinted: set[tuple[str, int, str]] = set()
        union: Path = records / "infer-union.fixes.jsonl"
        if union.is_file():
            for fix in map(json.loads, union.read_text(encoding="utf-8").splitlines()):
                if "checker" in fix["kinds"]:
                    hinted.add((str(fix["path"]), int(fix["line"]), str(fix["name"])))
        by_name: dict[str, list[_Function]]
        by_file: dict[str, dict[str, list[_Function]]]
        by_name, by_file = definitions(root)
        row: dict[str, object]
        for row in map(json.loads, (records / "census.rows.jsonl").read_text(encoding="utf-8").splitlines()):
            if row["fixed"] or row["unfixed"] not in REASONS:
                continue
            found: _Function | None = callee(row, by_name, by_file)
            kind: str = "unfound" if found is None else category(found)
            key: tuple[str, int, str] = (str(row["path"]), int(str(row["line"])), str(row["name"]))
            counted[corpus, str(row["unfixed"]), kind, key in hinted] += 1
        print(f"read {corpus}", file=sys.stderr, flush=True)
    kinds: tuple[str, ...] = ("param", "rests", "other", "none", "unfound")
    print(f"{'corpus':<10} {'reason':<9} " + " ".join(f"{k:>14}" for k in kinds))
    print(f"{'':<10} {'':<9} " + " ".join(f"{'all / hinted':>14}" for _ in kinds))
    for corpus in said.corpora:
        for reason in sorted(REASONS):
            cells: list[str] = [
                f"{counted[corpus, reason, k, False] + counted[corpus, reason, k, True]:>6} / "
                f"{counted[corpus, reason, k, True]:<5}"
                for k in kinds
            ]
            print(f"{corpus:<10} {reason:<9} " + " ".join(f"{c:>14}" for c in cells))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
