"""Which of `--fix`'s inferences are guesses (`--unsafe-fixes`), and what each rests on."""

import ast
import copy
from collections.abc import Iterator, Mapping, Sequence
from enum import StrEnum
from typing import Final, TypeAlias, cast

from constricter.fix.core.known import PARAM, Inference, Known, stood
from constricter.fix.libraries import stdlib, walks
from constricter.fix.libraries.library import library_class
from constricter.fix.libraries.opened import opened, opened_path
from constricter.fix.libraries.overloads import CLASSED, DECLARED, TEXT
from constricter.fix.values import called, decided, displays, echoed, shapes
from constricter.fix.values.inference import (
    CONTAINER_BUILDERS,
    OPERAND,
    RETURNED,
    classed,
    inference,
    inferred,
    inferring,
    joined,
    library_method,
    operand_typed,
    scalar,
    texted,
    undeclared,
)
from constricter.fix.values.loops import dict_view, targets_typed
from constricter.fix.values.members import (
    assigned_owner,
    awaited,
    awaited_origins,
    class_variable,
    member,
    partial_method,
    present,
    returned_method,
)
from constricter.fix.values.returns import BUILTIN_RETURNS
from constricter.fix.values.targets import DICT_VIEWS, ITERATORS
from constricter.offences import CONSTRUCTOR, MEMBER
from constricter.source.annotations import dotted
from constricter.source.walked import children

_PARAM: Final = "param"
# Builtins whose call is certain (when the module doesn't rebind the name): see `_is_guess`.
# a node's field, but a constant's value; a list holds `None` for a `**` key or a required keyword's default
_Field: TypeAlias = ast.AST | list[ast.AST | str | None] | str | int | None
# What types a value without its guessed names only as a guess of its own.
_GUESSED_ALONE: Final = frozenset({TEXT, OPERAND, CLASSED, DECLARED})
_UNKNOWN: Final = "_constricter_unknown"  # a name no scope binds: a value of no known type
_CERTAIN_BUILTINS: Final = frozenset(
    BUILTIN_RETURNS.keys() | CONTAINER_BUILDERS.keys() | ITERATORS | {"type", "getattr"},
)


class _Text(StrEnum):
    """The strings this module's `case`s match: a pattern reads a bare name as a capture."""

    PARAM = _PARAM


def guessed(
    value: ast.expr,
    known: Known,
    guesses: frozenset[str],
    declared: Mapping[str, str],
) -> bool:
    """Whether `inferred`'s annotation for `value` is a guess (`--unsafe-fixes`): it calls a class.

    A capitalised call may construct a generic class (`Box(1)` is really `Box[int]`) or be a factory
    function; literals, calls to a module function, a fixed-return builtin (`len`, `isinstance`,
    ...) or a method `members.member` types on a value whose type is known, and another local this
    scope already typed, are certain. Copying a local `inferred` itself only
    guessed (`guesses`) is no more certain than the guess it copies, unless the value's type is the
    same without it (see `_rests`).

    Returns:
      Whether any call in `value` is to something other than such a certain callee, or its type
      rests on a name in it that copies such a guess.

    """
    return guessing(value, known, guesses, {}, declared)[0]


def _deciding(value: ast.AST, known: Known, declared: Mapping[str, str]) -> Iterator[ast.AST]:
    """Walk what decides `value`'s type: all of it, but not the arguments of a call they can't change.

    `open(path, "rb")` is a file object by its mode, `logging.getLogger(name)` a `Logger`, whatever
    `path` or `name` are: a guess there doesn't make the call's type one; nor in `x.kind is None`, a
    `bool` whatever `x.kind` is, or an f-string. Nor does it in a call to a
    fixed-return builtin (`len(Box())`), a function declaring its return, or a method a certain
    source types (`"{}".format(Box())`, `self.items.get(key())`), though its receiver still counts.

    Yields:
      Each node.

    """
    # A stack, not a recursion: a nested generator passes each node up through every level above it.
    waiting: list[ast.AST | None] = [None, value]  # `None` at its bottom ends it
    node: ast.AST
    for node in iter(waiting.pop, None):
        yield node
        if isinstance(node, ast.expr) and scalar(node) is not None:
            continue
        if isinstance(node, ast.Call) and (opened(node, known) or library_class(node, known)):
            continue
        read: ast.Attribute | None = shapes.named_read(node, known) if isinstance(node, ast.Call) else None
        if isinstance(node, ast.Call) and fixed_by_callee(node, known, declared):
            waiting.append(node.func)
        elif read is not None:
            # Typed as the read it makes, `obj.name`: an attribute nothing declares is a guess there too.
            waiting.extend(reversed([read, *cast("ast.Call", node).args[2:]]))
        else:
            waiting.extend(reversed(children(node)))


def fixed_by_callee(call: ast.Call, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `call`'s type is its callee's alone, whatever its arguments are.

    Returns:
      Whether it is: a fixed-return builtin the module doesn't rebind, a function declaring its
      return (`Known.calls`), or a method a certain source types (see `_certain_method`).

    """
    name: str
    func: ast.expr
    match call:
        case ast.Call(func=ast.Name(id=name)) if name in BUILTIN_RETURNS and known.is_builtin(name):
            return True
        case ast.Call(func=ast.Name() | ast.Attribute() as func) if (
            dotted(func) in known.calls or dotted(func) in known.indirect.partial.calls
        ):
            return True
        case _:
            return _certain_method(call, known, declared)


def guessing(
    value: ast.expr,
    known: Known,
    guesses: frozenset[str],
    origins: Mapping[str, frozenset[str]],
    declared: Mapping[str, str],
) -> tuple[bool, frozenset[str]]:
    """Work out, in one pass, whether `value`'s type is a guess (see `guessed`), and what it rests on.

    `origins` holds what each guessed local (of `guesses`) rests on.

    Returns:
      Whether it's a guess; and if it is, its guessing mechanisms (`FIX_KINDS`): `returned` for a
      method typed only by its `return`s, `text` for a text overload's `str` signature, `constructor`
      for any other guessed call, and each guessed local's own.

    """
    # One walk, for both: the comprehensions whose targets the rest may use, then each node.
    walked: list[ast.AST] = list(_deciding(stood(value, declared), known, declared))
    inside: Mapping[str, str] = targets_typed(
        [node for node in walked if isinstance(node, shapes.COMPREHENSIONS)],
        known,
        declared,
        inference,
    )
    unsafe: bool = False
    named: bool = True  # only names are guesses, so far
    found: set[str] = set()
    operands: list[ast.AST] = []  # a text's operators with a value of no known type (see `operand_typed`)
    node: ast.AST
    for node in walked:
        if joined(node, known, declared):
            unsafe, named = True, False
            found.add(displays.JOINED)
        alone: str | None
        if (alone := _guessed_call(node, known, inside)) is not None:  # the comprehensions' targets typed
            unsafe, named = True, False
            found.add(alone)
        if operand_typed(node, known, inside):
            operands.append(node)
        if _is_guess(node, known, guesses, inside):
            unsafe = True
            named = named and isinstance(node, ast.Name)
            if isinstance(node, ast.Call):
                found.update(_guessed_by(node, known, inside))
            elif isinstance(node, ast.Attribute):
                found.update(_assigned_origins(node, known, inside) or ())
        found.update(origins.get(_read(node), ()))
    if operands and _rests_on_operands(value, operands, known, declared):
        unsafe, named = True, False
        found.add(OPERAND)
    if not unsafe or (named and not _rests(value, known, guesses, declared)):
        return False, frozenset()
    return True, frozenset(found)


def _guessed_call(node: ast.AST, known: Known, declared: Mapping[str, str]) -> str | None:
    """Name the guess a call's own type is, whatever its arguments: a text overload's, an installed class's.

    Returns:
      `TEXT` (see `texted`), `DECLARED` (see `undeclared`), `CLASSED` (see `classed`), or `None`.

    """
    if texted(node, known, declared):
        return TEXT
    if undeclared(node, known):
        return DECLARED
    return CLASSED if classed(node, known, declared) else None


def _rests_on_operands(
    value: ast.expr,
    operands: Sequence[ast.AST],
    known: Known,
    declared: Mapping[str, str],
) -> bool:
    """Check whether `value`'s type rests on the text operators in it typed by their text alone.

    `os.path.join(root + "/x")` is a `str` whatever its argument is: that argument's guess doesn't
    make it one.

    Returns:
      Whether it has another type with those operators of no known type, none, or one a guess
      gives.

    """
    alone: Inference | None = inference(_unknown_at(value, operands), known, declared)
    return (
        alone is None
        or bool(alone.kinds & _GUESSED_ALONE)
        or alone.annotation != inferred(value, known, declared)
    )


def _unknown_at(value: ast.expr, nodes: Sequence[ast.AST]) -> ast.expr:
    """Copy `value`, `nodes` in it each a name no scope binds; `value` itself is left as it is.

    Returns:
      The copy.

    """
    return cast("ast.expr", _replaced(value, frozenset(id(node) for node in nodes)))


def _replaced(node: ast.AST, nodes: frozenset[int]) -> ast.AST:
    """Copy `node` as `_unknown_at` does: each node under it copied shallow, each of `nodes` a name.

    Returns:
      The copy.

    """
    if id(node) in nodes:
        return ast.copy_location(ast.Name(_UNKNOWN, ast.Load()), node)
    copied: ast.AST = copy.copy(node)
    field: str
    for field in node._fields:
        child: _Field = cast("_Field", getattr(node, field, None))
        if isinstance(child, ast.AST):
            setattr(copied, field, _replaced(child, nodes))
        elif isinstance(child, list):
            setattr(
                copied,
                field,
                [_replaced(each, nodes) if isinstance(each, ast.AST) else each for each in child],
            )
    return copied


def _rests(value: ast.expr, known: Known, guesses: frozenset[str], declared: Mapping[str, str]) -> bool:
    """Check whether `value`'s type rests on the guessed names in it.

    `os.path.join(root, "x")` is a `str` by its literal, whatever `root` is: a guessed `root` doesn't
    make it a guess; `os.path.join(root, name)` is a `str` without it only as the text overload's,
    and `b"--" + boundary` a `bytes` only as its text operand's (`operand`).

    Returns:
      Whether it has another type, none, or only a text overload's guess, with those names' types
      unknown.

    """
    sure: dict[str, str] = {name: text for name, text in declared.items() if name not in guesses}
    alone: Inference | None = inference(value, known, sure)
    return (
        alone is None
        or bool(alone.kinds & _GUESSED_ALONE)
        or alone.annotation != inferred(value, known, declared)
    )


def _receiving(receiver: ast.expr, method: str, known: Known, declared: Mapping[str, str]) -> str | None:
    """Type the receiver of a call of `method`, as its member is looked up on it (see `members.present`).

    Returns:
      Its type, or `None` if it isn't known.

    """
    typed: str | None = inferred(receiver, known, declared)
    return None if typed is None else present(typed, method)


def _certain_method(call: ast.expr, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `call` is a method call a certain source types on its receiver's type.

    A member `members.member` knows (or one declared to return a vague part, see `Partial`), or a
    `dict`'s `.keys()`, `.values()` or `.items()`; its arguments can't change it (the receiver
    itself may still be a guess).

    Returns:
      Whether it is.

    """
    receiver: ast.expr
    method: str
    match call:
        case ast.Call(func=ast.Attribute(value=receiver, attr=method)):
            typed: str | None = _receiving(receiver, method, known, declared)
            return typed is not None and (
                member(typed, method, call, known) is not None
                or partial_method(typed, method, known) is not None
                or (
                    method in DICT_VIEWS
                    and dict_view(receiver, method, known, declared, inference) is not None
                )
            )
        case _:
            return False


def _overloaded_method(call: ast.Call, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `call` calls a method its arguments type: the standard library's, or `dict.get`.

    See `inference.library_method` and `shapes.defaulted`. Its arguments are walked as its parts: a
    guessed one makes it a guess.

    Returns:
      Whether it does.

    """
    receiver: ast.expr
    method: str
    match call:
        case ast.Call(func=ast.Attribute(value=receiver, attr=method)):
            typed: str | None = _receiving(receiver, method, known, declared)
            return typed is not None and (
                library_method(typed, method, known) is not None
                or shapes.defaulted(typed, call, inferring(known, declared), known) is not None
                or opened_path(typed, call, known) is not None
            )
        case _:
            return False


def _guessed_by(call: ast.Call, known: Known, declared: Mapping[str, str]) -> frozenset[str]:
    """Name what makes one guessed call a guess.

    Returns:
      A method typed by its `return`s: `returned`, and what those rest on; a function whose
      `return`s are guesses: what they rest on; a method that returns its parameter as given:
      `echoed`; anything else: `constructor`.

    """
    func: ast.expr
    callee: str | None
    receiver: ast.expr
    method: str
    typed: str | None
    defined: tuple[str, str] | None
    rests: frozenset[str] | None
    match call:
        case _ if rests := awaited_origins(call, known, inferring(known, declared)):
            return rests
        case ast.Call(func=ast.Name() | ast.Attribute() as func) if (
            callee := dotted(func)
        ) in known.returned.guesses:
            return known.returned.guesses[callee or ""]
        case ast.Call(func=ast.Attribute(value=receiver, attr=method)) if (
            typed := _receiving(receiver, method, known, declared)
        ) is not None and (defined := returned_method(typed, method, known)) is not None:
            return frozenset({RETURNED}) | known.returned.guesses.get(f"{defined[0]}.{method}", frozenset())
        case ast.Call(func=ast.Attribute(value=receiver, attr=method)) if (
            typed := _receiving(receiver, method, known, declared)
        ) is not None and echoed.echo(typed, method, known) is not None:
            return frozenset({echoed.KIND})
        case _:
            return frozenset({CONSTRUCTOR})


def _assigned_origins(
    node: ast.Attribute,
    known: Known,
    declared: Mapping[str, str],
) -> frozenset[str] | None:
    """Name what an attribute nothing declares rests on: its assignments, or its class's body.

    One typed only by its assignments (see `Returned.attributes`), or a plain class's variable typed
    by its value (see `ClassSide.variables`).

    Returns:
      `assigned`, and what its values' guesses rest on, or `member`; or `None` if it isn't one (a
      certain source types it, or nothing does).

    """
    if not any(
        node.attr in attributes
        for attributes in (*known.returned.attributes.values(), *known.class_side.variables.values())
    ):
        return None  # most attributes: no receiver to type
    typed: str | None = inferred(node.value, known, declared)
    if typed is None or member(typed, node.attr, None, known) is not None:
        return None
    owner: str | None
    if (owner := assigned_owner(typed, node.attr, known)) is not None:
        return known.returned.guesses[f"{owner}.{node.attr}"]
    return None if class_variable(typed, node.attr, known) is None else frozenset({MEMBER})


def _is_guess(
    node: ast.AST,
    known: Known,
    guesses: frozenset[str],
    declared: Mapping[str, str],
) -> bool:
    name: str
    func: ast.expr
    infer: shapes.Infer = inferring(known, declared)
    match node:
        case ast.Call(func=ast.Name(id=name)) if (
            name in _CERTAIN_BUILTINS and known.is_builtin(name)
        ) or name in known.indirect.awaits:
            return False
        # But an `async def`'s call typed by `return`s that are guesses, awaited: as they are.
        case ast.Call(func=func) if not awaited_origins(node, known, infer) and (
            _returned_certainly(func, known)
            or decided.decides(func, known)
            or dotted(func) in known.names.casts
            or stdlib.resolved(func, known.names.stdlib) in stdlib.KNOWN
            or dotted(func) in known.names.installed
            or opened(node, known) is not None
            or walks.walked(node, known, infer) is not None
            or _certain_method(node, known, declared)
            or _overloaded_method(node, known, declared)
            or called.result(node, known, declared, infer) is not None
            or shapes.partly(node, known, infer) is not None
            # A standard-library coroutine's: awaited, what it declares.
            or awaited(ast.Await(node), known, infer) is not None
        ):
            return False
        case ast.Call(func=func):
            return dotted(func) not in known.calls
        case ast.Name(id=name):
            return name in guesses
        case ast.Attribute():
            return _read(node) in guesses or _assigned_origins(node, known, declared) is not None
        case _:
            return False


def _read(node: ast.AST) -> str:
    """Name what a node reads that a scope types by name: a local, or a fixture's `request.param`.

    Returns:
      The key its type is under (see `Typed`); `""` for any other node.

    """
    name: str
    match node:
        case ast.Name(id=name):
            return name
        case ast.Attribute(value=ast.Name(id=name), attr=_Text.PARAM):
            return f"{name}{PARAM}"
        case _:
            return ""


def _returned_certainly(func: ast.expr, known: Known) -> bool:
    """Check whether `func` is an unannotated function (own or imported) certain of its `return`s' type.

    Returns:
      Whether it is.

    """
    callee: str | None = dotted(func)
    return callee in known.returned.calls and callee not in known.returned.guesses
