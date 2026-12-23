"""Wider types than a value's own, written only where `fix-widen` asks, each line marked (`MARK`).

A marked annotation is `--fix`'s own: it isn't LVA005, `--coverage` counts it apart, and a later
`--fix` replaces it once the value's type is known.
"""

import ast
import re
from collections import Counter
from collections.abc import Collection, Mapping, Sequence
from functools import lru_cache
from typing import Final, NamedTuple

from constricter.fix.core.known import ImportPlan, Inference
from constricter.fix.values import fills
from constricter.offences import (
    EMPTY_CONTAINERS,
    MARK,
    MIXED_CONTAINERS,
    UNKNOWN_CALLS,
    UNTYPED_CALLS,
    UNTYPED_PARAMETERS,
)
from constricter.source.annotations import dotted, node_name
from constricter.source.memos import per_file
from constricter.source.syntax import FUNCTION_DEFS, FunctionDef
from constricter.source.walked import children, classes, walk

_LIST: Final = "list"
_SET: Final = "set"
ANY: Final = "typing.Any"
_SELF: Final = "self"
_RECEIVERS: Final = frozenset({_SELF, "cls"})
_PROPERTIES: Final = frozenset({"property", "cached_property"})  # what makes a method an attribute's read
# The decorators that leave a method's call its own `return`s.
_BINDERS: Final = frozenset({"staticmethod", "classmethod"})
# The mark, ending its line, with the space before it: what a replaced widening's fix deletes.
_MARKED: Final = re.compile(rf"[ \t]*{re.escape(MARK)}(?=[ \t]*[\r\n]*$)")


def marks(lines: Sequence[str]) -> dict[int, tuple[int, int]]:
    """Find the lines a widening marked.

    Returns:
      Each one's number (from 1), and the mark's columns in it (UTF-8 bytes, as `ast` counts).

    """
    found: dict[int, tuple[int, int]] = {}
    number: int
    line: str
    for number, line in enumerate(lines, 1):
        marked: re.Match[str] | None
        if (marked := _MARKED.search(line) if MARK in line else None) is not None:
            start: int = len(line[: marked.start()].encode())
            found[number] = (start, start + len(marked.group().encode()))
    return found


@per_file
@lru_cache(maxsize=64)  # asked of each of a function's assignments with no fix
def untyped_parameters(function: FunctionDef) -> frozenset[str]:
    """Name a function's parameters nothing types: no annotation, no default, never bound again.

    A checker takes each for anything, wherever it's read. Not `*args` or `**kwargs`, nor a
    method's `self` or `cls`, which is its class's.

    Returns:
      Them.

    """
    args: ast.arguments = function.args
    positional: list[ast.arg] = [*args.posonlyargs, *args.args]
    plain: int = len(positional) - len(args.defaults)
    defaulted: set[str] = {arg.arg for arg in positional[plain:]}
    defaulted.update(
        arg.arg for arg, default in zip(args.kwonlyargs, args.kw_defaults, strict=True) if default
    )
    rebound: set[str] = {
        node.id
        for node in walk(function)
        if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load)
    }
    return frozenset(
        arg.arg
        for arg in (*positional, *args.kwonlyargs)
        if arg.annotation is None and arg.arg not in defaulted | rebound | _RECEIVERS
    )


def wider(
    function: FunctionDef | None,
    bound: tuple[ast.Name, ast.expr],
    typed: Collection[str],
    plan: ImportPlan | None,
) -> Inference | None:
    """Type a name `bound` to what comes of an untyped parameter of `function` as `Any`.

    A copy of it (`x = param`), or its method's call (`y = param.read()`), all on the name's line
    (the mark ends it); not one of `typed`, which something gives a type after all. What every
    checker takes it for already.

    Returns:
      The inference, or `None`: also where the module (`plan`) can't name `Any`.

    """
    target: ast.Name
    value: ast.expr
    target, value = bound
    if function is None or plan is None or value.end_lineno != target.lineno:
        return None
    name: str
    match value:
        case ast.Name(id=name) | ast.Call(func=ast.Attribute(value=ast.Name(id=name))) if (
            name in untyped_parameters(function) and name not in typed
        ):
            spelled: str | None = plan.spell(ANY)
            reason: str = f"what comes of `{name}`, a parameter no annotation types"
            return None if spelled is None else Inference(spelled, reason, frozenset({UNTYPED_PARAMETERS}))
        case _:
            return None


def container(value: ast.expr, plan: ImportPlan, kinds: Collection[str]) -> Inference | None:
    """Type a container whose elements aren't known with `Any` for them: `list[Any]`, `dict[str, Any]`.

    An empty one nothing in sight fills (`[]`, `dict()`: kind `empty-containers`), or a display
    whose elements' types differ or aren't known (`[1, "a"]`, `(x, y)`: `mixed-containers`); a dict
    display's keys are `str` where each is a string. Only the kinds among `kinds`.

    Returns:
      The inference, or `None`: for any other value, or where the module (`plan`) can't name `Any`.

    """
    empty: str | None = fills.empty(value)
    kind: str = EMPTY_CONTAINERS if empty is not None else MIXED_CONTAINERS
    spelled: str | None
    if (spelled := plan.spell(ANY) if kind in kinds else None) is None:
        return None
    keys: list[ast.expr | None]
    annotation: str | None
    match value:
        case ast.List(elts=[_, *_]):
            annotation = f"list[{spelled}]"
        case ast.Set():
            annotation = f"set[{spelled}]"
        case ast.Tuple(elts=[_, *_]):
            annotation = f"tuple[{spelled}, ...]"
        case ast.Dict(keys=keys) if keys:
            texts: bool = all(isinstance(key, ast.Constant) and isinstance(key.value, str) for key in keys)
            annotation = f"dict[{'str' if texts else spelled}, {spelled}]"
        case _ if empty in {_LIST, _SET}:
            annotation = f"{empty}[{spelled}]"
        case _:
            annotation = f"dict[{spelled}, {spelled}]" if empty else None
    if annotation is None:
        return None
    reason: str = "an empty container nothing fills" if empty else "a display of mixed or unknown elements"
    return Inference(annotation, reason, frozenset({kind}))


class Own(NamedTuple):
    """A module's functions and classes a call may name, each defined once: what `called` looks through.

    `functions`: its top-level functions, by name; `classes`: its classes, anywhere, by name.
    """

    functions: Mapping[str, FunctionDef]
    classes: Mapping[str, ast.ClassDef]


class Caller(NamedTuple):
    """The function a call is in: its class, where it reads a method's `self`, and the names it binds.

    `untyped`: the other checked files' functions its module calls that declare no return, as it
    spells them (see `Outside.untyped`).
    """

    owner: str | None
    bound: Collection[str]
    untyped: Collection[str] = ()


@per_file
@lru_cache(maxsize=2)  # asked of each scope of a module in turn
def own(tree: ast.Module) -> Own:
    """Read a module's `Own`.

    Returns:
      It.

    """
    defined: list[FunctionDef | ast.ClassDef] = [
        *(stmt for stmt in tree.body if isinstance(stmt, FUNCTION_DEFS)),
        *classes(tree),
    ]
    count: Counter[str] = Counter(node.name for node in defined)
    once: list[FunctionDef | ast.ClassDef] = [node for node in defined if count[node.name] == 1]
    return Own(
        {node.name: node for node in once if isinstance(node, FUNCTION_DEFS)},
        {node.name: node for node in once if isinstance(node, ast.ClassDef)},
    )


def undeclared(tree: ast.Module) -> frozenset[str]:
    """Name a module's top-level functions whose calls a checker reading no body takes for anything.

    Each defined once, declaring no return (see `_undeclared`), and not an `async def`.

    Returns:
      Them.

    """
    return frozenset(
        name for name, function in own(tree).functions.items() if _undeclared(function, awaited=False)
    )


def unseen_members(tree: ast.Module, untyped: Collection[str]) -> dict[str, frozenset[str]]:
    """Name what each class reads on `self` that a checker reading no body takes for anything.

    A property (or a `cached_property`) declaring no return, and an attribute a method stores a call
    of a function declaring no return in (`untyped`, as the module spells them): the class's own,
    and those of its bases in the module that no class before them binds.

    Returns:
      Them, by class.

    """
    found: Own = own(tree)
    return {name: _members(found, name, untyped, frozenset())[0] for name in found.classes}


def _members(
    found: Own,
    name: str,
    untyped: Collection[str],
    seen: frozenset[str],
) -> tuple[frozenset[str], frozenset[str]]:
    """Read a class's unseen members (see `unseen_members`), and every name it and its bases bind.

    Returns:
      Both; neither for a class that isn't the module's, or one `seen` already (bases that cycle).

    """
    node: ast.ClassDef | None = found.classes.get(name)
    if node is None or name in seen:
        return frozenset(), frozenset()
    methods: list[FunctionDef] = [stmt for stmt in node.body if isinstance(stmt, FUNCTION_DEFS)]
    bound: set[str] = {method.name for method in methods} | {
        each.id
        for stmt in node.body
        if not isinstance(stmt, FUNCTION_DEFS)
        for each in walk(stmt)
        if isinstance(each, ast.Name) and isinstance(each.ctx, ast.Store)
    }
    unseen: set[str] = {
        method.name
        for method in methods
        if method.returns is None
        and not method.type_comment
        and any(node_name(decorator) in _PROPERTIES for decorator in method.decorator_list)
    } | (_stored(methods, untyped) - bound)
    base: ast.expr
    for base in node.bases:
        above: tuple[frozenset[str], frozenset[str]] = (
            _members(found, base.id, untyped, seen | {name})
            if isinstance(base, ast.Name)
            else (frozenset(), frozenset())
        )
        unseen |= above[0] - bound
        bound |= above[1]
    return frozenset(unseen), frozenset(bound | unseen)


def _stored(methods: Sequence[FunctionDef], untyped: Collection[str]) -> set[str]:
    """Name the attributes a class's methods store a call of one of `untyped` in, on `self`.

    Returns:
      Them (`db`, for `self.db = get_repositories(session)`).

    """
    found: set[str] = set()
    receiver: str
    name: str
    func: ast.expr
    method: FunctionDef
    for method in methods:
        node: ast.AST
        for node in walk(method):
            match node:
                case ast.Assign(
                    targets=[ast.Attribute(value=ast.Name(id=receiver), attr=name)],
                    value=ast.Call(func=func),
                ) if receiver == _SELF and dotted(func) in untyped:
                    found.add(name)
                case _:
                    pass
    return found


def _method(found: Own, owner: str, name: str) -> FunctionDef | None:
    """Find the method a class's instance takes by `name`: its own, or the first of its bases'.

    Returns:
      Its definition, or `None`: where a class on the way isn't the module's, or binds the name
      more than once (overloads, a property's setter) or otherwise than by a `def`.

    """
    waiting: list[str | None] = [
        None,
        owner,
    ]  # each class still to look in, the next one last; `None` ends it
    seen: set[str] = set()  # each looked in once: a base two bases share, or bases that cycle
    current: str
    for current in iter(waiting.pop, None):
        if current in seen:
            continue
        seen.add(current)
        node: ast.ClassDef | None
        if (node := found.classes.get(current)) is None:
            return None
        bound: list[ast.AST]
        if bound := _bindings(node, name):
            method: ast.AST = bound[0]
            return method if len(bound) == 1 and isinstance(method, FUNCTION_DEFS) else None
        bases: list[str] = [base.id for base in node.bases if isinstance(base, ast.Name)]
        if len(bases) != len(node.bases):
            return None
        waiting.extend(reversed(bases))
    return None


def _bindings(node: ast.ClassDef, name: str) -> list[ast.AST]:
    """Find what binds `name` in a class's body: not in its methods' bodies, nor a nested class's.

    Returns:
      Each `def`, class and store of it.

    """
    found: list[ast.AST] = []
    waiting: list[ast.AST | None] = [None, *node.body]  # each node still to read; `None` ends it
    child: ast.AST
    for child in iter(waiting.pop, None):
        if isinstance(child, (*FUNCTION_DEFS, ast.ClassDef)):
            found.extend([child] if child.name == name else [])
        elif isinstance(child, ast.Name):
            found.extend([child] if child.id == name and isinstance(child.ctx, ast.Store) else [])
        else:
            waiting.extend(children(child))
    return found


def _undeclared(function: FunctionDef, *, awaited: bool) -> bool:
    """Check whether a function's call is one a checker reading no body takes for anything.

    Returns:
      Whether it declares no return, by an annotation or a type comment, is decorated at most as a
      static or class method, and is an `async def` just where its call is `awaited`.

    """
    return (
        function.returns is None
        and not function.type_comment
        and isinstance(function, ast.AsyncFunctionDef) == awaited
        and all(node_name(decorator) in _BINDERS for decorator in function.decorator_list)
    )


def _imported(func: ast.expr, caller: Caller) -> bool:
    """Check whether a call's function is another checked file's that declares no return.

    Returns:
      Whether `func` spells one of `caller.untyped`, through no name its function binds.

    """
    spelled: str | None = dotted(func)
    return spelled is not None and spelled in caller.untyped and spelled.partition(".")[0] not in caller.bound


def called(
    value: ast.expr,
    caller: Caller,
    found: Own,
    plan: ImportPlan,
    kinds: Collection[str],
) -> Inference | None:
    """Type a call of no known type as `Any`, awaited or not.

    Kind `untyped-calls` where it calls a function that declares no return, which a checker
    reading no body takes for anything already: a top-level function of the module's by its name,
    a method of `caller`'s class (or of its bases in the module) on `self` or `cls`, or another
    checked file's function (`caller.untyped`), not awaited. Kind `unknown-calls` for any other.
    Only the kinds among `kinds`.

    Returns:
      The inference, or `None`: for any other value, or where the module (`plan`) can't name `Any`.

    """
    awaited: bool = isinstance(value, ast.Await)
    call: ast.expr = value.value if isinstance(value, ast.Await) else value
    if not isinstance(call, ast.Call):
        return None
    callee: FunctionDef | None = None
    name: str
    receiver: str
    owner: str
    match call.func, caller.owner:
        case ast.Name(id=name), _ if name not in caller.bound:
            callee = found.functions.get(name)
        case ast.Attribute(value=ast.Name(id=receiver), attr=name), str() as owner if receiver in _RECEIVERS:
            callee = _method(found, owner, name)
        case _:
            pass
    untyped: bool = (
        (not awaited and _imported(call.func, caller))
        if callee is None
        else _undeclared(callee, awaited=awaited)
    )
    kind: str = UNTYPED_CALLS if untyped else UNKNOWN_CALLS
    spelled: str | None
    if (spelled := plan.spell(ANY) if kind in kinds else None) is None:
        return None
    reason: str = (
        f"a call of `{ast.unparse(call.func)}`, which declares no return"
        if untyped
        else "a call of no known type"
    )
    return Inference(spelled, reason, frozenset({kind}))
