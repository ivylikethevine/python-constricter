"""What a file's Django models' custom managers and query sets give, by their methods.

`Book.objects.public()`, where `Book`'s `objects` is made from a checked class (`BookQuerySet`,
`.as_manager()`), is what `public` returns (see `constricter.fix.values.query_methods`): by its
body, or its declared return, which the file writes as it can (`spelling.spelled_in`). The
manager's classes are followed through the checked files, with their checked bases' methods, and a
model that binds no manager takes its checked base's (an abstract model's).
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Final, TypeAlias

from constricter.fix.core.known import Guarded
from constricter.fix.index import plain, project, spelling
from constricter.fix.index.modules import Index, Module, module_at
from constricter.fix.values import classvars
from constricter.fix.values.queries import DJANGO
from constricter.fix.values.query_methods import DECLARED

_DOT: Final = "."
_Gives: TypeAlias = dict[str, tuple[Module, str]]  # each method's, with the module that writes it


def queries(
    catalog: Index,
    path: Path,
    frameworks: Mapping[str, str],
    guarded: dict[str, Guarded],
) -> dict[str, dict[str, str]]:
    """Find what each custom method of the Django models the file at `path` names gives.

    `frameworks`: its classes and those it names that are a framework's models, as it spells them;
    `guarded`: where a declared return's names to import for type checking are recorded.

    Returns:
      Each model's, as the file spells it: each method with what it gives, the model as `{}`; none
      for a model with no custom manager the checked files define, or a file `catalog` doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return {}
    found: dict[str, dict[str, str]] = {}
    key: str
    made: str
    for key, made in frameworks.items():
        defined: tuple[Module, str] | None = (
            _defined(catalog.modules, target, key) if made == DJANGO else None
        )
        gives: _Gives = {} if defined is None else _model(catalog.modules, defined, project.HOPS)
        written: dict[str, str]
        if written := _written(catalog.modules, target, gives, guarded):
            found[key] = written
    return found


def _written(
    modules: Mapping[str, Module],
    target: Module,
    gives: _Gives,
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Write what each method gives as `target` can: a declared return through its imports.

    Returns:
      Each method's that can be written.

    """
    written: dict[str, str] = {}
    method: str
    module: Module
    text: str
    for method, (module, text) in gives.items():
        spelled: str | None = (
            spelling.spelled_in(modules, (target, module), text.removeprefix(DECLARED), guarded)
            if text.startswith(DECLARED)
            else text
        )
        if spelled is not None:
            written[method] = spelled
    return written


def _defined(modules: Mapping[str, Module], module: Module, written: str) -> tuple[Module, str] | None:
    """Find the checked class a name or dotted path written in `module` is.

    Returns:
      Its module and name, or `None` for an installed package's, or one not found.

    """
    if written in module.bases:
        return module, written
    path: str = plain.resolved(modules, module, written)
    where: str
    name: str
    where, _, name = path.rpartition(_DOT)
    defined: tuple[Module, str] | None = project.definition(modules, (where, name), project.CLASS)
    return None if defined is None or defined[0].installed else defined


def _model(modules: Mapping[str, Module], defined: tuple[Module, str], hops: int) -> _Gives:
    """Read what a model's manager's methods give: its own `objects`, else its checked bases'.

    Returns:
      Each method's.

    """
    module: Module
    name: str
    module, name = defined
    if name in module.managed_by:
        gives: _Gives = {}
        written: str
        for written in module.managed_by[name]:
            made: tuple[Module, str] | None
            if (made := _defined(modules, module, written)) is not None:
                gives.update(_class(modules, made, hops))
        return gives
    base: str
    for base in module.bases.get(name, ()) if hops > 0 else ():
        above: tuple[Module, str] | None
        found: _Gives
        if (
            base != classvars.SPECIAL
            and (above := _defined(modules, module, base)) is not None
            and (found := _model(modules, above, hops - 1))
        ):
            return found
    return {}


def _class(modules: Mapping[str, Module], defined: tuple[Module, str], hops: int) -> _Gives:
    """Read what a manager's or query set's methods give: its checked bases', then its own over theirs.

    Returns:
      Each method's.

    """
    module: Module
    name: str
    module, name = defined
    gives: _Gives = {}
    base: str
    for base in reversed(module.bases.get(name, ()) if hops > 0 else ()):
        above: tuple[Module, str] | None
        if base != classvars.SPECIAL and (above := _defined(modules, module, base)) is not None:
            gives.update(_class(modules, above, hops - 1))
    own: Mapping[str, str] = module.query_methods.get(name, {})
    # A method the class defines again, which gives nothing read, hides its base's.
    kept: _Gives = {
        method: each for method, each in gives.items() if method not in module.bound.get(name, ())
    }
    return kept | {method: (module, text) for method, text in own.items()}
