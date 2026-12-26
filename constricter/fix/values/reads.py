"""Unannotated parameters typed by what a function reads of them: the one class with every member read.

Where the members a function reads of a parameter (`p.x`, `p.m()`: two names or more, no dunder)
are all members of exactly one class the module defines at its top level or imports from another
checked file (see `members`), or of one it defines and others inheriting from it, and not all of
any builtin type's nor any class's the standard-library tables hold, the parameter is that class's
instance; where no such class has them but the tables' classes do, and one of those is what every
other is under (`sqlite3.Connection` for `cursor` and `commit`; not `pathlib.Path` for `stem` and
`suffix`, which `zipfile.Path` has too), it's that one's. A guess (`reads`): another module's class,
or an installed package's, may have them too.
Not for a parameter the function probes (`isinstance(p, ...)`, `hasattr(p, ...)`): it expects more
than one type.
"""

import ast
import builtins
from collections.abc import Iterable, Iterator, Mapping, Sequence
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.empty import Empty
from constricter.fix.core.known import Classes
from constricter.fix.libraries import stdlib
from constricter.fix.values.classvars import BUILTIN_BASES, OBJECT, PASSED_OVER
from constricter.overrides import override
from constricter.source.syntax import FunctionDef, Start, within
from constricter.source.walked import of_type

KIND: Final = "reads"  # the guessing mechanism (`FIX_KINDS`)
_LEAST: Final = 2  # names read: one alone (`p.name`) fits too many classes
_PROBES: Final = frozenset({"isinstance", "hasattr", "getattr", "type"})
_DUNDER: Final = "__"
Named: TypeAlias = Mapping[str, frozenset[str]]  # every member of each class a file names, by its spelling
_UNNAMED: Final[Named] = Empty()  # a tree checked alone names no other file's class
# Every member of each class another checked file defines, by its spelling; `None`: it may have any.
Whole: TypeAlias = Mapping[str, frozenset[str] | None]
_UNSEEN: Final[Whole] = Empty()
# The classes a file names that each is under, through other checked files, by its spelling.
Under: TypeAlias = Mapping[str, frozenset[str]]
_APART: Final[Under] = Empty()
_PASSED: Final = frozenset({OBJECT, *PASSED_OVER, *(name.rpartition(".")[2] for name in PASSED_OVER)})
# Each builtin type's members, as the running Python has them.
_BUILTIN_MEMBERS: Final = tuple(
    frozenset(dir(kind))
    for kind in cast("Iterable[object]", vars(builtins).values())
    if isinstance(kind, type)
)
# Where a module takes a name's attributes, in source order, and each attribute's name.
_Spans: TypeAlias = tuple[list[Start], list[str]]
_Taken: TypeAlias = tuple[Start, str]  # where one attribute is taken, and its name


class Members(NamedTuple):
    """A class's members (see `members`), and the module's classes it inherits from."""

    names: frozenset[str]
    ancestors: frozenset[str]


class Across(NamedTuple):
    """What other checked files say of the classes a file names, each by its spelling there.

    `whole`: every member of each, through every base (see `classmembers.whole_members`); `under`:
    those of them each one is under (see `classmembers.under`).
    """

    whole: Whole = _UNSEEN
    under: Under = _APART


_ALONE: Final = Across()  # a tree checked alone: no other file says anything


class Read(Mapping[str, Members]):
    """The members of a module's classes (see `members`), each class's worked out when it's first asked for.

    Only a function reading two names or more of a parameter asks (see `readable`): most modules
    have none. The attributes the module takes are kept to tell which, and to find what its methods
    assign to their first parameter's without walking them.
    """

    def __init__(
        self,
        imported: dict[str, Members],
        own: dict[str, ast.ClassDef],
        attributes: Sequence[ast.Attribute],
        across: Across = _ALONE,
    ) -> None:
        """Keep the imported classes' members, the module's own classes, and every attribute it takes.

        `across`: other checked files' classes' members through every base (see `whole`), and the
        classes each of the module's own is under through other files (see `members`).
        """
        self.imported: dict[str, Members] = imported
        self.own: dict[str, ast.ClassDef] = own
        self.attributes: Sequence[ast.Attribute] = attributes
        self.others: Whole = across.whole
        self.under: Under = across.under
        self.names: tuple[str, ...] = tuple(dict.fromkeys([*imported, *own]))
        self.worked: dict[str, Members] = {}
        self.read: dict[str, _Spans] | None = None
        self.stored: dict[str, _Spans] | None = None

    @override
    def __getitem__(self, key: str) -> Members:
        """Find a class's members, as `members` names them.

        Returns:
          They; a `KeyError` for a class the module has none of.

        """
        if key not in self.own:
            return self.imported[key]
        found: Members | None
        if (found := self.worked.get(key)) is None:
            if self.stored is None:
                self.stored = _by_name(self.attributes, stored=True)
            seen: set[str] = set()
            names: set[str] = _inherited(key, self.own, seen, self.stored)
            # With an imported base's (`class Thing(BaseModel)`), which is then its ancestor too.
            base: str
            for base in _imported_bases(self.own, seen, self.imported):
                names |= self.imported[base].names
                seen.add(base)
            above: frozenset[str] = frozenset(seen - {key}) | self.under.get(key, frozenset())
            found = self.worked[key] = Members(frozenset(names), above)
        return found

    def whole(self, key: str) -> frozenset[str] | None:
        """Name every member of a class, through every base: what `self[key]` names, and more.

        A builtin base's own (`dir(dict)`) and another checked file's class's through its bases (see
        `classmembers.whole_members`). For `rebound.misread`, which asks whether a class lacks a member.

        Returns:
          Them; `None` for a class with a base out of sight, which may have anything, and for one
          the module has none of.

        """
        if key not in self.own:
            return self.others.get(key)
        names: set[str] = set(self[key].names)
        chain: Iterable[str] = (key, *(name for name in self[key].ancestors if name in self.own))
        name: str
        for name in chain:
            node: ast.ClassDef = self.own[name]
            if node.keywords:  # a metaclass may bind anything
                return None
            base: ast.expr
            for base in node.bases:
                spelled: str = ast.unparse(base.value if isinstance(base, ast.Subscript) else base)
                if spelled in self.own or spelled in _PASSED:
                    continue
                if spelled in BUILTIN_BASES:
                    names |= BUILTIN_BASES[spelled]
                    continue
                other: frozenset[str] | None
                if (other := self.others.get(spelled)) is None:
                    return None
                names |= other
        return frozenset(names)

    @override
    def __iter__(self) -> Iterator[str]:
        """Name the classes.

        Returns:
          An iterator of their names.

        """
        return iter(self.names)

    @override
    def __len__(self) -> int:
        """Count the classes.

        Returns:
          How many.

        """
        return len(self.names)

    def readable(self, function: FunctionDef, names: Iterable[str]) -> frozenset[str]:
        """Name those of `names` the module reads two names or more of within `function`'s span.

        Its nested functions' reads count too: no fewer than its own nodes read (see `typed`).

        Returns:
          Them.

        """
        if self.read is None:
            self.read = _by_name(self.attributes, stored=False)
        found: set[str] = set()
        name: str
        for name in names:
            spans: _Spans | None
            if (spans := self.read.get(name)) is not None and len(
                set(spans[1][within(spans[0], function)]),
            ) >= _LEAST:
                found.add(name)
        return frozenset(found)


def members(
    tree: ast.Module,
    imported: Classes | None = None,
    same: Iterable[frozenset[str]] = (),
    named: Named = _UNNAMED,
    across: Across = _ALONE,
) -> Read:
    """Name the members of each class `tree` defines once at its top level, and of those it imports.

    A class's own: what its body binds (methods, variables, nested classes), what its methods assign
    to their first parameter's attributes (`self.x = ...`), and the same of its bases the module
    defines or imports. `imported`: the typed members of the classes it imports from other checked
    files, as it spells each (see `Classes`), each by one spelling of those `same` groups (the
    shortest); `named`: every member of the classes it names and reads a member of, typed or not,
    other checked files' and installed packages' (see `classmembers.member_names`); `across`: other
    checked files' classes' members through every base, for `Read.whole`, and the classes each one
    is under through other checked files, which are its ancestors too.

    Returns:
      Each class's members, by its name as the module spells it.

    """
    found: dict[str, Members] = {} if imported is None else _imported(imported, same)
    # Every member of the classes it names (see `classmembers.member_names`), typed or not.
    key: str
    names: frozenset[str]
    for key, names in named.items():
        found[key] = Members(found[key].names | names if key in found else names, frozenset())
    _merge_spellings(found, same)
    for key in found.keys() & across.under.keys():
        found[key] = Members(found[key].names, found[key].ancestors | across.under[key])
    defined: dict[str, list[ast.ClassDef]] = {}
    stmt: ast.stmt
    for stmt in tree.body:
        if isinstance(stmt, ast.ClassDef):
            defined.setdefault(stmt.name, []).append(stmt)
    own: dict[str, ast.ClassDef] = {name: nodes[0] for name, nodes in defined.items() if len(nodes) == 1}
    # Kept with no class too: a standard-library class may have every member read (see `typed`).
    return Read(found, own, cast("Sequence[ast.Attribute]", of_type(tree, ast.Attribute)), across)


def readable(classes: Mapping[str, Members], function: FunctionDef, names: Iterable[str]) -> frozenset[str]:
    """Name those of `names` that `typed` may type in `function`: each it reads two names or more of.

    `classes`: the module's (see `members`); where they don't say what it reads, each of `names`.

    Returns:
      Them.

    """
    return classes.readable(function, names) if isinstance(classes, Read) else frozenset(names)


def _by_name(attributes: Iterable[ast.Attribute], *, stored: bool) -> dict[str, _Spans]:
    """Find where the module takes each name's attributes (`p.x`): any but a dunder, or those it assigns.

    Returns:
      Each name's, in source order: where each starts, and its name.

    """
    found: dict[str, list[_Taken]] = {}
    node: ast.Attribute
    for node in attributes:
        if isinstance(node.value, ast.Name) and (
            isinstance(node.ctx, ast.Store) if stored else not node.attr.startswith(_DUNDER)
        ):
            found.setdefault(node.value.id, []).append(((node.lineno, node.col_offset), node.attr))
    spans: dict[str, _Spans] = {}
    name: str
    each: list[_Taken]
    for name, each in found.items():
        each.sort()
        spans[name] = ([start for start, _ in each], [attr for _, attr in each])
    return spans


def _merge_spellings(found: dict[str, Members], same: Iterable[frozenset[str]]) -> None:
    """Keep a class `found` has by several spellings (`nx.Graph`, `nx.classes.graph.Graph`) by its shortest.

    One class, so its members are read as one: `typed` would take its spellings for two classes.
    """
    group: frozenset[str]
    for group in same:
        present: list[str] = sorted(group.intersection(found), key=lambda name: (len(name), name))
        extra: str
        for extra in present[1:]:
            merged: Members = found.pop(extra)
            found[present[0]] = Members(found[present[0]].names | merged.names, found[present[0]].ancestors)


def _imported(imported: Classes, same: Iterable[frozenset[str]]) -> dict[str, Members]:
    """Name the typed members of each class the module imports, by one of its spellings alone.

    Returns:
      Each one's, by that spelling.

    """
    spelled: set[str] = imported.attributes.keys() | imported.methods.keys()
    group: frozenset[str]
    for group in same:
        present: list[str] = sorted(group & spelled, key=lambda name: (len(name), name))
        spelled.difference_update(present[1:])
    return {
        name: Members(
            frozenset(imported.attributes.get(name, {})) | frozenset(imported.methods.get(name, {})),
            frozenset(),
        )
        for name in spelled
    }


def _imported_bases(
    own: Mapping[str, ast.ClassDef],
    seen: Iterable[str],
    imported: Mapping[str, Members],
) -> frozenset[str]:
    """Name the imported classes the module's classes `seen` have as bases (`Base`, `m.Base`).

    Returns:
      Them, as the module spells each.

    """
    spelled: list[str] = [ast.unparse(base) for name in seen for base in own[name].bases]
    return frozenset(base for base in spelled if base in imported)


def _inherited(
    name: str,
    own: Mapping[str, ast.ClassDef],
    seen: set[str],
    stored: Mapping[str, _Spans],
) -> set[str]:
    """Name the members of the class `own` has as `name`, with those of its bases `own` has too.

    `stored`: where the module assigns each name's attributes (see `_by_name`).

    Returns:
      Them; nothing for a class `seen` already (a cycle of bases).

    """
    if name in seen:
        return set()
    seen.add(name)
    node: ast.ClassDef = own[name]
    found: set[str] = _own(node, stored)
    base: ast.expr
    for base in node.bases:
        if isinstance(base, ast.Name) and base.id in own:
            found |= _inherited(base.id, own, seen, stored)
    return found


def _own(node: ast.ClassDef, stored: Mapping[str, _Spans]) -> set[str]:
    """Name what a class's own body binds, and what its methods assign to `self`'s attributes.

    `stored`: where the module assigns each name's attributes (see `_by_name`).

    Returns:
      Them.

    """
    found: set[str] = set()
    stmt: ast.stmt
    for stmt in node.body:
        name: str
        targets: list[ast.expr]
        match stmt:
            case ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name) | ast.ClassDef(name=name):
                found.add(name)
                if not isinstance(stmt, ast.ClassDef):
                    found |= _assigned(stmt, stored)
            case ast.Assign(targets=targets):
                found.update(target.id for target in targets if isinstance(target, ast.Name))
            case ast.AnnAssign(target=ast.Name(id=name)):
                found.add(name)
            case _:
                pass
    return found


def _assigned(method: FunctionDef, stored: Mapping[str, _Spans]) -> set[str]:
    """Name the attributes a method assigns to its first parameter (`self.x = ...`), anywhere in it.

    `stored`: where the module assigns each name's attributes (see `_by_name`): those within the
    method's span, from its first decorator on.

    Returns:
      Them.

    """
    named: list[ast.arg]
    spans: _Spans | None
    if (
        not (named := [*method.args.posonlyargs, *method.args.args])
        or (spans := stored.get(named[0].arg)) is None
    ):
        return set()
    begin: Start | None = (
        (method.decorator_list[0].lineno, method.decorator_list[0].col_offset)
        if method.decorator_list
        else None
    )
    return set(spans[1][within(spans[0], method, begin)])


def typed(
    nodes: Iterable[ast.AST],
    names: Sequence[str],
    classes: Mapping[str, Members],
) -> dict[str, str]:
    """Type each parameter of `names` by what `nodes` (a function's own) read of it (see the docstring).

    `classes`: the module's classes' members (see `members`).

    Returns:
      Each typed parameter's class, by its name.

    """
    read: dict[str, set[str]] = {name: set() for name in names}
    probed: set[str] = set()
    node: ast.AST
    for node in nodes:
        name: str
        attr: str
        probe: str
        match node:
            case ast.Attribute(value=ast.Name(id=name), attr=attr) if name in read and not attr.startswith(
                _DUNDER,
            ):
                read[name].add(attr)
            case ast.Call(func=ast.Name(id=probe), args=[ast.Name(id=name), *_]) if probe in _PROBES:
                probed.add(name)
            case _:
                pass
    found: dict[str, str] = {}
    each: set[str]
    for name, each in read.items():
        if len(each) < _LEAST or name in probed or any(each <= has for has in _BUILTIN_MEMBERS):
            continue
        matched: list[str] = [c for c, has in classes.items() if each <= has.names]
        root: list[str] = _root(classes, matched)
        library: frozenset[str] = _library(each)
        if len(root) == 1 and not library:
            found[name] = root[0]
        elif not matched and library:
            # The standard-library class every other with them is under, by its path (`pathlib.Path`):
            # the module spells it through an import (see `rules.calls`).
            found[name] = stdlib.root_class(library) or ""
        elif not matched:
            found[name] = _through_bases(classes, each)
    return {name: owner for name, owner in found.items() if owner}


def _through_bases(classes: Mapping[str, Members], read: set[str]) -> str:
    """Find the one class with every name of `read` among its members through every base.

    For a parameter no class has them all by its own module's lines: one whose base another file
    defines has them through it (`Read.whole`). Where several have them, the one every other is
    under, as for those that have them by the module's lines.

    Returns:
      Its name, as the module spells it; nothing where none has them, or several with no one of
      them above the others.

    """
    if not isinstance(classes, Read):
        return ""
    having: list[str] = [name for name in classes if read <= (classes.whole(name) or frozenset())]
    root: list[str] = _root(classes, having)
    return root[0] if len(root) == 1 else ""


def _root(classes: Mapping[str, Members], having: Sequence[str]) -> list[str]:
    """Find, of the classes `having` what's read, the one every other inherits from.

    Through the module's own classes and other checked files' (see `members`' `under`): a base, and
    the subclasses that have what it has. A cycle of bases has none.

    Returns:
      It alone; none, or more, where no one class is above the others.

    """
    return [c for c in having if all(other == c or c in classes[other].ancestors for other in having)]


def _library(read: set[str]) -> frozenset[str]:
    """Find the classes the standard-library tables hold that have every name of `read`.

    Returns:
      Their paths.

    """
    having: Mapping[str, frozenset[str]] = stdlib.member_classes()
    shared: frozenset[str] | None = None
    name: str
    for name in read:
        shared = having.get(name, frozenset()) if shared is None else shared & having.get(name, frozenset())
        if not shared:
            return frozenset()
    return shared or frozenset()
