"""`--fix` checking a file again where a fix imports a checked file's class it reads the members of."""

from pathlib import Path
from typing import Final

from constricter.cli import command as cli
from constricter.fix.index import crossed, project
from constricter.source.words import UTF8

_PY_GLOB: Final = "*.py"

_CLASS: Final = 'class TextIO:\n    encoding: str = "x"\n\n\nclass Other:\n    other: str = "x"\n'
_USE: Final = """
import tokenize


def f(p):
    with tokenize.open(p) as g:
        e = g.encoding
"""
_USE_FIXED: Final = "        e: str = g.encoding\n"


def test_a_fix_importing_a_class_types_what_the_file_reads_of_it_in_the_same_run(tmp_path: Path) -> None:
    """`g: TextIO`, from the standard-library tables: its members known only once the file spells it."""
    _ = (tmp_path / "typing.py").write_text(_CLASS, encoding=UTF8)
    use: Path = tmp_path / "use.py"
    _ = use.write_text(_USE, encoding=UTF8)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    assert _USE_FIXED in use.read_text(encoding=UTF8)


def test_what_a_file_reads_of_an_imported_class_is_told_by_its_members(tmp_path: Path) -> None:
    """Of a checked file's class alone, by a `from` import; nothing for a file the index doesn't have."""
    _ = (tmp_path / "typing.py").write_text(_CLASS, encoding=UTF8)
    use: Path = tmp_path / "use.py"
    _ = use.write_text(_USE, encoding=UTF8)
    catalog: project.Index = project.index(sorted(tmp_path.glob(_PY_GLOB)))
    assert crossed.reads_imported(catalog, use, ("from typing import TextIO",))
    assert not crossed.reads_imported(catalog, use, ("from typing import Other",))
    assert not crossed.reads_imported(catalog, use, ("from os import path", "import typing"))
    assert not crossed.reads_imported(catalog, tmp_path / "missing.py", ("from typing import TextIO",))


_QUERY: Final = """
from typing import Generic, TypeVar

T = TypeVar("T")


def marked(cls):
    return cls


class Item:
    size: int = 0


@marked
class Spare(Generic[T]):
    def spare(self) -> int:
        return 0


@marked
class Query(Generic[T]):
    def remove(self) -> int:
        return 0

    def first(self) -> T:
        raise LookupError
"""
_NODE: Final = """
from __future__ import annotations

from typing import TYPE_CHECKING, overload

if TYPE_CHECKING:
    from pkg.query import Item, Query, T


class Node:
    if TYPE_CHECKING:

        @overload
        def query(self, selector: str | None = None) -> Query[Item]: ...

        @overload
        def query(self, selector: type[T]) -> Query[T]: ...

    def query(self, selector: str | type[T] | None = None) -> Query[Item] | Query[T]:
        from pkg.query import Query

        return Query()

    def pick(self) -> Item:
        from pkg.query import Item

        return Item()
"""
_VIEW: Final = """
from pkg.node import Node


class View(Node):
    def clear(self):
        gone = self.query("a").remove()
        return gone

    def measure(self):
        size = self.pick().size
        return size

    def items(self):
        found = self.query("b")
        picked = self.pick()
        return found, picked
"""
_VIEW_FIXED: Final = """
from pkg.node import Node
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pkg.query import Item
    from pkg.query import Query


class View(Node):
    def clear(self):
        gone: int = self.query("a").remove()
        return gone

    def measure(self):
        size: int = self.pick().size
        return size

    def items(self):
        found: Query[Item] = self.query("b")
        picked: Item = self.pick()
        return found, picked
"""


def _package(tmp_path: Path) -> Path:
    """Write `pkg/`: a generic `Query` and a plain `Item`, a `Node` returning them, and `view.py` under it.

    Returns:
      `view.py`, which names neither class.

    """
    package: Path = tmp_path / "pkg"
    package.mkdir()
    name: str
    source: str
    for name, source in {"__init__": "", "query": _QUERY, "node": _NODE, "view": _VIEW}.items():
        _ = (package / f"{name}.py").write_text(source, encoding=UTF8)
    return package / "view.py"


def test_a_class_imported_for_type_checking_types_what_the_file_reads_of_it_in_the_same_run(
    tmp_path: Path,
) -> None:
    """A generic class's method and a plain one's attribute, each read above the fix importing the class."""
    view: Path = _package(tmp_path)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(view.parent)])
    assert view.read_text(encoding=UTF8) == _VIEW_FIXED


def test_what_a_file_reads_of_a_generic_class_is_told_by_its_own_members(tmp_path: Path) -> None:
    """`remove` is `Query`'s alone, a generic class's method: no plain table has it."""
    view: Path = _package(tmp_path)
    catalog: project.Index = project.index(sorted(view.parent.glob(_PY_GLOB)))
    assert crossed.reads_imported(catalog, view, ("from pkg.query import Query",))
    assert crossed.reads_imported(catalog, view, ("from pkg.query import Item",))
    assert not crossed.reads_imported(catalog, view, ("from pkg.query import Spare",))
