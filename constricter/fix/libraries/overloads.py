"""Standard-library calls whose arguments decide their type: the signatures a call may match.

`tables/overloads.json` holds each such function's signatures, in order, as each platform and Python
version reads them (see `stdlib_tables/overloads.py`): every parameter's kind, whether it has a
default, and which argument types (`SCALARS`) it certainly takes or refuses; and the return, as a
template naming classes by their dotted paths and type variables by their names.

A type checker picks the first overload whose parameters take a call's arguments. `--fix` types the
call only when that's certain enough: every signature that may be the one (not certainly refusing
them, up to the first that certainly takes them; an argument whose type isn't known, or a verdict
that depends on more than its type, leaves one open) gives the same type, in every variant. A call
none takes is left to the type checker, which rejects it anyway. A function overloaded on `str`
against `bytes` alone, its arguments' types unknown, is guessed a `str`'s (`TEXT`).
"""

import ast
import builtins
from collections.abc import Callable, Iterator, Mapping, Sequence
from functools import lru_cache
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.fix.core.known import SPELLED, Inference, Known
from constricter.fix.core.signatures import (
    AWAIT,
    BINDS,
    CLASS_BINDS,
    CLASS_BOUNDED,
    CLASS_TUPLE,
    CLASS_VERDICT,
    CONTAINER_BINDS,
    CONTAINER_VERDICTS,
    ELEMENT_OF,
    ELEMENT_VERDICTS,
    FUTURE_BINDS,
    GENERIC_BINDS,
    GENERIC_BOUNDS,
    INSTANCE,
    LITERALS,
    OWN,
    OWN_ELEMENTS,
    RETURNS,
    Accepts,
    Constant,
    Parameter,
    ReadSignature,
    Variant,
)
from constricter.fix.libraries import stdlib
from constricter.fix.libraries.receivers import (
    MAYBE,
    NO,
    SELF_TYPE,
    UNFOLLOWED,
    YES,
    Receiver,
    argument_matches,
    both,
    matches,
    parsed,
    receiver_of,
)
from constricter.source.walked import walk

_ELLIPSIS: Final = "..."
_NO_ARGUMENTS: Final = "()"
SCALARS: Final = ("str", "LiteralString", "bytes", "bytearray", "int", "float", "complex", "bool", "None")
_COLUMNS: Final = {scalar: index for index, scalar in enumerate(SCALARS)}
_LITERAL_STRING: Final = "LiteralString"  # the type of a `str` literal
_NONE: Final = "None"
_POSITIONAL: Final = frozenset({"p", "e"})
_KEYWORD: Final = frozenset({"e", "k"})
_STAR: Final = "a"
_STARS: Final = "w"
_BUILTINS: Final = frozenset({*dir(builtins), _NONE})
KIND: Final = "stdlib"
_GENERATOR: Final = "collections.abc.Generator"
_ITERATOR: Final = "collections.abc.Iterator"
_TUPLE: Final = "tuple"
_ANYTHING: Final = "t"  # `Accepts`' key for a parameter any argument binds
_RETURNED: Final = "r"  # `Accepts`' key for a callable parameter a function's return binds
_NESTED: Final = "ei"  # `Accepts`' key for an iterable of iterables' inner containers
_AWAITED: Final = "w"  # and for an awaitable one, which what awaiting a coroutine's call gives binds
_CALL: Final = "call"  # the fix kind of a declared return
# The builtin containers whose type arguments bind a parameter's type variable (`Iterable[_T]`'s).
CONTAINERS: Final = ("list", _TUPLE, "set", "frozenset", "dict")  # in the `scalars` table's order
_CONTAINERS: Final = frozenset(CONTAINERS)
# The builtin classes, each a class as an argument (`assertRaises(ValueError)`).
_BUILTIN_CLASSES: Final = frozenset(
    name for name in dir(builtins) if isinstance(cast("object", getattr(builtins, name)), type)
)
_SEQUENCES: Final = frozenset({"list", "tuple", "set", "frozenset"})  # whose elements `own_e` is asked of
_TYPE_OF: Final = "type["  # the annotation of a class as a value
_Infer: TypeAlias = Callable[[ast.expr], Inference | None]
# A signature that may be the one: its return template and its type variables' types (`None`:
# a return `--fix` can't write).
_Picked: TypeAlias = tuple[str, dict[str, str]] | None
TEXT: Final = "text"  # the fix kind (and guessing mechanism) of a text overload's `str` signature
# The fix kind (and guessing mechanism) of an installed function's call typed by the class every
# signature it may match returns (see `_classed`).
CLASSED: Final = "classed"
# The fix kind (and guessing mechanism) of a call typed by the signature of a package that declares
# no types (see `ReadSignature.guessed`).
DECLARED: Final = "declared"
_TAKEN_FOR: Final = ("str", "bytes", "int")  # what an untyped argument is taken for, in turn
_ANY_STR: Final = "AnyStr"  # `typing`'s text type variable


class Argument(NamedTuple):
    """One argument of a call: its type among `SCALARS` (`None` if it's none of them, or unknown).

    `constant`: the literal it is, if it is one (in a 1-tuple, as its value may be `None`);
    `found`: what `--fix` inferred it to be, whose kinds the call's type rests on too; `elements`:
    for a builtin container (`list[str]`), its name and type arguments (`tuple[str, ...]`'s `str`),
    and `inner`, the same of its first one (a `list[list[int]]`'s `list[int]`);
    `reads`: the names, attributes and subscripts in it, as source text; `returns`: for a function
    the module knows the declared return of (`helper`, `u.helper`), that return; `klass`: for a class
    passed as it is (`np.float64`), its name as written; `awaited`: for a coroutine's call, what
    awaiting it gives.
    """

    type: str | None
    constant: tuple[Constant] | None = None
    found: Inference | None = None
    elements: tuple[str, tuple[str, ...]] | None = None
    inner: tuple[str, tuple[str, ...]] | None = None  # its first type argument's, a container too
    reads: tuple[str, ...] = ()
    returns: Inference | None = None
    klass: str | None = None
    awaited: Inference | None = None
    own: tuple[str, ...] = ()  # its class's lineage, for a class the module names (`LibraryNames.lineage`)
    own_elements: tuple[str, ...] = ()  # a builtin sequence's or set's elements' class's
    # Whether `klass` is a library's class (a standard-library one, or what a value typed `type[C]`
    # is), which may be outside a `type[T]`'s bound as a builtin one may, and is a class only to a
    # parameter that speaks of classes: to another, it's the value `found` says.
    library: bool = False
    several: bool = False  # whether `klass` is the union of a tuple of classes (`(OSError, ValueError)`)

    @property
    def text(self) -> str | None:
        """Its type as the module writes it, or `None` if unknown (a literal's is its `type`)."""
        return None if self.found is None else self.found.annotation


class Arguments(NamedTuple):
    """A call's arguments: positional, then by keyword; and what the module knows, their classes' lineage."""

    args: list[Argument]
    keywords: dict[str, Argument]
    known: Known | None = None


def chosen(
    name: str,
    call: ast.Call,
    known: Known,
    infer: _Infer,
    method: stdlib.Method | None = None,
) -> Inference | None:
    """Type a call to standard-library function `name` by the signatures its arguments may match.

    `name` is an entry of `OVERLOADS` (of `AWAITED_OVERLOADS`, after `AWAIT`: an `async def`'s call,
    awaited), or `method_signatures` for a `method`'s call on an instance
    (whose type binds its class's type parameters); or an installed package's function, as the
    module calls it (`np.empty`: see `LibraryNames.installed`). `infer` types an argument. Where an
    `OVERLOADS` function's signatures disagree, it's guessed as `_text` does.

    Returns:
      The inference, its classes spelled (and imported, if they must be) as the module can; or
      `None` if they don't all agree, or its type can't be written.

    """
    read: Arguments | None
    if (read := _arguments(call, infer, known)) is None:
        return None
    installed: tuple[ReadSignature, ...] | None = known.names.installed.get(name)
    variants: tuple[tuple[ReadSignature, ...], ...] = _signatures(name) if installed is None else (installed,)
    receiver: Receiver | None = None if method is None else receiver_of(method, known)
    kinds: frozenset[str] = frozenset(
        {KIND}
        if installed is None
        else {_CALL, DECLARED}
        if all(each.guessed for each in installed)
        else {_CALL},
    )
    reason: str = f"`{name}`'s return type, for its arguments"
    annotation: str | None = _agreed(variants, read, method, receiver, known)
    if annotation is None and method is None and name in stdlib.OVERLOADS:
        annotation = _text(variants, read, known)
        kinds, reason = kinds | {TEXT}, f"`{name}`'s return type, its untyped arguments taken for `str`"
    elif annotation is None and method is None and installed is not None:
        annotation = _classed(installed, read, known)
        kinds, reason = (
            kinds | {CLASSED},
            f"the class every `{name}` signature its arguments may match returns",
        )
    if annotation is None:  # none, or several that disagree
        return None
    parts: list[Argument] = [*read.args, *read.keywords.values()]
    return Inference(
        annotation,
        reason,
        kinds.union(
            *(part.found.kinds for part in parts if part.found is not None),
            *(part.returns.kinds for part in parts if part.returns is not None),
        ),
        # What a type variable may take as its type: an argument of any type but a scalar's.
        tuple(written for part in parts if part.type is None for written in part.reads),
    )


def _agreed(
    variants: Sequence[Sequence[ReadSignature]],
    read: Arguments,
    method: stdlib.Method | None,
    receiver: Receiver | None,
    known: Known,
) -> str | None:
    """Type a call by every signature its arguments may match, in every variant (see `chosen`).

    Returns:
      The type they all give, written; or `None` if they disagree, or one can't be written.

    """
    instance: list[str] | None = None if method is None else method.instance
    # Variants mostly repeat each other's signatures: a pick is written once, as again it'd be the same.
    picks: list[_Picked] = []
    variant: Sequence[ReadSignature]
    for variant in variants:
        picked: _Picked
        for picked in _picked(variant, read, instance, receiver):
            if (picked := _receiving(picked, method)) not in picks:
                picks.append(picked)
    found: set[str | None] = {None if picked is None else write(picked, known) for picked in picks}
    if len(found) > 1 and None not in found:
        # Where Python versions differ only in which iterator they declare: the one all of them are.
        found = {None if picked is None else write(_iterator(picked), known) for picked in picks}
    return found.pop() if len(found) == 1 else None


def _classed(signatures: Sequence[ReadSignature], read: Arguments, known: Known) -> str | None:
    """Guess an installed function's call its signatures don't agree on by the class they all return.

    `np.array(rows)`, `rows` of no known type: one signature returns its argument's class, one an
    `NDArray[ScalarT]` of a scalar no argument binds, another `NDArray[Any]`; each an `ndarray`,
    which a type checker reads bare with its parameters' defaults (see `ReadSignature.klass`). A
    class that's a type variable's bound counts only beside a signature naming it itself: where
    every one returns the variable (Django's `get_object_or_404(Check, ...)`, `_T: Model`), an
    argument binds it to a class below the bound.

    Returns:
      The class, written as the module can; `None` where one returns another, or none, or isn't
      such a class, or each is a bound.

    """
    opened: list[ReadSignature] = [signature for signature, _ in _open(signatures, read, None, None)]
    found: set[str | None] = {signature.klass for signature in opened}
    klass: str | None = found.pop() if len(found) == 1 else None
    if klass is None or all(signature.bounded for signature in opened):
        return None
    return write((klass, {}), known)


def _text(variants: Sequence[Sequence[ReadSignature]], read: Arguments, known: Known) -> str | None:
    """Guess a call overloaded on `str` against `bytes` alone (`os.path.join(root, name)`): a `str`'s.

    Each argument of no known type is taken for a `str`, a `bytes` and an `int` in turn; text is
    nearly always a `str`. An `int` typed as the `str` is with `str` written `int` is a plain type
    variable's (`copy.copy(x)`), not text's. Not where an argument is typed by a type variable
    (beets' `path: AnyStr`, its paths `bytes`): its caller's type decides, and the call is no `str`'s.

    Returns:
      What the `str`s give, where it and the `bytes`' are certain and differ only in `str` for
      `bytes` (`list[str]`, `list[bytes]`); else `None`.

    """
    parts: tuple[Argument, ...] = (*read.args, *read.keywords.values())
    if not any(_untyped(arg) for arg in parts) or any(_variable(arg, known) for arg in parts):
        return None
    typed: list[str | None] = [
        _agreed(
            variants,
            Arguments(
                [Argument(kind) if _untyped(arg) else arg for arg in read.args],
                {key: Argument(kind) if _untyped(arg) else arg for key, arg in read.keywords.items()},
                read.known,
            ),
            None,
            None,
            known,
        )
        for kind in _TAKEN_FOR
    ]
    textual: str | None
    raw: str | None
    number: str | None
    textual, raw, number = typed
    if textual is None or raw is None or textual == raw:
        return None
    swapped: list[str] = [substituted(textual, {"str": kind}) for kind in _TAKEN_FOR[1:]]
    return textual if swapped[0] == raw and swapped[1] != number else None


def _variable(arg: Argument, known: Known) -> bool:
    """Check whether an argument is typed by a type variable: the module's, one it imports, `AnyStr`.

    Returns:
      Whether it is.

    """
    return arg.text is not None and (arg.text in known.type_vars or arg.text == _ANY_STR)


def _untyped(arg: Argument) -> bool:
    """Check whether an argument's type is unknown: no literal, no class, nothing inferred.

    Returns:
      Whether it is.

    """
    return arg.type is None and arg.found is None and arg.klass is None


def _iterator(picked: tuple[str, dict[str, str]]) -> tuple[str, dict[str, str]]:
    """Write a pick whose template is a `Generator[T, ...]` as the `Iterator[T]` every generator is.

    Returns:
      It; any other pick as it is.

    """
    head: ast.expr
    index: ast.expr
    match parsed(picked[0].removeprefix(SPELLED)):
        case ast.Subscript(value=ast.Attribute() as head, slice=index) if ast.unparse(head) == _GENERATOR:
            first: ast.expr = index.elts[0] if isinstance(index, ast.Tuple) else index
            return f"{_ITERATOR}[{ast.unparse(first)}]", picked[1]
        case _:
            return picked


def _receiving(picked: _Picked, method: stdlib.Method | None) -> _Picked:
    """Add what a method's receiver binds its class's type parameters to (`Method.types`) to a pick.

    Through an alias, its return's class parameters are first written as the alias has them
    (`Method.templates`).

    Returns:
      It, or `None` if an argument binds one differently (the call is an error).

    """
    types: Mapping[str, str] = {} if method is None else method.types
    if picked is None or any(types.get(name, text) != text for name, text in picked[1].items()):
        return None
    return (
        picked[0] if method is None else substituted(picked[0], method.templates),
        {**types, **picked[1]},
    )


def substituted(template: str, types: Mapping[str, str]) -> str:
    """Write a template or pattern with each bare name in `types` replaced by its text.

    Returns:
      It.

    """
    if not types:
        return template
    tree: ast.expr = parsed(template)
    if isinstance(tree, ast.Name):
        return types.get(tree.id, template)
    node: ast.AST
    for node in ast.walk(tree):  # a node's children are listed before it's changed: no text is replaced twice
        field: str
        for field in node._fields:
            setattr(node, field, _replaced(cast("object", getattr(node, field, None)), types))
    return ast.unparse(tree)


def _replaced(value: object, types: Mapping[str, str]) -> object:
    """Replace a field's name, or each name in its list, by its text in `types`.

    Returns:
      The field's new value.

    """
    if isinstance(value, list):
        return [_replaced(item, types) for item in cast("list[object]", value)]
    return parsed(types[value.id]) if isinstance(value, ast.Name) and value.id in types else value


def _arguments(call: ast.Call, infer: _Infer, known: Known) -> Arguments | None:
    """Read a call's arguments.

    Returns:
      Them; or `None` for a call unpacking `*args` or `**kwargs`, whose arguments can't be matched.

    """
    if any(isinstance(arg, ast.Starred) for arg in call.args):
        return None
    keywords: dict[str, Argument] = {}
    keyword: ast.keyword
    for keyword in call.keywords:
        if keyword.arg is None:
            return None
        keywords[keyword.arg] = _argument(keyword.value, infer, known)
    return Arguments([_argument(arg, infer, known) for arg in call.args], keywords, known)


def _argument(value: ast.expr, infer: _Infer, known: Known) -> Argument:
    constant: Constant
    named: tuple[str, bool] | None = _class_named(value, known)
    elts: list[ast.expr]
    match value:
        case ast.Constant(value=None):
            return Argument(_NONE, (None,))
        case ast.Constant(value=bool() | int() | float() | complex() | str() | bytes() as constant):
            kind: str = _LITERAL_STRING if isinstance(constant, str) else type(constant).__name__
            return Argument(kind, (constant,))
        case ast.Name() | ast.Attribute() if named is not None and not named[1]:
            return Argument(None, reads=(named[0],), klass=named[0])
        case ast.Name() | ast.Attribute() if named is not None:
            # A standard-library class, as the module writes it (`csv.Error`, `sqlite.OperationalError`).
            return _inferred(value, infer, known, klass=named[0])
        case ast.Tuple(elts=elts) if elts and all(_class_named(elt, known) is not None for elt in elts):
            # A tuple of classes (`(OSError, ValueError)`): their union, to a parameter that takes one.
            found: list[tuple[str, bool]] = [
                cast("tuple[str, bool]", _class_named(elt, known)) for elt in elts
            ]
            union: str = " | ".join(dict.fromkeys(text for text, _ in found))
            return _inferred(value, infer, known, klass=union)._replace(several=True)
        case _:
            return _inferred(value, infer, known)


def _class_named(value: ast.expr, known: Known) -> tuple[str, bool] | None:
    """Read a name or dotted path as a class the module knows, as written.

    Returns:
      It, and whether it's a library's (a standard-library class, which may be outside a `type[T]`'s
      bound), or `None` for anything else: the module's own class, an installed package's or a
      builtin, else the standard library's.

    """
    if not isinstance(value, ast.Name | ast.Attribute):
        return None
    written: str = ast.unparse(value)
    if (
        written in known.classes
        or written in known.names.classes
        or (written in _BUILTIN_CLASSES and known.is_builtin(written))
    ):
        return written, False
    return (written, True) if stdlib.class_argument(value, known) is not None else None


def _inferred(value: ast.expr, infer: _Infer, known: Known, klass: str | None = None) -> Argument:
    """Read an argument by what `--fix` infers it to be.

    Returns:
      It; `klass` is the class it is where that's known already, else the class a value typed
      `type[C]` is (`self.failureException`, a `type[BaseException]`).

    """
    found: Inference | None = infer(value)
    typed: str | None = None if found is None else found.annotation
    held: tuple[str, tuple[str, ...]] | None = None if typed is None else _elements(typed, known)
    lineage: Mapping[str, tuple[str, ...]] = known.names.lineage
    return Argument(
        typed if typed in _COLUMNS and typed != _LITERAL_STRING else None,
        found=found,
        elements=held,
        inner=_elements(held[1][0], known) if held and held[1] else None,
        own=lineage.get(typed or "", ()),
        own_elements=lineage.get(held[1][0], ()) if held and held[0] in _SEQUENCES and held[1] else (),
        reads=tuple(
            ast.unparse(node)
            for node in walk(value)
            if isinstance(node, ast.Name | ast.Attribute | ast.Subscript)
        ),
        returns=_function_return(value, known),
        awaited=infer(ast.Await(value)) if isinstance(value, ast.Call | ast.Name) else None,
        klass=_class_of(typed) if klass is None else klass,
        library=True,
    )


def _class_of(typed: str | None) -> str | None:
    """Read the class a value typed `type[C]` is.

    Returns:
      `C`, if `typed` is `type[C]` with `C` a name or dotted path; else `None`.

    """
    if typed is None or not typed.startswith(_TYPE_OF) or not typed.endswith("]"):
        return None
    inner: str = typed[len(_TYPE_OF) : -1]
    named: bool = bool(inner) and inner != SELF_TYPE and all(part.isidentifier() for part in inner.split("."))
    return inner if named else None


def _function_return(value: ast.expr, known: Known) -> Inference | None:
    """Type what a function passed as an argument returns, by its declared return (`partial(helper, x)`).

    Returns:
      The inference, or `None` for anything but a function whose return the module knows.

    """
    name: str = ast.unparse(value)
    if not isinstance(value, ast.Name | ast.Attribute) or name not in known.calls:
        return None
    return Inference(known.calls[name], f"`{name}`'s declared return type", frozenset({_CALL}))


def _elements(annotation: str, known: Known) -> tuple[str, tuple[str, ...]] | None:
    """Read a builtin container's type arguments (`dict[str, int]`), one for a tuple of one type.

    Returns:
      Its name and them, or `None` for anything else (a tuple of several types among them).

    """
    tree: ast.expr = parsed(annotation)
    name: str
    index: ast.expr
    match tree:
        case ast.Subscript(value=ast.Name(id=name), slice=index) if name in _CONTAINERS:
            pass
        case _:
            return None
    if not known.is_builtin(name):
        return None
    texts: list[str] = [ast.unparse(arg) for arg in (index.elts if isinstance(index, ast.Tuple) else [index])]
    if name == _TUPLE:  # `tuple[str, ...]`, or `tuple[str, str]`: `str`
        texts = [text for text in texts if text not in {_ELLIPSIS, _NO_ARGUMENTS}]
        return (name, (texts[0],)) if len(set(texts)) == 1 else None
    return name, tuple(texts)


@lru_cache(maxsize=512)
def _signatures(name: str) -> tuple[tuple[ReadSignature, ...], ...]:
    """Read a function's (or method's) variants from the tables, once, each parameter in full.

    Returns:
      Each variant's signatures.

    """
    variants: list[Variant] = (
        stdlib.AWAITED_OVERLOADS[name.removeprefix(AWAIT)]
        if name.startswith(AWAIT)
        else stdlib.OVERLOADS.get(name) or stdlib.method_signatures()[name]
    )
    return tuple(
        tuple(
            ReadSignature(
                # Each a list, as JSON holds it, where the tables' types say a tuple.
                tuple(
                    _parameter(param) for param in cast("list[Sequence[object] | str]", signature["params"])
                ),
                signature[RETURNS],
                signature.get(INSTANCE),
            )
            for signature in variant
        )
        for variant in variants
    )


def _parameter(written: Sequence[object] | str) -> Parameter:
    """Read a parameter as the tables write it (`"name kind="`: one every signature has alike).

    Returns:
      It in full.

    """
    if not isinstance(written, str):
        return cast("Parameter", tuple(written))
    name: str
    kind: str
    name, _, kind = written.partition(" ")
    return name, kind.removesuffix("="), kind.endswith("="), None


def _picked(
    variant: Sequence[ReadSignature],
    read: Arguments,
    instance: Sequence[str] | None,
    receiver: Receiver | None,
) -> Iterator[_Picked]:
    """Find the signatures a call may match: up to the first that certainly takes its arguments.

    `instance`: for a method, its receiver's type arguments (`Pattern[str]`'s), if it has them; a
    signature for another instance type (`self: Pattern[bytes]`) refuses it. An installed method's
    signature declaring its `self` is matched against `receiver`'s type (see `Receiver`).

    Yields:
      Each one that doesn't certainly refuse them: its return template and type variables' types.

    """
    signature: ReadSignature
    bound: dict[str, str]
    for signature, bound in _open(variant, read, instance, receiver):
        yield None if signature.returns is None else (signature.returns, bound)


def _open(
    variant: Sequence[ReadSignature],
    read: Arguments,
    instance: Sequence[str] | None,
    receiver: Receiver | None,
) -> Iterator[tuple[ReadSignature, dict[str, str]]]:
    """Find the signatures a call may match, as `_picked` does.

    Yields:
      Each one, with its type variables' types.

    """
    signature: ReadSignature
    for signature in variant:
        verdict: str
        bound: dict[str, str]
        verdict, bound = _matched(signature.params, read)
        if signature.instance is not None and signature.instance != instance:
            verdict = NO if instance is not None else MAYBE if verdict == YES else verdict
        if signature.receiver is not None and verdict != NO:
            verdict = both(verdict, MAYBE if receiver is None else matches(receiver, signature, bound))
        if verdict != NO:
            yield signature, bound
        if verdict == YES:
            return


def _matched(params: Sequence[Parameter], read: Arguments) -> tuple[str, dict[str, str]]:
    """Match a call's arguments to one signature's parameters.

    Returns:
      Whether it takes them (`YES`, `NO`, `MAYBE`), and the type variables they bind.

    """
    pairs: list[tuple[Parameter, Argument]] | None
    if (pairs := _bound(params, read)) is None:
        return NO, {}
    verdicts: set[str] = set()
    types: dict[str, str] = {}
    clashing: set[str] = set()  # type variables two arguments bind differently: unwritable
    param: Parameter
    arg: Argument
    for param, arg in pairs:
        verdict: str
        generic: dict[str, str]
        verdict, generic = _generic(param[3], arg, read.known)
        verdicts.add(verdict)
        bound: tuple[str, str] | None = None if verdict != YES else _binding(param[3], arg)
        variable: str
        text: str
        for variable, text in (*(() if bound is None else (bound,)), *generic.items()):
            if types.setdefault(variable, text) != text:
                verdicts.add(MAYBE)
                clashing.add(variable)
    if NO in verdicts:
        return NO, {}
    return (MAYBE if MAYBE in verdicts else YES), {
        name: text for name, text in types.items() if name not in clashing
    }


def _generic(accepts: Accepts | None, arg: Argument, known: Known | None) -> tuple[str, dict[str, str]]:
    """Decide whether a parameter takes an argument, its type matched against its pattern where it has one.

    A parameter naming its type variables inside a generic class (`list[T]`, `QuerySet[_T]`, `g`):
    an argument of that class binds them by its type arguments' places, where every class fits,
    even where a bound may not hold (the call is then an error).

    Returns:
      The verdict (see `_verdict`), and the type variables the pattern binds.

    """
    verdict: str = _verdict(accepts, arg)
    taken: Accepts = accepts or {"v": ""}
    pattern: str | None = taken.get(GENERIC_BINDS)
    if pattern is None or known is None or arg.text is None or verdict == NO:
        return verdict, {}
    matched: str
    bound: dict[str, str]
    matched, bound = argument_matches(arg.text, pattern, taken.get(GENERIC_BOUNDS, {}), known)
    return (verdict if matched == MAYBE else matched), bound


def _binding(accepts: Accepts | None, arg: Argument) -> tuple[str, str] | None:
    """Find the type variable an argument binds, taken by a parameter that is one (or has one).

    A scalar by the parameter's own verdicts (`var`); else anything by its type, for a parameter that
    is an unbounded type variable (`t`), and a builtin container by its type argument, for one that
    is a generic class of one (`e`, `of`).

    Returns:
      Its name and type, or `None`.

    """
    kind: str | None = arg.type
    if accepts is None or (arg.klass is not None and (CLASS_BINDS in accepts or not arg.library)):
        # A class binds `type[T]`'s `T` (`kv`), or nothing; a library's is a value to any other
        # parameter; a tuple of classes binds it to their union (one taking no tuple refused it, see
        # `_verdict`).
        variable: str | None = None if accepts is None else accepts.get(CLASS_BINDS)
        return None if variable is None or arg.klass is None else (variable, arg.klass)
    if kind is not None:
        binds: str | dict[str, list[str]] = accepts.get(BINDS, {})
        if isinstance(binds, str):  # each type binds it to itself; a `str` literal to `str`
            return binds, "str" if kind == _LITERAL_STRING else kind
        found: list[str] | None = binds.get(kind)
        return None if found is None else (found[0], found[1])
    # Anything, by its type (`t`); a function, by its declared return (`r`).
    named: str | None
    text: str | None
    for named, text in (
        (accepts.get(_ANYTHING), arg.text),
        (accepts.get(_RETURNED), None if arg.returns is None else arg.returns.annotation),
        (accepts.get(_AWAITED), None if arg.awaited is None else arg.awaited.annotation),
        (accepts.get(FUTURE_BINDS), None if arg.awaited is None else arg.text),
    ):
        if named is not None and text is not None:
            return named, text
    of: dict[str, int] = accepts.get(ELEMENT_OF, {})
    elements: tuple[str, tuple[str, ...]] | None = arg.elements
    if elements is not None and elements[0] in of:
        return _element_binding(accepts, arg, elements[1][of[elements[0]]])
    # A bounded type variable a builtin container argument binds, its bound certainly taking it.
    container: str | None = accepts.get(CONTAINER_BINDS)
    return None if container is None or elements is None or arg.text is None else (container, arg.text)


def _bound(params: Sequence[Parameter], read: Arguments) -> list[tuple[Parameter, Argument]] | None:
    """Bind a call's arguments to a signature's parameters, as Python does.

    Returns:
      Each parameter with its argument (a `*args` or `**kwargs` one with each it takes), or `None` if
      they don't fit: too many, an unknown keyword, one bound twice, a required parameter missing.

    """
    positional: list[Parameter] = [param for param in params if param[1] in _POSITIONAL]
    star: Parameter | None = next((param for param in params if param[1] == _STAR), None)
    stars: Parameter | None = next((param for param in params if param[1] == _STARS), None)
    pairs: list[tuple[Parameter, Argument]] = []
    index: int
    arg: Argument
    for index, arg in enumerate(read.args):
        taking: Parameter | None
        if (taking := positional[index] if index < len(positional) else star) is None:
            return None
        pairs.append((taking, arg))
    filled: set[str] = {param[0] for param in positional[: len(read.args)]}
    keyword: str
    for keyword, arg in read.keywords.items():
        named: Parameter | None = next(
            (param for param in params if param[0] == keyword and param[1] in _KEYWORD),
            stars,
        )
        if named is None or keyword in filled:
            return None
        filled.add(keyword)
        pairs.append((named, arg))
    required: list[str] = [param[0] for param in params if not param[2] and param[1] not in {_STAR, _STARS}]
    return pairs if set(required) <= filled else None


def _verdict(accepts: Accepts | None, arg: Argument) -> str:
    """Decide whether a parameter takes an argument.

    Returns:
      `YES`, `NO`, or `MAYBE` (its type unknown, or not enough to tell).

    """
    if accepts is None:
        return YES
    if arg.klass is not None and (CLASS_VERDICT in accepts or CLASS_BOUNDED in accepts or not arg.library):
        # A builtin or library class may be outside a `type[T]`'s bound (`dtype=bool`, `T` a numpy
        # scalar): the signature that takes it then is another's.
        outside: bool = (arg.library or arg.klass in _BUILTIN_CLASSES) and accepts.get(CLASS_BOUNDED, False)
        untaken: bool = arg.several and not accepts.get(CLASS_TUPLE, False)  # a tuple, where one class is
        return NO if untaken else MAYBE if outside else accepts.get(CLASS_VERDICT, MAYBE)
    if arg.constant is not None and any(_same(arg.constant[0], value) for value in accepts.get(LITERALS, [])):
        return YES
    table: str = accepts.get("c", accepts["v"]) if arg.constant is not None else accepts["v"]
    if arg.type is not None:
        return table[_COLUMNS[arg.type]]
    # A checked file's parameter that takes only checked files' classes, by the argument's lineage.
    wanted: list[str] | None
    line: tuple[str, ...]
    for wanted, line in ((accepts.get(OWN), arg.own), (accepts.get(OWN_ELEMENTS), arg.own_elements)):
        if wanted is not None and line:
            return YES if set(wanted) & set(line) else MAYBE if UNFOLLOWED in line else NO
    taken: bool = (
        (_ANYTHING in accepts and arg.text is not None)
        or (FUTURE_BINDS in accepts and arg.awaited is not None and arg.text is not None)
        or (
            arg.elements is not None
            and arg.elements[0] in accepts.get(ELEMENT_OF, {})
            and (_NESTED not in accepts or _nested(accepts, arg) is not None)
        )
        or (_RETURNED in accepts and arg.returns is not None)
        or (_AWAITED in accepts and arg.awaited is not None)
    )
    return YES if taken else _container_verdict(accepts, arg)


def _element_binding(accepts: Accepts, arg: Argument, element: str) -> tuple[str, str] | None:
    """Bind a parameter's element type variable (`e`) by a container argument's `element`.

    Of an iterable of iterables (`Iterable[Iterable[_S]]`, `ei`): by that element's own.

    Returns:
      The variable's name and type, or `None`.

    """
    if _NESTED not in accepts:
        return accepts.get("e", ""), element
    inner: tuple[str, tuple[str, ...]] | None = _nested(accepts, arg)
    return None if inner is None else (accepts.get("e", ""), inner[1][accepts[_NESTED][inner[0]]])


def _nested(accepts: Accepts, arg: Argument) -> tuple[str, tuple[str, ...]] | None:
    """Find the container an argument's elements are, where a parameter takes an iterable of them (`ei`).

    Returns:
      Its name and type arguments, or `None` if the elements' type isn't one it takes, or the outer
      container's type argument it reads isn't its first.

    """
    of: dict[str, int] = accepts.get(ELEMENT_OF, {})
    inner: tuple[str, tuple[str, ...]] | None = arg.inner
    first: bool = arg.elements is not None and of.get(arg.elements[0]) == 0
    return inner if first and inner is not None and inner[0] in accepts.get(_NESTED, {}) else None


def _container_verdict(accepts: Accepts, arg: Argument) -> str:
    """Decide whether a parameter takes a builtin container argument, by its elements' type where it says.

    Returns:
      The verdict: `MAYBE` for any other argument, or a parameter that doesn't say.

    """
    elements: tuple[str, tuple[str, ...]] | None
    if (elements := arg.elements) is None:
        # A parameter bounded by a future takes no coroutine's call: awaitable, but no future.
        return NO if FUTURE_BINDS in accepts and arg.awaited is not None else MAYBE
    verdict: str = accepts.get(CONTAINER_VERDICTS, {}).get(elements[0], MAYBE)
    of: str | None = accepts.get(ELEMENT_VERDICTS, {}).get(elements[0])
    if verdict != YES or of is None:
        return verdict
    element: str = elements[1][0]
    return of[_COLUMNS[element]] if element in _COLUMNS else MAYBE


def _same(constant: Constant, value: Constant) -> bool:
    """Compare a literal argument with a `Literal[...]`'s value, types too (`True` isn't `1`).

    Returns:
      Whether they're the same.

    """
    return type(constant) is type(value) and constant == value


def write(picked: tuple[str, dict[str, str]], known: Known) -> str | None:
    """Write a return template as the module can: its type variables bound, its classes spelled.

    Returns:
      The annotation, each union member once; or `None` if a type variable is unbound, a builtin
      rebound, or a class can't be named. A template that's spelled already (`SPELLED`) is its own.

    """
    template: str
    types: dict[str, str]
    template, types = picked
    if template.startswith(SPELLED):
        return template.removeprefix(SPELLED)
    tree: ast.expr | None = _rewritten(parsed(template), types, known)
    return None if tree is None else " | ".join(dict.fromkeys(members(tree)))


def _rewritten(node: ast.expr, types: Mapping[str, str], known: Known) -> ast.expr | None:
    """Rewrite a freshly parsed template in place: each name and dotted path as `_spelled` has it.

    A template is names, dotted paths, subscripts, tuples of their arguments, unions and `...`.

    Returns:
      The tree, or `None` if a name can't be spelled.

    """
    text: str | None
    parts: list[ast.expr | None]
    match node:
        case ast.Name() | ast.Attribute():
            return None if (text := _spelled(node, types, known)) is None else parsed(text)
        case ast.Subscript():
            parts = [_rewritten(node.value, types, known), _rewritten(node.slice, types, known)]
            node.value, node.slice = parts[0] or node.value, parts[1] or node.slice
        case ast.Tuple():
            parts = [_rewritten(element, types, known) for element in node.elts]
            node.elts = [part for part in parts if part is not None]
        case ast.BinOp():
            parts = [_rewritten(node.left, types, known), _rewritten(node.right, types, known)]
            node.left, node.right = parts[0] or node.left, parts[1] or node.right
        case _:
            parts = []
    return None if None in parts else node


def _spelled(node: ast.Name | ast.Attribute, types: Mapping[str, str], known: Known) -> str | None:
    """Spell one name of a template: a class's dotted path, a bound type variable, a builtin.

    Returns:
      Its text, or `None`.

    """
    if isinstance(node, ast.Attribute):
        return None if known.names.plan is None else known.names.plan.spell(ast.unparse(node))
    if node.id in types:
        return types[node.id]
    return node.id if node.id in _BUILTINS and (node.id == _NONE or known.is_builtin(node.id)) else None


def members(tree: ast.expr) -> Iterator[str]:
    """Walk a union's members (`a | b | c`), not into brackets.

    Yields:
      Each one's text.

    """
    if isinstance(tree, ast.BinOp) and isinstance(tree.op, ast.BitOr):
        yield from members(tree.left)
        yield from members(tree.right)
    else:
        yield ast.unparse(tree)
