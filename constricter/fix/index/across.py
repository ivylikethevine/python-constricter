"""What a checked file knows from the other checked files: `outside`, read from the index.

Each file is checked knowing what the files it imports declare and return, the hints a type
checker gave it, and what the index's other readers say of the names it imports (see `Outside`).
"""

import re
from collections.abc import Mapping
from dataclasses import replace
from pathlib import Path
from typing import TYPE_CHECKING, Final, TypeAlias

from constricter.fix.core.known import Guarded, Hints, Origin, Outside, Passed, Returns
from constricter.fix.index import (
    awaits,
    beyond,
    callers,
    classmembers,
    consistent,
    crossed,
    custom_queries,
    decorated,
    fixtures,
    linked,
    loose,
    managed,
    offers,
    overridden,
    own_methods,
    own_types,
    plain,
    project,
    publics,
    sides,
    taken,
    tuples,
)
from constricter.fix.index.modules import DECLARED, module_at
from constricter.fix.index.spelling import canonical_origin
from constricter.fix.index.stubs import stubbed
from constricter.fix.values.aliased import FACTORIES
from constricter.fix.values.queries import DJANGO

if TYPE_CHECKING:
    from constricter.fix.core.signatures import ReadSignature


# A dotted name in a type (`trio.SocketListener`): a class spelled through a module.
_DOTTED: Final = re.compile(r"\b[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+")
_QUERY_SET: Final = "QuerySet"
# A file's class-side calls, the names their types need, and those an untyped package's (`sides.calls`)
_Sides: TypeAlias = tuple[dict[str, str], dict[str, Guarded], frozenset[str]]
_QUERY_SET_MODULE: Final = "django.db.models.query"  # where django-stubs declares it, generic
_QUERY_SET_PUBLIC: Final = "django.db.models"  # and the module that re-exports it, as Django's docs import it


def whole(modules: project.Index) -> None:
    """Work out what every file's `outside` asks of the index as a whole, ahead of the first.

    The modules calling each one's open functions, the names the files annotate alike, and what
    each class's subclasses bind (see `Memo`): a tenth of a second each on the standard library,
    which a worker's first file would wait on, and those that follow it in the order with it.
    """
    _ = callers.calling(modules)
    _ = consistent.agreed(modules)
    _ = overridden.under(modules)


def outside(modules: project.Index, path: Path, hinted: Mapping[Path, tuple[Hints, ...]]) -> Outside:
    """Find what's known of a file from outside it: what it imports from the others, and its hints.

    Returns:
      It.

    """
    seeded: dict[str, Guarded] = {}
    seeds: dict[str, Passed] = fixtures.visible(modules, path, seeded)
    named: dict[str, Passed] = consistent.visible(modules, path, seeded)
    imported: project.Imported = crossed.imported(
        modules,
        path,
        (seeded, fixtures.attributes({**named, **seeds})),
    )
    # Its calls to other modules' class-side methods, and those that are an untyped package's.
    side: _Sides = sides.calls(modules, path, imported.guarded)
    guarded: dict[str, Guarded] = side[1]
    # Before the installed classes it names are read: a query set passed binds a parameter by it.
    _query_set(modules, path, imported.frameworks, guarded)
    methods: stubbed.Methods = stubbed.methods(modules, path, guarded)
    hints: tuple[Hints, ...] = offers.vetted(modules, path, hinted.get(path, ()))
    # What only a hint can name: the classes the file imports for type checking alone.
    own: offers.Own = offers.own(modules, path) if hints else offers.Own()
    lineage: own_types.Lineages = own_types.lineages(modules, path, guarded, methods.lineage)
    overloaded: dict[str, tuple[ReadSignature, ...]] = {
        **stubbed.overloaded(modules, path, guarded),
        **methods.signatures,
        **own_methods.overloaded(modules, path, guarded),
    }
    found: Outside = Outside(
        calls={
            **imported.calls,
            **{call: each for call, each in side[0].items() if call not in side[2]},
            **decorated.own(modules, path),
        },
        hints=hints,
        type_vars=project.type_vars(modules, path),
        defaulted=project.defaulted(modules, path),
        class_aliases=project.class_aliases(modules, path),
        returned=_returned(modules, path, imported.returned, side),
        guarded=guarded,
        generics=imported.generics | own.generics,
        defaulted_generics=imported.defaulted_generics,
        generic=dict(imported.generic),
        descriptors=dict(imported.descriptors),
        frameworks=dict(imported.frameworks),
        queries=custom_queries.queries(modules, path, imported.frameworks, guarded),
        installed_generics=imported.installed_generics,
        callees=callers.callees(modules, path),
        resumable=_resumable(modules, path),
        rechecked=_rechecked(modules, path),
        parameters=callers.own_parameters(modules, path),
        overloaded=overloaded,
        installed_classes=stubbed.classes(modules, path),
        read_members=classmembers.member_names(modules, path),
        whole_members=classmembers.whole_members(modules, path),
        installed_parameters=methods.parameters,
        installed_lineage=lineage,
        written=lineage.written(),
        installed_aliases=methods.aliases,
        checking=own.guarded,
        plain=plain.classes(modules, path),
        members={**imported.members, **plain.members(modules, path)},
        same=linked.same(modules, path, {**offers.imported(path, hints), **guarded}),
        partial=imported.partial,
        tuples=tuples.fields(modules, path, guarded),
        fixtures=seeds,
        named=named,
        beyond=beyond.library_bases(modules, path),
        owners=beyond.owners(modules, path),
        awaits=awaits.calls(modules, path, guarded),
        values=linked.values(modules, path),
        untyped=linked.untyped(modules, path),
        unseen=beyond.unseen(modules, path),
        unions=tuples.unions(modules, path, guarded),
        managers=managed.calls(modules, path, guarded),
        vouched=decorated.vouched(modules, path),
        takers=taken.calls(modules, path, guarded),
        emptied=beyond.emptied(modules, path),
        factories=factories(modules, path),
        overridden=overridden.overridden(modules, path),
    )
    # With those of the classes the types above import for type checking (an overloaded method's
    # return, an awaited call's, an item's): read last, as each of them adds to `guarded`.
    found = replace(found, classes=crossed.guarded_classes(modules, path, imported, guarded, _spelled(found)))
    # The private classes those types name, each by its public base, whose import joins `guarded`.
    found = replace(found, publics=publics.publics(modules, path, guarded))
    # Last, `guarded` whole: which of the classes it can name are under which.
    return replace(found, class_under=classmembers.under(modules, path, guarded, _classes(found)))


def _returned(modules: project.Index, path: Path, functions: Returns, side: _Sides) -> Returns:
    """Find the returns of the unannotated functions and methods the file at `path` calls.

    `functions`: its imported functions' (see `loose.returned`); `side`: its class-side calls (see
    `sides.calls`), whose untyped packages' ones are added, each a guess (`declared`).

    Returns:
      Them.

    """
    imported: Returns = loose.returned(modules, path, side[1], functions)
    found: Returns = awaits.returned(modules, path, side[1], imported)
    if not side[2]:
        return found
    return found._replace(
        calls={**found.calls, **{call: side[0][call] for call in side[2]}},
        guesses={**found.guesses, **dict.fromkeys(side[2], DECLARED)},
    )


def _classes(found: Outside) -> frozenset[str]:
    """Name the classes found of a file from outside it that `fix.values.reads` matches a parameter to.

    Returns:
      Them, as the file spells each: those it takes a typed member of, and those it reads any of.

    """
    typed: frozenset[str] = (
        frozenset()
        if found.classes is None
        else frozenset(found.classes.attributes) | frozenset(found.classes.methods)
    )
    return typed | frozenset(found.read_members)


def _spelled(found: Outside) -> frozenset[str]:
    """Find the dotted names in the types found of a file from outside it: `trio.SocketListener`.

    Returns:
      Them.

    """
    types: list[str] = [
        *found.calls.values(),
        *found.awaits.values(),
        *found.tuples.values(),
        *found.unions.values(),
        *found.returned.calls.values(),
    ]
    return frozenset(match.group() for each in types for match in _DOTTED.finditer(each))


def factories(modules: project.Index, path: Path) -> frozenset[str]:
    """Find the names the file at `path` imports that are a type's factory where they're defined.

    `TypeVarTuple` as sqlalchemy's `util.typing` re-exports it from `typing_extensions`, followed
    there (`canonical_origin`): what it binds can't be annotated (see `aliased.factory`).

    Returns:
      Them, as the file binds them; none for a file `modules` doesn't have.

    """
    target: project.Module | None
    if (target := module_at(modules, path)) is None:
        return frozenset()
    found: set[str] = set()
    local: str
    origin: Origin
    for local, origin in {**target.guarded, **target.names}.items():
        where: Origin = canonical_origin(modules.modules, origin)
        if where[1] is not None and f"{where[0]}.{where[1]}" in FACTORIES:
            found.add(local)
    return frozenset(found)


def _query_set(
    modules: project.Index,
    path: Path,
    frameworks: Mapping[str, str],
    guarded: dict[str, Guarded],
) -> None:
    """Offer Django's `QuerySet` to the file at `path` to import for type checking, where it's generic.

    A file naming a Django model, which doesn't bind `QuerySet` itself, with django-stubs installed
    (`django.db.models.query`'s `QuerySet` declares its type parameters): `Book.objects.filter(...)`
    is a `QuerySet[Book]` there, as a type checker reads it (see `queries.chained`).
    """
    target: project.Module | None = module_at(modules, path)
    if (
        target is None
        or DJANGO not in frameworks.values()
        or _QUERY_SET in target.names
        or _QUERY_SET in guarded
        or not _generic_query_set(modules)
    ):
        return
    guarded[_QUERY_SET] = Guarded(
        (_QUERY_SET_PUBLIC, _QUERY_SET),
        f"from {_QUERY_SET_PUBLIC} import {_QUERY_SET}",
    )


def _generic_query_set(modules: project.Index) -> bool:
    """Check whether the installed Django declares `QuerySet` generic: django-stubs' does.

    Returns:
      Whether it does.

    """
    defining: project.Module | None = modules.modules.get(_QUERY_SET_MODULE)
    return (
        defining is not None
        and defining.installed
        and not defining.untyped
        and _QUERY_SET in defining.generics
    )


def _resumable(modules: project.Index, path: Path) -> bool:
    """Check whether the file at `path`'s check is to be kept for a resume (see `callers.calling`).

    Returns:
      Whether a checked file calls one of its open functions; yes for a file `modules` doesn't have.

    """
    target: project.Module | None = module_at(modules, path)
    return target is None or target.name in callers.calling(modules)


def _rechecked(modules: project.Index, path: Path) -> bool:
    """Check whether the file at `path` may be checked again knowing others' returns anew (`Index.rechecked`).

    Returns:
      Whether it may.

    """
    if not modules.rechecked:
        return False
    target: project.Module | None = module_at(modules, path)
    return target is not None and target.name in modules.rechecked
