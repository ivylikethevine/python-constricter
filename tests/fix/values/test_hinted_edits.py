"""`--infer-with`: what a hint's edits import, the aliases a hint declares, and checkers agreeing."""

import ast
import textwrap
from typing import Final

import pytest

from constricter import Checks, Offence, check_source
from constricter.fix.core import fixes
from constricter.fix.core.known import Hints, Known, Offered, Outside
from constricter.fix.values.hinted import type_alias
from constricter.offences import UNSEEN, FixPolicy
from tests.fix.values.hinting import AGREED_BY_THREE, CHECKER, DEFAULT, PYREFLY, TY, checked, hinted_fixes


def _offering(
    source: str,
    offered: dict[str, Offered],
    checks: Checks = DEFAULT,
    shown: str = "Shape",
) -> list[Offence]:
    """Check `source`, the checker hinting each name in `offered` as `shown`, with those edits.

    Returns:
      The offences.

    """
    text: str = textwrap.dedent(source)
    ends: dict[str, tuple[int, int]] = {
        node.id: (node.lineno, node.end_col_offset or 0)
        for node in ast.walk(ast.parse(text))
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store) and node.id in offered
    }
    hints: Hints = Hints(
        CHECKER,
        dict.fromkeys(ends.values(), shown),
        {where: offered[name] for name, where in ends.items()},
    )
    return check_source(text, checks=checks, outside=Outside(hints=(hints,)))


def _applied(source: str, offences: list[Offence]) -> str:
    """Apply `offences`' fixes to `source`.

    Returns:
      It, fixed.

    """
    return "".join(fixes.apply(source.splitlines(keepends=True), [o for o in offences if o.edit is not None]))


_USE: Final = "def f(q) -> None:\n    x = q.make()\n"
_SHAPE: Final = Offered("Shape", ("from shapes import Shape",))


@pytest.mark.parametrize(
    ("offered", "fixed"),
    [
        (_SHAPE, "    from shapes import Shape\ndef f(q) -> None:\n    x: Shape = q.make()\n"),
        (
            Offered("Shape", ("from .shapes import Shape",)),
            "    from .shapes import Shape\ndef f(q) -> None:\n    x: Shape = q.make()\n",
        ),
        (
            Offered("S", ("from shapes import Shape as S",)),
            "    from shapes import Shape as S\ndef f(q) -> None:\n    x: S = q.make()\n",
        ),
    ],
)
def test_a_class_the_hints_edits_import_is_imported_for_type_checking(offered: Offered, fixed: str) -> None:
    """A class the file doesn't bind is imported from where the checker's own edit says, unrun."""
    expected: str = "from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n" + fixed
    assert _applied(_USE, _offering(_USE, {"x": offered}, shown=offered.text)) == expected


_GENERATOR: Final = "from collections.abc import Generator\n"


@pytest.mark.parametrize(
    ("source", "offered", "fixed"),
    [
        (
            _USE,
            Offered("GeneratorType[int, None, None]", ("from types import GeneratorType",)),
            _GENERATOR + _USE.replace("x =", "x: Generator[int, None, None] ="),
        ),
        (
            "import types\n" + _USE,
            Offered("types.GeneratorType[str, None, None]"),
            "import types\n" + _GENERATOR + _USE.replace("x =", "x: Generator[str, None, None] ="),
        ),
        (
            "from types import GeneratorType\n" + _USE,
            Offered("GeneratorType[int, None, None]"),
            "from types import GeneratorType\n"
            + _GENERATOR
            + _USE.replace("x =", "x: Generator[int, None, None] ="),
        ),
    ],
)
def test_a_generators_class_is_as_checkers_type_one(source: str, offered: Offered, fixed: str) -> None:
    """A generator's class as ty prints it (`GeneratorType[...]`) is `Generator[...]`, as others type it."""
    assert _applied(source, _offering(source, {"x": offered}, shown=offered.text)) == fixed


def test_a_generators_class_nothing_imports_is_no_fix() -> None:
    """Neither the module nor the hint's edits say where `GeneratorType` is from."""
    unbound: Offered = Offered("GeneratorType[int, None, None]")
    assert [o.fix for o in _offering(_USE, {"x": unbound}, shown=unbound.text)] == [None]


def test_an_edit_importing_a_module_names_no_class() -> None:
    """`import shapes` says the module, not which of its names is a class: no fix."""
    module: Offered = Offered("shapes.Shape", ("import shapes",))
    assert [o.fix for o in _offering(_USE, {"x": module}, shown="shapes.Shape")] == [None]


def test_a_module_bodys_annotation_with_such_a_class_is_quoted() -> None:
    """Evaluated when the module runs, where the class isn't bound: the annotation is a string."""
    source: str = "x = make()\n"
    offences: list[Offence] = _offering(source, {"x": _SHAPE}, Checks(all_scopes=True))
    assert [o.fix for o in offences] == ['"Shape"']


def test_an_import_the_module_runs_is_used_before_one_is_added() -> None:
    """With the class's module imported, or the class under another name, the file names it that way."""
    assert [o.fix for o in _offering("import shapes\n" + _USE, {"x": _SHAPE})] == ["shapes.Shape"]
    assert [o.fix for o in _offering("from shapes import Shape as S\n" + _USE, {"x": _SHAPE})] == ["S"]


def test_a_name_the_module_binds_some_other_way_isnt_imported() -> None:
    """A parameter or a local named like the class would shadow the import, or it them: no fix."""
    source: str = "def g(Shape) -> None: ...\n" + _USE
    assert [o.fix for o in _offering(source, {"x": _SHAPE})] == [None]
    several: Offered = Offered("dict[Shape, Other]", ("from shapes import Shape", "from shapes import Other"))
    assert [o.fix for o in _offering(source, {"x": several})] == [None]


def test_two_hints_naming_one_class_share_its_import_and_a_namesake_has_no_fix() -> None:
    """The first hint's import is what the name means in the file: another module's class isn't it."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    y = q.make()\n    z = q.make()\n"
    other: Offered = Offered("Shape", ("from elsewhere import Shape",))
    offences: list[Offence] = _offering(source, {"x": _SHAPE, "y": _SHAPE, "z": other})
    assert [(o.name, o.fix) for o in offences] == [("x", "Shape"), ("y", "Shape"), ("z", None)]
    assert _applied(source, offences).count("import Shape") == 1


def test_a_name_no_edit_imports_has_no_fix() -> None:
    """An edit importing one of a hint's classes says nothing of another."""
    offered: Offered = Offered("dict[Shape, Other]", ("from shapes import Shape",))
    assert [o.fix for o in _offering(_USE, {"x": offered}, shown="dict[Shape, Other]")] == [None]


def test_an_annotation_is_written_as_the_hint_shows_it_or_as_its_edit_spells_it() -> None:
    """What the hint shows comes first, then its edit's spelling through a module the file imports."""
    counter: Offered = Offered("typing.Counter[str]")
    shown: list[Offence] = _offering("import typing\n" + _USE, {"x": counter}, shown="Counter[str]")
    assert [(o.fix, o.edit.imports if o.edit else None) for o in shown] == [
        ("Counter[str]", ("from collections import Counter",)),
    ]
    thing: Offered = Offered("things.Thing[str]")
    spelled: list[Offence] = _offering("import things\n" + _USE, {"x": thing}, shown="Thing[str]")
    assert [o.fix for o in spelled] == ["things.Thing[str]"]
    assert [o.fix for o in _offering(_USE, {"x": thing}, shown="Thing[str]")] == [None]


def test_an_edit_writing_a_generic_under_another_name_is_no_fix() -> None:
    """A generic alias ty's edit writes as its class keeps the alias's arguments: not the class's."""
    numpy: str = "import numpy as np\n" + _USE
    array: Offered = Offered("np.ndarray[np.float64]")
    assert [o.fix for o in _offering(numpy, {"x": array}, shown="NDArray[float64]")] == [None]
    nested: Offered = Offered("list[np.ndarray[np.float64]]")
    assert [o.fix for o in _offering(numpy, {"x": nested}, shown="list[_Array1D[float64]]")] == [None]
    both: Offered = Offered("np.ndarray[tuple[int], np.dtype[np.float64]]")
    shown: str = "ndarray[tuple[int], dtype[float64]]"
    assert [o.fix for o in _offering(numpy, {"x": both}, shown=shown)] == [both.text]


def test_an_edit_writing_a_generic_by_the_files_name_for_it_is_a_fix() -> None:
    """A name the file, or the edit's own import, binds to the class shown is that class."""
    renamed: Offered = Offered("T[str]")
    source: str = "from things import Thing as T\n" + _USE
    assert [o.fix for o in _offering(source, {"x": renamed}, shown="Thing[str]")] == ["T[str]"]
    imported: Offered = Offered("S[str]", ("from shapes import Shape as S",))
    assert [o.fix for o in _offering(_USE, {"x": imported}, shown="Shape[str]")] == ["S[str]"]
    assert [o.fix for o in _offering(_USE, {"x": Offered("Thing[")}, shown="Thing[")] == [None]


def test_a_well_known_class_is_imported_to_run_unless_the_edit_says_another() -> None:
    """A standard-library class a checker prints bare is imported as ever; a namesake, as its edit says."""
    standard: Offered = Offered("Path", ("from pathlib import Path",))
    mine: Offered = Offered("Path", ("from mine import Path",))
    offences: list[Offence] = [
        *_offering(_USE, {"x": standard}, shown="Path"),
        *_offering(_USE, {"x": mine}, shown="Path"),
    ]
    assert [(o.edit.imports, o.edit.guarded) if o.edit else None for o in offences] == [
        (("from pathlib import Path",), ()),
        (("from typing import TYPE_CHECKING",), ("from mine import Path",)),
    ]


@pytest.mark.parametrize(
    ("shown", "imported", "fix"),
    [
        ("itemgetter[str]", "from operator import itemgetter", "itemgetter[str]"),
        ("itemgetter", "from operator import itemgetter", None),  # a generic class, bare
        ("dict[str, itemgetter]", "from operator import itemgetter", None),
        ("IPv4Address", "from ipaddress import IPv4Address", "IPv4Address"),
        ("dict_keys[str, int]", "from _collections_abc import dict_keys", None),  # a private module
        ("SupportsRead[str]", "from _typeshed import SupportsRead", None),  # the stubs' own
        ("path", "from os import path", None),  # a module
        ("getLogger", "from logging import getLogger", None),  # a function
        ("Thing", "from mine._impl import Thing", "Thing"),  # not the standard library's
    ],
)
def test_a_standard_library_class_an_edit_imports_must_be_one_the_file_can_write(
    shown: str,
    imported: str,
    fix: str | None,
) -> None:
    """A class its tables know, from a public module, and no generic one without its arguments."""
    offered: Offered = Offered(shown, (imported,))
    assert [o.fix for o in _offering(_USE, {"x": offered}, shown=shown)] == [fix]


def test_a_generic_class_a_hint_shows_bare_is_no_fix() -> None:
    """A checker prints a generic class bare when it doesn't know its arguments: nothing to write."""
    source: str = """
    from typing import Generic, TypeVar

    T = TypeVar("T")


    class Box(Generic[T]): ...


    def f(q) -> None:
        x = q.make()
        y = q.make()
    """
    assert hinted_fixes(source, {"x": "Box", "y": "Box[int]"}) == [
        ("x", None, False),
        ("y", "Box[int]", True),
    ]


_ALIASES: Final = """
class Shape: ...


Json = dict[str, "Json"] | str
Pair = tuple[int, str]
Same = Shape


def f(q) -> None:
    Local = dict[str, int]
"""


@pytest.mark.parametrize(
    ("imports", "fix", "added"),
    [
        ("", "TypeAlias", ("from typing import TypeAlias",)),
        ("from typing import TypeAlias\n", "TypeAlias", ()),
        ("from typing_extensions import TypeAlias\n", "TypeAlias", ()),
        ("import typing as t\n", "t.TypeAlias", ()),
        (
            "import typing\nfrom typing_extensions import TypeAlias\n",
            "TypeAlias",
            (),
        ),  # the name itself first
        ("TypeAlias = 1\n", "typing.TypeAlias", ("import typing",)),
        ("TypeAlias = typing = 1\n", None, ()),  # no name is free to import it by
    ],
)
def test_a_composite_alias_is_declared_one(imports: str, fix: str | None, added: tuple[str, ...]) -> None:
    """`TypeAlias`, hinted for an alias's assignment, declares a module's alias made of other types.

    One written as a subscript or a union.

    Named as the module's imports can, else imported from `typing`. Never a bare class's alias, which
    declared one loses the class's type parameters, nor a function's local.
    """
    names: dict[str, str] = dict.fromkeys(("Json", "Pair", "Same", "Local"), "TypeAlias")
    offences: list[Offence] = [
        o for o in checked(imports + _ALIASES, names, Checks(all_scopes=True)) if o.name in names
    ]
    assert [(o.name, o.fix) for o in offences] == [
        ("Json", fix),
        ("Pair", fix),
        ("Same", None),
        ("Local", None),
    ]
    assert {o.edit.imports for o in offences if o.edit is not None} <= {added}


def test_a_hint_declares_an_alias_fix_alone_cant_vouch_for() -> None:
    """A union of a class an unchecked package defines: only the checker says it's a type (a guess)."""
    source: str = "from typing import TypeAlias\nfrom other import Thing\nMaybe = Thing | None\n"
    offences: list[Offence] = checked(source, {"Maybe": "TypeAlias"}, Checks(all_scopes=True))
    assert [(o.name, o.fix, o.unsafe) for o in offences] == [("Maybe", "TypeAlias", True)]
    assert [o.edit.kinds for o in offences if o.edit is not None] == [{"checker"}]


def test_an_alias_is_declared_only_for_what_could_be_a_type() -> None:
    """Not a value read through a subscript (`sctypes["float"][-1]`), nor a call; a `Literal`'s own values."""
    source: str = (
        "from typing import Literal, TypeAlias\n"
        "sctypes = {}\n"
        'MAX_FLOAT = sctypes["float"][-1]\n'
        "Made = make()[0]\n"
        "Mode = Literal[1, b'x', 'r']\n"
        'Json = dict[str, "Json"] | None | ...\n'
    )
    names: dict[str, str] = dict.fromkeys(("MAX_FLOAT", "Made", "Mode", "Json"), "TypeAlias")
    offences: list[Offence] = [o for o in checked(source, names, Checks(all_scopes=True)) if o.name in names]
    assert {o.name: o.fix for o in offences} == {
        "MAX_FLOAT": None,
        "Made": None,
        "Mode": "TypeAlias",
        "Json": "TypeAlias",
    }


def test_an_alias_is_declared_only_where_typealias_is_bound_by_then() -> None:
    """A module body's annotation is evaluated: an import of `TypeAlias` further down doesn't name it."""
    source: str = "Pair = tuple[int, str]\nfrom typing import TypeAlias\nJson = dict[str, int]\n"
    names: dict[str, str] = {"Pair": "TypeAlias", "Json": "TypeAlias"}
    offences: list[Offence] = checked(source, names, Checks(all_scopes=True))
    assert [(o.name, o.fix) for o in offences] == [("Pair", None), ("Json", "TypeAlias")]
    assert type_alias(Known({}, frozenset(), {}, {}), 1) is None  # a module not read for its imports
    old: list[Offence] = checked(
        "Pair = tuple[int, str]\n",
        {"Pair": "TypeAlias"},
        Checks(all_scopes=True, min_python=(3, 9)),
    )
    assert [o.fix for o in old] == [None]  # `typing.TypeAlias` is 3.10's
    spelled: list[Offence] = _offering(
        "import typing\ndef f(q) -> None:\n    x = q.kind\n",
        {"x": Offered("typing.TypeAlias")},
        shown="list[TypeAlias]",
    )
    assert [o.fix for o in spelled] == [None]  # nowhere else is it an annotation


def test_a_class_the_module_imports_for_type_checking_is_used_as_it_is() -> None:
    """A class the index finds among the module's `if TYPE_CHECKING:` imports: quoted in a module body."""
    source: str = """
    from typing import TYPE_CHECKING

    if TYPE_CHECKING:
        from shapes import Late, Shape, sizes

    x = make()


    def g(Late) -> None: ...


    def f(q) -> None:
        a = q.make()
        b = q.make()
        c = q.make()
    """
    hinted: dict[str, str] = {"x": "Shape", "a": "dict[str, Shape]", "b": "sizes", "c": "Late"}
    offences: list[Offence] = checked(source, hinted, Checks(all_scopes=True), ("Shape", "Late"))
    assert [(o.name, o.fix) for o in offences if o.name in hinted] == [
        ("x", '"Shape"'),
        ("a", "dict[str, Shape]"),
        ("b", None),  # not a class
        ("c", None),  # a parameter's name too
    ]
    assert all(o.edit is None or not (o.edit.imports or o.edit.guarded) for o in offences)


def test_a_hint_two_checkers_agree_on_rests_on_their_agreement() -> None:
    """A set of its own, `checker` with `agreed`; a later checker's unusable hint or other type isn't."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    y = q.make()\n    z = q.make()\n"
    first: Hints = Hints(TY, {(2, 5): "int", (3, 5): "int", (4, 5): "Unknown"})
    second: Hints = Hints(CHECKER, {(2, 5): "int", (3, 5): "str", (4, 5): "bytes"})
    third: Hints = Hints(PYREFLY, {(2, 5): "int", (3, 5): "Unknown", (4, 5): "bytes"})
    offences: list[Offence] = check_source(source, outside=Outside(hints=(first, second, third)))
    assert [(o.name, o.fix, sorted(o.edit.kinds) if o.edit else None) for o in offences] == [
        ("x", "int", ["agreed", "checker"]),
        ("y", "int", ["checker"]),
        ("z", "bytes", ["agreed", "checker"]),
    ]
    assert offences[0].edit is not None
    assert offences[0].edit.reason == AGREED_BY_THREE
    ignored: Checks = Checks(fixes=FixPolicy(ignore=frozenset({"agreed"})))
    alone: list[Offence] = check_source(source, checks=ignored, outside=Outside(hints=(first, second, third)))
    assert [sorted(o.edit.kinds) if o.edit else None for o in alone] == [["checker"]] * 3


_UNSEEN: Final = """
def make(q):
    return q


top = make(None)


def declared(q) -> int:
    return 1


def f(q) -> None:
    repos = make(q)
    group = repos.groups.get(q)
    direct = make(q).first
    typed = declared(q)
    loose = q.other()
    twice = make(q)
    twice = q
    reread = twice.value
"""


def test_a_hint_resting_on_a_call_of_a_function_declaring_no_return_is_marked() -> None:
    """Such a call mypy reads as `Any`: the hint is a set of its own (`unseen`), through names bound once."""
    # Where each name's hint goes: its line, and the column its name ends at.
    ends: dict[str, tuple[int, int]] = {
        "top": (6, 3),
        "repos": (14, 9),
        "group": (15, 9),
        "direct": (16, 10),
        "typed": (17, 9),
        "loose": (18, 9),
        "reread": (21, 10),
    }
    types: dict[tuple[int, int], str] = dict.fromkeys(ends.values(), "int")
    offences: list[Offence] = check_source(
        textwrap.dedent(_UNSEEN),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(TY, types), Hints(CHECKER, types))),
    )
    assert {o.name: sorted(o.edit.kinds) for o in offences if o.edit is not None and o.name in ends} == {
        "top": ["agreed", "checker", "unseen"],  # at the module's level too
        "repos": ["agreed", "checker", "unseen"],
        "group": ["agreed", "checker", "unseen"],
        "direct": ["agreed", "checker", "unseen"],
        "typed": ["call"],  # `--fix`'s own, before any hint
        "loose": ["agreed", "checker"],
        "reread": ["agreed", "checker"],  # `twice` is bound twice: its value isn't followed
    }


_GUESSED: Final = """
def make(q):
    return q


def f(q) -> None:
    repos: Repos = make(q)
    group = repos.groups.get(q)
    own: Repos = make(q)
    other = own.groups.get(q)
"""


def test_a_hint_read_through_a_name_an_earlier_round_guessed_is_marked() -> None:
    """A checker reads through the annotation as a declaration; one the file had is its author's."""
    ends: dict[str, tuple[int, int]] = {"group": (8, 9), "other": (10, 9)}
    types: dict[tuple[int, int], str] = dict.fromkeys(ends.values(), "int")
    guessed: frozenset[tuple[int, str]] = frozenset({(7, "repos")})
    offences: list[Offence] = check_source(
        textwrap.dedent(_GUESSED),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(CHECKER, types, guessed=guessed),)),
    )
    marked: dict[str, bool] = {
        o.name: UNSEEN in o.edit.kinds for o in offences if o.edit is not None and o.name in ends
    }
    assert marked == {"group": True, "other": False}


_RAISED: Final = """
from typing import Generic, TypeVar

Output = TypeVar("Output")


class Runs(Generic[Output]):
    def retried(self, q) -> None:
        first = q.first()
        cause = q.first()
        kept = q.first()
        plain = q.first()
        if q:
            raise first
        if kept:
            raise ValueError from cause
        raise plain
"""


def test_a_hint_naming_a_type_variable_for_a_name_the_function_raises_is_no_fix() -> None:
    """A type variable narrowed to an exception is printed as the variable; raised, or as the cause."""
    ends: dict[str, tuple[int, int]] = {"first": (9, 13), "cause": (10, 13), "kept": (11, 12)}
    types: dict[tuple[int, int], str] = {**dict.fromkeys(ends.values(), "Output"), (12, 13): "ValueError"}
    offences: list[Offence] = check_source(
        textwrap.dedent(_RAISED),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(CHECKER, types),)),
    )
    assert {o.name: o.fix for o in offences if o.name in {*ends, "plain"}} == {
        "first": None,
        "cause": None,
        "kept": "Output",
        "plain": "ValueError",
    }


_UNSEEN_MEMBERS: Final = """
import other
from functools import cached_property


def make(q):
    return q


class Base:
    @property
    def repos(self):
        return make(1)

    @property
    def typed(self) -> int:
        return 1

    @property
    def hidden(self):
        return 1

    def method(self):
        return 1


class Mid(Base):
    hidden: int = 1
    declared: int

    def __init__(self, q) -> None:
        self.db = make(q)
        self.declared = make(q)
        self.plain = q


class Side(other.Thing):
    @property
    def late(self):
        return 1


class Controller(Mid, Side, Missing):
    @cached_property
    def repo(self):
        return self.repos.groups

    def run(self, q) -> None:
        a = self.repos.groups.get(q)
        b = self.repo.get(q)
        c = self.db.users.get(q)
        d = self.late.get(q)
        e = self.typed.get(q)
        f = self.hidden.get(q)
        g = self.declared.get(q)
        h = self.plain.get(q)
        i = self.method.get(q)
        j = q.repos.get(q)


class Loop(Loop):
    def run(self, q) -> None:
        k = self.repos.get(q)
"""


def test_a_hint_resting_on_a_property_declaring_no_return_is_marked() -> None:
    """Read on `self`: the class's own or a base's in the module, and an attribute stored from such a call."""
    names: str = "abcdefghijk"
    lines: list[str] = textwrap.dedent(_UNSEEN_MEMBERS).splitlines()
    ends: dict[str, tuple[int, int]] = {
        name: (at, line.index(f" {name} = ") + 2)
        for at, line in enumerate(lines, 1)
        for name in names
        if f" {name} = self." in line or f" {name} = q." in line
    }
    types: dict[tuple[int, int], str] = dict.fromkeys(ends.values(), "int")
    offences: list[Offence] = check_source(
        textwrap.dedent(_UNSEEN_MEMBERS),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(TY, types), Hints(CHECKER, types))),
    )
    marked: dict[str, bool] = {
        o.name: UNSEEN in o.edit.kinds for o in offences if o.edit is not None and o.name in ends
    }
    assert marked == {
        "a": True,  # `Base`'s property, two classes up
        "b": True,  # its own `cached_property`
        "c": True,  # `Mid` stores `make(q)` in it
        "d": True,  # `Side`'s, whose own base is out of the module
        "e": False,  # declared
        "f": False,  # `Mid` binds it before `Base`'s property
        "g": False,  # declared in `Mid`'s body, whatever is stored
        "h": False,
        "i": False,  # a method, not a property
        "j": False,  # not on `self`
        "k": False,  # a class under itself has none
    }


_UNSEEN_ABOVE: Final = """
import other


class Controller(other.Base):
    def run(self, q) -> None:
        a = self.repos.get(q)
        b = self.plain.get(q)
"""


def test_a_hint_resting_on_another_files_bases_property_is_marked() -> None:
    """What the index says a class reads on `self` of a base in another checked file, and nothing else."""
    lines: list[str] = textwrap.dedent(_UNSEEN_ABOVE).splitlines()
    ends: dict[str, tuple[int, int]] = {
        name: (at, line.index(f" {name} = ") + 2)
        for at, line in enumerate(lines, 1)
        for name in "ab"
        if f" {name} = self." in line
    }
    types: dict[tuple[int, int], str] = dict.fromkeys(ends.values(), "int")
    offences: list[Offence] = check_source(
        textwrap.dedent(_UNSEEN_ABOVE),
        checks=Checks(all_scopes=True),
        outside=Outside(
            hints=(Hints(TY, types), Hints(CHECKER, types)),
            unseen={"Controller": frozenset({"repos"}), "Gone": frozenset({"plain"})},
        ),
    )
    marked: dict[str, bool] = {
        o.name: UNSEEN in o.edit.kinds for o in offences if o.edit is not None and o.name in ends
    }
    assert marked == {"a": True, "b": False}


_MISBINDS: Final = """
from typing import TYPE_CHECKING

SSLContext = None
try:
    from ssl import SSLContext
except ImportError:
    pass

if TYPE_CHECKING:
    Address = str
else:
    class Address:
        pass


def f(q) -> None:
    context = q.make()
    other = q.make()
"""


def test_a_hint_naming_a_variable_or_for_a_declared_name_is_no_fix() -> None:
    """A name bound to a plain value is a variable, never a type; one a `class` declares isn't annotated."""
    types: dict[tuple[int, int], str] = {(11, 11): "str", (18, 11): "SSLContext", (19, 9): "int"}
    offences: list[Offence] = check_source(
        textwrap.dedent(_MISBINDS),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(TY, types),)),
    )
    assert {o.name: o.fix for o in offences if o.name in {"Address", "context", "other"}} == {
        "Address": None,
        "context": None,
        "other": "int",
    }


_HELD: Final = """
class Parser:
    pass


_parser = Parser
only = [_parser]
both = (str, bytes)
table = {"a": _parser}
kinds = (int, 3)
count = 3
"""


def test_a_hint_naming_what_its_display_holds_as_a_type_is_no_fix() -> None:
    """A class a display holds, printed by the name it's read through, isn't its elements' type.

    Basedpyright prints so a class object read through a name the module binds to the class; a
    hint with a `type[...]` says which elements are classes, and is kept.
    """
    types: dict[tuple[int, int], str] = {
        (7, 4): "list[_parser]",
        (8, 4): "tuple[str, bytes]",
        (9, 5): "dict[str, _parser]",
        (10, 5): "tuple[type[int], int]",
        (11, 5): "int",
    }
    offences: list[Offence] = check_source(
        textwrap.dedent(_HELD),
        checks=Checks(all_scopes=True),
        outside=Outside(hints=(Hints(TY, types),)),
    )
    assert {o.name: o.fix for o in offences if o.name in {"only", "both", "table", "kinds", "count"}} == {
        "only": None,
        "both": None,
        "table": None,
        "kinds": "tuple[type[int], int]",
        "count": "int",
    }


_ALIASED: Final = """
class Runs:
    pass


Application = type[Runs]


def f(app: Application, pick) -> None:
    instance = app()
    maybe = app()
    count = pick()
"""


def test_a_hint_naming_an_alias_of_a_class_type_for_a_calls_result_is_no_fix() -> None:
    """A call's result printed by the alias its class was read through names the class, not the instance."""
    types: dict[tuple[int, int], str] = {
        (10, 12): "Application",
        (11, 9): "Application | None",
        (12, 9): "int",
    }
    offences: list[Offence] = check_source(
        textwrap.dedent(_ALIASED),
        outside=Outside(hints=(Hints(TY, types),)),
    )
    assert {o.name: o.fix for o in offences} == {"instance": None, "maybe": None, "count": "int"}


_LATER: Final = """
def f(pairs, again, unknown) -> None:
    item = "a"
    print(item)
    item = pairs.get()
    print(item)
    kept = "a"
    print(kept)
    kept = again.get()
    print(kept)
    loose = "a"
    print(loose)
    loose = unknown.get()
    print(loose)
"""


def test_a_later_binding_a_checker_hints_another_type_takes_the_fix() -> None:
    """`item = "a"`, later bound to what a checker hints vaguely, no fix in itself: still another type."""
    types: dict[tuple[int, int], str] = {(5, 8): "dict[str, Any]", (9, 8): "str", (13, 9): "Unknown"}
    offences: list[Offence] = check_source(
        textwrap.dedent(_LATER),
        outside=Outside(hints=(Hints(TY, types),)),
    )
    assert {o.name: o.fix for o in offences if o.line in {3, 7, 11}} == {
        "item": None,
        "kept": "str",  # the same type
        "loose": "str",  # one the checker doesn't know either: a guess, as before (`rebound`)
    }


def test_the_first_checker_whose_hint_is_usable_wins() -> None:
    """With two checkers, the first named whose hint the file can use types the name."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    y = q.make()\n"
    first: Hints = Hints(TY, {(2, 5): "Unknown", (3, 5): "int"})
    second: Hints = Hints(CHECKER, {(2, 5): "str", (3, 5): "bytes"})
    offences: list[Offence] = check_source(source, outside=Outside(hints=(first, second)))
    assert [(o.name, o.fix, o.edit.reason if o.edit else None) for o in offences] == [
        ("x", "str", "basedpyright's inferred type"),
        ("y", "int", "ty's inferred type"),
    ]
