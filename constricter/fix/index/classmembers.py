"""What the classes a file names have: each one's members, and each one's through every base.

For `fix.values.reads`, which matches what a function reads of a parameter to the one class with
all of it, and for `rebound.misread`, which asks whether a class lacks a member.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Final

from constricter.fix.index import plain
from constricter.fix.index.crossed import BUILTIN, OUT, bound_members, resolution, spelled_classes
from constricter.fix.index.modules import Index, Module, module_at
from constricter.fix.values import classvars

_DOT: Final = "."


def member_names(catalog: Index, path: Path) -> dict[str, frozenset[str]]:
    """Name every member of each class the file at `path` names and reads a member of, as it spells the class.

    What the class's body binds (`Module.bound`), typed or not, with its bases' in its own module;
    an installed package's class too. For `fix.values.reads`, which asks what a class has, not what
    type each member is.

    Returns:
      Each such class's members, by its spelling; nothing for a file `catalog` doesn't have.

    """
    found: dict[str, frozenset[str]] = {}
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return found
    key: str
    defined: tuple[Module, str]
    for key, defined in spelled_classes(catalog, target, (target.names, target.attributes), set()):
        names: frozenset[str] = bound_members(defined[0], defined[1], set())
        if names & target.attributes:
            found[key] = names
    return found


def whole_members(catalog: Index, path: Path) -> dict[str, frozenset[str] | None]:
    """Name every member of each class other checked files define that the file at `path` names.

    Through its whole method resolution order (see `whole`), as the file spells the class.

    Returns:
      Each one's members, `None` for one with a base out of sight; nothing for a file `catalog`
      doesn't have.

    """
    target: Module | None = module_at(catalog, path)
    return (
        {}
        if target is None
        else {
            key: whole(catalog.modules, defined)
            for key, defined in spelled_classes(catalog, target, (target.names, target.attributes), set())
        }
    )


def whole(modules: Mapping[str, Module], defined: tuple[Module, str]) -> frozenset[str] | None:
    """Name what a class's body and every class above it bind, through its method resolution order.

    The checked files' classes, the first installed package's class that declares its types (its
    tables hold its own file's bases'), a builtin base's own (`dir(dict)`), and what the bodies of
    an untyped installed package's class and of its bases bind (see `plain.untyped_bodies`), which
    is what a type checker reading the package's code finds on it.

    Returns:
      Them; `None` past any other base out of sight (a computed one, a generic installed class, a
      standard-library class): it may have anything.

    """
    found: set[str] = set()
    sighted: set[str] = set()
    each: str
    for each in resolution(modules, f"{defined[0].name}.{defined[1]}", frozenset()):
        out: str = each.removeprefix(OUT)
        where: str
        name: str
        where, _, name = out.rpartition(_DOT)
        module: Module | None = modules.get(where)
        beyond: frozenset[str] | None
        if each.startswith(BUILTIN):
            found.update(classvars.BUILTIN_BASES[each.removeprefix(BUILTIN)])
        elif each == out and module is not None:
            found.update(module.bound.get(name, ()))
            sighted.add(out)
        elif module is not None and module.installed and out in sighted:
            continue  # a typed installed class, whose tables hold what it takes
        elif (beyond := plain.untyped_bodies(modules, out)) is not None:
            found.update(beyond)
        else:
            return None
    return frozenset(found)
