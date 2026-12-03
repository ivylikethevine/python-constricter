"""Calls to the standard library `--fix` types from the tables (see `constricter.fix.libraries.stdlib`).

A class, or a function returning one (`library_class`); a function with a fixed builtin result, one
whose arguments decide its type (`constricter.fix.libraries.overloads`), an installed package's too (see
`constricter.fix.index.stubs.stubbed`), or `os.environ.get` (`library_call`).
"""

import ast
import re
from collections.abc import Callable, Mapping
from typing import TYPE_CHECKING, Final, TypeAlias

from constricter.fix.core.imports import added_dotted
from constricter.fix.core.known import ImportPlan, Inference, Known
from constricter.fix.core.signatures import AWAIT, ReadSignature
from constricter.fix.libraries import operators, overloads, stdlib
from constricter.fix.libraries.receivers import parsed
from constricter.source.annotations import dotted, vague_fits

if TYPE_CHECKING:
    from constricter.fix.core.signatures import Expansion

_OPTIONAL_STR: Final = "str | None"
_STDLIB: Final = "stdlib"  # the fix kind
_STR: Final = "str"
_DOT: Final = "."
_WITH_DEFAULT: Final = 2  # `os.environ.get(key, default)`'s arguments
_TYPING_ANY: Final = "typing.Any"
_ARITHMETIC: Final = "arithmetic"  # the fix kind
_NUMBERS: Final = frozenset({"bool", "int", "float", "complex"})  # whose operators take these alone
_NAMED: Final = (ast.Name, ast.Attribute)  # what a module's variable is written as: `argv`, `sys.argv`
# A method an entry reads an attribute of the return of: `m` in `C.m().x` (see `chains`).
_CHAIN: Final = re.compile(r"\.([^.]*)(?=\(\)\.)")
_Installed: TypeAlias = Mapping[str, tuple[ReadSignature, ...]]  # `LibraryNames.installed`
_Chained: TypeAlias = tuple[_Installed, frozenset[str]]  # one, and the methods it has a chain of
# The last one `chains` asked of, kept alive beside its methods (see `_chained`).
_CHAINED: Final[list[_Chained]] = []
_Operator: TypeAlias = type[ast.operator]
_Operands: TypeAlias = tuple[Inference | None, Inference | None]
# The method each binary operator calls on its left operand (see `library_operator`).
_OPERATORS: Final[dict[_Operator, str]] = {
    ast.Add: "__add__",
    ast.Sub: "__sub__",
    ast.Mult: "__mul__",
    ast.Div: "__truediv__",
    ast.FloorDiv: "__floordiv__",
    ast.Mod: "__mod__",
    ast.BitAnd: "__and__",
    ast.BitOr: "__or__",
    ast.BitXor: "__xor__",
}


def library_class(value: ast.Call, known: Known) -> Inference | None:
    """Infer a call to a standard-library class, or a function returning one (`stdlib.CLASSES`).

    Returns:
      The class, spelled (and imported, if it must be) as the module can; or `None`.

    """
    name: str | None = stdlib.resolved(value.func, known.names.stdlib)
    plan: ImportPlan | None = known.names.plan
    spelled: str | None = (
        None if name not in stdlib.CLASSES or plan is None else plan.spell(stdlib.CLASSES[name])
    )
    return None if spelled is None else Inference(spelled, f"`{name}`'s return type", frozenset({_STDLIB}))


def library_operator(op: ast.operator, sides: _Operands, known: Known) -> Inference | None:
    """Type an operator by its left operand's standard-library class's method (`__add__`, `__sub__`).

    `when - start`, two `datetime`s, is a `timedelta` (see `operators.operated`). Where the right
    operand is a builtin's or a standard-library class's instance too: another class's reflected
    method may be the one that answers. A builtin number's, left of a standard-library class's
    instance (not a class under the number's own), is the right one's reflected method's
    (`2 * span`, a `timedelta`). A class the module defines under a library one is that one's (see
    `_as_library`), its `Self` the module's own; a generic class's instance is matched by its type
    arguments (`Counter[str] + Counter[str]`, see `operators.operated`).

    Returns:
      The inference, or `None`.

    """
    name: str | None = _OPERATORS.get(type(op))
    if name is None or sides[0] is None or sides[1] is None:
        return None
    kinds: frozenset[str] = sides[0].kinds | sides[1].kinds | {_ARITHMETIC}
    receiver: str = sides[0].annotation
    other: str = sides[1].annotation
    named: tuple[str, str] = (name, f"__r{name[2:]}")
    taken: str = _as_library(receiver, named, known)
    given: str = _as_library(other, named, known)
    left: str | None
    right: str | None
    arguments: tuple[str, ...] | None
    left, _ = _operand(taken, known)
    right, arguments = _operand(given, known)
    if left in _NUMBERS and right is not None and _DOT in right and not stdlib.inherits(right, left):
        # A builtin number's own methods take builtin numbers alone: a standard-library class's
        # Reflected method answers (`2 * span`, `timedelta.__rmul__`).
        name, receiver, taken, left, right = named[1], other, given, right, left
    method: stdlib.Method | None = stdlib.overloaded_method(taken, name, known)
    if left is None or right is None or method is None:
        return None
    found: Inference | None = operators.operated(
        stdlib.for_receiver(method, receiver),
        (left, right),
        known,
        arguments,
        same=other == receiver,
    )
    return None if found is None else found._replace(kinds=found.kinds | kinds)


def _as_library(annotation: str, names: tuple[str, str], known: Known) -> str:
    """Read an operand of a class the module defines as the library class it takes an operator from.

    `class Money(Decimal)`: a `Decimal`, where neither it nor a class between binds the operator's
    method or its reflected twin (`names`).

    Returns:
      That class as its subclass writes it (`deque[int]`), or `annotation` itself.

    """
    found: set[str | None] = {known.class_side.lineage.definer(annotation, name) for name in names}
    base: str | None = found.pop() if len(found) == 1 else None
    return annotation if base is None or base == annotation or _operand(base, known)[0] is None else base


def _operand(annotation: str, known: Known) -> tuple[str | None, tuple[str, ...] | None]:
    """Name an operand's type as an operator's `takes` does, a generic class's instance by its class.

    Returns:
      Its name (see `stdlib.operand`), and a generic class's instance's type arguments, as written.

    """
    tree: ast.expr = parsed(annotation)
    if not isinstance(tree, ast.Subscript):
        return stdlib.operand(annotation, known), None
    head: str | None = stdlib.operand(ast.unparse(tree.value), known)
    parts: list[ast.expr] = tree.slice.elts if isinstance(tree.slice, ast.Tuple) else [tree.slice]
    return head, tuple(ast.unparse(part) for part in parts)


def library_variable(value: ast.expr, known: Known) -> Inference | None:
    """Infer a standard-library module's variable (`sys.path`, `os.sep`, `from sys import argv`).

    Returns:
      Its type, a class spelled (and imported, if it must be) as the module can, its type arguments
      too (`sys.modules`: a `dict[str, ModuleType]`); or `None`.

    """
    name: str | None = stdlib.resolved(value, known.names.stdlib) if isinstance(value, _NAMED) else None
    found: str | None = None if name is None else stdlib.VARIABLES.get(name)
    plan: ImportPlan | None = known.names.plan
    if found is not None and stdlib.is_class(found):
        found = None if plan is None else plan.spell(found)
    elif found is not None and _DOT in found:  # a template: classes' paths, in a type that says more
        found = overloads.write((found, {}), known)
    return (
        None
        if found is None
        else Inference(found, f"`{name}`'s annotation in typeshed", frozenset({_STDLIB}))
    )


def installed_call(
    value: ast.expr,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    """Infer a call to an installed package's function whose arguments decide its type (`np.empty`).

    By the signature its arguments certainly match (see `constricter.fix.index.stubs.stubbed`); `infer`
    types an argument.

    Returns:
      The inference, or `None` for any other call, or arguments that don't decide it.

    """
    callee: str | None
    func: ast.Name | ast.Attribute
    match value:
        case ast.Call(func=ast.Name() | ast.Attribute() as func) if (
            known.names.installed and (callee := dotted(func)) in known.names.installed
        ):
            return overloads.chosen(callee or "", value, known, infer)
        case _:
            return None


def installed_method(receiver: str, name: str, known: Known) -> stdlib.Method | None:
    """Find an installed class's method whose arguments or instance decide its type, on a receiver's type.

    Its class's type parameters bound to the receiver's type arguments (`np.ndarray[tuple[int], ...]`),
    and `Self` to the receiver's type; through a public alias of the class (`npt.NDArray[np.float64]`),
    the alias's parameters bound instead, and the class's by what the alias writes for them.

    Returns:
      It (its `entry`: the method's key in `LibraryNames.installed`), or `None`.

    """
    tree: ast.expr = parsed(receiver)
    base: str = _imported(ast.unparse(tree.value if isinstance(tree, ast.Subscript) else tree), known)
    entry: str
    if (entry := f"{base}.{name}") not in known.names.installed:
        return None
    args: list[ast.expr] = []
    if isinstance(tree, ast.Subscript):
        args = list(tree.slice.elts) if isinstance(tree.slice, ast.Tuple) else [tree.slice]
    texts: list[str] = [ast.unparse(arg) for arg in args]
    expansion: Expansion | None
    if (expansion := known.names.aliases.get(base)) is not None:
        own: dict[str, str] = dict(zip(expansion.params, texts, strict=False))
        return stdlib.Method(
            entry,
            None,
            {**own, stdlib.SELF_TYPE: receiver},
            dict(expansion.templates),
            overloads.substituted(expansion.receiver, own),
        )
    params: tuple[str, ...] = known.names.parameters.get(base, ())
    return stdlib.Method(entry, None, {**dict(zip(params, texts, strict=False)), stdlib.SELF_TYPE: receiver})


def _imported(base: str, known: Known) -> str:
    """Name a class `--fix` is importing (`NDArray`) as the module's imports do (`np.typing.NDArray`).

    An import that runs, or one under `if TYPE_CHECKING:` it's adding for a package the module
    imports in its functions alone, or by a call (`np = pytest.importorskip("numpy")`).

    Returns:
      It, as `LibraryNames.installed` has its methods (by its dotted path, where no import of the
      module's leads to it); `base` itself for any other.

    """
    plan: ImportPlan | None = known.names.plan
    qualified: str | None
    if plan is None or (qualified := _importing(base, plan)) is None:
        return base
    bound: str
    origin: str
    for bound, origin in plan.bound.items():
        if qualified.startswith(f"{origin}{_DOT}"):
            return f"{bound}{qualified.removeprefix(origin)}"
    return qualified


def _importing(base: str, plan: ImportPlan) -> str | None:
    """Find the dotted origin of a name an import `--fix` is adding binds (see `_imported`).

    Returns:
      It, or `None` for a name no such import binds.

    """
    if base in plan.added:
        return added_dotted(plan.added[base])
    if base in plan.guarded and base not in plan.checking.bound:
        return _DOT.join(part for part in plan.guarded[base].origin if part)
    return None


def installed_chain(
    value: ast.expr,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    """Infer an attribute of what an installed class's method returns, off the call (`cap.readouterr().out`).

    By the entry the index wrote for it beside the method's (see `constricter.fix.index.stubs.chained`),
    the receiver's type arguments binding it as they do the method's own return.

    Returns:
      The inference, or `None` for any other value, a receiver of no known type, or no such entry.

    """
    receiver: ast.expr
    call: ast.Call
    name: str
    attr: str
    match value:
        case ast.Attribute(
            value=ast.Call(func=ast.Attribute(value=receiver, attr=name)) as call,
            attr=attr,
        ):
            owner: Inference | None = infer(receiver)
            method: stdlib.Method | None = (
                None if owner is None else installed_method(owner.annotation, f"{name}().{attr}", known)
            )
            if owner is None or method is None:
                return None
            found: Inference | None = overloads.chosen(
                method.entry,
                call,
                known,
                infer,
                stdlib.for_receiver(method, owner.annotation),
            )
            return None if found is None else found._replace(kinds=found.kinds | owner.kinds - {"copy"})
        case _:
            return None


def chains(value: ast.expr, known: Known) -> bool:
    """Check whether `value` calls a method the index wrote its return's attribute of (see `installed_chain`).

    Returns:
      Whether it may: a method of that name has one, whatever its receiver is.

    """
    name: str
    match value:
        case ast.Call(func=ast.Attribute(attr=name)):
            return name in _chained(known.names.installed)
        case _:
            return False


def _chained(installed: _Installed) -> frozenset[str]:
    """Name the methods an entry of `installed` reads an attribute of the return of: `m`, by `C.m().x`.

    Kept for the last `installed` asked of: a file's every assignment asks of the same one.

    Returns:
      Each name a `.` comes before and a `().` after, in an entry.

    """
    if not _CHAINED or _CHAINED[0][0] is not installed:
        _CHAINED[:] = [
            (installed, frozenset(found[1] for entry in installed for found in _CHAIN.finditer(entry))),
        ]
    return _CHAINED[0][1]


def _any(text: str, known: Known, found: Inference) -> Inference | None:
    """Spell a table's bare `Any` (`json.loads`'s) as the module can, where `vague` lets it be written.

    Returns:
      `found`, as the module names `Any`; `None` where it's vaguer than `vague` allows, or `Any`
      can't be named. Any other type as it is.

    """
    if text != stdlib.ANY:
        return found
    plan: ImportPlan | None = known.names.plan
    spelled: str | None = (
        None
        if plan is None or not vague_fits(ast.Name(text), known.limits.vague)
        else plan.spell(_TYPING_ANY)
    )
    return None if spelled is None else found._replace(annotation=spelled)


def library_awaited(
    value: ast.expr,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    """Infer `await` of a call of a standard-library coroutine (see `stdlib.awaited_call`).

    A function's, by its arguments where they decide it (`await asyncio.wait_for(fetch(), 1)`), or a
    method's on a receiver whose type `infer` knows; or of any value typed as an awaitable of
    something (`await asyncio.gather(a(), b())`, an `asyncio.Future[tuple[A, B]]`; `await task`).

    Returns:
      The inference, or `None` for any other value.

    """
    call: ast.Call
    held: ast.expr
    match value:
        case ast.Await(value=ast.Call() as call):
            return _awaited_call(call, known, infer) or _awaited_value(call, known, infer)
        case ast.Await(value=held):
            return _awaited_value(held, known, infer)
        case _:
            return None


def _awaited_call(
    call: ast.Call,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    receiver: ast.expr
    name: str
    owner: Inference | None = None
    found: Inference | None = None
    match call.func:
        case ast.Attribute(value=receiver, attr=name) if (owner := infer(receiver)) is not None:
            found = stdlib.awaited_member(owner.annotation, name, known)
            method: stdlib.Method | None
            # A generic class's own coroutine, by the receiver's arguments (`await queue.get()`).
            if found is None and (
                (method := stdlib.overloaded_method(owner.annotation, f"{AWAIT}{name}", known)) is not None
            ):
                found = overloads.chosen(
                    method.entry,
                    call,
                    known,
                    infer,
                    stdlib.for_receiver(method, owner.annotation),
                )
        case _:
            pass
    if found is not None and owner is not None:
        return found._replace(kinds=found.kinds | owner.kinds - {"copy"})
    path: str | None = stdlib.resolved(call.func, known.names.stdlib)
    return stdlib.awaited_call(call.func, known) or (
        overloads.chosen(f"{AWAIT}{path}", call, known, infer) if path in stdlib.AWAITED_OVERLOADS else None
    )


def _awaited_value(
    value: ast.expr,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    made: Inference | None = infer(value)
    given: str | None = None if made is None else stdlib.awaited_value(made.annotation, known)
    return (
        None
        if made is None or given is None
        else made._replace(annotation=given, reason=f"{made.reason}, awaited")
    )


def library_call(
    call: ast.Call,
    known: Known,
    infer: Callable[[ast.expr], Inference | None],
) -> Inference | None:
    """Infer a call to a standard-library function the tables type (see `constricter.fix.libraries.stdlib`).

    A fixed builtin result, whatever the arguments; the signature its arguments certainly match, for
    one whose overloads or type variables they decide (see `constricter.fix.libraries.overloads`), or
    a text overload's `str` signature, a guess; and `os.environ.get`'s `str | None` (`str` with a
    `str` default), passed positionally. `infer` types an argument.

    Returns:
      The inference, or `None` for any other call, or arguments that don't decide it.

    """
    args: list[ast.expr] = call.args
    name: str | None = stdlib.resolved(call.func, known.names.stdlib)
    reason: str = f"`{name}`'s return type"
    kinds: frozenset[str] = frozenset({_STDLIB})
    if name in stdlib.RETURNS:
        return _any(stdlib.RETURNS[name], known, Inference(stdlib.RETURNS[name], reason, kinds))
    if name is not None and name in stdlib.OVERLOADS:
        return overloads.chosen(name, call, known, infer)
    # `os.environ.get`, decided by its positional arguments' types, worked out only for it.
    if call.keywords or name != stdlib.ENVIRONMENT:
        return None
    parts: list[Inference | None] = [infer(arg) for arg in args]
    if len(args) == 1:
        return Inference(_OPTIONAL_STR, reason, kinds)
    default: Inference | None = parts[1] if len(args) == _WITH_DEFAULT else None
    return Inference(_STR, reason, kinds | default.kinds) if default and default.annotation == _STR else None
