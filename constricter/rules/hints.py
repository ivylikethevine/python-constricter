"""`--infer-with` in a scope: a binding typed by the type checkers' hints for it, where usable."""

import ast
import re
from typing import TYPE_CHECKING, Final

from constricter.fix.core.known import Hints, Inference
from constricter.fix.values import hinted
from constricter.fix.values.doubts import Facts, bare, narrowing, none_tested, says_self, undeclared
from constricter.fix.values.inference import foreign_compared
from constricter.rules.scoped import Reading
from constricter.source.annotations import is_composite
from constricter.source.flow import members

if TYPE_CHECKING:
    from constricter.source.syntax import FunctionDef

_NONE: Final = "None"
_BOOL: Final = "bool"
_SELF_WORD: Final = re.compile(r"\bSelf\b")  # `Self` in an annotation, `typing.Self` too


def hint(scope: Reading, target: ast.Name, value: ast.expr | None = None) -> Inference | None:
    """Type `target` by the type checkers' hints for it (`--infer-with`): the first the file can use.

    `value`: what a plain assignment binds it to. One hinted `TypeAlias` is declared an alias,
    in a module body, where it's written as a type made of others (not a bare class's alias,
    which declared one loses the class's type parameters). Where a later checker's usable hint
    gives the same type, the fix rests on their agreement too (`hinted.AGREED`), a set of its own.
    Where any checker's hint holds a flag's one value beside other types (`hinted.flagged`), no
    checker's hint types it.

    Returns:
      The inference (a guess), or `None`.

    """
    where: tuple[int, int] = (target.lineno, target.end_col_offset or 0)
    composite: bool = value is not None and scope.kind.function is None and is_composite(value)
    hints: tuple[Hints, ...] = scope.settings.hints
    flag: bool = any(each.kind == hinted.KIND and hinted.flagged(each.types.get(where, "")) for each in hints)
    place: int
    found: Hints
    for place, found in enumerate(hints):
        if flag and found.kind == hinted.KIND:
            continue
        # Not used at all where not offered: what follows from it would rest on it unseen.
        text: str | None = (
            found.types.get(where) if scope.settings.checks.fixes.allows(frozenset({found.kind})) else None
        )
        typed: str | None
        if text == hinted.ALIAS:
            if composite and (typed := hinted.type_alias(scope.settings.known, target.lineno)) is not None:
                return hinted.inference(typed, found)
            continue
        if text is None or (typed := _usable(scope, target, value, found, text)) is None:
            continue
        agreeing: int = 1
        other: Hints
        said: str | None
        for other in hints[place + 1 :] if _agreeable(scope, found) else ():
            said = other.types.get(where) if other.kind == hinted.KIND else None
            agreeing += said is not None and _usable(scope, target, value, other, said) == typed
        return hinted.inference(typed, found, agreeing)
    return None


def _agreeable(scope: Reading, found: Hints) -> bool:  # a checker's hint, where its agreement is offered
    return found.kind == hinted.KIND and scope.settings.checks.fixes.allows(frozenset({hinted.AGREED}))


def _usable(scope: Reading, target: ast.Name, value: ast.expr | None, found: Hints, text: str) -> str | None:
    """Write a checker's hint `text` for `target` as the file can use it (see `hint`).

    Returns:
      The annotation, `None` added where the function tests for it; `None` where it can't be used.

    """
    where: tuple[int, int] = (target.lineno, target.end_col_offset or 0)
    typed: str | None = hinted.hinted(
        text,
        scope.settings.known,
        hinted.Site(
            scope.settings.checks.nesting,
            # A module body's annotation is evaluated there: only what's bound before it.
            target.lineno if scope.kind.function is None else None,
            isinstance(value, ast.BinOp),
        ),
        found.offered.get(where),
    )
    if typed is None:
        return None
    typed = _optional(scope, target.id, typed)
    if (
        # A generic class a checker prints bare has arguments it doesn't know.
        bare(typed, scope.settings.facts.generics)
        or hinted.renames(target.id, typed, local=scope.kind.function is not None)
        or _undeclared(scope, typed)
        or _misread(scope, target.id, typed)
        or _foreign_bool(scope, value, typed)
    ):
        return None
    return typed


def _foreign_bool(scope: Reading, value: ast.expr | None, annotation: str) -> bool:
    """Check whether a `bool` hint is for a comparison of another class's value (see `foreign_compared`).

    A numpy value's comparison, printed `bool`, is a `numpy.bool` to mypy.

    Returns:
      Whether it is.

    """
    return (
        annotation == _BOOL
        and value is not None
        and foreign_compared(value, scope.settings.known, scope.inferred.types)
    )


def _optional(scope: Reading, name: str, annotation: str) -> str:
    """Add `None` to a hint for a name this scope's function compares with `None`, if it lacks one.

    The hint is the first value's type as the checker reads it; a test for `None` says the author
    expects one (`rec = fairy.record`, hinted `Record`, then `if rec is not None`), and the
    package's own checker may read the value as `Record | None`.

    Returns:
      The annotation, `None` added where the test says so.

    """
    function: FunctionDef | None
    if (function := scope.kind.function) is None or name not in none_tested(function):
        return annotation
    return annotation if _NONE in (members(annotation) or ()) else f"{annotation} | {_NONE}"


def _misread(scope: Reading, name: str, annotation: str) -> bool:
    """Check whether a hint is one this scope's function reads otherwise than declared.

    A union for a name it never tests: used as it is, it's taken for one of its members
    (`opt.cb`, hinted `Option | None`), which the union declared would make an error; tested
    (`if opt is None`), a checker narrows it. And any hint for a name it returns where its
    signature says `Self`: the checker hints the class, which isn't `Self`. And a hint naming
    `Self` where its signature doesn't: pyrefly takes `self` for `Self` everywhere
    (`type(self)(...)`, `self[mask]`), mypy only there, and for its class elsewhere.

    Returns:
      Whether it is.

    """
    function: FunctionDef | None
    if (function := scope.kind.function) is None:
        return False
    if _SELF_WORD.search(annotation) is not None and not says_self(function):
        return True
    if len(scope.inferred.members(annotation)) > 1:  # an alias of a union is one
        return name not in narrowing(function)
    return says_self(function) and any(
        isinstance(node.value, ast.Name) and node.value.id == name
        for node in ast.walk(function)
        if isinstance(node, ast.Return)
    )


def _undeclared(scope: Reading, annotation: str) -> bool:
    """Check whether a hint names a type variable this scope's function doesn't declare.

    See `undeclared`.

    Returns:
      Whether it does.

    """
    facts: Facts = scope.settings.facts
    function: FunctionDef | None = scope.kind.function
    owner: str | None = None if function is None else scope.settings.owners.get(id(function))
    return undeclared(annotation, function, facts.type_vars, facts.bound.get(owner or "", frozenset()))
