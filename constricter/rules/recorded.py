"""What a finished function's scope says its `return`s, `yield`s and stores to `self`'s attributes give.

Recorded for `constricter.fix.values.returned`, which types the function's calls and its class's attributes
from them.
"""

import ast
from typing import TYPE_CHECKING, Final

from constricter.fix.core.known import ImportPlan, Inference
from constricter.fix.values import bodies, entered, fills, stored
from constricter.fix.values.inference import RETURNED, inference
from constricter.fix.values.loops import looped
from constricter.fix.values.targets import iterated
from constricter.rules.narrowed_reads import tested_read
from constricter.rules.scope import Scope, guesses_in
from constricter.source.syntax import FunctionDef, own_nodes
from constricter.source.walked import walk

if TYPE_CHECKING:
    from collections.abc import Mapping

_YIELDS_REASON: Final = "its `yield`s"
_GENERATOR: Final = "collections.abc.Generator"


def returns(scope: Scope, func: FunctionDef, module: ast.Module) -> list[stored.Recorded]:
    """Record a finished function's `return` statements; a generator's one type instead (see `_generator`).

    `module`: the function's, whose `yield`s say which functions to look in for one.

    Returns:
      Each one's value.

    """
    if isinstance(func, ast.FunctionDef) and bodies.is_generator(module, func):
        return _generator(scope, func, bare=entered.is_manager(func))
    return [
        (None, frozenset()) if value is None else _recorded(scope, value) for value in scope.inferred.returns
    ]


def assigned(scope: Scope) -> list[stored.Assigned]:
    """Record a finished function's `self.x = value` assignments, each value as a `return`'s is.

    But a value reading a local bound more than once is unknown: the scope's type for it is its last
    binding's, not what reaches the assignment (`x = None`, `if c: x = 1`, then `self.x = x`).

    Returns:
      Each attribute, and its value's inference and guesses.

    """
    return [
        (attr, (None, frozenset()) if _rebound_in(scope, value) else _recorded(scope, value))
        for attr, value in scope.inferred.assigned
    ]


def used(scope: Scope, func: FunctionDef, module: ast.Module) -> list[stored.Used]:
    """Record a finished method's reads of the attributes its class binds to an empty container.

    Each as `fills.stored` judges it; what one adds is typed as an assigned value is (see `assigned`).

    Returns:
      Each attribute, and what the read adds to it.

    """
    kinds: Mapping[str, str]
    if not (kinds := stored.empties(module, func)):
        return []
    return [
        (attr, _added(scope, use, kinds[attr]) if isinstance(use, fills.Fill) else (() if use else None))
        for attr, use in fills.stored(func.body, kinds)
    ]


def _added(scope: Scope, use: fills.Fill, kind: str) -> stored.Added:
    """Record what one fill of an empty container's attribute adds to it.

    Returns:
      Each part's inference and guesses (a `dict`'s key and value, any other's element).

    """
    values: list[ast.expr] = (
        iterated(use.value) if use.spread else [part for part in (use.key, use.value) if part is not None]
    )
    if any(_rebound_in(scope, value) for value in values):
        return ((None, frozenset()),)
    origins: frozenset[str] = guesses_in(scope, values)[1]
    return tuple(
        (part, origins) for part in fills.added(use, kind, scope.settings.known, scope.inferred.types)
    )


def _recorded(scope: Scope, value: ast.expr) -> stored.Recorded:
    """Record a value as its finished function's scope sees it.

    A read the tests around it narrow is what they leave of its union, as a binding of it would be
    (`self.index = index` after `if not isinstance(index, Index): raise`, an `Index`).

    Returns:
      Its inference (`None` for an unknown value), and what that rests on if it's a guess.

    """
    found: Inference | None
    if (found := inference(value, scope.settings.known, scope.inferred.types)) is not None:
        found = tested_read(scope, value, found) or found
    # What it rests on counts only for a typed value (see `returned`).
    return found, frozenset() if found is None else guesses_in(scope, [value])[1]


def _generator(scope: Scope, func: ast.FunctionDef, *, bare: bool = False) -> list[stored.Recorded]:
    """Record what calling a generator function gives, if its `yield`s decide it.

    Each a statement of its own (nothing is sent in), all of one type `T`, and no `return` of a
    value: a `Generator[T, None, None]`, named as the module can; `bare`: `T` itself, what `with`
    gives of one `@contextmanager` makes a manager.

    Returns:
      That type, as a lone `return`'s value; or nothing.

    """
    nodes: list[ast.AST] = list(own_nodes(func.body))
    statements: set[int] = {id(node.value) for node in nodes if isinstance(node, ast.Expr)}
    yields: list[ast.Yield | ast.YieldFrom] = [
        node for node in nodes if isinstance(node, ast.Yield | ast.YieldFrom)
    ]
    if any(value is not None for value in scope.inferred.returns) or any(
        id(node) not in statements for node in yields
    ):
        return []
    found: list[stored.Recorded] = [_yielded(scope, node) for node in yields]
    types: set[str | None] = {None if part is None else part.annotation for part, _ in found}
    element: str | None = next(iter(types)) if len(types) == 1 else None
    plan: ImportPlan | None = scope.settings.known.names.plan
    spelled: str | None = None
    if not bare and plan is not None and element is not None:
        spelled = plan.spell(_GENERATOR)
    if element is None or not (bare or spelled):
        return []
    text: str = element if bare else f"{spelled}[{element}, None, None]"
    typed: Inference = Inference(text, _YIELDS_REASON, frozenset({RETURNED}))
    return [(typed, frozenset[str]().union(*(origins for _, origins in found)))]


def _yielded(scope: Scope, node: ast.Yield | ast.YieldFrom) -> stored.Recorded:
    """Record what one `yield` gives: its value, or (`yield from`) each element of it.

    Unknown for a bare `yield`, and a value reading a local bound more than once (see `assigned`).

    Returns:
      Its inference, and what that rests on if it's a guess.

    """
    value: ast.expr | None = node.value
    if value is None or _rebound_in(scope, value):
        return None, frozenset()
    if isinstance(node, ast.Yield):
        return _recorded(scope, value)
    found: Inference | None = looped(value, scope.settings.known, scope.inferred.types, inference)
    return found, frozenset() if found is None else guesses_in(scope, iterated(value))[1]


def _rebound_in(scope: Scope, value: ast.expr) -> bool:
    """Check whether `value` reads a local of `scope` bound more than once.

    Returns:
      Whether it does.

    """
    return any(
        isinstance(node, ast.Name) and node.id in scope.flow and len(scope.flow[node.id].bindings) > 1
        for node in walk(value)
    )
