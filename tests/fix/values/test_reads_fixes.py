"""`--fix` for what's read of an unannotated parameter whose members read are one class's of the module's."""

import ast
import textwrap
from pathlib import Path
from typing import Final, TypeAlias

import pytest

from constricter import Checks, FixPolicy, Offence, check_source
from constricter.cli import command as cli
from constricter.fix.core.known import Classes, Outside
from constricter.fix.libraries import stdlib
from constricter.fix.values import reads
from constricter.offences import UNANNOTATED_PARAMETER
from constricter.source.words import UTF8

# Each offence's fix and whether it's a guess.
_Fixed: TypeAlias = dict[str, tuple[str | None, bool]]
_READS: Final = FixPolicy(unsafe_select=frozenset({"reads"}))
_DAY_LOCALS: Final = frozenset({"y", "s"})
_DATE: Final = "datetime.date"
_SHOW: Final = "def show(row: Row, wide: Wide) -> None:"
SHOWN: Final = "    shown: list[str] = row.cells()\n"
WIDE: Final = "    wide: int = row.width\n"
SOURCE: Final = """
class Reader:
    size: int = 0
    '''A reader.'''

    def __init__(self):
        self.name = "r"

    def chunk(self) -> bytes:
        return b""


class Sized:
    size: int = 1


def use(reader, n, probed, typed: Reader):
    a = reader.name
    b = reader.chunk()
    c = reader.size
    d = n.size
    if isinstance(probed, Reader):
        pass
    e = probed.name
    f = probed.chunk()
    g = typed.name
    return a, b, c, d, e, f, g
"""


def _fixed(checks: Checks | None = None, source: str = SOURCE) -> _Fixed:
    found: list[Offence] = check_source(textwrap.dedent(source), checks=checks or Checks())
    return {o.name: (o.fix, o.unsafe) for o in found if len(o.name) == 1}


def test_a_parameter_is_typed_by_what_is_read_of_it() -> None:
    """Two members read of a parameter, one module class's alone: what's read of it is typed, as guesses."""
    assert _fixed() == {
        "a": ("str", True),
        "b": ("bytes", True),
        "c": ("int", True),
        "d": (None, False),  # one member read fits both classes
        "e": (None, False),  # probed: it's expected to be more than one type
        "f": (None, False),
        "g": ("str", True),  # `assigned`'s guess alone
    }


def test_trusted_reads_are_certain() -> None:
    """`unsafe-fix-select = ["reads"]` makes them certain, where they rest on nothing else."""
    trusted: _Fixed = _fixed(Checks(fixes=_READS))
    assert (trusted["a"], trusted["c"]) == (("str", True), ("int", False))


def test_a_shadowed_or_rebound_name_is_not_typed() -> None:
    """A class a name of the function shadows isn't the module's; a parameter it binds again isn't typed."""
    source: str = """
    class Reader:
        def __init__(self):
            self.name = "r"

        def chunk(self) -> bytes:
            return b""


    def shadowed(reader, Reader):
        a = reader.name
        b = reader.chunk()


    def rebound(reader):
        c = reader.name
        d = reader.chunk()
        reader = None
    """
    assert _fixed(source=source) == dict.fromkeys("abcd", (None, False))


def test_members_elsewhere_are_not_one_class() -> None:
    """Members two unrelated module classes have, or a builtin type or a stdlib class, aren't one's."""
    source: str = """
    class Stack:
        def append(self, item) -> None: ...
        def pop(self) -> int: ...


    class File:
        def read_text(self) -> str: ...
        stem: str = ""


    class Left:
        def run(self) -> int: ...
        def stop(self) -> int: ...


    class Right:
        def run(self) -> int: ...
        def stop(self) -> int: ...


    def use(stack, path, side):
        a = stack.pop()
        stack.append(1)
        b = path.read_text()
        c = path.stem
        d = side.run()
        e = side.stop()
    """
    assert _fixed(source=source) == dict.fromkeys("abcde", (None, False))


def test_a_base_is_taken_over_the_classes_inheriting_from_it() -> None:
    """Members a module class has, and others inheriting from it: that class's; a cycle of bases has none."""
    source: str = """
    class Machine:
        def run(self) -> int: ...
        def stop(self) -> str: ...


    class Fast(Machine):
        pass


    class Faster(Fast, Machine):
        pass


    class Loop(Cycle):
        def spin(self) -> int: ...
        def halt(self) -> int: ...


    class Cycle(Loop):
        pass


    def use(machine, looped):
        a = machine.run()
        b = machine.stop()
        c = looped.spin()
        d = looped.halt()
    """
    assert _fixed(source=source) == {
        "a": ("int", True),
        "b": ("str", True),
        "c": (None, False),
        "d": (None, False),
    }


def test_members() -> None:
    """A class's members: what its body binds, what its methods set on `self`, and its module bases'."""
    tree: ast.Module = ast.parse(
        textwrap.dedent(
            """
            import abc


            class Twice:
                pass


            class Twice:
                pass


            class Base(abc.ABC, Child):
                kept = 1
                one, two = 1, 2
                self_attr: int
                other.attr: int = 1
                pass

                @staticmethod
                def bare():
                    other.ignored = 1

                async def run(self, other):
                    self.ran = True
                    other.missed = 1
                    self.ran.deep = 1

                @property
                def sized(self):
                    self.size = 1

                class Inner:
                    inner_only = 1


            class Child(Base):
                child = 1


            class Grandchild(Child, Base):
                pass
            """,
        ),
    )
    found: reads.Read = reads.members(tree)
    names: frozenset[str] = frozenset(
        {"kept", "self_attr", "bare", "run", "ran", "sized", "size", "Inner", "child"},
    )
    assert found == {
        "Base": reads.Members(names, frozenset({"Child"})),
        "Child": reads.Members(names, frozenset({"Base"})),
        "Grandchild": reads.Members(names, frozenset({"Base", "Child"})),
    }
    assert found["Base"] is found["Base"]  # worked out once
    assert len(found) == len(list(found))


def test_readable() -> None:
    """A parameter is typed by its reads only where the function reads two names or more of it."""
    tree: ast.Module = ast.parse(
        textwrap.dedent(
            """
            class Machine:
                def go(self): ...
                def halt(self): ...


            def both(p, q):
                p.go()
                p.halt()
                q.go()


            def nested(p):
                def inner():
                    p.go()
                    p.halt()


            def dunder(p):
                p.__class__
                p.go()
            """,
        ),
    )
    found: reads.Read = reads.members(tree)
    functions: dict[str, ast.FunctionDef] = {
        node.name: node for node in tree.body if isinstance(node, ast.FunctionDef)
    }
    assert reads.readable(found, functions["both"], ["p", "q", "r"]) == {"p"}
    assert reads.readable(found, functions["nested"], ["p"]) == {"p"}  # within its span
    assert not reads.readable(found, functions["dunder"], ["p"])
    # Classes that don't say what the module reads: each may be typed.
    assert reads.readable({"Machine": found["Machine"]}, functions["dunder"], ["p"]) == {"p"}
    classless: reads.Read = reads.members(ast.parse("def f(p):\n    p.a\n    p.b\n"))
    assert not reads.readable(classless, functions["both"], ["p"])


def test_typed_reads_only_named_members() -> None:
    """A dunder read is the object's, not its class's; a probe through `hasattr` counts as one."""
    tree: ast.Module = ast.parse("p.__class__; p.go; p.halt; q.go; q.halt; hasattr(q, 'go'); hasattr(1, 'x')")
    classes: dict[str, reads.Members] = {
        "Machine": reads.Members(frozenset({"go", "halt", "__class__"}), frozenset()),
    }
    assert reads.typed(ast.walk(tree), ["p", "q"], classes) == {"p": "Machine"}
    # No class with them, and a table that says nothing of bases: no second look.
    unplugged: ast.Module = ast.parse("p.go; p.unplugged")
    assert not reads.typed(ast.walk(unplugged), ["p"], classes)


def test_a_class_another_checked_file_defines() -> None:
    """A class the file imports from another checked file, by its typed members and one spelling of it."""
    source: str = """
    import pkg.types as t
    from pkg.types import Row


    class Local:
        def run(self) -> int: ...
        def stop(self) -> int: ...


    def use(row, t, other, local):
        a = row.cells()
        b = row.width
        c = other.spin()
        d = other.halt()
        e = local.run()
        f = local.stop()


    def spun(other):
        g = other.spin()
        h = other.halt()
    """
    imported: Classes = Classes(
        {"Row": {"width": "int"}, "t.Row": {"width": "int"}},
        {
            "Row": {"cells": "list[str]"},
            "t.Row": {"cells": "list[str]"},
            "t.Other": {"spin": "int", "halt": "str"},
            "t.Twin": {"run": "int", "stop": "int"},
        },
    )
    outside: Outside = Outside(classes=imported, same=(frozenset({"Row", "t.Row"}), frozenset({"t.Gone"})))
    found: list[Offence] = check_source(textwrap.dedent(source), outside=outside)
    assert {o.name: (o.fix, o.unsafe) for o in found if len(o.name) == 1} == {
        "a": ("list[str]", True),
        "b": ("int", True),
        "c": (None, False),  # the parameter `t` shadows the module `t.Other` is spelled through
        "d": (None, False),
        "e": (None, False),  # `Local` and `t.Twin` both have them
        "f": (None, False),
        "g": ("int", True),
        "h": ("str", True),
    }


def test_a_standard_library_class_with_every_member_read() -> None:
    """`year` and `strftime` are `datetime.date`'s, under which every other class with them is: a guess.

    `stem` and `suffix` are `pathlib.PurePath`'s, but `zipfile.Path`'s too, under no one class;
    `read` and `seek` are a builtin file's; a module class with members a library class has too
    is one of two (see `test_members_elsewhere_are_not_one_class`).
    """
    source: str = """
    def when(day) -> None:
        y = day.year
        s = day.strftime("%Y")


    def where(path) -> None:
        a = path.stem
        b = path.suffix


    def read(stream) -> None:
        c = stream.read()
        stream.seek(0)
    """
    found: list[Offence] = check_source(textwrap.dedent(source), checks=Checks(parameters=True))
    fixed: _Fixed = {o.name: (o.fix, o.unsafe) for o in found if o.code == UNANNOTATED_PARAMETER}
    assert fixed == {
        "day": ("date", True),  # `from datetime import date`, added
        "path": (None, False),
        "stream": (None, False),
    }
    assert {o.name: o.fix for o in found if o.name in _DAY_LOCALS} == {"y": "int", "s": "str"}


# `datetime.date`'s every member read, its name and its module's bound by the module itself.
_UNNAMEABLE: Final = """\
date = datetime = None


def when(day) -> None:
    y = day.year
    s = day.strftime("%Y")
"""


def test_a_standard_library_class_the_module_cant_name_is_no_fix() -> None:
    """Where the module binds both the class's name and its module's, no import can be added."""
    found: list[Offence] = check_source(_UNNAMEABLE, checks=Checks(parameters=True))
    assert [o.fix for o in found if o.code == UNANNOTATED_PARAMETER] == [None]


def test_root_class() -> None:
    """The one class the others are under, by the tables; none for unrelated classes."""
    assert stdlib.root_class(["datetime.datetime", _DATE]) == _DATE
    assert stdlib.root_class([_DATE]) == _DATE
    assert stdlib.root_class(["pathlib.Path", "zipfile.Path"]) is None
    assert stdlib.root_class([]) is None


def test_the_cli_types_by_another_files_class(tmp_path: Path) -> None:
    """Checked with the file defining it, a class it imports types what's read of a parameter."""
    _ = (tmp_path / "rows.py").write_text(
        textwrap.dedent(
            """
            class Row:
                width: int = 0

                def cells(self) -> list[str]:
                    return []
            """,
        ),
        encoding=UTF8,
    )
    app: Path = tmp_path / "app.py"
    _ = app.write_text(
        "from rows import Row\n\n\ndef show(row):\n    shown = row.cells()\n    wide = row.width\n",
        encoding=UTF8,
    )
    _ = cli.main(["--fix", "-q", "--unsafe-fix-select", "reads", str(tmp_path)])
    fixed: str = app.read_text(encoding=UTF8)
    assert SHOWN in fixed
    assert WIDE in fixed


def test_the_cli_types_by_another_files_unannotated_class(tmp_path: Path) -> None:
    """Every member of a class another file defines counts, typed or not; a subclass's take its base's."""
    _ = (tmp_path / "rows.py").write_text(
        textwrap.dedent(
            """
            class Row:
                def __init__(self):
                    self.width = 0

                def cells(self):
                    return []

                def shown(self):
                    return True
            """,
        ),
        encoding=UTF8,
    )
    app: Path = tmp_path / "app.py"
    _ = app.write_text(
        textwrap.dedent(
            """
            from rows import Row


            class Wide(Row):
                def span(self):
                    return 2


            def show(row, wide) -> None:
                a = row.cells()
                b = row.shown()
                c = wide.span()
                d = wide.cells()
            """,
        ),
        encoding=UTF8,
    )
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--extend-select=LVA015", str(tmp_path)])
    fixed: str = app.read_text(encoding=UTF8)
    assert _SHOW in fixed


_STREAMS: Final = """
class Stream:
    def open(self):
        return 1

    def close(self):
        return 2
"""
_BUFFERED: Final = """
from streams import Stream


class Buffered(Stream):
    def flush(self):
        return 3

    def tell(self):
        return 4


class Tagged(Stream):
    def tell(self):
        return 5
"""
_LINED: Final = """
from buffered import Buffered


class Lined(Buffered):
    def tell(self):
        return 6
"""
_RUN: Final = """
from buffered import Buffered, Tagged
from lined import Lined
from streams import Stream


def one(stream) -> None:
    a = stream.open()
    b = stream.close()


def two(wide) -> None:
    c = wide.flush()
    d = wide.close()


def three(either) -> None:
    e = either.tell()
    g = either.close()
"""
_RAN: Final = (
    "def one(stream: Stream) -> None:",
    "def two(wide: Buffered) -> None:",
    "def three(either) -> None:",
)


def test_the_cli_types_by_a_class_that_has_what_is_read_through_another_files_base(tmp_path: Path) -> None:
    """Where no class has it all by its own file: `Buffered` has `flush`, and `Stream`'s `close`.

    So has `Lined` under it in a third file, which leaves `Buffered`, the one above. Not where two
    apart have it so (`Buffered` and `Tagged`): nothing says which. A class with it all by its own
    file is taken as before, whatever its subclasses have through it.
    """
    name: str
    text: str
    files: tuple[tuple[str, str], ...] = (
        ("streams", _STREAMS),
        ("buffered", _BUFFERED),
        ("lined", _LINED),
        ("app", _RUN),
    )
    for name, text in files:
        _ = (tmp_path / f"{name}.py").write_text(textwrap.dedent(text), encoding=UTF8)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--extend-select=LVA015", str(tmp_path)])
    fixed: str = (tmp_path / "app.py").read_text(encoding=UTF8)
    assert [line for line in fixed.splitlines() if line.startswith("def ")] == [*_RAN]


_SHAPES: Final = """
class Shape:
    def area(self):
        return 1

    def edges(self):
        return 2

    def label(self):
        return "shape"


class Blob:
    def area(self):
        return 3

    def label(self):
        return "blob"
"""
_SQUARES: Final = """
from shapes import Shape


class Square(Shape):
    def area(self):
        return 5

    def edges(self):
        return 4

    def side(self):
        return 6


class Tile(Square):
    def area(self):
        return 7

    def side(self):
        return 8

    def grout(self):
        return 9
"""
_DRAW: Final = """
from shapes import Blob, Shape
from squares import Square, Tile


class Stamp(Tile):
    def area(self):
        return 10

    def side(self):
        return 11


def base(shape) -> None:
    a = shape.area()
    b = shape.edges()


def middle(square) -> None:
    c = square.area()
    d = square.side()


def apart(thing) -> None:
    e = thing.area()
    f = thing.label()
"""
_DRAWN: Final = (
    "def base(shape: Shape) -> None:",
    "def middle(square: Square) -> None:",
    "def apart(thing) -> None:",
)


def test_the_cli_takes_the_class_every_other_with_what_is_read_is_under(tmp_path: Path) -> None:
    """A base in one file and its subclasses in others all bind what's read: the base is the type.

    `Shape`, which `Square` and `Tile` are under, each binding `area` and `edges` anew; `Square`
    for `area` and `side`, which `Tile` and the file's own `Stamp` bind too. Not where a class
    apart has it as well: `Blob`, with `Shape`'s `area` and `label`, is under neither.
    """
    name: str
    text: str
    for name, text in (("shapes", _SHAPES), ("squares", _SQUARES), ("app", _DRAW)):
        _ = (tmp_path / f"{name}.py").write_text(textwrap.dedent(text), encoding=UTF8)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--extend-select=LVA015", str(tmp_path)])
    fixed: str = (tmp_path / "app.py").read_text(encoding=UTF8)
    assert [line for line in fixed.splitlines() if line.startswith("def ")] == [*_DRAWN]


_DECLARED: Final = """
class Shape:
    width: int = 0

    def area(self) -> int:
        return 1

    def edges(self) -> int:
        return 2
"""
_RESTING: Final = "fix '"  # how `--show-fixes` starts a fix's line, before its name
_COPIED: Final = """
from shapes import Shape


def first(shape) -> None:
    kept = shape.area()
    wide = shape.width
    print(kept, wide, shape.edges())
"""
_LIKELY_ALONE: Final = """
from shapes import Shape


def first(shape) -> None:
    kept: int = shape.area()
    wide = shape.width
    print(kept, wide, shape.edges())
"""


def test_what_rests_on_a_read_parameter_lists_reads_among_its_kinds(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """What's computed from a parameter typed by its reads lists `reads` too: a set of its own.

    `method` with `reads` is a likely set, `attribute` with it isn't, and the parameter's own
    guess isn't: `--likely` writes the first and leaves the others.
    """
    _ = (tmp_path / "shapes.py").write_text(textwrap.dedent(_DECLARED), encoding=UTF8)
    app: Path = tmp_path / "app.py"
    _ = app.write_text(textwrap.dedent(_COPIED), encoding=UTF8)
    _ = cli.main(["--show-fixes", "--unsafe-fixes", "--extend-select=LVA015", str(tmp_path)])
    shown: list[str] = [line for line in capsys.readouterr().out.splitlines() if _RESTING in line]
    assert [line.rpartition(" [")[2] for line in shown] == [
        "reads] (a guess: --unsafe-fixes)",
        "method, reads] (a guess: --likely)",
        "attribute, reads] (a guess: --unsafe-fixes)",
    ]
    _ = cli.main(["--fix", "--likely", "-q", "--extend-select=LVA015", str(tmp_path)])
    assert app.read_text(encoding=UTF8) == textwrap.dedent(_LIKELY_ALONE)


def test_a_news_first_parameter_is_the_class_not_what_its_reads_say() -> None:
    """`cls` of `__new__` or `__init_subclass__` is `type[C]`, as a classmethod's: its reads guess no base."""
    source: str = """
    from typing import Self


    class Base:
        @classmethod
        def new(cls) -> Self:
            return cls()

        @classmethod
        def count(cls) -> int:
            return 1


    class Sub(Base):
        def __new__(cls, size):
            a = cls.new()
            b = cls.count()
            return a

        def __init_subclass__(cls):
            c = cls.count()

        @classmethod
        def make(cls):
            d = cls.new()
            return d

        @staticmethod
        def build(cls):
            e = cls.new()
            return e
    """
    assert _fixed(source=source) == {
        "a": ("Sub", False),  # as `d`, a classmethod's
        "b": ("int", False),
        "c": ("int", False),
        "d": ("Sub", False),
        "e": (None, False),  # a staticmethod's plain parameter: its one read fits both classes
    }
