"""A read in a scope that the tests around it narrow: typed by what they leave of its union."""

import ast
from typing import TYPE_CHECKING, Final

from constricter.fix.core.known import Inference
from constricter.fix.values.inference import inference
from constricter.fix.values.narrowed import checked_to, narrowed_to, read_narrowed
from constricter.rules.scoped import Reading
from constricter.source.flow import members

if TYPE_CHECKING:
    from collections.abc import Mapping

    from constricter.source.syntax import FunctionDef

TESTED: Final = "tested"  # the fix kind of a read a test around it narrows
_READS: Final = (ast.Name, ast.Attribute, ast.Subscript)  # a read of a value a type checker may narrow


def tested_read(scope: Reading, value: ast.expr, found: Inference) -> Inference | None:
    """Type a read the tests around it narrow, as a binding of it would be (see `narrowed_read`).

    Returns:
      The inference, or `None` where no test narrows it, or one narrows it otherwise.

    """
    named: Inference = found._replace(
        annotation=scope.inferred.unions.get(found.annotation, found.annotation),
    )
    return narrowed_read(scope, value, named, value.lineno)


def narrowed_read(scope: Reading, value: ast.expr, named: Inference, line: int) -> Inference | None:
    """Type a read the tests around it narrow by what they leave of its union.

    `conn = self.conn` after `if self.conn is None: return` is a `Conn`, of a `Conn | None`;
    in `if isinstance(x, int):`, `y = x` is an `int`, of an `int | str`. Only a name's or an
    attribute's read in a function (see `narrowed.narrowed_to`).

    Returns:
      The inference, or `None` where no test narrows it, or one narrows it otherwise.

    """
    function: FunctionDef | None = scope.kind.function
    if function is None or not isinstance(value, ast.Name | ast.Attribute):
        return None
    text: str = ast.unparse(value)
    union: frozenset[str] = members(named.annotation) or frozenset()
    if not union or not read_narrowed(scope.settings.facts.narrowed, text, line, union=len(union) > 1):
        return None
    written: str = named.annotation
    ordered: list[str] = sorted(union, key=lambda m: (written.find(m) < 0, written.find(m), m))
    left: list[str] | None = narrowed_to(scope.settings.facts.narrowed, text, line, ordered, function)
    if left is None or len(left) == len(ordered):
        return None
    return Inference(
        " | ".join(left),
        f"{named.reason}, narrowed by the test around it",
        named.kinds | {TESTED},
        named.reads,
    )


def takes_narrowed(scope: Reading, value: ast.expr, fix: Inference, line: int) -> bool:
    """Check whether a fix takes its type from a read narrowed at `line`: `deepcopy(x)`, in `if x:`.

    Or holds one in a display (`[x]`, `[self.x]`, there): its elements are the narrowed type's. Or
    calls a method of one a check narrows that returns the receiver's own type (`node.copy()`,
    a `Self`, in `if isinstance(node, Reference):`): it returns the narrowed one.

    Returns:
      Whether it does: the read has another type there than it's declared.

    """
    types: Mapping[str, str] = scope.inferred.types
    held: list[str] = [
        ast.unparse(element)
        for element in (value.elts if isinstance(value, ast.List | ast.Set | ast.Tuple) else ())
        if isinstance(element, _READS)
    ]
    receiver: ast.expr | None = (
        value.func.value if isinstance(value, ast.Call) and isinstance(value.func, ast.Attribute) else None
    )
    to: frozenset[str] | None = (
        checked_to(scope.settings.facts.narrowed, ast.unparse(receiver), line)
        if isinstance(receiver, _READS)
        else None
    )
    typed: Inference | None = (
        None
        if receiver is None or to is None or to == frozenset({fix.annotation})
        else inference(receiver, scope.settings.known, types)
    )
    if typed is not None and typed.annotation == fix.annotation:
        return True
    return any(
        read_narrowed(
            scope.settings.facts.narrowed,
            read,
            line,
            union=len(scope.inferred.members(types.get(read, ""))) > 1,
        )
        for read in (*fix.reads, *held)
    )
