"""A checked file's functions defined with `@overload`, or returning the class passed (`type[T]`), for calls.

Their signatures are read as an installed package's are (see `constricter.fix.index.stubs.stubbed`), but
for what each returns: a type the calling file writes as it would any other checked file's.
"""

import ast
from typing import Final

from constricter.fix.core.known import SPELLED, Guarded
from constricter.fix.core.signatures import CLASS_BINDS, GENERIC_BINDS, Accepts, ReadSignature
from constricter.fix.index import spelling
from constricter.fix.index.modules import Index, Module
from constricter.fix.index.stubs.declared import Signature
from constricter.fix.libraries.receivers import variables_of
from constricter.source.words import EVAL

_ANY_BINDS: Final = (
    "t"  # `Accepts`' key for a parameter that is a type variable alone, any argument binding it
)
_NO_PATTERN: Final = "None"  # a parameter with no pattern's (see `Accepts`), naming no type variable


def written(module: Module, name: str) -> tuple[Signature, ...]:
    """Find a function's signatures as written: an installed module's, or a checked file's overloads.

    Returns:
      Them.

    """
    return module.signatures[name]


def spelled(
    catalog: Index,
    target: Module,
    defined: tuple[Module, str],
    read: tuple[ReadSignature, ...],
    guarded: dict[str, Guarded] | None,
) -> tuple[ReadSignature, ...]:
    """Write a checked file's overloads' returns as `target` can (see `spelling.spelled_in`).

    Each is the type itself then (`SPELLED`), not a template, but for a type variable alone that a
    parameter binds to the class a call passes (`kind: type[T]) -> T`): a template, the class as the
    call writes it.

    Returns:
      The signatures; none if a return isn't declared, or `target` can't write it (any other type
      variable, a generic class without its arguments, a name it binds otherwise), or for a function
      with one that binds no class (`kind: type[Base]) -> Base`), whose declared return stands.

    """
    if len(read) == 1 and not _templated(read[0]):
        return ()
    found: list[ReadSignature] = []
    names: dict[str, Guarded] = dict(guarded or {})
    signature: Signature
    each: ReadSignature
    for signature, each in zip(defined[0].overloads[defined[1]], read, strict=True):
        if _templated(each):
            found.append(each)
            continue
        text: str | None = (
            None
            if signature.returns is None
            else spelling.spelled_in(
                catalog.modules,
                (target, defined[0]),
                _unquoted(signature.returns),
                names,
            )
        )
        if text is None:
            return ()
        found.append(each._replace(returns=f"{SPELLED}{text}"))
    if guarded is not None:
        guarded.update(names)
    return tuple(found)


def _templated(read: ReadSignature) -> bool:
    """Check whether a signature's return names a type variable a parameter binds, alone or inside a class.

    `kind: type[T]) -> T`, by the class passed; `def unwrap(self, value: T) -> T`, a parameter of it
    alone; `def first(values: list[T]) -> T`, one of it inside a generic class; and as much for a
    return of it inside one (`-> list[T]`): a call's argument binds `T`, as the call writes it.

    Returns:
      Whether it does.

    """
    if read.returns is None:
        return False
    bound: set[str] = set()
    accepts: Accepts | None
    for *_, accepts in read.params:
        if accepts is not None:
            bound.update(name for name in (accepts.get(_ANY_BINDS), accepts.get(CLASS_BINDS)) if name)
            bound.update(variables_of(accepts.get(GENERIC_BINDS) or _NO_PATTERN))
    return not variables_of(read.returns).isdisjoint(bound)


def _unquoted(returns: str) -> str:
    """Read a return written in quotes (`-> "Frame"`) as the type it names.

    Returns:
      Its text; any other return as it is.

    """
    node: ast.expr = ast.parse(returns, mode=EVAL).body
    return node.value if isinstance(node, ast.Constant) and isinstance(node.value, str) else returns
