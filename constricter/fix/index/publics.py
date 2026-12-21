"""An installed package's private class a file can't write, by its nearest public base.

A stub package may declare a method returning a class it keeps to itself: django-stubs' `Client.get`
returns `_MonkeyPatchedWSGIResponse`, declared for type checking alone. A file can't import it, so
the call has no type to write; the nearest base the package makes public (`HttpResponseBase`) can
be written instead, where the name it's bound to reads nothing of it that the base lacks (see
`Scope.placed`).
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Final

from constricter.fix.core.known import Guarded, Public
from constricter.fix.index import plain
from constricter.fix.index.modules import Index, Module, module_at
from constricter.fix.index.spelling import spelled_in
from constricter.fix.index.stubs.atoms import private_name

_DOT: Final = "."
_DUNDER: Final = "__"
_HOPS: Final = 4  # private classes on the way to a public one: few stubs stack more


def publics(catalog: Index, path: Path, guarded: dict[str, Guarded]) -> dict[str, Public]:
    """Find the private classes the file at `path` would import for its types, each with its public base.

    Those `guarded` names (see `Guarded`) that an installed package declaring its types defines
    under a private name (`django.test.client._MonkeyPatchedWSGIResponse`), each by single bases
    through such classes to the first public one, in a public module and not generic; the base's
    import is added to `guarded`.

    Returns:
      Each one's public base as the file writes it, and what the private classes bind, by the name
      the file would write the private class with; nothing for a file `catalog` doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return {}
    found: dict[str, Public] = {}
    name: str
    each: Guarded
    for name, each in list(guarded.items()):
        public: Public | None
        if each.origin[1] is not None and (
            public := _public(catalog.modules, target, f"{each.origin[0]}{_DOT}{each.origin[1]}", guarded)
        ):
            found[name] = public
    return found


def _public(
    modules: Mapping[str, Module],
    target: Module,
    defined: str,
    guarded: dict[str, Guarded],
) -> Public | None:
    """Follow a private class (`defined`: its dotted path) up its single bases to a public one.

    Returns:
      Its public base, as `target` writes it (its import added to `guarded`), and what the private
      classes bind; `None` for a class that isn't such a private one, or whose line ends at none
      the file can write.

    """
    hidden: set[str] = set()
    hop: int
    for hop in range(_HOPS):
        where: str
        name: str
        where, _, name = defined.rpartition(_DOT)
        module: Module | None = modules.get(where)
        if module is None or not module.installed or module.untyped or name in module.generics:
            return None
        if not _private(name):  # the first public class, in a public module: the base
            written: str | None = (
                None
                if not hop or private_name(where)
                else spelled_in(modules, (target, module), name, guarded)
            )
            return None if written is None else Public(written, frozenset(hidden))
        bases: tuple[str, ...] = (
            module.bases.get(name, ())
            if module.declared is None or name not in module.declared.classes
            else module.declared.classes[name].bases
        )
        if name not in module.bound or len(bases) != 1:
            return None
        hidden.update(module.bound[name])
        defined = plain.resolved(modules, module, bases[0])
    return None


def _private(name: str) -> bool:
    """Check whether a class's name keeps it to its module: one underscore before it, not a dunder's two.

    Returns:
      Whether it does.

    """
    return name.startswith("_") and not name.startswith(_DUNDER)
