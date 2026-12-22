"""What `--fix` infers a value's type from: literals, calls, and the locals a scope already typed."""

import ast
from collections.abc import Mapping
from enum import StrEnum
from typing import TYPE_CHECKING, Final, TypeAlias

from constricter.fix.core import asked
from constricter.fix.core.known import PARAM, Inference, Known, kinds_of, stood
from constricter.fix.libraries import overloads, stdlib
from constricter.fix.libraries.library import (
    installed_call,
    installed_chain,
    installed_method,
    library_call,
    library_class,
    library_operator,
    library_variable,
)
from constricter.fix.libraries.opened import opened, opened_path
from constricter.fix.values import called, decided, displays, echoed, operated, queries, shapes
from constricter.fix.values.documented import KIND as DOCUMENTED
from constricter.fix.values.loops import comprehended, dict_view, looped, rebased
from constricter.fix.values.members import (
    assigned_attribute,
    assigned_owner,
    awaited,
    class_variable,
    keyed,
    member,
    own_instance,
    present,
    returned_method,
    subscripted,
)
from constricter.fix.values.targets import (
    SAME_ELEMENTS,
    dict_sides,
    iterator_call,
)
from constricter.offences import MEMBER
from constricter.source.annotations import dotted
from constricter.source.flow import members

if TYPE_CHECKING:
    from types import EllipsisType

    from constricter.fix.core.signatures import ReadSignature

_F_STRING_REASON: Final = "an f-string"
_DECLARED: Final = frozenset({"declared"})  # the fix kind of an untyped package's own annotation
_NOT_REASON: Final = "`not`, always a `bool`"
_IN_REASON: Final = "`in` or `is`, always a `bool`"
_LITERAL_REASON: Final = "a literal"
_CONDITIONAL_REASON: Final = "both sides of a conditional"
_ARITHMETIC: Final = "arithmetic"
_PATH_REASON: Final = "a path joined by `/`"
_BOOL: Final = "bool"
_COMPARE_REASON: Final = "a comparison of builtin values"
_STR: Final = "str"
_CONTAINER: Final = "container"
_PARAM: Final = "param"
_PARAMS_REASON: Final = "its fixture's `params`"
_KEYS: Final = "keys"
_CONDITIONAL: Final = "conditional"
_COMPARE: Final = "compare"
_BUILDER: Final = "builder"
_COMPREHENSION: Final = "comprehension"
# Comparisons whose result is always a real `bool`, whatever the operands: `in` converts `__contains__`'s
# result, and identity can't be overridden (`==` and `<` can return anything, as numpy's do).
_BOOLEAN_TESTS: Final = (ast.In, ast.NotIn, ast.Is, ast.IsNot)


_NUMBERS: Final = (int, float, complex)
_DISPLAYS: Final = (ast.List, ast.Set, ast.Dict)  # what `joined` asks about: a tuple's elements stay apart
# The builtin classes whose comparisons (`==`, `<`, ...) give a real `bool` (`None`'s, by identity).
_COMPARABLE: Final = frozenset(
    {
        "bool",
        "int",
        "float",
        "complex",
        "str",
        "bytes",
        "bytearray",
        "list",
        "tuple",
        "dict",
        "set",
        "frozenset",
        "range",
        "None",
    },
)
RETURNED: Final = "returned"  # the fix kind of an unannotated function's `return`s
_DOCUMENTED: Final = frozenset({DOCUMENTED})
OPERAND: Final = "operand"  # the fix kind of a text's operator with a value of no known type (a guess)
_TEXTS: Final = frozenset({"str", "bytes"})
_NONE_KINDS: Final[frozenset[str]] = frozenset()
ASSIGNED: Final = "assigned"  # the fix kind of an instance attribute typed by its assignments
_SUBSCRIPT: Final = "subscript"  # the fix kind of a subscript
_GET_ITEM: Final = "__getitem__"  # what types one of a class's instance
_Pair: TypeAlias = tuple[Inference | None, Inference | None]  # a `dict` display's entry: key, value
# Builtins that build a container of their argument's elements, and the type they build.
CONTAINER_BUILDERS: Final = {
    "sorted": "list[{}]",
    "list": "list[{}]",
    "set": "set[{}]",
    "frozenset": "frozenset[{}]",
    "tuple": "tuple[{}, ...]",
}


class _Text(StrEnum):
    """The strings this module's `case`s match: a pattern reads a bare name as a capture."""

    KEYS = _KEYS
    PARAM = _PARAM


def inferred(value: ast.expr, known: Known, declared: Mapping[str, str]) -> str | None:
    """Return the annotation `value` makes unambiguous, given what the module declares (`known`).

    `inference`'s annotation, without its reason.

    Returns:
      The annotation as source text, or `None` if the value doesn't decide one.

    """
    found: Inference | None = inference(value, known, declared)
    return None if found is None else found.annotation


def inference(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer the annotation `value` makes unambiguous, and say how.

    A literal's type (containers too, when their elements agree), a call to a module function that
    declares its return type, a class it constructs, or (`declared`) another local this scope
    already gave a type: a plain copy, a subscript of a known container, an attribute of a class
    defined in this module, or a method call on it (a `str`/`bytes` or `list`/`set`/`dict` method,
    or a method of a class defined in this module; see `method_return`).

    Returns:
      The annotation as source text and its reason, or `None` if the value doesn't decide one.

    """
    held: tuple[Inference | None] | None
    if (held := asked.asked(value, known, declared)) is not None:
        return held[0]
    # A framework's query (`Book.objects.get(...)`) before its receiver, which nothing else types.
    found: Inference | None = (
        queries.chained(value, known, declared)
        or _from_local(value, known, declared)
        or _from_value(value, known, declared)
    )
    asked.keep(value, known, declared, found)
    return found


def inferring(known: Known, declared: Mapping[str, str]) -> shapes.Infer:
    """Bind `inference` to a scope's `known` and `declared`: what a helper types a value's parts by.

    Returns:
      The one-argument `inference`.

    """
    return lambda arg: inference(arg, known, declared)


def _from_local(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer from what this scope already typed: a copy of a local, or a member of any typed value.

    A member (an attribute, a method call, a subscript) has its receiver typed as any value is (a
    local, `self.index`, `f()`, `x[0]`), and is looked up on it (see `members.member`); a method
    typed only by its `return`s is a guess. What typed a receiver that isn't a plain local decided
    the member too (its fix kinds).

    Returns:
      The inference, or `None`.

    """
    name: str
    receiver: ast.expr
    attr: str
    match value:
        case ast.Name(id=name) if name in declared:
            return Inference(declared[name], f"a copy of `{name}`", frozenset({"copy"}))
        case ast.Attribute(value=ast.Name(id=name), attr=_Text.PARAM) if f"{name}{PARAM}" in declared:
            return Inference(declared[f"{name}{PARAM}"], _PARAMS_REASON, frozenset({"copy"}))
        case (
            ast.Attribute(value=receiver, attr=attr) | ast.Call(func=ast.Attribute(value=receiver, attr=attr))
        ):
            pass
        case ast.Subscript(value=receiver):
            attr = ""
        case _:
            return None
    typed: Inference | None
    if (typed := inference(receiver, known, declared)) is None:
        return installed_chain(stood(value, declared), known, inferring(known, declared))
    held: str = present(typed.annotation, attr)
    found: Inference | None = _member_of(
        value,
        held if attr else rebased(held, _GET_ITEM, known),
        attr,
        known,
        declared,
    )
    if found is None:
        return None
    return found if isinstance(receiver, ast.Name) else found._replace(kinds=found.kinds | typed.kinds)


def _member_of(
    value: ast.expr,
    receiver: str,
    attr: str,
    known: Known,
    declared: Mapping[str, str],
) -> Inference | None:
    """Type `value`, a subscript, a method call or an attribute (`attr`) of a value typed `receiver`.

    Returns:
      The inference, or `None`.

    """
    text: str | None
    match value:
        case ast.Subscript():
            text = subscripted(receiver, value, inferred(value.slice, known, declared))
            return (
                keyed(receiver, value.slice, known) or _item(value, receiver, known, declared)
                if text is None
                else Inference(
                    text,
                    f"a subscript of `{ast.unparse(value.value)}`, a `{receiver}`",
                    frozenset({_SUBSCRIPT}),
                )
            )
        case ast.Call():
            infer: shapes.Infer = inferring(known, declared)
            found: Inference | None = member(receiver, attr, value, known) or own_instance(
                value,
                receiver,
                attr,
                known,
                declared,
            )
            method: stdlib.Method | None
            if found is None and (method := library_method(receiver, attr, known)) is not None:
                found = overloads.chosen(
                    method.entry,
                    value,
                    known,
                    infer,
                    stdlib.for_receiver(method, receiver),
                )
                definer: str = _base(receiver, attr, known)
                # The base itself is its `Self`: the receiver's own class, which the base isn't.
                found = None if found is not None and receiver != definer == found.annotation else found
            if found is None:
                found = shapes.defaulted(receiver, value, infer, known) or opened_path(receiver, value, known)
            defined: tuple[str, str] | None = (
                returned_method(receiver, attr, known) if found is None else None
            )
            if found is None and defined is None:
                return echoed.result(receiver, attr, value, known, infer)
            return (
                found
                if defined is None
                else Inference(
                    defined[1],
                    f"`{defined[0]}.{attr}`'s `return`s",
                    # A docstring's type, named: what else a method's guess rests on isn't (see `LIKELY`).
                    frozenset({RETURNED})
                    | (_DOCUMENTED & known.returned.guesses.get(f"{defined[0]}.{attr}", _NONE_KINDS)),
                )
            )
        case _:
            return (
                member(receiver, attr, None, known)
                or own_instance(value, receiver, attr, known, declared)
                or _unannotated(receiver, attr, known)
            )


def _base(receiver: str, attr: str, known: Known) -> str:
    """Name the class `receiver`'s `attr` comes from: a class of the module's takes a library base's.

    Returns:
      The class (see `Lineage.definer`), or `receiver` itself.

    """
    return known.class_side.lineage.definer(receiver, attr) or receiver


def library_method(receiver: str, attr: str, known: Known) -> stdlib.Method | None:
    """Find the standard library's or an installed package's method `attr` on `receiver`, or its base's.

    A class of the module's takes a library base's method, matched as the base's own is (see `_base`).

    Returns:
      The method, or `None`.

    """
    base: str = _base(receiver, attr, known)
    return (  # a `Method` is a non-empty tuple, never false
        stdlib.overloaded_method(receiver, attr, known)
        or stdlib.overloaded_method(base, attr, known)
        or installed_method(receiver, attr, known)
        or installed_method(base, attr, known)
    )


def _item(
    value: ast.Subscript,
    receiver: str,
    known: Known,
    declared: Mapping[str, str],
) -> Inference | None:
    """Type a subscript of a standard-library class's instance: what its `__getitem__` gives the index.

    As a call passing it is typed: `proxy["k"]` on a `MappingProxyType[str, int]` is an `int`.

    Returns:
      The inference, or `None`.

    """
    call: ast.Call = ast.copy_location(
        ast.Call(ast.Attribute(value.value, _GET_ITEM, ast.Load()), [value.slice], []),
        value,
    )
    found: Inference | None = stdlib.library_member(receiver, _GET_ITEM, call, known)
    method: stdlib.Method | None
    if found is None and (method := stdlib.overloaded_method(receiver, _GET_ITEM, known)) is not None:
        found = overloads.chosen(method.entry, call, known, inferring(known, declared), method)
    return None if found is None else found._replace(kinds=found.kinds | {_SUBSCRIPT})


def _unannotated(receiver: str, attr: str, known: Known) -> Inference | None:
    """Type an attribute nothing declares: by its class's assignments, or its value in the class's body.

    Returns:
      The inference (a guess), or `None`.

    """
    text: str | None
    if (text := assigned_attribute(receiver, attr, known)) is not None:
        owner: str | None = assigned_owner(receiver, attr, known)
        if known.returned.guesses.get(f"{owner}.{attr}") == _DECLARED:  # an untyped package's own annotation
            return Inference(text, f"`{receiver}.{attr}`'s declared type", _DECLARED)
        return Inference(text, f"`{receiver}.{attr}`'s assignments", frozenset({ASSIGNED}))
    if (text := class_variable(receiver, attr, known)) is not None:
        return Inference(text, f"`{attr}`'s value in its class's body", frozenset({MEMBER}))
    return None


def _scalar_reason(value: ast.expr) -> str:
    """Say how `_scalar` typed `value`.

    Returns:
      The reason.

    """
    match value:
        case ast.JoinedStr():
            return _F_STRING_REASON
        case ast.UnaryOp(op=ast.Not()):
            return _NOT_REASON
        case ast.Compare():
            return _IN_REASON
        case _:
            return _LITERAL_REASON


def _from_value(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer from the value itself: a literal, a container of them, or a call.

    Returns:
      The inference, or `None`.

    """
    found: str | None
    if found := scalar(value):
        return Inference(found, _scalar_reason(value), frozenset({"literal"}))
    # Each kind of value is asked only of what types one: most values are names, and calls.
    match value:
        case ast.Call():
            return _computed(value, known, declared) or _from_call(value, known, declared)
        case ast.Name() | ast.Attribute():
            return (
                shapes.module_text(value, known)
                or shapes.class_text(value, known)
                or shapes.class_of(value, known, inferring(known, declared))
                or library_variable(value, known)
            )
        case ast.Subscript():
            return shapes.environment(value, known)
        case ast.List() | ast.Set() | ast.Tuple() | ast.Dict():
            return _container(value, known, declared)
        case _:
            return _computed(value, known, declared)


def _from_call(value: ast.Call, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer a call by what it calls: a builtin, a library's function or class, or the project's own.

    Returns:
      The inference, or `None`.

    """
    infer: shapes.Infer = inferring(known, declared)
    return (
        decided.builtin(value, known, infer, lambda arg: looped(arg, known, declared, inference))
        or shapes.cast(value, known.names.casts)
        or opened(value, known)
        or library_class(value, known)
        or library_call(value, known, infer)
        or installed_call(value, known, infer)
        or _returns(value, known)
        or shapes.class_of(value, known, infer)
        or called.typed_call(value, known)
        or called.result(value, known, declared, infer)
        or shapes.partly(value, known, infer)
        or shapes.attribute_of(value, known, infer)
    )


def _returns(value: ast.expr, known: Known) -> Inference | None:
    """Infer a call to an unannotated function (the module's, or imported) whose `return`s decide its type.

    Returns:
      The inference, or `None`.

    """
    func: ast.expr
    callee: str | None
    match value:
        case ast.Call(func=ast.Name() | ast.Attribute() as func) if (
            callee := dotted(func)
        ) in known.returned.calls and callee not in known.calls:
            # With what the function's own `return`s rest on (`constructor`, `declared`), as a method's.
            return Inference(
                known.returned.calls[callee or ""],
                f"`{callee}`'s `return`s",
                frozenset({RETURNED}) | known.returned.guesses.get(callee or "", frozenset()),
            )
        case _:
            return None


def _computed(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer a value computed from others whose types are known.

    `a if c else b` when both agree, or one is `None`; `a or b` and `a and b` of one type (see
    `constricter.fix.values.shapes`); arithmetic on builtin scalars, and their comparisons (`_operated`);
    a list, set or dict comprehension whose elements' type is known, its targets typed as a loop's;
    `sorted`, `list`, `set`, `frozenset` or `tuple` of something whose elements are known; and
    `await` of a call to one of the module's `async def`s.

    Returns:
      The inference, or `None`.

    """
    name: str
    first: ast.expr
    keywords: list[ast.keyword]
    match value:
        case ast.IfExp() | ast.BoolOp():
            return _joined(value, known, declared)
        case ast.BinOp() | ast.Compare() | ast.UnaryOp(op=ast.USub() | ast.UAdd() | ast.Invert()):
            return _operated(value, known, declared)
        case ast.ListComp() | ast.SetComp() | ast.DictComp():
            return _comprehension(value, known, declared)
        case ast.Call(func=ast.Name(id=name), args=[first], keywords=keywords) if (
            name in CONTAINER_BUILDERS
            and known.is_builtin(name)
            # `sorted`'s keywords only order what it gives.
            and (not keywords or (name in SAME_ELEMENTS and iterator_call(value) is not None))
        ):
            found: Inference | None = looped(first, known, declared, inference)
            built: str = CONTAINER_BUILDERS[name]
            return (
                None
                if found is None
                else Inference(
                    built.format(found.annotation),
                    f"`{name}` of {found.reason}",
                    kinds_of(found, kind=_BUILDER),
                )
            )
        case _:
            # What awaiting a checked file's or a standard-library coroutine's call gives, or nothing.
            return awaited(value, known, inferring(known, declared))


def _operated(
    value: ast.BinOp | ast.Compare | ast.UnaryOp,
    known: Known,
    declared: Mapping[str, str],
) -> Inference | None:
    """Infer an operator's result on builtin values: arithmetic, a comparison, or a number's sign.

    Returns:
      The inference, or `None`.

    """
    if isinstance(value, ast.BinOp):
        return _arithmetic(value, known, declared)
    if isinstance(value, ast.Compare):
        return _compared(value, known, declared)
    return decided.unary(value, inferring(known, declared))


def _joined(value: ast.IfExp | ast.BoolOp, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer `a if c else b`, and `a or b`: the one type their parts have (see `shapes`).

    A conditional's both sides', or one side's and `None`.

    Returns:
      The inference, or `None` if the parts' types differ, or one isn't known.

    """
    if isinstance(value, ast.BoolOp):
        return shapes.boolean(value, inferring(known, declared))
    sides: tuple[Inference | None, Inference | None] = (
        inference(value.body, known, declared),
        inference(value.orelse, known, declared),
    )
    if sides[0] and sides[1] and sides[0].annotation == sides[1].annotation:
        return Inference(
            sides[0].annotation,
            _CONDITIONAL_REASON,
            kinds_of(*sides, kind=_CONDITIONAL),
        )
    infer: shapes.Infer = inferring(known, declared)
    return shapes.optional(value, infer) or shapes.emptied(value, infer)


def _arithmetic(value: ast.BinOp, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer arithmetic on builtin values, whose operators nothing can overload (see `operated`).

    And a `pathlib` path's `/` with a `str` or another (`stdlib.joins_path`).

    Returns:
      The inference, or `None` for any other operator or operand.

    """
    sides: tuple[Inference | None, Inference | None] = (
        inference(value.left, known, declared) or _keys(value.left, known, declared),
        inference(value.right, known, declared) or _keys(value.right, known, declared),
    )
    left: str | None = None if sides[0] is None else sides[0].annotation
    right: str | None = None if sides[1] is None else sides[1].annotation
    kinds: frozenset[str] = kinds_of(*sides, kind=_ARITHMETIC)
    if isinstance(value.op, ast.Div) and left is not None and stdlib.joins_path(left, right, known):
        return Inference(left, _PATH_REASON, kinds)
    text: str | None = operated.operated(value, left, right, known.limits.max_length)
    builtin: str = "arithmetic on builtin types"
    if text is not None:
        return Inference(text, builtin, kinds)
    return library_operator(value.op, sides, known) or _with_text(value, sides)


def _with_text(value: ast.BinOp, sides: tuple[Inference | None, Inference | None]) -> Inference | None:
    """Infer a `str`'s or `bytes`'s `+` or `*` with a value of no known type, as a checker takes it (a guess).

    `"pre-" + x`, `x + ".pyc"`, `" " * n`: the text's type, unless the other side's own operator
    gives something else (a NumPy array's, a pandas `Series`'s).

    Returns:
      The inference, or `None` for another operator, or neither side or both known.

    """
    typed: list[Inference] = [side for side in sides if side is not None]
    if not isinstance(value.op, ast.Add | ast.Mult) or len(typed) != 1 or typed[0].annotation not in _TEXTS:
        return None
    return Inference(
        typed[0].annotation,
        f"a `{typed[0].annotation}` and a value of no known type, by `{typed[0].annotation}`'s operator",
        typed[0].kinds | {OPERAND},
    )


def operand_typed(value: ast.AST, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `value` is an operator typed by its one text operand: a guess (see `_with_text`).

    Returns:
      Whether it is.

    """
    if not isinstance(value, ast.BinOp):
        return False
    found: Inference | None = inference(value, known, declared)
    return (
        found is not None
        and OPERAND in found.kinds
        and not (inference(value.left, known, declared) and inference(value.right, known, declared))
    )


def _keys(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Type a `dict`'s `.keys()` as an operand: its operators give a `set` of its keys, as a `set`'s do.

    Returns:
      The `set[K]`, or `None` if `value` isn't such a call.

    """
    receiver: ast.expr
    match value:
        case ast.Call(func=ast.Attribute(value=receiver, attr=_Text.KEYS), args=[], keywords=[]):
            found: Inference | None = dict_view(receiver, _KEYS, known, declared, inference)
            return None if found is None else found._replace(annotation=f"set[{found.annotation}]")
        case _:
            return None


def _compared(value: ast.Compare, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer a comparison of builtin values: `n < 3`, `len(xs) == 0`, `name != "x"`.

    Each builtin's own comparison gives a real `bool`, or declines for the other side's to (and one
    both decline is `is`/`is not`, a `bool` too); a class's may give anything (numpy's arrays).

    Returns:
      `bool`, if every operand's type (each member of a union's) is a builtin class; else `None`.

    """
    parts: list[Inference | None] = [
        inference(part, known, declared) for part in (value.left, *value.comparators)
    ]
    builtin: bool = all(
        part is not None
        and all(
            _root(member) in _COMPARABLE and known.is_builtin(_root(member))
            for member in members(part.annotation) or ()
        )
        for part in parts
    )
    return Inference(_BOOL, _COMPARE_REASON, kinds_of(*parts, kind=_COMPARE)) if builtin else None


def foreign_compared(value: ast.expr, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `value` compares a value known to be of a class whose comparison may give anything.

    `np.nanmin(a) < b`: a numpy value's comparison is a `numpy.bool`, not a `bool`, where a checker
    may print `bool`. Not `is`, `is not`, `in` or `not in` alone, which give a `bool` whatever they
    compare.

    Returns:
      Whether it does: an operand's type known, with a member no builtin class's.

    """
    if not isinstance(value, ast.Compare) or all(isinstance(op, _BOOLEAN_TESTS) for op in value.ops):
        return False
    part: ast.expr
    for part in (value.left, *value.comparators):
        found: Inference | None = inference(part, known, declared)
        if found is not None and any(
            _root(member) not in _COMPARABLE for member in members(found.annotation) or ()
        ):
            return True
    return False


def _root(annotation: str) -> str:
    """Name an annotation's outer type (`list` for `list[int]`).

    Returns:
      Its text before any `[`.

    """
    return annotation.partition("[")[0]


def _comprehension(
    value: ast.ListComp | ast.SetComp | ast.DictComp,
    known: Known,
    declared: Mapping[str, str],
) -> Inference | None:
    """Infer a comprehension's type from its elements', its targets typed as a loop's are.

    Returns:
      The inference, or `None` if an element's type isn't known.

    """
    inside: Mapping[str, str] = comprehended(value, known, declared, inference)
    reason: str = "a comprehension's elements"
    # What the targets iterate over decided them too.
    loops: list[Inference | None] = [looped(g.iter, known, inside, inference) for g in value.generators]
    match value:
        case ast.DictComp():
            key: Inference | None = inference(value.key, known, inside)
            key = key and shapes.sifted(value, value.key, key)
            item: Inference | None = inference(value.value, known, inside)
            item = item and shapes.sifted(value, value.value, item)
            return (
                Inference(
                    f"dict[{key.annotation}, {item.annotation}]",
                    reason,
                    kinds_of(key, item, *loops, kind=_COMPREHENSION),
                )
                if key and item
                else None
            )
        case _:
            element: Inference | None = inference(value.elt, known, inside)
            element = element and shapes.sifted(value, value.elt, element)
            kind: str = "list" if isinstance(value, ast.ListComp) else "set"
            return (
                Inference(
                    f"{kind}[{element.annotation}]",
                    reason,
                    kinds_of(element, *loops, kind=_COMPREHENSION),
                )
                if element
                else None
            )


def scalar(value: ast.expr) -> str | None:
    """Type a value that is what it is whatever its parts are: a literal, an f-string, `not x`, `x is y`.

    Returns:
      Its type, or `None` for any other value.

    """
    constant: str | bytes | bool | int | float | complex | EllipsisType | None
    ops: list[ast.cmpop]
    match value:
        case ast.Constant(value=bool() | int() | float() | complex() | str() | bytes() as constant):
            return type(constant).__name__
        case ast.UnaryOp(op=ast.USub() | ast.UAdd(), operand=ast.Constant(value=constant)) if isinstance(
            constant,
            _NUMBERS,
        ) and not isinstance(constant, bool):
            return type(constant).__name__
        case ast.UnaryOp(op=ast.Not()):  # `not x` always yields a real `bool`, unlike a comparison
            return _BOOL
        case ast.Compare(ops=ops) if all(isinstance(op, _BOOLEAN_TESTS) for op in ops):
            return _BOOL
        case ast.JoinedStr():
            return _STR
        case _:
            return None


def _container(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Infer a list, set, tuple or dict display whose elements' types agree.

    A starred element (`[*names, s]`) gives each of what it unpacks, and `**d` a `dict`'s keys and
    values; a tuple that unpacks one, whose length then isn't known, is a `tuple[T, ...]`.

    Returns:
      The inference, or `None`.

    """
    elements: list[ast.expr]
    keys: list[ast.expr | None]
    values: list[ast.expr]
    found: str | None = None
    parts: list[Inference | None] = []
    mixed: bool = False  # whether the elements' types differ, and are joined
    match value:
        case ast.List(elts=elements) | ast.Set(elts=elements) if elements:
            parts = [_element(element, known, declared) for element in elements]
            element: str | None
            element, mixed = displays.element_type(elements, parts)
            found = f"{'list' if isinstance(value, ast.List) else 'set'}[{element}]" if element else None
        case ast.Tuple(elts=elements) if elements:
            parts = [_element(element, known, declared) for element in elements]
            starred: bool = any(isinstance(element, ast.Starred) for element in elements)
            found = displays.tuple_type(parts, -1 if starred else known.limits.max_length)
        case ast.Dict(keys=keys, values=values) if keys:
            pairs: list[_Pair] = [
                _pair(key, item, known, declared) for key, item in zip(keys, values, strict=True)
            ]
            parts = [part for pair in pairs for part in pair]
            sides: list[tuple[str | None, bool]] = [
                displays.element_type(keys, [pair[0] for pair in pairs]),
                displays.element_type(values, [pair[1] for pair in pairs]),
            ]
            found = f"dict[{sides[0][0]}, {sides[1][0]}]" if sides[0][0] and sides[1][0] else None
            mixed = sides[0][1] or sides[1][1]
        case _:
            pass
    if found is None:
        return None
    kinds: frozenset[str] = kinds_of(*parts, kind=_CONTAINER)
    built: str = _root(found)
    if mixed:
        return Inference(found, f"a {built} of its elements' types, joined", kinds | {displays.JOINED})
    return Inference(found, f"a {built} whose elements' types agree", kinds)


def _element(element: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Type one element of a display: itself, or each of those a starred one unpacks.

    Returns:
      The inference, or `None`.

    """
    if isinstance(element, ast.Starred):
        return looped(element.value, known, declared, inference)
    return inference(element, known, declared)


def _pair(key: ast.expr | None, item: ast.expr, known: Known, declared: Mapping[str, str]) -> _Pair:
    """Type one entry of a `dict` display: its key and value, or (`**item`) those of a `dict` it unpacks.

    Returns:
      The key's inference and the value's, each `None` if it isn't known.

    """
    if key is not None:
        return inference(key, known, declared), inference(item, known, declared)
    sides: tuple[Inference, Inference] | None = dict_sides(inference(item, known, declared))
    return (None, None) if sides is None else sides


def joined(value: ast.AST, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `value` is a display typed by its elements' joined types: a guess.

    A checker joins them too, but not always to the same union (mypy to their common base).

    Returns:
      Whether it is.

    """
    if not isinstance(value, _DISPLAYS):
        return False
    found: Inference | None = _container(value, known, declared)
    return found is not None and displays.JOINED in found.kinds


def classed(value: ast.AST, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `value` is an installed function's call typed by its signatures' class: a guess.

    See `overloads.CLASSED`.

    Returns:
      Whether it is.

    """
    if not isinstance(value, ast.Call) or dotted(value.func) not in known.names.installed:
        return False
    found: Inference | None = inference(value, known, declared)
    return found is not None and overloads.CLASSED in found.kinds


def undeclared(value: ast.AST, known: Known) -> bool:
    """Check whether `value` is a call of a package's that declares no types, by its signature: a guess.

    See `ReadSignature.guessed`.

    Returns:
      Whether it is.

    """
    found: tuple[ReadSignature, ...] = (
        known.names.installed.get(dotted(value.func) or "", ()) if isinstance(value, ast.Call) else ()
    )
    return bool(found) and all(each.guessed for each in found)


def texted(value: ast.AST, known: Known, declared: Mapping[str, str]) -> bool:
    """Check whether `value` is a standard-library call typed as its text overload's `str` one: a guess.

    See `overloads.TEXT`; its arguments' calls are walked as its parts.

    Returns:
      Whether it is, or an argument's type rests on one.

    """
    if (
        not isinstance(value, ast.Call)
        or stdlib.resolved(value.func, known.names.stdlib) not in stdlib.OVERLOADS
    ):
        return False
    found: Inference | None = inference(value, known, declared)
    return found is not None and overloads.TEXT in found.kinds
