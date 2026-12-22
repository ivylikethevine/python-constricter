"""What a module's custom Django managers and query sets give: each method by its body's `return`s.

A model's `objects = BookQuerySet.as_manager()` (or `BookManager()`, or
`BookManager.from_queryset(BookQuerySet)()`) gives `Book.objects.public()` what `public` returns: a
query set of the model where each `return` is one of `self`'s (`self.filter(...)`, `self.all()`,
`self.get_queryset()`, a name bound only to such, one of the class's own such methods, two joined
with `|` or `&`), narrowed by the query set's own methods (`.distinct()`), or what one of those
gives at the end (`self.filter(...).first()`, the model or `None`). Written with the model as `{}`
(see `queries.QUERY_SET_OF`); `index.custom_queries` reads them for the classes a model's manager
names, and `queries.chained` types the call.
"""

import ast
from collections.abc import Iterable, Iterator, Mapping
from typing import Final, TypeAlias

from constricter.fix.values.queries import DJANGO_GIVES, DJANGO_SAME, QUERY_SET_OF
from constricter.source.annotations import dotted

_OBJECTS: Final = "objects"
_AS_MANAGER: Final = "as_manager"
_FROM_QUERYSET: Final = "from_queryset"
_GET_QUERYSET: Final = "get_queryset"
_SUPER: Final = "super"
_NONE: Final = "None"
DECLARED: Final = "="  # before a method's declared return, as its module writes it
# A function's names, each with the values it binds it to (`None`: bound some other way too).
_Bound: TypeAlias = dict[str, list[ast.expr] | None]


def managers(tree: ast.Module) -> dict[str, tuple[str, ...]]:
    """Name the classes each of a module's top-level classes takes its `objects` manager from.

    `BookQuerySet.as_manager()`, `BookManager()`, `BookManager.from_queryset(BookQuerySet)()`: their
    methods are the manager's.

    Returns:
      Each class's, by its name, the classes as the module writes them.

    """
    found: dict[str, tuple[str, ...]] = {}
    stmt: ast.stmt
    for stmt in tree.body:
        named: tuple[str, ...]
        if isinstance(stmt, ast.ClassDef) and (named := _manager_of(stmt)):
            found[stmt.name] = named
    return found


def _manager_of(node: ast.ClassDef) -> tuple[str, ...]:
    """Name the classes a class body's `objects = ...` is made from, the last one's.

    Returns:
      Them, as written; none where it binds no such manager.

    """
    named: tuple[str, ...] = ()
    stmt: ast.stmt
    for stmt in node.body:
        if isinstance(stmt, ast.Assign) and [node_id(target) for target in stmt.targets] == [_OBJECTS]:
            named = _made_from(stmt.value)
    return named


def node_id(node: ast.expr) -> str | None:
    """Read a target's name.

    Returns:
      It, for a bare name; `None` for anything else.

    """
    return node.id if isinstance(node, ast.Name) else None


def _made_from(value: ast.expr) -> tuple[str, ...]:
    """Name the classes a manager is made from, as written.

    Returns:
      Them; none for anything else.

    """
    head: ast.expr
    other: ast.expr
    attr: str
    match value:
        case ast.Call(func=ast.Call(func=ast.Attribute(value=head, attr=attr), args=[other])) if (
            attr == _FROM_QUERYSET
        ):
            return tuple(name for name in (dotted(head), dotted(other)) if name is not None)
        case ast.Call(func=ast.Attribute(value=head, attr=attr)) if attr == _AS_MANAGER:
            pass
        case ast.Call(func=ast.Name() | ast.Attribute() as head):
            pass
        case _:
            return ()
    name: str | None = dotted(head)
    return () if name is None else (name,)


def methods(tree: ast.Module) -> dict[str, dict[str, str]]:
    """Read what each method of a module's top-level classes gives, where its body says (see the docstring).

    Returns:
      Each class's, by its name: each such method with what it gives, the model as `{}`.

    """
    found: dict[str, dict[str, str]] = {}
    stmt: ast.stmt
    for stmt in tree.body:
        gives: dict[str, str]
        if isinstance(stmt, ast.ClassDef) and (gives := _class_methods(stmt)):
            found[stmt.name] = gives
    return found


def _class_methods(node: ast.ClassDef) -> dict[str, str]:
    """Read what a class's undecorated methods give: an unannotated one's by its body (see `_bodies`).

    An annotated one gives its declared return (`-> Profile`), marked `DECLARED`: written as the
    module has it, which the file calling it may spell otherwise (see `index.custom_queries`).

    Returns:
      Each such method's.

    """
    undecorated: list[ast.FunctionDef] = [
        stmt for stmt in node.body if isinstance(stmt, ast.FunctionDef) and not stmt.decorator_list
    ]
    declared: dict[str, str] = {}
    stmt: ast.FunctionDef
    for stmt in undecorated:
        text: str | None = None if stmt.returns is None else _unquoted(stmt.returns)
        if text is not None and text != _NONE:
            declared[stmt.name] = f"{DECLARED}{text}"
    return {**declared, **_bodies({stmt.name: stmt for stmt in undecorated if stmt.returns is None})}


def _unquoted(returns: ast.expr) -> str:
    """Read a declared return, one in quotes (`-> "Profile"`) as what it names.

    Returns:
      Its text.

    """
    return (
        returns.value
        if isinstance(returns, ast.Constant) and isinstance(returns.value, str)
        else ast.unparse(returns)
    )


def _bodies(defined: Mapping[str, ast.FunctionDef]) -> dict[str, str]:
    """Read what unannotated methods give by their bodies, each one's calls of the others known in turn.

    Returns:
      Each such method's.

    """
    gives: dict[str, str] = {}
    for _ in defined:  # each round reads one more at least, or ends
        found: dict[str, str] = {}
        name: str
        function: ast.FunctionDef
        for name, function in defined.items():
            text: str | None
            if name not in gives and (text := _gives(function, gives)) is not None:
                found[name] = text
        if not found:
            break
        gives.update(found)
    return gives


def _gives(function: ast.FunctionDef, own: Mapping[str, str]) -> str | None:
    """Read what a method gives: what every `return` of it gives alike.

    Returns:
      It, or `None` where one gives something else, or nothing, or the method yields.

    """
    args: list[ast.arg] = [*function.args.posonlyargs, *function.args.args]
    walked: list[ast.AST] = list(_walked(function.body))
    returns: list[ast.Return] = [node for node in walked if isinstance(node, ast.Return)]
    if not args or not returns or any(isinstance(node, ast.Yield | ast.YieldFrom) for node in walked):
        return None
    reading: _Reading = _Reading(args[0].arg, _locals(function, walked), own)
    found: set[str | None] = {
        None if each.value is None else reading.read(each.value, frozenset()) for each in returns
    }
    return found.pop() if len(found) == 1 else None


class _Reading:
    """Reads one method's values: `self` as named, its locals' bindings, and the class's other methods."""

    def __init__(self, receiver: str, bound: _Bound, own: Mapping[str, str]) -> None:
        """Read with `self` named `receiver`, each local's values (`None`: bound some other way)."""
        self.receiver: str = receiver
        self.bound: _Bound = bound
        self.own: Mapping[str, str] = own

    def read(self, value: ast.expr, seen: frozenset[str]) -> str | None:
        """Read what a value gives, the model as `{}`.

        Returns:
          It, or `None`.

        """
        receiver: ast.expr
        method: str
        name: str
        values: list[ast.expr] | None
        match value:
            case ast.Call(func=ast.Attribute(value=receiver, attr=method)):
                return self.called(receiver, method, seen)
            case ast.BinOp(op=ast.BitOr() | ast.BitAnd()):
                sides: set[str | None] = {self.read(value.left, seen), self.read(value.right, seen)}
                return QUERY_SET_OF if sides == {QUERY_SET_OF} else None
            case ast.Name(id=name) if name not in seen and (values := self.bound.get(name)):
                found: set[str | None] = {self.read(each, seen | {name}) for each in values}
                return found.pop() if len(found) == 1 else None
            case _:
                return None

    def called(self, receiver: ast.expr, method: str, seen: frozenset[str]) -> str | None:
        """Read what a method's call on `receiver` gives.

        Returns:
          It, or `None`.

        """
        if isinstance(receiver, ast.Name) and receiver.id == self.receiver:
            if method in self.own:
                return self.own[method]
            return (
                QUERY_SET_OF if method in DJANGO_SAME or method == _GET_QUERYSET else DJANGO_GIVES.get(method)
            )
        if _super(receiver):
            return QUERY_SET_OF if method == _GET_QUERYSET else None
        if self.read(receiver, seen) != QUERY_SET_OF:
            return None
        return QUERY_SET_OF if method in DJANGO_SAME else DJANGO_GIVES.get(method)


def _super(value: ast.expr) -> bool:
    """Check whether a value is `super()`'s call.

    Returns:
      Whether it is.

    """
    return isinstance(value, ast.Call) and isinstance(value.func, ast.Name) and value.func.id == _SUPER


def _locals(function: ast.FunctionDef, walked: list[ast.AST]) -> _Bound:
    """Gather each name a function binds and the values it binds it to (see `_Bound`).

    A parameter, a loop's target, an augmented assignment, an unpacking: bound to what the method's
    caller gives, or to something else.

    Returns:
      Them.

    """
    arguments: ast.arguments = function.args
    found: _Bound = dict.fromkeys(
        each.arg
        for each in (
            *arguments.posonlyargs,
            *arguments.args,
            *arguments.kwonlyargs,
            arguments.vararg,
            arguments.kwarg,
        )
        if each is not None
    )
    # The names an assignment binds alone (`queryset = ...`), by their nodes: any other store isn't one.
    single: set[int] = {
        id(node.targets[0])
        for node in walked
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name)
    }
    node: ast.AST
    for node in walked:
        name: str
        value: ast.expr
        match node:
            case ast.Assign(targets=[ast.Name(id=name)], value=value) if (
                name not in found or found[name] is not None
            ):
                found[name] = [*(found.get(name) or []), value]
            case ast.Name(id=name, ctx=ast.Store()) if id(node) not in single:
                found[name] = None
            case _:
                pass
    return found


def _walked(nodes: Iterable[ast.AST]) -> Iterator[ast.AST]:
    """Walk a function's body, not into a function, a lambda or a class inside it.

    Yields:
      Each node.

    """
    node: ast.AST
    for node in nodes:
        yield node
        if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef | ast.Lambda | ast.ClassDef):
            yield from _walked(ast.iter_child_nodes(node))
