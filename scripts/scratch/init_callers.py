"""Size item 43: unfixed `self.x` reads an `__init__` parameter alone sets, and what constructor calls pass it.

  local/.venv/bin/python -u -m scripts.scratch.init_callers corpus-runs/mega-12-19-2026-1958 [CORPUS...]

Reads each corpus's `census.rows.jsonl` (every corpus with records when none is named) for the
bindings with no fix whose value is `self.x` (shape `attr: self.x`), and its checkout
(`local/corpus-suites/<corpus>-<tag>`, see `returns_by_arguments.checkout`). Each is put in one
category, by the class around it (its own body, not its bases):

- `unset`: the class assigns `self.x` nowhere;
- `other`: somewhere other than `__init__`, or not a bare parameter of it;
- `param`: only `__init__`'s `self.x = p`, `p` an unannotated parameter. These are split by the
  calls in the checkout constructing the class (`Name(...)` or `mod.Name(...)`, by the class's name
  alone): `uncalled` none found; `literal` every one passes `p` a literal of one builtin type (what
  `callers` could type at the least); `default` none passes it, a literal default its type;
  `mixed` anything else (another value, unpacked arguments, literals of several types).

Output: a row per corpus, and the total. A file that doesn't parse is skipped.
"""

import argparse
import ast
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Final

from scripts.scratch.returns_by_arguments import checkout

_SHAPE: Final = "attr: self.x"
_SELF: Final = "self"
_INIT: Final = "__init__"
_CATEGORIES: Final = ("unset", "other", "uncalled", "literal", "default", "mixed")
_Trees = dict[Path, ast.Module | None]


def _parsed(path: Path, trees: _Trees) -> ast.Module | None:
    """Parse a file once, `None` where it doesn't parse."""
    if path not in trees:
        try:
            trees[path] = ast.parse(path.read_text(encoding="utf-8", errors="replace"))
        except (SyntaxError, ValueError):
            trees[path] = None
    return trees[path]


def _enclosing(tree: ast.Module, line: int) -> ast.ClassDef | None:
    """Find the innermost class whose body holds `line`."""
    found: ast.ClassDef | None = None
    for node in ast.walk(tree):
        if isinstance(node, ast.ClassDef) and node.lineno <= line <= (node.end_lineno or node.lineno):
            if found is None or node.lineno >= found.lineno:
                found = node
    return found


def _assignments(
    klass: ast.ClassDef, attr: str
) -> list[tuple[ast.FunctionDef | ast.AsyncFunctionDef, ast.expr | None]]:
    """List each `self.attr = value` in the class's methods: the method, and the value."""
    found: list[tuple[ast.FunctionDef | ast.AsyncFunctionDef, ast.expr | None]] = []
    for method in klass.body:
        if not isinstance(method, ast.FunctionDef | ast.AsyncFunctionDef):
            continue
        for node in ast.walk(method):
            targets: list[ast.expr] = []
            value: ast.expr | None = None
            if isinstance(node, ast.Assign):
                targets, value = node.targets, node.value
            elif isinstance(node, ast.AnnAssign | ast.AugAssign):
                targets, value = [node.target], node.value
            for target in targets:
                if (
                    isinstance(target, ast.Attribute)
                    and target.attr == attr
                    and isinstance(target.value, ast.Name)
                    and target.value.id == _SELF
                ):
                    found.append((method, value))
    return found


def _parameter(klass: ast.ClassDef, attr: str) -> tuple[int, str, ast.expr | None] | None:
    """Find the `__init__` parameter alone setting `self.attr`: its position (after `self`), name and default.

    Returns:
      It; `None` where the class sets `self.attr` any other way too.
    """
    sets: list[tuple[ast.FunctionDef | ast.AsyncFunctionDef, ast.expr | None]] = _assignments(klass, attr)
    names: set[str] = set()
    for method, value in sets:
        if method.name != _INIT or not isinstance(value, ast.Name):
            return None
        names.add(value.id)
    init: ast.FunctionDef | ast.AsyncFunctionDef = sets[0][0]
    if len(names) != 1:
        return None
    name: str = names.pop()
    positional: list[ast.arg] = [*init.args.posonlyargs, *init.args.args]
    defaults: list[ast.expr | None] = [None] * (len(positional) - len(init.args.defaults)) + list(
        init.args.defaults,
    )
    for at, arg in enumerate(positional):
        if arg.arg == name and arg.annotation is None and at:
            return at - 1, name, defaults[at]
    for arg, default in zip(init.args.kwonlyargs, init.args.kw_defaults, strict=True):
        if arg.arg == name and arg.annotation is None:
            return -1, name, default
    return None


def _literal(node: ast.expr | None) -> str | None:
    """Name a literal's builtin type, `None` for anything else."""
    if isinstance(node, ast.Constant):
        return type(node.value).__name__
    if isinstance(node, ast.UnaryOp) and isinstance(node.operand, ast.Constant):
        return type(node.operand.value).__name__
    return None


def _calls(root: Path, trees: _Trees) -> dict[str, list[ast.Call]]:
    """Find every call in the checkout by the name it calls (`Name(...)`, `mod.Name(...)`)."""
    found: dict[str, list[ast.Call]] = defaultdict(list)
    for path in root.rglob("*.py"):
        if ".venv" in path.parts:
            continue
        tree: ast.Module | None = _parsed(path, trees)
        for node in ast.walk(tree) if tree is not None else ():
            if isinstance(node, ast.Call):
                func: ast.expr = node.func
                name: str | None = (
                    func.id
                    if isinstance(func, ast.Name)
                    else func.attr
                    if isinstance(func, ast.Attribute)
                    else None
                )
                if name is not None:
                    found[name].append(node)
    return found


def _passed(calls: list[ast.Call], parameter: tuple[int, str, ast.expr | None]) -> str:
    """Say what the calls pass the parameter (see the module docstring)."""
    if not calls:
        return "uncalled"
    at, name, default = parameter
    kinds: set[str | None] = set()
    for call in calls:
        if any(isinstance(arg, ast.Starred) for arg in call.args) or any(
            k.arg is None for k in call.keywords
        ):
            return "mixed"
        given: ast.expr | None = next((k.value for k in call.keywords if k.arg == name), None)
        if given is None and 0 <= at < len(call.args):
            given = call.args[at]
        kinds.add(_literal(default) if given is None else _literal(given))
    if None in kinds or len(kinds) != 1:
        return "mixed"
    passed: bool = any(
        any(k.arg == name for k in call.keywords) or 0 <= at < len(call.args) for call in calls
    )
    return "literal" if passed else "default"


def measure(run: Path, corpus: str) -> Counter[str] | None:
    """Count one corpus's unfixed `self.x` reads by category (see the module docstring)."""
    root: Path | None = checkout(corpus)
    rows_file: Path = run / "records" / corpus / "mega+dev" / "census.rows.jsonl"
    if root is None or not rows_file.is_file():
        return None
    rows: list[dict[str, object]] = [
        row
        for row in map(json.loads, rows_file.read_text(encoding="utf-8").splitlines())
        if not row["fixed"] and row["shape"] == _SHAPE
    ]
    files: dict[str, Path] = {}
    for path in root.rglob("*.py"):
        if ".venv" not in path.parts:
            files.setdefault(path.as_posix(), path)
    trees: _Trees = {}
    calls: dict[str, list[ast.Call]] | None = None
    counted: Counter[str] = Counter()
    for row in rows:
        suffix: str = "/" + str(row["path"])
        path: Path | None = next((each for key, each in files.items() if key.endswith(suffix)), None)
        tree: ast.Module | None = None if path is None else _parsed(path, trees)
        klass: ast.ClassDef | None = None if tree is None else _enclosing(tree, int(str(row["line"])))
        attr: str = str(row["source"]).removeprefix("self.")
        if klass is None or not _assignments(klass, attr):
            counted["unset"] += 1
            continue
        parameter: tuple[int, str, ast.expr | None] | None = _parameter(klass, attr)
        if parameter is None:
            counted["other"] += 1
            continue
        if calls is None:
            calls = _calls(root, trees)
        counted[_passed(calls.get(klass.name, []), parameter)] += 1
    return counted


def main(argv: list[str]) -> int:
    """Measure each corpus named, or every one with records, and print a row each."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("run", type=Path)
    _ = parser.add_argument("corpora", nargs="*")
    said: argparse.Namespace = parser.parse_args(argv)
    corpora: list[str] = said.corpora or sorted(path.name for path in (said.run / "records").iterdir())
    total: Counter[str] = Counter()
    print(f"{'corpus':<22} " + " ".join(f"{name:>8}" for name in _CATEGORIES))
    for corpus in corpora:
        counted: Counter[str] | None = measure(said.run, corpus)
        if counted is None:
            print(f"{corpus}: no checkout or records", file=sys.stderr)
            continue
        total.update(counted)
        print(f"{corpus:<22} " + " ".join(f"{counted[name]:>8}" for name in _CATEGORIES), flush=True)
    print(f"{'total':<22} " + " ".join(f"{total[name]:>8}" for name in _CATEGORIES))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
