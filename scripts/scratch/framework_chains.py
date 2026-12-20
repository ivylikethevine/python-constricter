"""Count the bindings with no fix whose value a framework convention would type (Django, SQLAlchemy).

  local/.venv/bin/python -W ignore -m constricter --format=json --level=suffocate --all-scopes \
      --jobs=1 --exit-zero --output-file local/framework-NAME.json TREE
  local/.venv/bin/python scripts/scratch/framework_chains.py local/framework-NAME.json TREE [...]

Reads each check's `--format=json` output (pairs of the output and the tree it checked) and each
binding it reports (LVA001, LVA002) with no fix, classified by its value (an `await` unwrapped):

- `django manager`: a call or attribute chain whose root is a manager, `X.objects` or
  `X._default_manager` (whatever `X` is), counted by the chain's last method too;
- `flask-sqlalchemy query`: a chain through a capitalised name's `.query` (`Users.query.filter_by(...)`);
- `sqlalchemy mapped`: `obj.attr` where some class of the tree declares `attr: Mapped[...]`;
- `sqlalchemy query`: a chain through `.scalars(`, `.scalar(`, `.scalar_one(`,
  `.scalar_one_or_none(`, `.one(`, `.one_or_none(`, `.first(` of an `execute`, or `session.get(...)`;
- `other`.

Prints each tree's bindings with no fix, each kind's count and share, how many of each are in a
function that declares something, and the manager chains' commonest last methods.
"""

import ast
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Final, cast

_CODES: Final = frozenset({"LVA001", "LVA002"})
_MANAGERS: Final = frozenset({"objects", "_default_manager"})
_QUERY: Final = frozenset({"scalars", "scalar", "scalar_one", "scalar_one_or_none", "one", "one_or_none"})
_TOP: Final = 10
_MAPPED: Final = "Mapped"


def _mapped(tree: Path) -> frozenset[str]:
    """Name every attribute a class of the tree declares `Mapped[...]`."""
    found: set[str] = set()
    path: Path
    for path in tree.rglob("*.py"):
        try:
            module: ast.Module = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        node: ast.AST
        for node in ast.walk(module):
            if (
                isinstance(node, ast.AnnAssign)
                and isinstance(node.target, ast.Name)
                and _MAPPED in ast.unparse(node.annotation)
            ):
                found.add(node.target.id)
    return frozenset(found)


def _root(node: ast.expr) -> ast.expr:
    """Walk a chain of calls, attributes and subscripts down to its first part."""
    while True:
        if isinstance(node, ast.Call):
            node = node.func
        elif isinstance(node, ast.Attribute | ast.Subscript):
            if isinstance(node, ast.Attribute) and node.attr in _MANAGERS:
                return node
            node = node.value
        else:
            return node


def _flask_query(node: ast.expr) -> bool:
    """Check whether a chain starts at a capitalised name's `.query` (Flask-SQLAlchemy's `Model.query`)."""
    while isinstance(node, ast.Call | ast.Attribute | ast.Subscript):
        if (
            isinstance(node, ast.Attribute)
            and node.attr == "query"
            and isinstance(node.value, ast.Name)
            and node.value.id[:1].isupper()
        ):
            return True
        node = node.func if isinstance(node, ast.Call) else node.value
    return False


def _methods(node: ast.expr) -> list[str]:
    """Name the chain's methods, outermost first."""
    found: list[str] = []
    while isinstance(node, ast.Call | ast.Attribute | ast.Subscript):
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Attribute):
            found.append(node.func.attr)
            node = node.func.value
        elif isinstance(node, ast.Call):
            node = node.func
        else:
            node = node.value
    return found


def kind(value: ast.expr, mapped: frozenset[str]) -> tuple[str, str]:
    """Classify a value (see the module's docstring).

    Returns:
      Its kind, and for a manager chain its last method ("" else).

    """
    if isinstance(value, ast.Await):
        value = value.value
    root: ast.expr = _root(value)
    methods: list[str] = _methods(value)
    if isinstance(root, ast.Attribute) and root.attr in _MANAGERS:
        return "django manager", methods[0] if methods else "(the manager)"
    if _flask_query(value):
        return "flask-sqlalchemy query", ""
    if isinstance(value, ast.Attribute) and value.attr in mapped:
        return "sqlalchemy mapped", ""
    if set(methods) & _QUERY or (methods and methods[-1] == "get" and "session" in ast.unparse(value)):
        return "sqlalchemy query", ""
    return "other", ""


def _value(module: ast.Module, line: int, name: str) -> tuple[ast.expr | None, bool]:
    """Find the value bound to `name` at `line`, and whether its function declares something."""
    best: tuple[ast.expr | None, bool] = (None, False)
    functions: list[ast.FunctionDef | ast.AsyncFunctionDef] = [
        node for node in ast.walk(module) if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef)
    ]
    node: ast.AST
    for node in ast.walk(module):
        if isinstance(node, ast.Assign | ast.AnnAssign) and node.lineno == line and node.value is not None:
            targets: list[ast.expr] = node.targets if isinstance(node, ast.Assign) else [node.target]
            if any(isinstance(each, ast.Name) and each.id == name for each in targets):
                inside: list[ast.FunctionDef | ast.AsyncFunctionDef] = [
                    each for each in functions if each.lineno <= line <= (each.end_lineno or each.lineno)
                ]
                declares: bool = bool(inside) and (
                    inside[-1].returns is not None
                    or any(arg.annotation is not None for arg in inside[-1].args.args)
                )
                best = (node.value, declares)
    return best


def count(output: Path, tree: Path) -> None:
    """Print one tree's counts (see the module's docstring)."""
    results: list[dict[str, object]] = cast(
        "list[dict[str, object]]", json.loads(output.read_text(encoding="utf-8"))
    )
    mapped: frozenset[str] = _mapped(tree)
    parsed: dict[str, ast.Module | None] = {}
    kinds: Counter[str] = Counter()
    declared: Counter[str] = Counter()
    last: Counter[str] = Counter()
    result: dict[str, object]
    for result in results:
        if result.get("code") not in _CODES or result.get("fix") is not None:
            continue
        path: str = str(result["path"])
        if path not in parsed:
            try:
                parsed[path] = ast.parse(Path(path).read_text(encoding="utf-8"))
            except (SyntaxError, UnicodeDecodeError, OSError):
                parsed[path] = None
        module: ast.Module | None = parsed[path]
        name: str = str(result["message"]).split("'")[1]
        value: ast.expr | None
        declares: bool
        value, declares = (
            (None, False) if module is None else _value(module, int(cast("int", result["line"])), name)
        )
        found: tuple[str, str] = ("other", "") if value is None else kind(value, mapped)
        kinds[found[0]] += 1
        declared[found[0]] += declares
        if found[1]:
            last[found[1]] += 1
    total: int = sum(kinds.values())
    print(f"{tree}: {total:,} bindings with no fix, {len(mapped)} `Mapped` attributes declared")
    each: str
    for each, number in kinds.most_common():
        print(
            f"  {number:>6,}  {number / max(total, 1):6.1%}  {each:<20} in a declaring function {declared[each]:,}"
        )
    if last:
        print("  manager chains' last methods:", ", ".join(f"{m} {n}" for m, n in last.most_common(_TOP)))


def main(argv: list[str]) -> int:
    """Count each pair of output and tree.

    Returns:
      0.

    """
    at: int
    for at in range(0, len(argv), 2):
        count(Path(argv[at]), Path(argv[at + 1]))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
