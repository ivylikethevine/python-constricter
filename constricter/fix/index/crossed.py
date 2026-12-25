"""What crosses into a file from the other checked files it imports, for `--fix`.

`imported` gives a file the return types of the functions it imports (see `spelling.calls`), and
each imported class's attributes and methods' returns, its plain classes' variables, which are
generic and which are descriptors, each keyed as the file spells the class (`spelled_classes`):
only where every name in a type means the same in the file as where it was written (see
`spelling.portable`).
"""

import ast
from collections.abc import Callable, Iterable, Iterator, Mapping
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.fix.core.known import Classes, Guarded, Origin, Partial, Returns
from constricter.fix.index import frameworks, plain
from constricter.fix.index.modules import (
    Above,
    ClassKey,
    Index,
    Memo,
    Module,
    classes_under,
    exported,
    module_at,
)
from constricter.fix.index.project import (
    BUILTINS,
    CLASS,
    HOPS,
    NO_TYPE,
    PARTIAL,
    Imported,
    definition,
    is_type_var,
    starred_names,
)
from constricter.fix.index.spelling import (
    calls,
    generic_portable,
    is_generic,
    portable,
    renamed,
    resolved,
    returned,
    spelled_in,
    typed_calls,
)
from constricter.fix.values import classvars
from constricter.source.annotations import dotted, roots
from constricter.source.declarations import GenericClass
from constricter.source.words import EVAL

_Named: TypeAlias = tuple[Mapping[str, Origin], frozenset[str] | None]  # see `spelled_classes`
_Line: TypeAlias = tuple[Module, str]  # a class in a method resolution order: its module and name
_GET: Final = "__get__"
_SELF: Final = "Self"  # a generic class's method returning its receiver (see `GenericClass`)
_OUT: Final = "?"  # before a base out of sight, which ends a class's order (see `above`)
_BUILTIN: Final = "!"  # before a builtin base, which binds its own names and ends nothing (see `above`)
_DOT: Final = "."
_PASSED: Final = frozenset({classvars.OBJECT, *classvars.PASSED_OVER})  # bases that bind nothing
_Table: TypeAlias = Callable[[Module], Mapping[str, Mapping[str, str]]]  # a kind of member, by class


def _attributes_of(module: Module) -> Mapping[str, Mapping[str, str]]:
    return module.classes


def _methods_of(module: Module) -> Mapping[str, Mapping[str, str]]:
    return module.methods


def _partial_of(module: Module) -> Mapping[str, Mapping[str, str]]:
    return module.partial_methods


# What `_take` takes of a class: its attributes, its methods' returns, and its partial methods'.
_TABLES: Final[tuple[_Table, ...]] = (_attributes_of, _methods_of, _partial_of)


def imported(
    catalog: Index,
    path: Path,
    seeded: tuple[Mapping[str, Guarded], frozenset[str]] | None = None,
) -> Imported:
    """Return, for the file at `path`, what it imports from other checked files that it can name.

    Each function's return type (`calls`), and each class's attributes and methods' returns, keyed as
    the file spells the class (`Row`, `m.Row`); a type naming the class itself (a `Self` return) is
    spelled that way too. `seeded`: the names its fixtures' types are written with, imported for type
    checking alone (see `fixtures.visible`), whose classes' members it takes as well; and the
    attributes those types take of a module it imports (`MonkeyPatch`, in `pytest.MonkeyPatch`).

    Returns:
      Them, and the names their types need imported for type checking alone (see `Guarded`); nothing
      for a file `catalog` doesn't have (a notebook, standard input).

    """
    taken: _Taken = _taking({}, {})
    guarded: dict[str, Guarded] = {} if seeded is None else dict(seeded[0])
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return Imported({}, Classes(taken.attributes, taken.methods))
    # Its own attributes as they are where the fixtures' add none: the index keeps what they find.
    attributes: frozenset[str] = (
        target.attributes
        if seeded is None or seeded[1] <= target.attributes
        else target.attributes | seeded[1]
    )
    checking: dict[str, Origin] = {
        name: found.origin for name, found in guarded.items() if name not in target.names
    }
    # What it imports for type checking alone, `if TYPE_CHECKING:`: a parameter annotated with one is one.
    own: dict[str, Origin] = {
        name: origin
        for name, origin in target.guarded.items()
        if name not in target.names and name not in checking and origin[0] != target.name
    }
    _take(catalog, target, (checking, attributes), taken, guarded)
    if own:
        _take(catalog, target, (own, attributes), taken, guarded)
    _take(catalog, target, (target.names, attributes), taken, guarded)
    found: tuple[dict[str, str], Returns, dict[str, str]] = (
        calls(catalog, path, guarded),
        returned(catalog, path, guarded),
        {name: each for name, each, _ in typed_calls(catalog, path, PARTIAL, guarded)},
    )
    known: set[str] = {*checking, *target.names}
    for _ in range(HOPS):  # a class those types need imported is a receiver's too, needing more in turn
        fresh: dict[str, Origin] = {name: each.origin for name, each in guarded.items() if name not in known}
        # Any class their packages re-export: the types naming them aren't written in the file yet.
        _take(catalog, target, (fresh, None), taken, guarded)
        known.update(fresh)
    return Imported(
        found[0],
        Classes(taken.attributes, taken.methods),
        found[1],
        guarded,
        frozenset(taken.generics),
        taken.members,
        Partial(found[2], {name: each for name, each in taken.partial.items() if each}),
        taken.generic,
        taken.descriptors,
        frozenset(taken.defaulted_generics),
        {**_own_frameworks(catalog, target), **taken.frameworks},
        frozenset(taken.installed_generics),
    )


def _own_frameworks(catalog: Index, target: Module) -> dict[str, str]:
    """Find the file's own classes that are a framework's models (see `index.frameworks`).

    Returns:
      Each one's name, and the framework.

    """
    found: dict[str, str] = {}
    name: str
    for name in target.bases:
        made: str | None
        if (made := frameworks.framework(catalog.modules, (target, name))) is not None:
            found[name] = made
    return found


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
        names: frozenset[str] = _bound_members(defined[0], defined[1], set())
        if names & target.attributes:
            found[key] = names
    return found


def _bound_members(module: Module, name: str, seen: set[str]) -> frozenset[str]:
    """Name what the class `name` of `module` binds in its body, with its bases' there (see `member_names`).

    Returns:
      Them; nothing for a class `seen` already (a cycle of bases).

    """
    if name in seen or name not in module.bound:
        return frozenset()
    seen.add(name)
    return frozenset(module.bound[name]).union(
        *(_bound_members(module, base, seen) for base in module.bases.get(name, ())),
    )


def whole_members(catalog: Index, path: Path) -> dict[str, frozenset[str] | None]:
    """Name every member of each class other checked files define that the file at `path` names.

    Through its whole method resolution order (see `whole`), as the file spells the class.

    Returns:
      Each one's members, `None` for one with a base out of sight; nothing for a file `catalog`
      doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return {}
    return {
        key: whole(catalog.modules, defined)
        for key, defined in spelled_classes(catalog, target, (target.names, target.attributes), set())
    }


def whole(modules: Mapping[str, Module], defined: tuple[Module, str]) -> frozenset[str] | None:
    """Name what a class's body and every class above it bind, through its method resolution order.

    The checked files' classes, the first installed class that declares its types (its tables hold
    its own file's bases'), a builtin's own (`dir(dict)`), and `plain.untyped_bodies`'s.

    Returns:
      Them; `None` past any other base out of sight (a computed one, a generic installed class, a
      standard-library class): it may have anything.

    """
    found: set[str] = set()
    sighted: set[str] = set()
    each: str
    for each in _order(modules, f"{defined[0].name}.{defined[1]}", frozenset()):
        out: str = each.removeprefix(_OUT)
        where: str
        name: str
        where, _, name = out.rpartition(_DOT)
        module: Module | None = modules.get(where)
        beyond: frozenset[str] | None
        if each.startswith(_BUILTIN):
            found.update(classvars.BUILTIN_BASES[each.removeprefix(_BUILTIN)])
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


def guarded_classes(
    catalog: Index,
    path: Path,
    found: Imported,
    guarded: dict[str, Guarded],
    spelled: frozenset[str],
) -> Classes:
    """Add the members of the classes `guarded` names that `found` hasn't taken, as the file names them.

    Those of the imports later steps add for type checking (an overloaded method's return):
    `df = pd.DataFrame(...).set_index("C")`, typed `DataFrame` by its import: `df.explode()` is one of
    that class's methods in the same pass, not only once the import is written. And those `spelled`
    names through a module the file imports, as the types those steps give write them
    (`trio.SocketListener`, which `trio` re-exports): the file reads no such attribute until a fix
    writes the type, so `found` took none of them. What their members' types need imported is added
    to `guarded`, and is a receiver's class in turn: `line, = ax.plot(...)`, `ax` an `Axes` by an
    overload, is a `Line2D` the file imports for it, and `line.get_xdata()` one of its methods.

    Returns:
      `found`'s classes, with theirs.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return found.classes
    known: set[str] = {*found.guarded, *target.names, *found.classes.methods}
    fresh: dict[str, Origin] = {name: each.origin for name, each in guarded.items() if name not in known}
    through: dict[str, Origin] = {}
    attributes: set[str] = set()
    each: str
    for each in spelled:
        root: str = each.partition(".")[0]
        if each not in found.classes.methods and root in target.names:
            through[root] = target.names[root]
            attributes.add(each.rpartition(".")[2])
    if not fresh and not through:
        return found.classes
    taken: _Taken = _taking(
        {key: dict(each) for key, each in found.classes.attributes.items()},
        {key: dict(each) for key, each in found.classes.methods.items()},
    )
    if through:
        _take(catalog, target, (through, frozenset(attributes)), taken, guarded)
    for _ in range(HOPS):  # as `imported` follows them: each hop's classes are receivers' too
        fresh = {name: each.origin for name, each in guarded.items() if name not in known}
        _take(catalog, target, (fresh, None), taken, guarded)
        known.update(fresh)
    return Classes(taken.attributes, taken.methods)


class _Taken(NamedTuple):
    """What `imported` takes of the classes a file names, each keyed as the file spells the class."""

    attributes: dict[str, dict[str, str]]
    methods: dict[str, dict[str, str]]
    partial: dict[str, dict[str, str]]
    members: dict[str, Mapping[str, str]]
    generics: set[str]
    generic: dict[str, GenericClass]
    descriptors: dict[str, str | None]
    defaulted_generics: set[str]
    frameworks: dict[str, str]  # its classes that are a framework's models (see `index.frameworks`)
    installed_generics: set[str]  # those of `generics` an installed package defines


def _taking(attributes: dict[str, dict[str, str]], methods: dict[str, dict[str, str]]) -> _Taken:
    """Start what `imported` takes, from classes' attributes and methods taken already.

    Returns:
      It, nothing else taken yet.

    """
    return _Taken(attributes, methods, {}, {}, set(), {}, {}, set(), {}, set())


def _take_generic(key: str, defined: tuple[Module, str], taken: _Taken) -> None:
    """Add a class to `taken`'s generics as the file spells it (`key`): defaulted or not, installed."""
    if defined[1] in defined[0].generics:
        taken.generics.add(key)
        if defined[0].installed:
            taken.installed_generics.add(key)
    if defined[1] in defined[0].defaulted_generics:
        taken.defaulted_generics.add(key)


def _take(catalog: Index, target: Module, named: _Named, taken: _Taken, guarded: dict[str, Guarded]) -> None:
    """Add to `taken` the members `target` uses of the classes `named` finds (see `spelled_classes`)."""
    key: str
    defined: tuple[Module, str]
    for key, defined in spelled_classes(catalog, target, named, taken.generics):
        _take_generic(key, defined, taken)
        if defined[1] in defined[0].generic_members:
            klass: GenericClass = defined[0].generic_members[defined[1]]
            taken.generic[key] = generic_portable(catalog.modules, (target, defined), key, klass, guarded)
        if defined[1] in defined[0].plain and defined[1] in defined[0].members:
            taken.members[key] = _variables(catalog.modules, (target, defined), key, guarded)
        made: str | None
        if (made := frameworks.framework(catalog.modules, defined)) is not None:
            taken.frameworks[key] = made
        if defined[1] in defined[0].descriptors:
            gives: str | None = defined[0].descriptors[defined[1]]
            # What the file can't write is unread, as an overloaded `__get__` is.
            taken.descriptors[key] = (
                None
                if gives is None
                else portable(catalog.modules, (target, defined), key, {_GET: gives}, guarded).get(_GET)
            )
        if _declared_members(catalog, defined).isdisjoint(target.attributes):
            # Most classes it can name: it takes none of their members, and asks whether it names one
            # only by what it writes (`m.Row(...)` constructs one).
            if _written(key, target.attributes):
                taken.attributes[key], taken.methods[key], taken.partial[key] = {}, {}, {}
            continue
        taken.attributes[key], taken.methods[key], taken.partial[key] = (
            _inherited(catalog, (target, defined), key, table, guarded) for table in _TABLES
        )


def _inherited(
    catalog: Index,
    where: tuple[Module, tuple[Module, str]],
    key: str,
    table: "_Table",
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Keep what the file (`where[0]`) takes of a class's members of a kind (`table`, one of `_TABLES`).

    The class's own, with those it takes from its own file's classes (see `_used`), then each
    class above it in another checked file (see `above`), in its order: a member no class before
    binds, its type written as the file can from where it's declared. A method declared to return a
    bare `Self` there gives the receiver's class (`key`). A generic class's member naming its type
    parameters is written with the arguments a class below it gives them (see `_arguments`), and
    left out where one has none.

    Returns:
      Each kept member's type.

    """
    defined: _Line = where[1]
    kept: dict[str, str] = _used(catalog.modules, where, key, table(defined[0]).get(defined[1]), guarded)
    lines: tuple[_Line, ...]
    if not (lines := above(catalog, defined)):
        return kept
    hidden: set[str] = {*_bound_members(defined[0], defined[1], set()), *kept}
    arguments: dict[ClassKey, dict[str, str]] = (
        _arguments(catalog.modules, where[0], (defined, *lines), guarded)
        if any(each[1] in each[0].generics for each in lines)
        else {}
    )
    line: ClassKey
    for line in _lines(catalog, defined):
        if not line[0]:  # a builtin base: what it has itself is its own, whatever comes after binds
            hidden.update(classvars.BUILTIN_BASES[line[1]])
            continue
        each: _Line = (catalog.modules[line[0]], line[1])
        generic: GenericClass | None = _generic_line(catalog.modules, each)
        members: Mapping[str, str] = _line_table(each, generic, table)
        fresh: dict[str, str] = {
            name: typed
            for name, typed in members.items()
            if name not in hidden and name in where[0].attributes
        }
        if fresh:
            kept.update(
                _line_written(
                    catalog.modules,
                    (where[0], each),
                    key,
                    (table, generic, arguments.get(line, {}), fresh),
                    guarded,
                ),
            )
        # A generic class's record is its own body's alone: its own file's bases come as lines of their own.
        hidden.update(_bound_members(each[0], each[1], set()) if generic is None else generic.bound, members)
    return kept


def _line_written(
    modules: Mapping[str, Module],
    where: tuple[Module, _Line],
    key: str,
    read: tuple["_Table", GenericClass | None, Mapping[str, str], Mapping[str, str]],
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Write the members the file (`where[0]`) takes of one class above another (see `_inherited`).

    `read`: the kind of member, the class's generic record if it has one, its parameters' bound
    arguments, and the members no class before binds, with their types as declared.

    Returns:
      Each one's type the file can write: a method returning a bare `Self` the receiver's class (`key`).

    """
    table: _Table
    generic: GenericClass | None
    bound: Mapping[str, str]
    fresh: Mapping[str, str]
    table, generic, bound, fresh = read
    line: _Line = where[1]
    selfish: frozenset[str] = (
        frozenset()
        if table is not _methods_of
        else _selfish(line)
        if generic is None
        else frozenset(name for name, typed in fresh.items() if typed == _SELF)
    )
    kept: dict[str, str] = {name: key for name in fresh if name in selfish}
    others: dict[str, str] = {name: typed for name, typed in fresh.items() if name not in selfish}
    if (
        others and generic is None
    ):  # `""`: no member is the class itself, which `portable` would write as `key`
        kept.update(portable(modules, (where[0], (line[0], "")), key, others, guarded))
    elif others and generic is not None:
        kept.update(_bound(modules, (where[0], line[0]), (generic.params, bound), others, guarded))
    return kept


def _generic_line(modules: Mapping[str, Module], line: _Line) -> GenericClass | None:
    """Find a generic class's parameters and members, where the index can bind them (see `above`).

    Its module's record (`generic_members`), or one whose parameters are imported names, where each
    is a type variable (`imported_generics`, `is_type_var`).

    Returns:
      Them; `None` for a class that isn't generic, or isn't read.

    """
    module: Module
    name: str
    module, name = line
    if name not in module.generics:
        return None
    if name in module.generic_members:
        return module.generic_members[name]
    klass: GenericClass | None = module.imported_generics.get(name)
    if klass is None or not all(is_type_var(modules, module, param) for param in klass.params):
        return None
    return klass


def _line_table(line: _Line, generic: GenericClass | None, table: "_Table") -> Mapping[str, str]:
    """Read a class's members of a kind (`table`): a generic one's from its record, which has no partial ones.

    Returns:
      Each member's type, as declared.

    """
    if generic is None:
        return table(line[0]).get(line[1], {})
    return generic.attributes if table is _attributes_of else generic.methods if table is _methods_of else {}


def _arguments(
    modules: Mapping[str, Module],
    target: Module,
    chain: tuple[_Line, ...],
    guarded: dict[str, Guarded],
) -> dict[ClassKey, dict[str, str]]:
    """Bind each generic class in a method resolution order (`chain`) to the arguments a class below it gives.

    The first class in the order to subscript it (`class FrameGroup(GroupBy[Frame])`) gives them,
    each written as `target` can from where it's written, and a generic class's own parameters there
    by what it's bound to in turn (`class GroupBy(Base[T])`). A parameter with no such argument, or
    one `target` can't write, is left out.

    Returns:
      Each generic class's parameters bound, by its module and name.

    """
    lines: dict[ClassKey, _Line] = {(module.name, name): (module, name) for module, name in chain}
    found: dict[ClassKey, dict[str, str]] = {}
    writer: _Line
    for writer in chain:
        mine: GenericClass | None = _generic_line(modules, writer)
        binding: tuple[tuple[str, ...], Mapping[str, str]] = (
            () if mine is None else mine.params,
            found.get((writer[0].name, writer[1]), {}),
        )
        text: str
        for text in writer[0].subscripts.get(writer[1], ()):
            subscript: tuple[ClassKey, list[str]] = _subscript(modules, writer[0], text)
            line: _Line | None = lines.get(subscript[0])
            generic: GenericClass | None = None if line is None else _generic_line(modules, line)
            if generic is None or subscript[0] in found or len(subscript[1]) != len(generic.params):
                continue
            given: dict[str, str] = dict(zip(generic.params, subscript[1], strict=True))
            found[subscript[0]] = _bound(modules, (target, writer[0]), binding, given, guarded)
    return found


def _subscript(modules: Mapping[str, Module], module: Module, text: str) -> tuple[ClassKey, list[str]]:
    """Read a subscripted base as `module` writes it (`GroupBy[DataFrame]`): the class, and its arguments.

    `text`: one of `Module.subscripts`', always a (dotted) name subscripted.

    Returns:
      The class's module and name, through imports; each argument as written.

    """
    node: ast.Subscript = cast("ast.Subscript", ast.parse(text, mode=EVAL).body)
    where: str
    called: str
    where, _, called = plain.resolved(modules, module, cast("str", dotted(node.value))).rpartition(".")
    given: list[ast.expr] = node.slice.elts if isinstance(node.slice, ast.Tuple) else [node.slice]
    return (where, called), [ast.unparse(arg) for arg in given]


def _argument(
    modules: Mapping[str, Module],
    where: tuple[Module, Module],
    text: str,
    binding: tuple[frozenset[str], Mapping[str, str]],
    guarded: dict[str, Guarded],
) -> str | None:
    """Write a type argument as the file (`where[0]`) can, from the module it's written in (`where[1]`).

    `binding`: the writing class's own type parameters, and what each of them is bound to.

    Returns:
      It, its writer's parameters replaced by their arguments; `None` where one has none.

    """
    named: frozenset[str] = roots(text) & binding[0]
    if not named <= binding[1].keys():
        return None
    written: str | None = spelled_in(modules, where, text, guarded, binding[0])
    if written is None or not named:
        return written
    return renamed(written, {param: binding[1][param] for param in named})


def _bound(
    modules: Mapping[str, Module],
    where: tuple[Module, Module],
    binding: tuple[tuple[str, ...], Mapping[str, str]],
    types: Mapping[str, str],
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Write a generic class's members' types as the file (`where[0]`) can, its parameters bound.

    `binding`: the class's parameters, and the arguments those bound have (see `_arguments`).

    Returns:
      Each kept member's type: none naming a parameter with no argument.

    """
    kept: dict[str, str] = {}
    member: str
    text: str
    for member, text in types.items():
        written: str | None = _argument(modules, where, text, (frozenset(binding[0]), binding[1]), guarded)
        if written is not None:
            kept[member] = written
    return kept


def _selfish(defined: tuple[Module, str]) -> frozenset[str]:
    """Name a class's methods declared to return a bare `Self`, its own file's classes above it's too.

    Returns:
      Them.

    """
    return _own_selfish(defined[0], defined[1], set())


def _own_selfish(module: Module, name: str, seen: set[str]) -> frozenset[str]:
    """Name what `_selfish` names for the class `name` of `module`, its bases there first walked.

    Returns:
      Them; nothing for a class `seen` already (a cycle of bases).

    """
    if name in seen:
        return frozenset()
    seen.add(name)
    return frozenset(module.selfish.get(name, ())).union(
        *(_own_selfish(module, base, seen) for base in module.bases.get(name, ()) if base in module.bases),
    )


def above(catalog: Index, defined: tuple[Module, str]) -> tuple[tuple[Module, str], ...]:
    """Name the classes other checked files define above a class, in its method resolution order.

    Python's linearisation, over the checked files' classes, passing over `object`, `abc.ABC` and
    `typing.Generic`, and the first installed package's class that declares its types, whose tables
    hold its own file's bases' members (`django.test.TestCase`'s `client`, under a project's
    `BaseTestCase`), up to the first base out of sight: an untyped or generic installed class, a
    generic class whose parameters aren't read (see `_generic_line`), a computed one, or one given a
    keyword, which may bind any name, and so ends it. A builtin base (`dict`, `ValueError`) is
    passed: it binds its own names (see `_lines`) and no other. A decorated class, or one given a
    metaclass, is followed: neither unbinds what its body binds. The class's own file's classes are
    left out: its module's tables hold their members already. None for a generic class, whose
    receiver binds it.

    Returns:
      Each one's module and name; none where the order can't be made.

    """
    return tuple((catalog.modules[module], name) for module, name in _lines(catalog, defined) if module)


def _lines(catalog: Index, defined: tuple[Module, str]) -> Above:
    """Name what `above` names, and the builtin bases on the way, each where its order has it.

    Returns:
      Each class's module's name and its own; a builtin base's with no module (`("", "dict")`): what
      comes after it takes none of the names it has itself.

    """
    if defined[1] in defined[0].generics:
        return ()
    memo: Memo | None = catalog.memo
    kept: ClassKey = (defined[0].name, defined[1])
    found: Above | None
    if (found := None if memo is None else memo.above.get(kept)) is None:
        order: list[str] = _order(catalog.modules, f"{defined[0].name}.{defined[1]}", frozenset())
        lines: list[ClassKey] = []
        each: str
        for each in order[1:]:
            if each.startswith(_OUT):
                break
            module: str
            name: str
            module, _, name = each.removeprefix(_BUILTIN).rpartition(".")
            if module != defined[0].name:
                lines.append((module, name))
        found = tuple(lines)
        if memo is not None:
            memo.above[kept] = found
    return found


def _order(modules: Mapping[str, Module], defined: str, seen: frozenset[str]) -> list[str]:
    """Make a class's method resolution order (`defined`: its dotted path), as Python does.

    Returns:
      Its path, then its bases' in order; one out of sight as `_OUT` and its path, as is a class whose
      order can't be made (inconsistent, or a cycle).

    """
    where: str
    name: str
    where, _, name = defined.rpartition(".")
    module: Module | None
    if (module := modules.get(where)) is None:
        return [f"{_OUT}{defined}"]
    if module.installed:
        # A class of a package that declares its types ends the order: its tables hold what it
        # takes from its own file's classes, and what's above those is out of sight.
        typed: bool = not module.untyped and name in module.bound and name not in module.generics
        return [defined, f"{_OUT}{defined}"] if typed else [f"{_OUT}{defined}"]
    if (
        name not in module.bases
        or (name in module.generics and _generic_line(modules, (module, name)) is None)
        or defined in seen
    ):
        return [f"{_OUT}{defined}"]
    written: tuple[str, ...] = module.bases[name]
    if classvars.SPECIAL in written and not module.marks.get(name):
        return [defined, f"{_OUT}{defined}"]  # a computed base, or a keyword: out of sight
    orders: list[list[str]] = [
        [f"{_BUILTIN}{base}"] if _is_builtin(module, each, base) else _order(modules, base, seen | {defined})
        for each, base in (
            (each, plain.resolved(modules, module, each)) for each in written if each != classvars.SPECIAL
        )
        if base not in _PASSED
    ]
    # Each base as its own order begins: one out of sight is `_OUT` and its path in both.
    merged: list[str] | None = _merged([*orders, [order[0] for order in orders]])
    return [defined, *(merged if merged is not None else [f"{_OUT}{defined}"])]


def _is_builtin(module: Module, written: str, base: str) -> bool:
    """Check whether a class's base, as `module` writes it, is a builtin class (`dict`, `ValueError`).

    Returns:
      Whether it is: one of `classvars.BUILTIN_BASES` the module neither imports, defines nor assigns.

    """
    return written == base and base in classvars.BUILTIN_BASES and base not in module.assigned


def _merged(orders: list[list[str]]) -> list[str] | None:
    """Merge bases' orders and the bases themselves, as Python's linearisation does.

    Returns:
      The merged order; `None` where there's none (Python raises `TypeError`). A base out of sight
      ends it, and what can't follow it is left out.

    """
    pending: list[list[str]] = [list(order) for order in orders if order]
    found: list[str] = []
    # Each round takes one class out of every order: at most as many rounds as there are classes.
    for _ in range(len({each for order in pending for each in order})):
        head: str | None = next(
            (order[0] for order in pending if not any(order[0] in other[1:] for other in pending)),
            None,
        )
        if head is None:
            return None
        found.append(head)
        if head.startswith(_OUT):
            return found
        pending = [[each for each in order if each != head] for order in pending]
        pending = [order for order in pending if order]
    return found


def reads_imported(catalog: Index, path: Path, statements: Iterable[str]) -> bool:
    """Check whether a file reads a member of a checked file's class that `statements` import into it.

    It took none of the class's members while it didn't spell the class (see `_take`): those it
    declares a type for, and a generic class's own, which `_take` reads from its record.

    Returns:
      Whether it does; not for a file `catalog` doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None:
        return False
    statement: str
    for statement in statements:
        node: ast.stmt = ast.parse(statement).body[0]
        names: list[ast.alias] = node.names if isinstance(node, ast.ImportFrom) else []
        module: str = node.module or "" if isinstance(node, ast.ImportFrom) else ""
        alias: ast.alias
        for alias in names:
            defined: tuple[Module, str] | None = definition(catalog.modules, (module, alias.name), CLASS)
            if defined is None or defined[0].installed:
                continue
            generic: GenericClass | None = _generic_line(catalog.modules, defined)
            own: set[str] = set() if generic is None else {*generic.attributes, *generic.methods}
            if not (_declared_members(catalog, defined) | own).isdisjoint(target.attributes):
                return True
    return False


def binds_stubbed(catalog: Index, path: Path, statements: Iterable[str]) -> bool:
    """Check whether `statements` import into a file a name only its own stub imported (`Module.stub_names`).

    Its stub's types naming it had none in the file's own check while its source didn't bind it:
    `aspect = self.get_aspect()`, declared `float | Literal["auto"]`, has one once `Literal` is imported.

    Returns:
      Whether they do; not for a file `catalog` doesn't have.

    """
    target: Module | None
    if (target := module_at(catalog, path)) is None or not target.stub_names:
        return False
    statement: str
    for statement in statements:
        node: ast.stmt = ast.parse(statement).body[0]
        names: list[ast.alias] = node.names if isinstance(node, ast.Import | ast.ImportFrom) else []
        if any((alias.asname or alias.name).partition(".")[0] in target.stub_names for alias in names):
            return True
    return False


def _written(spelled: str, attributes: frozenset[str]) -> bool:
    """Check whether a file can write a class as `spelled`: each part after its first an attribute it takes.

    Returns:
      Whether it can.

    """
    return attributes.issuperset(spelled.split(".")[1:])


def _variables(
    modules: Mapping[str, Module],
    where: tuple[Module, tuple[Module, str]],
    key: str,
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Write a plain class's variables' types as the file (`where[0]`) can (see `portable`).

    Returns:
      Each one's type: its own, made of builtins alone; one naming anything else, as the file
      spells it, or `NO_TYPE` where it can't, which still holds a class under it to no other.

    """
    typed: Mapping[str, str] = where[1][0].members[where[1][1]]
    named: dict[str, str] = {name: text for name, text in typed.items() if not roots(text) <= BUILTINS}
    written: dict[str, str] = portable(modules, where, key, named, guarded) if named else {}
    return {name: written.get(name, NO_TYPE) if name in named else text for name, text in typed.items()}


def _declared_members(catalog: Index, defined: tuple[Module, str]) -> frozenset[str]:
    """Name the members a class declares a type for, those above it in other files too, once for the index.

    Returns:
      Their attributes' and methods' names.

    """
    module: Module
    name: str
    module, name = defined
    memo: Memo | None = catalog.memo
    found: frozenset[str] | None
    if (found := None if memo is None else memo.members.get((module.name, name))) is None:
        found = frozenset[str]().union(
            *(table(module).get(name, ()) for table in _TABLES),
            *(
                _line_table(each, _generic_line(catalog.modules, each), table)
                for each in above(catalog, defined)
                for table in _TABLES
            ),
        )
        if memo is not None:
            memo.members[module.name, name] = found
    return found


def _used(
    modules: Mapping[str, Module],
    where: tuple[Module, tuple[Module, str]],
    key: str,
    members: Mapping[str, str] | None,
    guarded: dict[str, Guarded],
) -> dict[str, str]:
    """Keep the types of a class's `members` that the file (`where[0]`) takes of something, and can write.

    Returns:
      Each kept member's type (see `portable`): none for most classes it can name, whose members it
      doesn't use.

    """
    used: frozenset[str] = where[0].attributes
    taken: dict[str, str] = {name: typed for name, typed in (members or {}).items() if name in used}
    return portable(modules, where, key, taken, guarded) if taken else {}


def spelled_classes(
    catalog: Index,
    target: Module,
    named: _Named,
    generics: set[str],
) -> Iterator[tuple[str, tuple[Module, str]]]:
    """Find the classes other checked files define that `target` names, each as it spells it.

    `named`: the names it's to find them by, and the attributes it takes of anything (`None`: any).
    `Row` after `from m import Row`; `m.Row`, or `pkg.m.Row` after `import pkg.m`, for a module's,
    and `pkg.Row` for one `pkg` re-exports, where `Row` is such an attribute.
    The generic classes a module it imports re-exports are added to `generics`, as it spells them.

    Yields:
      Each spelling, and the module defining the class and its name there.

    """
    memo: Memo | None = catalog.memo
    if memo is None or named[0] is not target.names or named[1] is not target.attributes:
        yield from _spelled_classes(catalog, target, named, generics)
        return
    kept: tuple[str, str]  # with its folder: several `conftest.py`s share the one name
    if (kept := (target.name, target.folder)) not in memo.spelled:
        added: set[str] = set()
        memo.spelled[kept] = (
            [
                (key, defined[0].name, defined[1])
                for key, defined in _spelled_classes(catalog, target, named, added)
            ],
            sorted(added),
        )
    generics.update(memo.spelled[kept][1])
    key: str
    module: str
    name: str
    for key, module, name in memo.spelled[kept][0]:
        yield key, (catalog.modules[module], name)


def _spelled_classes(
    catalog: Index,
    target: Module,
    named: _Named,
    generics: set[str],
) -> Iterator[tuple[str, tuple[Module, str]]]:
    """Find the classes `spelled_classes` yields, from the index itself.

    Yields:
      Each spelling, and the module defining the class and its name there.

    """
    local: str
    origin: Origin
    for local, origin in resolved(catalog, named[0]):
        spelled: list[tuple[str, Origin]] = []
        if origin[1] is not None and origin[0] != target.name:
            spelled = [(local, origin)]
            generics.update([local] * is_generic(catalog.modules, origin))
        elif origin[1] is None:
            package: Module | None = catalog.modules.get(origin[0])
            spelled = [
                *classes_under(catalog, local, origin[0], CLASS),
                *(
                    (f"{local}.{name}", where)
                    for name, where in (
                        () if package is None else _reexported(catalog.modules, package).items()
                    )
                    if (named[1] is None or name in named[1])
                    and where[1] is not None
                    and where[0] != origin[0]
                ),
            ]
            generics.update(_reexported_generics(catalog.modules, local, origin[0]))
        key: str
        where: Origin
        for key, where in spelled:
            defined: tuple[Module, str] | None
            if (defined := definition(catalog.modules, where, CLASS)) is not None:
                yield key, defined


def _reexported(modules: Mapping[str, Module], module: Module) -> Mapping[str, Origin]:
    """Name what a module imports from others, by name or everything (see `exported`, `starred_names`).

    Returns:
      Each, by its name there.

    """
    return {**starred_names(modules, module), **exported(module)} if module.stars else exported(module)


def _reexported_generics(modules: Mapping[str, Module], local: str, name: str) -> Iterator[str]:
    """Spell the generic classes module `name` re-exports (`from ._c import OrderedSet`) as `local.C`.

    Only its own names, not its submodules': a package's `__init__` is where they're re-exported,
    for type checking alone too, where it imports them only when they're asked for (pydantic's).

    Yields:
      Each spelling.

    """
    module: Module | None = modules.get(name)
    reexported: str
    origin: Origin
    for reexported, origin in () if module is None else _reexported(modules, module).items():
        if origin[1] is not None and origin[0] != name and is_generic(modules, origin):
            yield f"{local}.{reexported}"
