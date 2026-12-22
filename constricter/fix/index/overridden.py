"""The names a checked class's subclasses in any checked file bind: what each may override.

`echoed` types a method's call by the parameter it returns as given; a subclass that defines the
method again (a hook: `_validate_setitem_value`) may return anything. A module sees its own
subclasses; the index sees every checked file's.
"""

from collections.abc import Mapping
from pathlib import Path
from typing import Final

from constricter.fix.index import plain
from constricter.fix.index.modules import Index, Memo, Module, module_at

_DOT: Final = "."


def overridden(catalog: Index, path: Path) -> dict[str, frozenset[str]]:
    """Name what the subclasses in the checked files of each class of the file at `path` bind.

    Through every checked file's class whose line of bases reaches it, its own module's included.

    Returns:
      Each class's, by its name in the file; none for a class nothing checked inherits from, or a
      file `catalog` doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return {}
    under: dict[str, frozenset[str]] = _under(catalog)
    defined: dict[str, str] = {name: f"{target.name}{_DOT}{name}" for name in target.bases}
    return {name: under[path] for name, path in defined.items() if under.get(path)}


def _under(catalog: Index) -> dict[str, frozenset[str]]:
    """Gather what each checked class's subclasses bind, once for the index.

    Returns:
      Each class's, by its dotted path: the union of what every class under it binds in its body.

    """
    memo: Memo | None = catalog.memo
    if memo is not None and memo.under_bound is not None:
        return memo.under_bound
    children: dict[str, set[str]] = {}
    bound: dict[str, frozenset[str]] = {}
    module: Module
    for module in catalog.modules.values():
        if module.installed:
            continue
        name: str
        bases: tuple[str, ...]
        for name, bases in module.bases.items():
            defined: str = f"{module.name}{_DOT}{name}"
            bound[defined] = frozenset(module.bound.get(name, ()))
            base: str
            for base in bases:
                above: str = (
                    f"{module.name}{_DOT}{base}"
                    if base in module.bases
                    else plain.resolved(catalog.modules, module, base)
                )
                children.setdefault(above, set()).add(defined)
    found: dict[str, frozenset[str]] = {
        parent: frozenset[str]().union(*(bound.get(child, frozenset()) for child in _below(parent, children)))
        for parent in children
    }
    if memo is not None:
        memo.under_bound = found
    return found


def _below(parent: str, children: Mapping[str, set[str]]) -> set[str]:
    """Find every class under `parent`, through its children's children (a cycle of bases visited once).

    Returns:
      Their dotted paths.

    """
    seen: set[str] = set()
    waiting: list[str] = list(children.get(parent, ()))
    child: str
    for child in iter(lambda: waiting.pop() if waiting else None, None):
        if child not in seen:
            seen.add(child)
            waiting.extend(children.get(child, ()))
    return seen
