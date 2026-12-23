"""`--infer-with`: the names a hint may use are classes and aliases the index knows, no generic one bare."""

import sys
from dataclasses import replace
from pathlib import Path
from typing import Final

import pytest

from constricter.fix.core.known import Guarded, Hints, Offered
from constricter.fix.index import crossed, offers, project
from constricter.source.words import UTF8

_BASEDPYRIGHT: Final = "basedpyright"
_PYREFLY: Final = "pyrefly"
_TY: Final = "ty"

_SHAPES: Final = """
from typing import Generic, TypeAlias, TypeVar

T = TypeVar("T")
sizes = 3


class Box(Generic[T]):
    pass


class Shape:
    pass


class Line:
    pass


def make() -> Shape:
    return Shape()


Pair = tuple[int, Shape]
Rows: TypeAlias = Shape
Boxes = list[Box[T]]
Same = Shape
if sizes:
    Either = Shape | Line
try:
    Lines = list[Line]
except NameError:
    pass
"""
_USE: Final = """
from typing import TYPE_CHECKING

from .shapes import Line, make

if TYPE_CHECKING:
    from decimal import Decimal
    from operator import itemgetter

    from elsewhere import Thing

    from . import shapes
    from .shapes import T, Box, Boxes, Line, Pair, Shape, make, sizes

x = make()
"""
_AT: Final = (1, 1)


def _package(tmp_path: Path) -> list[Path]:
    """Write `pkg/`: `shapes.py`, an `__init__.py` re-exporting from it, and `use.py`.

    Returns:
      Their paths, `use.py` last.

    """
    package: Path = tmp_path / "pkg"
    package.mkdir()
    paths: list[Path] = [package / "__init__.py", package / "shapes.py", package / "use.py"]
    sources: list[str] = ["from .shapes import Box as Crate\n", _SHAPES, _USE]
    path: Path
    source: str
    for path, source in zip(paths, sources, strict=True):
        _ = path.write_text(source, encoding=UTF8)
    return paths


@pytest.mark.parametrize(
    ("offered", "shown", "kept"),
    [
        (Offered("Shape", ("from .shapes import Shape",)), "Shape", True),
        (Offered("Shape", ("from pkg.shapes import Shape",)), "Shape", True),
        (Offered("Box[int]", ("from .shapes import Box",)), "Box[int]", True),
        (Offered("shapes.Box[int]", ("from .shapes import Box",)), "Box[int]", True),
        (Offered("Decimal", ("from decimal import Decimal",)), "Decimal", True),  # `hinted`'s to judge
        (Offered("Box", ("from .shapes import Box",)), "Box", False),  # a generic class, bare
        (Offered("Crate", ("from pkg import Crate",)), "Crate", False),  # through a re-export
        (Offered("B | None", ("from .shapes import Box as B",)), "B | None", False),
        (Offered("list[Box]", ("from .shapes import Box",)), "list[Box]", False),
        (Offered("shapes.Box[int]", ("from .shapes import Box",)), "Box", False),  # bare as it's shown
        (Offered("sizes", ("from .shapes import sizes",)), "sizes", False),  # not a class
        (Offered("Thing", ("from elsewhere import Thing",)), "Thing", False),  # not a checked file's
        (Offered("pkg.shapes.Shape", ("import pkg.shapes",)), "Shape", False),  # names no class
        (Offered("Shape", ("from v3.0.0.c import Shape",)), "Shape", False),  # no module's name
        (Offered("Pair", ("from .shapes import Pair",)), "Pair", True),  # a type alias: a subscript
        (Offered("Rows", ("from .shapes import Rows",)), "Rows", True),  # one annotated `TypeAlias`
        (Offered("Either | None", ("from .shapes import Either",)), "Either | None", True),  # under an `if`
        (Offered("Lines", ("from .shapes import Lines",)), "Lines", True),  # under a `try`
        (Offered("Boxes[int]", ("from .shapes import Boxes",)), "Boxes[int]", True),
        (Offered("Boxes", ("from .shapes import Boxes",)), "Boxes", False),  # a generic alias, bare
        (Offered("Same", ("from .shapes import Same",)), "Same", False),  # a bare name's: not indexed
    ],
)
def test_an_edits_import_must_name_a_class_and_no_generic_one_bare(
    tmp_path: Path,
    offered: Offered,
    shown: str,
    *,
    kept: bool,
) -> None:
    """A hint's name may be a module's, and a generic class shown bare has arguments unknown: no import.

    A type alias (a name annotated `TypeAlias`, or bound to a subscript or a union) is taken as a class is.
    """
    paths: list[Path] = _package(tmp_path)
    hints: tuple[Hints, ...] = (Hints(_BASEDPYRIGHT, {_AT: shown}, {_AT: offered}),)
    found: Hints = offers.vetted(project.index(paths), paths[-1], hints)[0]
    assert found.types == {_AT: shown}
    assert found.offered == ({_AT: offered} if kept else {})


def test_an_installed_packages_private_module_isnt_imported_from(tmp_path: Path) -> None:
    """A class a hint places in an installed package's private module may move with its next release."""
    paths: list[Path] = _package(tmp_path)
    private: Path = paths[1].with_name("_plane.py")
    _ = private.write_text("class Plane: ...\n", encoding=UTF8)
    catalog: project.Index = project.index([*paths, private])
    offered: Offered = Offered("Plane", ("from pkg._plane import Plane",))
    hints: tuple[Hints, ...] = (Hints(_PYREFLY, {_AT: "Plane"}, {_AT: offered}),)
    assert offers.vetted(catalog, paths[-1], hints)[0].offered == {_AT: offered}  # a checked file's
    catalog.modules["pkg._plane"] = replace(catalog.modules["pkg._plane"], installed=True)
    assert offers.vetted(catalog, paths[-1], hints)[0].offered == {}


def test_one_class_two_edits_import_by_two_statements_is_imported_by_the_first(tmp_path: Path) -> None:
    """A class re-exported (`pint`'s `Unit`, `pint.registry`'s) is one import, as the file writes it once."""
    paths: list[Path] = _package(tmp_path)
    first: Offered = Offered("Shape", ("from .shapes import Shape",))
    second: Offered = Offered("Shape", ("from pkg.shapes import Shape",))
    hints: tuple[Hints, ...] = (
        Hints(_BASEDPYRIGHT, {_AT: "Shape", (2, 1): "Shape"}, {(2, 1): second, _AT: first}),
    )
    assert offers.vetted(project.index(paths), paths[-1], hints)[0].offered == {_AT: first, (2, 1): first}


def test_a_hint_importing_a_namesake_of_a_guarded_class_is_dropped(tmp_path: Path) -> None:
    """The file imports `Shape` for type checking: another module's, judged by what it shows, would be it."""
    paths: list[Path] = _package(tmp_path)
    other: Path = paths[1].with_name("plane.py")
    _ = other.write_text("class Shape: ...\n", encoding=UTF8)
    shown: str
    for shown in ("Shape", "Shape["):  # read as the file's `Shape`, or as text that writes no name
        offered: Offered = Offered(shown, ("from pkg.plane import Shape",))
        hints: tuple[Hints, ...] = (Hints(_TY, {_AT: shown, (2, 1): "int"}, {_AT: offered}),)
        found: Hints = offers.vetted(project.index([*paths, other]), paths[-1], hints)[0]
        assert (found.types, found.offered) == ({(2, 1): "int"}, {})


def test_what_the_edits_import_is_each_name_one_statement_binds(tmp_path: Path) -> None:
    """A spelling of its class beside the file's own (`linked.same`): not a name two statements bind."""
    path: Path = _package(tmp_path)[-1]
    hints: tuple[Hints, ...] = (
        Hints(_TY, {}, {_AT: Offered("Shape", ("from .shapes import Shape", "from .shapes import Line"))}),
        Hints(_PYREFLY, {}, {_AT: Offered("Line", ("from elsewhere import Line",))}),
    )
    assert offers.imported(path, hints) == {
        "Shape": Guarded(("pkg.shapes", "Shape"), "from .shapes import Shape"),
    }


def test_hints_without_edits_are_left_as_they_are(tmp_path: Path) -> None:
    """Hints that offer nothing aren't looked at: a file the index doesn't have is no trouble."""
    hints: tuple[Hints, ...] = (Hints(_TY, {_AT: "int"}), Hints(_BASEDPYRIGHT))
    assert offers.vetted(project.index([]), tmp_path / "missing.py", hints) is hints


@pytest.mark.skipif(sys.version_info < (3, 12), reason="`type` statements are Python 3.12+")
def test_a_type_statement_is_an_alias(tmp_path: Path) -> None:
    """`type X = ...` is indexed as an alias, generic if it has type parameters of its own."""
    path: Path = tmp_path / "aliases.py"
    _ = path.write_text("type Pair = tuple[int, str]\ntype Many[T] = list[T]\n", encoding=UTF8)
    assert project.index([path]).modules["aliases"].aliases == {"Pair": False, "Many": True}


_MADE: Final = """
from typing import TypeVar

from typing_extensions import TypeAliasType

T = TypeVar("T")
Many = TypeAliasType("Many", list[T], type_params=(T,))
Listed = TypeAliasType("Listed", list[T], type_params=[T])
Plain = TypeAliasType("Plain", list[int])
Empty = TypeAliasType("Empty", list[int], type_params=())
"""


def test_an_alias_type_alias_type_makes_with_type_parameters_is_generic(tmp_path: Path) -> None:
    """As mcp's `ElicitationResult`: written bare it's missing its arguments, here and where it's imported."""
    made: Path = tmp_path / "made.py"
    _ = made.write_text(_MADE, encoding=UTF8)
    user: Path = tmp_path / "user.py"
    _ = user.write_text("from made import Many, Plain\n", encoding=UTF8)
    catalog: project.Index = project.index([made, user])
    assert catalog.modules["made"].aliases == {"Many": True, "Listed": True}
    assert {"Many", "Listed"} <= catalog.modules["made"].generics
    assert not {"Plain", "Empty"} & catalog.modules["made"].generics
    assert crossed.imported(catalog, user).generics == {"Many"}


def test_the_classes_a_file_imports_for_type_checking_are_its_own(tmp_path: Path) -> None:
    """Of a file's `if TYPE_CHECKING:` imports, the classes and aliases: no module, value, or what runs."""
    paths: list[Path] = _package(tmp_path)
    catalog: project.Index = project.index(paths)
    own: offers.Own = offers.own(catalog, paths[-1])
    assert own.guarded == {
        "Decimal": Guarded(("decimal", "Decimal"), None),
        "itemgetter": Guarded(("operator", "itemgetter"), None),
        "Box": Guarded(("pkg.shapes", "Box"), None),
        "Boxes": Guarded(("pkg.shapes", "Boxes"), None),
        "Pair": Guarded(("pkg.shapes", "Pair"), None),
        "Shape": Guarded(("pkg.shapes", "Shape"), None),
    }
    assert own.generics == {"itemgetter", "Box", "Boxes"}
    assert offers.own(catalog, tmp_path / "missing.py") == offers.Own()
    assert offers.own(catalog, tmp_path / "notebook.ipynb") == offers.Own()


@pytest.mark.parametrize(
    ("source", "kept"),
    [
        ("import enum\n\n\nclass Enum:\n    pass\n\n\nx = 1\n", False),  # `enum.Enum`, or its own?
        ("class Enum:\n    pass\n\n\nx = 1\n", True),  # its own alone
        ("import enum\n\n\nx = 1\n", True),  # nothing of its own of that name
    ],
)
def test_a_name_the_file_binds_and_a_module_it_imports_has_too_is_no_hint(
    tmp_path: Path,
    source: str,
    *,
    kept: bool,
) -> None:
    """As basedpyright writes `enum.Enum`: `Enum`, where the file may define an `Enum` of its own.

    What the hint shows is taken before its edit, so the hint goes whole, not its edit alone.
    """
    path: Path = tmp_path / "kinds.py"
    _ = path.write_text(source, encoding=UTF8)
    offered: Offered = Offered("MappingProxyType[str, Enum]", ("from types import MappingProxyType",))
    hints: tuple[Hints, ...] = (Hints(_BASEDPYRIGHT, {_AT: offered.text, (2, 1): "int"}, {_AT: offered}),)
    found: Hints = offers.vetted(project.index([path]), path, hints)[0]
    assert found.offered == ({_AT: offered} if kept else {})
    assert found.types == ({_AT: offered.text, (2, 1): "int"} if kept else {(2, 1): "int"})


@pytest.mark.parametrize("text", ["Decimal", "Decimal["])
def test_an_edit_nothing_can_call_ambiguous_is_kept(tmp_path: Path, text: str) -> None:
    """A file the index doesn't have binds no name; a text that doesn't parse writes none."""
    path: Path = tmp_path / "kinds.py"
    _ = path.write_text("x = 1\n", encoding=UTF8)
    offered: Offered = Offered(text, ("from decimal import Decimal",))
    hints: tuple[Hints, ...] = (Hints(_BASEDPYRIGHT, {_AT: text}, {_AT: offered}),)
    catalog: project.Index
    for catalog in (project.index([]), project.index([path])):
        assert offers.vetted(catalog, path, hints)[0].offered == {_AT: offered}


def test_a_class_a_whole_import_reexports_is_the_one_the_file_binds(tmp_path: Path) -> None:
    """`pandas.Index` is `pandas.core.indexes.base.Index`: a hint showing `Index` names the one class."""
    (tmp_path / "pkg").mkdir()
    _ = (tmp_path / "pkg" / "__init__.py").write_text(
        "from pkg.base import Index as Index\n",
        encoding=UTF8,
    )
    _ = (tmp_path / "pkg" / "base.py").write_text("class Index:\n    pass\n", encoding=UTF8)
    path: Path = tmp_path / "pkg" / "uses.py"
    _ = path.write_text("import pkg\nfrom pkg.base import Index\n\nx = 1\n", encoding=UTF8)
    offered: Offered = Offered("list[Index]", ())
    hints: tuple[Hints, ...] = (Hints(_BASEDPYRIGHT, {_AT: offered.text}, {_AT: offered}),)
    paths: list[Path] = [tmp_path / "pkg" / "__init__.py", tmp_path / "pkg" / "base.py", path]
    found: Hints = offers.vetted(project.index(paths), path, hints)[0]
    assert (found.types, found.offered) == ({_AT: offered.text}, {_AT: offered})


@pytest.mark.parametrize(
    ("package", "uses"),
    [
        ("class Index:\n    pass\n", "import pkg\nfrom pkg import Index\n\nx = 1\n"),  # the one it binds
        ("def Index() -> None:\n    pass\n", "import pkg\n\n\nclass Index:\n    pass\n\n\nx = 1\n"),
    ],
)
def test_a_whole_imports_name_that_is_no_other_class_leaves_the_hint(
    tmp_path: Path,
    package: str,
    uses: str,
) -> None:
    """The very name the file binds, or a whole-imported module's function of the name, is no other class."""
    (tmp_path / "pkg").mkdir()
    _ = (tmp_path / "pkg" / "__init__.py").write_text(package, encoding=UTF8)
    path: Path = tmp_path / "pkg" / "uses.py"
    _ = path.write_text(uses, encoding=UTF8)
    offered: Offered = Offered("list[Index]", ())
    hints: tuple[Hints, ...] = (Hints(_BASEDPYRIGHT, {_AT: offered.text}, {_AT: offered}),)
    found: Hints = offers.vetted(project.index([tmp_path / "pkg" / "__init__.py", path]), path, hints)[0]
    assert (found.types, found.offered) == ({_AT: offered.text}, {_AT: offered})


_MODELS: Final = "class Response:\n    pass\n\n\nclass Path:\n    pass\n"
_BOUND: Final = """
from typing import TYPE_CHECKING

import ext.events

from .models import Path, Response

if TYPE_CHECKING:
    from elsewhere import Pic
    from pkg import Image

x = 1


class Own:
    pass


Alias = Response
"""


def _bound(tmp_path: Path) -> list[Path]:
    """Write `pkg/`: `models.py`, `other.py` (another `Response`), `Image.py` (its `Image`), and `use.py`.

    `use.py` binds `Response` and `Path` to `models.py`'s, and `Image` to the module, for type checking.

    Returns:
      Their paths, `use.py` last.

    """
    package: Path = tmp_path / "pkg"
    package.mkdir()
    sources: dict[str, str] = {
        "__init__": "",
        "models": _MODELS,
        "other": "class Response:\n    pass\n",
        "Image": "class Image:\n    pass\n",
        "use": _BOUND,
    }
    paths: list[Path] = []
    name: str
    source: str
    for name, source in sources.items():
        path: Path = package / f"{name}.py"
        _ = path.write_text(source, encoding=UTF8)
        paths.append(path)
    return paths


@pytest.mark.parametrize(
    ("shown", "offered", "kept"),
    [
        ("Response", Offered("Response", ("from pkg.other import Response",)), None),  # httpcore's
        ("Response", Offered("Response", ("import pkg.other",)), None),  # its module's, bare
        ("list[Response]", Offered("list[Response]", ("from pkg.other import Response",)), None),
        ("Response", Offered("Response", ("from pkg.models import Response",)), "Response"),  # the file's own
        ("Response", Offered("Response", ("from .models import Response",)), "Response"),
        ("Response", Offered("Response", ("from pkg.other import Other",)), "Response"),  # says nothing of it
        ("list[Response]", Offered("list[Response]"), "list[Response]"),
        ("Path", Offered("Path", ("from pathlib import Path",)), None),  # the standard library's
        ("Image", Offered("Image", ("from pkg.Image import Image",)), None),  # the file's is the module
        ("Image", Offered("Image"), None),  # a module, written bare, edits or none
        ("Image", Offered("Image", ("from pkg import Image",)), None),  # the module, as the file binds it
        ("Image.Image", Offered("Image.Image"), "Image.Image"),  # through the module
        ("Image", Offered("Image.Image"), "Image.Image"),  # as the edit writes it
        ("Image", Offered("pkg.Image.Image", ("import pkg.Image",)), "pkg.Image.Image"),
        ("Pic", Offered("Pic", ("from elsewhere.Pic import Pic",)), None),  # a module the index hasn't
        ("Pic", Offered("Pic", ("from pkg.other import Response as Pic",)), "Pic"),  # the file's, unknown
        # An installed package's class the index didn't read (hypercorn's `list[Event]`, h2's): by
        # basedpyright's import, dropped; by ty's and pyrefly's dotted edit, written as the edit has it.
        ("list[Response]", Offered("list[Response]", ("from ext.events import Response",)), None),
        ("list[Response]", Offered("list[ext.events.Response]"), "list[ext.events.Response]"),
        ("Response", Offered("pkg.models.Response"), "Response"),  # dotted, the file's own
        ("Response", Offered("models.Response"), "Response"),  # through no module the file binds: unsaid
        ("Response", Offered("x.Response"), "Response"),  # through a name the file binds to a value
        ("Response", Offered("x[0].Response"), "Response"),  # through no name at all
        # A builtin's name the file doesn't bind, another module's class by the edit (numpy's `bool`):
        # placed in that module's stub, dropped; written through the module, taken as the edit has it.
        ("bool", Offered("bool", ("from ext.events import bool",)), None),
        ("bool", Offered("ext.events.bool"), "ext.events.bool"),
        ("tuple[bool, bool]", Offered("tuple[bool, ext.events.bool]"), None),  # one of the two, bare still
        ("bool", Offered("bool", ("from builtins import bool",)), "bool"),  # the builtin, said so
        ("list[bool]", Offered("list[ext.events.Thing]", ("import ext.events",)), "list[bool]"),
        # A name the file binds itself, by a class or an assignment, which the edit imports from
        # another module (marshmallow's `URL`, `validate`'s where `fields.py` has `URL = Url`).
        ("Alias", Offered("Alias", ("from pkg.other import Alias",)), None),
        ("Own", Offered("Own", ("from pkg.other import Own",)), None),
        ("Own", Offered("Own", ("from pkg.use import Own",)), "Own"),  # the file's own, by its module
        ("x", Offered("x", ("from pkg.models import Response as x",)), None),
        # A union naming one member twice is two classes (langchain's two `BaseModel`s): as the edit
        # tells them apart, or not at all.
        ("Response | None | Response", Offered("Response | None | Response"), None),
        (
            "type[Response] | type[Response]",
            Offered("type[pkg.models.Response] | type[pkg.other.Response]"),
            "type[pkg.models.Response] | type[pkg.other.Response]",
        ),
        ("Response |", Offered("Response |"), "Response |"),  # no expression: left to its judge
    ],
)
def test_a_hint_naming_another_thing_than_the_file_binds_is_dropped(
    tmp_path: Path,
    shown: str,
    offered: Offered,
    kept: str | None,
) -> None:
    """As sphinx's `img: Image` (its `Image` is `PIL.Image`) and httpx's `resp: Response` (httpcore's).

    A checker prints a class by its bare name, whatever the file binds that name to: where the file's
    is a module, or its edits import another class, the hint goes whole, unless its edit writes the
    class otherwise (`datetime.datetime`, where the file's `datetime` is the module).
    """
    paths: list[Path] = _bound(tmp_path)
    hints: tuple[Hints, ...] = (Hints(_PYREFLY, {_AT: shown, (2, 1): "int"}, {_AT: offered}),)
    found: Hints = offers.vetted(project.index(paths), paths[-1], hints)[0]
    assert found.types == ({(2, 1): "int"} if kept is None else {_AT: kept, (2, 1): "int"})


_KINDS: Final = "class Kind: ...\n\n\nclass Shown: ...\n\n\nclass Listed: ...\n"
_LIB: Final = """
from pkg.kinds import Kind, Listed, Shown as Shown

__all__ = ["Listed", "make"]

class Own: ...
def make() -> Kind: ...
"""
_THROUGH: Final = "import pkg.lib\nfrom pkg import lib, src\n\nx = lib.make()\n"
_KIND: Final = Offered("Kind", ("from pkg.kinds import Kind",))


def _stubbed(tmp_path: Path) -> tuple[project.Index, Path]:
    """Write `pkg/`: `kinds.py`, a stub alone `lib.pyi` and `src.py`, each importing `Kind`, and `use.py`.

    Returns:
      The index of `kinds.py` and `use.py`, with `lib` and `src` as installed modules are; and `use.py`.

    """
    package: Path = tmp_path / "pkg"
    package.mkdir()
    sources: dict[str, str] = {
        "__init__.py": "",
        "kinds.py": _KINDS,
        "use.py": _THROUGH,
        "lib.pyi": _LIB,
        "src.py": "from pkg.kinds import Kind\n",
    }
    name: str
    source: str
    for name, source in sources.items():
        _ = (package / name).write_text(source, encoding=UTF8)
    catalog: project.Index = project.index([package / name for name in list(sources)[:3]])
    for name in list(sources)[3:]:
        module: project.Module | None = project.read(package / name, f"pkg.{Path(name).stem}")
        assert module is not None
        catalog.modules[module.name] = module
    return catalog, package / "use.py"


@pytest.mark.parametrize(
    ("shown", "offered", "kept", "edited"),
    [
        ("list[lib.Kind]", None, None, False),  # pandas's `list[lib.ArrayLike]`: the stub's own import
        ("lib.Kind", Offered("pkg.lib.Kind"), None, False),  # however the module is spelled
        ("list[Kind]", Offered("list[lib.Kind]"), "list[Kind]", False),  # the edit alone goes
        ("lib.Kind", _KIND, "Kind", True),  # written as the edit has it
        ("lib.Shown", None, "lib.Shown", False),  # imported `as` itself
        ("lib.Listed", None, "lib.Listed", False),  # in its `__all__`
        ("pkg.lib.Own", None, "pkg.lib.Own", False),  # the stub's own class
        ("src.Kind", None, "src.Kind", False),  # a source file's imports are re-exported
        ("lib.make.Kind", None, "lib.make.Kind", False),  # through no module
        ("there.Kind", None, "there.Kind", False),  # through nothing the file binds
        ("<class 'lib.Kind'>", None, "<class 'lib.Kind'>", False),  # no expression: `hinted`'s to read
    ],
)
def test_a_name_through_a_stub_that_doesnt_reexport_it_is_no_hint(
    tmp_path: Path,
    shown: str,
    offered: Offered | None,
    kept: str | None,
    *,
    edited: bool,
) -> None:
    """A stub's `from m import X` makes `X` no attribute of it to a type checker: `lib.X` names nothing.

    Beside another hint with an edit: a file's hints are looked at only where one offers something.
    """
    catalog: project.Index
    use: Path
    catalog, use = _stubbed(tmp_path)
    other: tuple[int, int] = (2, 1)
    edits: dict[tuple[int, int], Offered] = (
        {other: _KIND} if offered is None else {other: _KIND, _AT: offered}
    )
    hints: tuple[Hints, ...] = (Hints(_PYREFLY, {_AT: shown, other: "Kind"}, edits),)
    found: Hints = offers.vetted(catalog, use, hints)[0]
    assert found.types == ({other: "Kind"} if kept is None else {_AT: kept, other: "Kind"})
    assert found.offered == ({other: _KIND, _AT: offered} if edited else {other: _KIND})
