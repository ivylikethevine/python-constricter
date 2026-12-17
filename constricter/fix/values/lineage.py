"""A class variable's type across its class's line: what each class inherits from, and types joined.

A class variable's type is invariant, so the classes above and under one that bind it too take
one type (`joined`), and one a method, property or nested class of theirs shadows is left out
(`unshadowed`). For `constricter.fix.values.classvars` in one module, and
`constricter.fix.index.plain` across them all.
"""

import ast
from collections.abc import Mapping, Sequence
from typing import Final, TypeAlias, cast

from constricter.source.flow import members as union
from constricter.source.words import EVAL

Bases: TypeAlias = Mapping[str, tuple[str, ...]]  # each class's bases as written (see `classvars.bases`)
_ANY_LENGTH: Final = ", ...]"
_NONE: Final = "None"
_TOWER: Final = ("bool", "int", "float", "complex")  # each fits where any after it is declared
_NO_CLASSES: Final = frozenset[str]()
_TUPLE: Final = "tuple"


def ancestors(name: str, found: Bases) -> list[str]:
    """Name every class of `found` that `name` inherits from, however far.

    Returns:
      Them, sorted.

    """
    return sorted(_ancestors(name, found, frozenset({name})))


def _ancestors(name: str, found: Bases, seen: frozenset[str]) -> set[str]:
    """Name every class of `found` that `name` inherits from, however far.

    Returns:
      Them.

    """
    above: set[str] = {base for base in found[name] if base in found and base not in seen}
    base: str
    for base in sorted(above):
        above |= _ancestors(base, found, seen | above)
    return above


def joined(
    typed: Mapping[str, Mapping[str, str]],
    bare: Mapping[str, frozenset[str]],
    found: Bases,
    declared: Mapping[str, Mapping[str, str]],
    reached: frozenset[str] = _NO_CLASSES,
) -> dict[str, dict[str, str]]:
    """Type a variable alike in every class that binds it under another that does, as a checker holds them.

    A class variable's type is invariant: an override of `priority: int` can't be `priority: float`,
    nor one of `name: str | None` a `str`. So each class of `typed` (its variables' types) and `bare`
    (its variables bound to `None`, see `classvars.nulls`), with every class of them above or under
    it that binds the name too (by `found`, each class's bases), takes the one type their values fit: their
    type, if they agree; the widest, if they're numbers (`int`, then `float`); a tuple of any length,
    if they're tuples of one type (`tuple[str, ...]`); with `None`, if one binds it to that. One whose
    values fit no one type, or under a class `declared` annotates the name in, is left as it is, but
    in a class of `reached` (see `unshadowed`), untyped.

    Returns:
      `typed`, each such variable's type joined, those bound to `None` among them.

    """
    out: dict[str, dict[str, str]] = {name: dict(each) for name, each in typed.items()}
    binders: dict[str, list[str]] = {}
    owner: str
    variable: str
    for owner in sorted(typed.keys() | bare.keys()):
        for variable in {*typed.get(owner, {}), *bare.get(owner, ())} if owner in found else ():
            binders.setdefault(variable, []).append(owner)
    above: dict[str, list[str]] = {}
    joins: list[list[str]] = [ancestors(owner, found) for owner, each in found.items() if len(each) > 1]
    owners: list[str]
    for variable, owners in binders.items():
        if len(owners) == 1:
            continue
        for owner in owners:
            if owner not in above:
                above[owner] = ancestors(owner, found)
        group: list[str]
        for group in _groups(owners, above, joins):
            if len(group) > 1 and not any(
                variable in declared.get(base, {})
                for each in group
                for base in above[each]
                if base not in group
            ):
                _join(out, (variable, group), (typed, bare), reached)
    return out


def _join(
    out: dict[str, dict[str, str]],
    line: tuple[str, Sequence[str]],
    values: tuple[Mapping[str, Mapping[str, str]], Mapping[str, frozenset[str]]],
    reached: frozenset[str],
) -> None:
    """Type one variable alike in a group of classes binding it (see `joined`), in `out`.

    `line`: the variable, and the group; `values`: as `joined` takes `typed` and `bare`.
    """
    variable: str
    group: Sequence[str]
    variable, group = line
    atoms: set[str] = {values[0][each][variable] for each in group if variable in values[0].get(each, {})}
    one: str | None = _one(atoms, none=any(variable in values[1].get(each, ()) for each in group))
    each: str
    for each in group if one is not None else ():
        out.setdefault(each, {})[variable] = cast("str", one)
    for each in reached.intersection(group) if one is None else ():
        _ = out.get(each, {}).pop(variable, None)


def _groups(
    owners: Sequence[str],
    above: Mapping[str, Sequence[str]],
    joins: Sequence[Sequence[str]] = (),
) -> list[list[str]]:
    """Split the classes binding a name into those joined by one being above another.

    `above`: every class each one inherits from; `joins`: every class above each class of several
    bases, whose binding of the name a checker holds alike there.

    Returns:
      Each group, sorted.

    """
    group: dict[str, str] = {owner: owner for owner in owners}  # each class's group, by a class in it
    grouped: dict[str, list[str]] = {owner: [owner] for owner in owners}

    def merge(one: str, other: str) -> None:
        kept: str = group[one]
        gone: str = group[other]
        if kept != gone:
            moved: str
            for moved in grouped.pop(gone):
                group[moved] = kept
                grouped[kept].append(moved)

    owner: str
    for owner in owners:
        base: str
        for base in above[owner]:
            if base in group:
                merge(owner, base)
    lines: Sequence[str]
    for lines in joins:
        met: list[str] = [base for base in lines if base in group]
        for base in met[1:]:
            merge(met[0], base)
    return [sorted(each) for each in grouped.values()]


def promoted(annotation: str, held: frozenset[str]) -> bool:
    """Check whether a value's type fits a variable `joined` widened to another type.

    Returns:
      Whether `annotation` is one of the numeric tower's, under one of `held`'s; or a tuple, one of
      `held` the tuple of any length of its element type.

    """
    return (
        annotation in _TOWER
        and any(each in _TOWER and _TOWER.index(each) > _TOWER.index(annotation) for each in held)
    ) or any(each.endswith(_ANY_LENGTH) and _tupled({annotation, each}) == each for each in held)


def _tupled(atoms: set[str]) -> str | None:
    """Write the one tuple type tuples of types `atoms` fit: of any length, of their one element type.

    Returns:
      It (`tuple[str, ...]`), or `None` if one isn't a tuple, or their elements differ.

    """
    elements: set[str] = set()
    atom: str
    for atom in atoms:  # annotations `--fix` wrote: each parses
        node: ast.expr = ast.parse(atom, mode=EVAL).body
        if not (
            isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name) and node.value.id == _TUPLE
        ):
            return None
        parts: list[ast.expr] = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
        if parts[1:] and isinstance(parts[-1], ast.Constant) and parts[-1].value is Ellipsis:
            parts = parts[:-1]
        elements.update(
            ast.unparse(part) for part in parts if not (isinstance(part, ast.Tuple) and not part.elts)
        )
    return f"tuple[{next(iter(elements))}, ...]" if len(elements) == 1 else None


def unshadowed(
    typed: Mapping[str, Mapping[str, str]],
    bare: Mapping[str, frozenset[str]],
    seen: tuple[Mapping[str, frozenset[str]], Bases],
    reached: frozenset[str],
) -> tuple[dict[str, dict[str, str]], dict[str, frozenset[str]]]:
    """Leave out a newly typed class variable that a class above or under it defines.

    A method, a property or a nested class of the name, which an annotation of the variable would make
    an incompatible override. A variable of a class of `reached` (plain only by its decorators' and
    metaclass's being inert, see `classvars.marked`), or one bound to `None` (`bare`, which only
    `joined` types) in any class. `typed` and `bare`: as `joined` takes them; `seen`: what each
    class's body defines (see `classvars.defined`), and each class's bases.

    Returns:
      `typed` and `bare`, without them.

    """
    bound: Mapping[str, frozenset[str]]
    found: Bases
    bound, found = seen
    kept: dict[str, dict[str, str]] = {name: dict(each) for name, each in typed.items()}
    nones: dict[str, frozenset[str]] = dict(bare)
    if not reached and not bare:
        return kept, nones
    under: dict[str, set[str]] = {name: set() for name in found}
    name: str
    for name in found:
        base: str
        for base in ancestors(name, found):
            under[base].add(name)
    dropped: dict[str, set[str]] = {}
    for name in sorted(reached.intersection(typed).union(bare)):
        line: list[str] = [*ancestors(name, found), *under.get(name, ())]
        other: set[str]
        if other := {variable for each in line for variable in bound.get(each, frozenset())}:
            dropped[name] = other
    for name in sorted(dropped):
        if name in reached:
            kept[name] = {
                variable: annotation
                for variable, annotation in kept.get(name, {}).items()
                if variable not in dropped[name]
            }
        if name in nones:
            nones[name] -= dropped[name]
    return kept, nones


def _one(atoms: set[str], *, none: bool) -> str | None:
    """Write the one type values of types `atoms` fit, with `None` if `none`.

    Returns:
      It, or `None` where there's none: no type, or types that aren't one or the numeric tower's.

    """
    one: str
    each: str | None
    if len(atoms) == 1:
        one = next(iter(atoms))
    elif atoms and atoms <= set(_TOWER):
        one = max(atoms, key=_TOWER.index)
    elif (each := _tupled(atoms)) is not None:
        one = each
    else:
        return None
    return one if not none or _NONE in (union(one) or ()) else f"{one} | None"
