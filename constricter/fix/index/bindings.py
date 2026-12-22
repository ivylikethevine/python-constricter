"""What a module's tree binds and writes, as the cross-file index records it (see `modules.read`).

Its aliases, variables, fixtures, context managers and loose methods, how often its top level
assigns each name, and the dotted names it writes.
"""

import ast
from collections import Counter
from collections.abc import Sequence
from typing import Final, cast

from constricter.fix.core.signatures import AWAIT
from constricter.fix.index import used
from constricter.fix.values import entered
from constricter.fix.values.bodies import yields_itself
from constricter.fix.values.returned import unannotated
from constricter.source import quoted
from constricter.source.annotations import dotted, is_composite, node_name
from constricter.source.declarations import defined_type_vars, generic_alias_types
from constricter.source.decorators import is_fixture
from constricter.source.syntax import child_statements, top_level
from constricter.source.walked import of_type

_DOT: Final = "."
_TYPE_ALIAS: Final = "TypeAlias"  # the annotation, and the node class of `type X = ...` (Python 3.12+)
# What a type checker decides an `if` by, taking one arm alone: `sys.version_info`, `TYPE_CHECKING`.
_DECIDED: Final = frozenset({"version_info", "platform", "TYPE_CHECKING"})
# Calls at a module's top level that make a type, so the name they bind is one (see `variables`).
_MAKERS: Final = frozenset(
    {
        "NewType",
        "TypeVar",
        "ParamSpec",
        "TypeVarTuple",
        "TypeAliasType",
        "namedtuple",
        "NamedTuple",
        "TypedDict",
        "Enum",
        "IntEnum",
        "StrEnum",
        "Flag",
        "IntFlag",
        "type",
    },
)
_ANNOTATION: Final = 200  # the longest string read for the names a type in it is written with


def loose(body: Sequence[ast.stmt]) -> frozenset[str]:
    """Name a class's methods whose `return`s could type their calls, as the files calling them name them.

    Returns:
      Each one's name, an `async def`'s after `AWAIT` (see `used.attributes`).

    """
    return unannotated(body) | {
        f"{AWAIT}{stmt.name}"
        for stmt in body
        if isinstance(stmt, ast.AsyncFunctionDef) and stmt.returns is None
    }


def managers(tree: ast.Module) -> dict[str, str]:
    """Find a module's top-level functions `@contextmanager` makes context managers.

    Returns:
      Each one's name, and what it declares it yields (`""`: nothing, see `entered.undeclared`).

    """
    declared: dict[str, str] = entered.managers(tree)
    return {
        **dict.fromkeys(entered.undeclared(tree), ""),
        **{name: yielded for name, yielded in declared.items() if _DOT not in name},
    }


def written(tree: ast.Module) -> dict[str, tuple[str, ...]]:
    """Find the dotted names a module writes: each attribute chain on a name, and those its strings hold.

    A string's (an annotation in quotes, a `cast`'s target) and a type comment's count: a type may
    be written in either.

    Returns:
      Them, sorted, by their first name; each chain's own beginnings too (`pkg.m`, of `pkg.m.Row`).

    """
    found: set[str] = set()
    node: ast.AST
    for node in of_type(tree, ast.Attribute):
        text: str | None
        if (text := dotted(cast("ast.Attribute", node))) is not None:
            found.add(text)
    texts: list[str] = [
        node.value
        for node in cast("list[ast.Constant]", of_type(tree, ast.Constant))
        if isinstance(node.value, str) and len(node.value) <= _ANNOTATION
    ]
    texts.extend(
        cast("str | None", getattr(node, "type_comment", None)) or ""
        for kind in (ast.FunctionDef, ast.AsyncFunctionDef, ast.Assign, ast.For, ast.With, ast.arg)
        for node in of_type(tree, kind)
    )
    chain: str
    for chain in cast("list[str]", used.DOTTED.findall("\n".join(texts))):
        parts: list[str] = chain.split(".")
        found.update(".".join(parts[:count]) for count in range(2, len(parts) + 1))
    grouped: dict[str, list[str]] = {}
    for chain in sorted(found):
        grouped.setdefault(chain.partition(".")[0], []).append(chain)
    return {root: tuple(chains) for root, chains in grouped.items()}


def fixtures(tree: ast.Module) -> dict[str, bool]:
    """Find the module's top-level pytest fixtures.

    Returns:
      Each one's name, and whether it's a generator.

    """
    return {
        stmt.name: yields_itself(stmt)
        for stmt in tree.body
        if isinstance(stmt, ast.FunctionDef) and is_fixture(stmt)
    }


def aliases(tree: ast.Module) -> dict[str, bool]:
    """Find a module's type aliases, at its top level or under an `if` or `try` there.

    A name annotated `TypeAlias`, bound to a subscript or a union (`Json = dict[str, "Json"] | str`),
    a `type` statement's, or one `TypeAliasType` makes with type parameters
    (`Result = TypeAliasType("Result", Accepted[T] | Declined, type_params=(T,))`), which is generic.

    Returns:
      Each one's name, and whether it takes type arguments: its value names one of the module's type
      variables, in a forward reference too, or it has type parameters of its own.

    """
    type_vars: frozenset[str] = defined_type_vars(tree)
    found: dict[str, bool] = {}
    stmt: ast.stmt
    name: str
    value: ast.expr
    annotation: ast.expr
    for stmt in top_level(tree.body):
        match stmt:
            case ast.AnnAssign(
                target=ast.Name(id=name),
                annotation=annotation,
                value=ast.expr() as value,
            ) if node_name(annotation) == _TYPE_ALIAS:
                found[name] = _alias_names_any(value, type_vars)
            case ast.Assign(targets=[ast.Name(id=name)], value=value) if is_composite(value):
                found[name] = _alias_names_any(value, type_vars)
            case _ if type(stmt).__name__ == _TYPE_ALIAS:
                named: ast.Name = cast("ast.Name", getattr(stmt, "name", None))
                found[named.id] = bool(cast("object", getattr(stmt, "type_params", ())))
            case _:
                pass
    return found | dict.fromkeys(generic_alias_types(tree), True)


def assigned(body: Sequence[ast.stmt]) -> Counter[str]:
    """Count how many times a run of a module's top level may assign each name, as a type checker reads it.

    Under its `if`s and `try`s too: both arms of an `if`, but one of an `if` a checker decides
    (`sys.version_info >= (3, 10)`, `TYPE_CHECKING`), and never the arm a constant rules out
    (`elif False:`). A name assigned twice is a variable to it, not an alias (`if MYPY: X = A` /
    `else: X = B`).

    Returns:
      Each name's count.

    """
    counts: Counter[str] = Counter()
    stmt: ast.stmt
    name: str
    test: ast.expr
    constant: bool
    for stmt in body:
        match stmt:
            case (
                ast.Assign(targets=[ast.Name(id=name)])
                | ast.AnnAssign(target=ast.Name(id=name), value=ast.expr())
            ):
                counts[name] += 1
            case ast.If(test=ast.Constant(value=bool() as constant)):
                counts += assigned(stmt.body if constant else stmt.orelse)
            case ast.If(test=test):
                arms: tuple[Counter[str], Counter[str]] = (assigned(stmt.body), assigned(stmt.orelse))
                counts += (arms[0] | arms[1]) if _names_any(test, _DECIDED) else (arms[0] + arms[1])
            case ast.Try() | ast.TryStar():
                counts += assigned(child_statements(stmt))
            case _:
                pass
    return counts


def variables(body: Sequence[ast.stmt]) -> frozenset[str]:
    """Name what a module's top level binds that a type checker reads as a variable, not a class.

    A name bound to a call's result (`Observer = _get_observer_cls()`), unless the call makes a type
    (`ShuffleId = NewType("ShuffleId", str)`, a `namedtuple`, an `Enum`; `_MAKERS`), or bound, by
    assignment or import, in more than one arm of an `if` or a `try` (`if is_linux(): from .inotify
    import InotifyObserver as Observer` / `else: ...`), whatever the test. And a name bound to a
    function the top level defines (`G = get = _get`, django-dynamic-fixture's): a function, whatever
    its name's case.

    Returns:
      Each such name.

    """
    called: set[str] = set(_functions_bound(body))
    counts: Counter[str] = Counter()
    stmt: ast.stmt
    name: str
    func: ast.expr
    for stmt in body:
        match stmt:
            case (
                ast.Assign(targets=[ast.Name(id=name)], value=ast.Call(func=func))
                | ast.AnnAssign(target=ast.Name(id=name), value=ast.Call(func=func))
            ):
                if node_name(func) not in _MAKERS:
                    called.add(name)
            case ast.If():
                arms: list[Counter[str]] = [_bound(stmt.body), _bound(stmt.orelse)]
                counts += Counter({each: 1 for arm in arms for each in arm})
                called |= set().union(*(variables(arm) for arm in (stmt.body, stmt.orelse)))
            case ast.Try() | ast.TryStar():
                handlers: list[Sequence[ast.stmt]] = [
                    stmt.body,
                    *(h.body for h in stmt.handlers),
                    stmt.orelse,
                ]
                counts += Counter({each: 1 for arm in handlers for each in _bound(arm)})
                called |= set().union(*(variables(arm) for arm in handlers))
            case _:
                pass
    return frozenset(called) | frozenset(each for each, count in counts.items() if count > 1)


def _functions_bound(body: Sequence[ast.stmt]) -> frozenset[str]:
    """Name what a module's top level binds to a function it defines: `G = get`, `G = get = _get`.

    By the last binding of each, in order: one bound to anything else after is none.

    Returns:
      Each such name.

    """
    functions: set[str] = set()
    bound: dict[str, bool] = {}
    stmt: ast.stmt
    for stmt in body:
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef):
            functions.add(stmt.name)
        elif isinstance(stmt, ast.Assign):
            function: bool = isinstance(stmt.value, ast.Name) and stmt.value.id in functions
            bound.update((target.id, function) for target in stmt.targets if isinstance(target, ast.Name))
    return frozenset(name for name, function in bound.items() if function and name not in functions)


def _bound(body: Sequence[ast.stmt]) -> Counter[str]:
    """Count the names a run of statements binds, by assignment or import, under its `if`s and `try`s too.

    Returns:
      Each name's count.

    """
    counts: Counter[str] = Counter()
    stmt: ast.stmt
    name: str
    names: list[ast.alias]
    alias: ast.alias
    for stmt in top_level(body):
        match stmt:
            case (
                ast.Assign(targets=[ast.Name(id=name)])
                | ast.AnnAssign(target=ast.Name(id=name), value=ast.expr())
            ):
                counts[name] += 1
            case ast.Import(names=names) | ast.ImportFrom(names=names):
                for alias in names:
                    counts[(alias.asname or alias.name).partition(".")[0]] += 1
            case _:
                pass
    return counts


def _names_any(value: ast.expr, names: frozenset[str]) -> bool:
    return any(node_name(node) in names for node in ast.walk(value))


def _alias_names_any(value: ast.expr, names: frozenset[str]) -> bool:
    """Check whether a type alias's value names any of `names`, in a forward reference too (`"Mapper[_T]"`).

    Returns:
      Whether it does.

    """
    node: ast.AST
    for node in ast.walk(value):
        if node_name(node) in names:
            return True
        if isinstance(node, ast.Constant) and isinstance(node.value, str):
            inner: ast.expr = quoted.parsed(node)
            if inner is not node and _alias_names_any(inner, names):
                return True
    return False
