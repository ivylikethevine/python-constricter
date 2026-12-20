"""Count why each `member` call with no fix has none, by the method it waited on (`waited`).

  local/.venv/bin/python -W ignore -m constricter --format=json --level=suffocate --all-scopes \
      --jobs=1 --exit-zero --output-file local/census-NAME.json TREE
  local/.venv/bin/python scripts/scratch/member_causes.py local/census-NAME.json TREE

Reads a check's `--format=json` output and the tree it checked. Each result with no fix whose
`unfixed` is `member` names `Class.method` (`waited`); the class is found by name among the tree's
classes, and the method in it or, by name, in its bases there, depth first. Each call is counted
under the first cause that holds:

- `an alias, ...`: no `def` of the method, but a class body binding it to another method's name
  (`agg = aggregate`), with the cause that method's call would have;
- `not found`: no class of that name, or no `def` of the method in it or its bases in the tree
  (an attribute, an accessor, a base outside the tree);
- `overloaded`: the method is defined with `@overload`;
- `decorated`: a decorator other than `staticmethod`, `classmethod`, `final`, `override` or
  `property`;
- `no return declared`;
- `declared, a base in another file`: a declared return, on a base defined in another file than
  the receiver's class (`Self` or not, counted apart);
- `declared, the class's own file`: a declared return, in the receiver's class or a base in its file.

Prints each cause's calls and its commonest methods, and the commonest decorators.
"""

import ast
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Final, NamedTuple, cast

_TRANSPARENT: Final = frozenset({"staticmethod", "classmethod", "final", "override", "property"})
_TOP: Final = 12


class _Class(NamedTuple):
    path: Path
    node: ast.ClassDef


def _classes(tree: Path) -> dict[str, list[_Class]]:
    found: dict[str, list[_Class]] = {}
    path: Path
    for path in sorted(tree.rglob("*.py")):
        try:
            module: ast.Module = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        node: ast.AST
        for node in ast.walk(module):
            if isinstance(node, ast.ClassDef):
                found.setdefault(node.name, []).append(_Class(path, node))
    return found


def _name(node: ast.expr) -> str:
    target: ast.expr = node.func if isinstance(node, ast.Call) else node
    if isinstance(target, ast.Attribute):
        return target.attr
    return target.id if isinstance(target, ast.Name) else ast.unparse(target)


def _defs(each: _Class, method: str) -> list[ast.FunctionDef | ast.AsyncFunctionDef]:
    return [
        node
        for node in each.node.body
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == method
    ]


def _aliased(each: _Class, method: str) -> str | None:
    """Name the method a class body binds `method` to (`agg = aggregate`), where it does."""
    node: ast.stmt
    for node in each.node.body:
        match node:
            case ast.Assign(targets=[ast.Name(id=name)], value=ast.Name(id=other)) if name == method:
                return other
            case _:
                pass
    return None


def _find(
    classes: dict[str, list[_Class]],
    name: str,
    method: str,
    seen: set[str],
) -> tuple[_Class, list[ast.FunctionDef | ast.AsyncFunctionDef]] | None:
    if name in seen or name not in classes:
        return None
    seen.add(name)
    each: _Class
    for each in classes[name]:
        if defs := _defs(each, method):
            return each, defs
    for each in classes[name]:
        base: ast.expr
        for base in each.node.bases:
            found: tuple[_Class, list[ast.FunctionDef | ast.AsyncFunctionDef]] | None = _find(
                classes, _name(base.value if isinstance(base, ast.Subscript) else base), method, seen
            )
            if found is not None:
                return found
    return None


def _alias_of(classes: dict[str, list[_Class]], name: str, method: str, seen: set[str]) -> str | None:
    """Find what a class or its bases bind `method` to by a plain assignment, depth first."""
    if name in seen or name not in classes:
        return None
    seen.add(name)
    each: _Class
    other: str | None
    for each in classes[name]:
        if (other := _aliased(each, method)) is not None:
            return other
    for each in classes[name]:
        base: ast.expr
        for base in each.node.bases:
            if (
                other := _alias_of(
                    classes, _name(base.value if isinstance(base, ast.Subscript) else base), method, seen
                )
            ) is not None:
                return other
    return None


def _cause(classes: dict[str, list[_Class]], waited: str, decorators: Counter[str]) -> str:
    owner: str
    method: str
    owner, _, method = waited.rpartition(".")
    owner = owner.rpartition(".")[2].partition("[")[0]  # `pd.DataFrame`, `Foo[int]`: the class's name
    found: tuple[_Class, list[ast.FunctionDef | ast.AsyncFunctionDef]] | None = _find(
        classes, owner, method, set()
    )
    other: str | None
    if found is None and (other := _alias_of(classes, owner, method, set())) is not None:
        return "an alias, " + _cause(classes, f"{owner}.{other}", decorators).removeprefix("an alias, ")
    if found is None:
        return "not found"
    where: _Class
    defs: list[ast.FunctionDef | ast.AsyncFunctionDef]
    where, defs = found
    names: list[str] = [_name(each) for node in defs for each in node.decorator_list]
    if "overload" in names:
        return "overloaded"
    opaque: list[str] = [name for name in names if name not in _TRANSPARENT]
    if opaque:
        decorators.update(opaque)
        return "decorated"
    returns: ast.expr | None = defs[-1].returns
    if returns is None:
        return "no return declared"
    own: set[Path] = {each.path for each in classes.get(owner, [])}
    selfish: str = " (Self)" if "Self" in ast.unparse(returns) else ""
    return (
        f"declared, the class's own file{selfish}"
        if where.path in own
        else f"declared, a base in another file{selfish}"
    )


def main(argv: list[str]) -> int:
    """Print the counts (see the module's docstring).

    Returns:
      The exit status.

    """
    results: list[dict[str, object]] = cast(
        "list[dict[str, object]]", json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    )
    classes: dict[str, list[_Class]] = _classes(Path(argv[1]))
    members: list[str] = [
        str(result["waited"])
        for result in results
        if result.get("fix") is None and result.get("unfixed") == "member" and result.get("waited")
    ]
    causes: Counter[str] = Counter()
    methods: dict[str, Counter[str]] = {}
    decorators: Counter[str] = Counter()
    waited: str
    for waited in members:
        cause: str = _cause(classes, waited, decorators)
        causes[cause] += 1
        methods.setdefault(cause, Counter())[waited] += 1
    print(f"{len(members):,} member calls with no fix")
    count: int
    for cause, count in causes.most_common():
        common: str = ", ".join(f"{name} {n}" for name, n in methods[cause].most_common(_TOP))
        print(f"{count:>7,}  {cause:<42} {common}")
    print("decorators: " + ", ".join(f"{name} {n}" for name, n in decorators.most_common(_TOP)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
