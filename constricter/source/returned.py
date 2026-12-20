"""The declared returns of the plain functions directly in a body, for `--fix` to type their calls."""

import ast
from collections import Counter
from collections.abc import Iterator, Mapping, Sequence
from typing import Final, NamedTuple

from constricter.source.annotations import is_vague, node_name, words
from constricter.source.decorators import spelled
from constricter.source.usable import OVERLOADS, agreed, usable_return
from constricter.source.words import EVAL

UNDECORATED: Final[frozenset[str]] = frozenset()  # no decorators: a plain function or method
NO_NAMES: Final[frozenset[str]] = frozenset()
_ACCESSORS: Final = frozenset({"setter", "deleter"})  # `@name.setter`: the same property, not a redefinition


class Reading(NamedTuple):
    """What a function's declared return is read against: the module's `type_vars` and its `own` classes.

    A return naming one of the type variables is left out; a generic's name that's one of its own
    classes isn't vague (see `syntax.own_classes`).
    """

    type_vars: frozenset[str]
    own: frozenset[str] = NO_NAMES


def declared_returns(
    body: Sequence[ast.stmt],
    names: Reading,
    *,
    awaited: bool = False,
    decorators: frozenset[str] = UNDECORATED,
    vouched: frozenset[str] | None = UNDECORATED,
) -> dict[str, str]:
    """Find the plain functions (`async` ones if `awaited`) directly in `body` `--fix` can annotate.

    Plain means decorated only as `vouched` spells (`None`: by anything `decorators.spelled`
    reads), and with `decorators`, by exactly one of them too. A property's `@name.setter` or
    `@name.deleter` is the same property, not a redefinition. Not one whose return has a vague
    part (see `vague_returns`).

    Returns:
      Each such function's name, and its return annotation as source text.

    """
    found: dict[str, tuple[str, bool]] = _every_return(
        body,
        names,
        awaited=awaited,
        decorators=decorators,
        vouched=vouched,
    )
    return {name: annotation for name, (annotation, partial) in found.items() if not partial}


def vague_returns(
    body: Sequence[ast.stmt],
    names: Reading,
    *,
    awaited: bool = False,
    decorators: frozenset[str] = UNDECORATED,
    vouched: frozenset[str] | None = UNDECORATED,
) -> dict[str, str]:
    """Find the plain functions directly in `body` whose declared return has a vague part.

    As `declared_returns` finds the others.

    Returns:
      Each such function's name, and its return annotation as source text.

    """
    found: dict[str, tuple[str, bool]] = _every_return(
        body,
        names,
        awaited=awaited,
        decorators=decorators,
        vouched=vouched,
    )
    return {name: annotation for name, (annotation, partial) in found.items() if partial}


def aliased(found: Mapping[str, str], body: Sequence[ast.stmt]) -> dict[str, str]:
    """Add to a class's functions' returns `found` in its `body` the names it binds to them (see `aliases`).

    Returns:
      Them, with each alias's taken from its function's.

    """
    return {**found, **{alias: found[other] for alias, other in aliases(body).items() if other in found}}


def aliases(body: Sequence[ast.stmt]) -> dict[str, str]:
    """Find the names a class body binds to one of its functions (`agg = aggregate`, `__radd__ = __add__`).

    A plain assignment of one name to another, after every `def` of that other, where nothing else
    in the body binds the name: the same function, under a second name.

    Returns:
      Each such name, and the function's.

    """
    bound: Counter[str] = Counter(_bindings(body))
    lines: dict[str, int] = {}
    stmt: ast.stmt
    for stmt in body:
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef):
            lines[stmt.name] = stmt.lineno
    found: dict[str, str] = {}
    name: str
    other: str
    for stmt in body:
        match stmt:
            case ast.Assign(targets=[ast.Name(id=name)], value=ast.Name(id=other)) if (
                bound[name] == 1 and lines.get(other, stmt.lineno) < stmt.lineno
            ):
                found[name] = other
            case _:
                pass
    return found


def _bindings(body: Sequence[ast.stmt]) -> Iterator[str]:
    """Name what each statement directly in a body binds, once a binding.

    Yields:
      Each name.

    """
    stmt: ast.stmt
    targets: list[ast.expr]
    name: str
    for stmt in body:
        match stmt:
            case ast.FunctionDef() | ast.AsyncFunctionDef() | ast.ClassDef():
                yield stmt.name
            case ast.Assign(targets=targets):
                yield from (
                    node.id for target in targets for node in ast.walk(target) if isinstance(node, ast.Name)
                )
            case ast.AnnAssign(target=ast.Name(id=name)) | ast.AugAssign(target=ast.Name(id=name)):
                yield name
            case _:
                pass


def _every_return(
    body: Sequence[ast.stmt],
    names: Reading,
    *,
    awaited: bool,
    decorators: frozenset[str],
    vouched: frozenset[str] | None,
) -> dict[str, tuple[str, bool]]:
    """Read the declared return of each plain function directly in `body` (see `declared_returns`).

    Returns:
      Each one's name, its return annotation as source text, and whether that has a vague
      part.

    """
    defined: dict[str, list[ast.FunctionDef | ast.AsyncFunctionDef]] = {}
    stmt: ast.stmt
    for stmt in body:
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef) and not _accessor(stmt):
            defined.setdefault(stmt.name, []).append(stmt)
    found: dict[str, tuple[str, bool]] = {}
    name: str
    defs: list[ast.FunctionDef | ast.AsyncFunctionDef]
    for name, defs in defined.items():
        declared: tuple[str, bool] | None = usable_return(defs[0]) if len(defs) == 1 else agreed(defs)
        if (
            declared is not None
            and isinstance(defs[-1], ast.AsyncFunctionDef) == awaited
            and _plain(defs[-1], decorators, vouched)
            and all(_plain(each, decorators, vouched, ignored=OVERLOADS) for each in defs[:-1])
        ):
            found[name] = (declared[0], declared[1] and _vague(declared[0], names.own))
    return {name: read for name, read in found.items() if not names.type_vars & set(words(read[0]))}


def _vague(annotation: str, own: frozenset[str]) -> bool:
    """Check a declared return already read as vague again, its module's own classes not generics.

    Returns:
      Whether it's vague still.

    """
    return not own or is_vague(ast.parse(annotation, mode=EVAL).body, own)


def _accessor(func: ast.FunctionDef | ast.AsyncFunctionDef) -> bool:
    """Check whether `func` is a property's setter or deleter (`@name.setter`).

    Returns:
      Whether it is.

    """
    return any(
        isinstance(decorator, ast.Attribute) and decorator.attr in _ACCESSORS
        for decorator in func.decorator_list
    )


def _plain(
    func: ast.FunctionDef | ast.AsyncFunctionDef,
    decorators: frozenset[str],
    vouched: frozenset[str] | None,
    *,
    ignored: frozenset[str] = NO_NAMES,
) -> bool:
    """Check that `func` is decorated as asked, for its declared return to type its calls.

    `ignored`: decorators passed over (an overload's `@overload`).

    Returns:
      Whether it is: decorated by exactly one of `decorators` (if any), and otherwise only as
      `vouched` spells (`None`: by anything spelled).

    """
    listed: list[ast.expr] = [d for d in func.decorator_list if node_name(d) not in ignored]
    others: list[ast.expr] = [d for d in listed if node_name(d) not in decorators]
    spellings: list[str | None] = [spelled(decorator) for decorator in others]
    return (
        len(listed) - len(others) == bool(decorators)
        and None not in spellings
        and (vouched is None or vouched.issuperset(spellings))
    )
