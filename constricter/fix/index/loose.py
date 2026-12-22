"""What another checked file's unannotated methods return, for the files calling them.

A module's functions' `return`s type their calls in the files importing them (see
`spelling.returned`); its classes' methods' type `self.method()` under a base of another file's, and
a call on an instance of an imported class, the same way: as guesses, since a subclass may
override one. A file is checked after the modules whose classes it names that have such a method
it calls (`needs`).
"""

from collections.abc import Callable, Iterator, Mapping
from pathlib import Path

from constricter.fix.core.known import Guarded, Returns
from constricter.fix.core.signatures import AWAIT
from constricter.fix.index import crossed, spelling
from constricter.fix.index.modules import Index, Module, module_at


def _classes(catalog: Index, target: Module) -> Iterator[tuple[str, tuple[Module, str]]]:
    """Find the classes `target` names whose module has a method it calls that only `return`s could type.

    Yields:
      Each, as it spells it, and the module defining it and its name there.

    """
    called: frozenset[str] = _called(target)  # once: a file may name thousands of classes
    key: str
    defined: tuple[Module, str]
    for key, defined in crossed.spelled_classes(catalog, target, (target.names, target.attributes), set()):
        if defined[0].name != target.name and not defined[0].loose.isdisjoint(called):
            yield key, defined


def _called(target: Module) -> frozenset[str]:
    """Name the methods `target` calls on anything, and (after `AWAIT`) those it awaits a call of.

    Returns:
      Them, as `Module.loose` names a class's.

    """
    return target.method_calls | {name for name in target.attributes if name.startswith(AWAIT)}


def needs(catalog: Index, module: Module) -> set[str]:
    """Find the other modules whose classes' unannotated methods `module` may call.

    Returns:
      Their names.

    """
    return {defined[0].name for _, defined in _classes(catalog, module)}


def returned(
    catalog: Index,
    path: Path,
    guarded: dict[str, Guarded] | None = None,
    functions: Returns | None = None,
) -> Returns:
    """Return, for the file at `path`, what `spelling.returned` does, and the methods it calls too.

    Those of the classes it names, in modules already checked, by each class as it spells it; a
    guessed one's origins as `C.m`. `functions`: `spelling.returned`'s, if it's worked out already.

    Returns:
      Them; `spelling.returned`'s alone for a file `catalog` doesn't have.

    """
    found: Returns = functions or spelling.returned(catalog, path, guarded)
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return found
    guesses: dict[str, frozenset[str]] = dict(found.guesses)
    called: frozenset[str] = _called(target)
    methods: dict[str, dict[str, str]] = _taken(
        catalog,
        target,
        _classes(catalog, target),
        (lambda defined: defined[0].returned.methods.get(defined[1], {}), called),
        (guesses, {} if guarded is None else guarded),
    )
    # An untyped package's classes' declared attributes the file reads (see `installed.as_untyped`).
    attributes: dict[str, dict[str, str]] = _taken(
        catalog,
        target,
        _attributed(catalog, target),
        (lambda defined: defined[0].returned.attributes.get(defined[1], {}), target.attributes),
        (guesses, {} if guarded is None else guarded),
    )
    if not (methods or attributes):
        return found
    return found._replace(guesses=guesses, methods=methods, attributes=attributes)


def _taken(
    catalog: Index,
    target: Module,
    classes: Iterator[tuple[str, tuple[Module, str]]],
    asked: tuple[Callable[[tuple[Module, str]], Mapping[str, str]], frozenset[str]],
    into: tuple[dict[str, frozenset[str]], dict[str, Guarded]],
) -> dict[str, dict[str, str]]:
    """Take what `target` uses of each of `classes`' table `asked` (its methods' returns, its attributes).

    `asked`: the table's reader, and the names `target` uses; `into`: the guesses, which each kept
    one's origins join (as `C.m`, the class as `target` spells it), and its imports for type checking.

    Returns:
      Each class's, as `target` spells it, as it can write them.

    """
    found: dict[str, dict[str, str]] = {}
    key: str
    defined: tuple[Module, str]
    for key, defined in classes:
        wanted: dict[str, str] = {name: each for name, each in asked[0](defined).items() if name in asked[1]}
        kept: dict[str, str] = (
            spelling.portable(catalog.modules, (target, defined), key, wanted, into[1]) if wanted else {}
        )
        if kept:
            found[key] = kept
        name: str
        for name in kept:
            rests: frozenset[str] | None
            if (rests := defined[0].returned.guesses.get(f"{defined[1]}.{name}")) is not None:
                into[0][f"{key}.{name}"] = rests
    return found


def _attributed(catalog: Index, target: Module) -> Iterator[tuple[str, tuple[Module, str]]]:
    """Find the classes `target` names whose module's `returned.attributes` has one it reads.

    Yields:
      Each, as it spells it, and the module defining it and its name there.

    """
    key: str
    defined: tuple[Module, str]
    for key, defined in crossed.spelled_classes(catalog, target, (target.names, target.attributes), set()):
        if not target.attributes.isdisjoint(defined[0].returned.attributes.get(defined[1], {})):
            yield key, defined
