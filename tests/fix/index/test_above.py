"""A checked file's class's members declared on a base in a third file, in its method resolution order."""

from pathlib import Path
from typing import Final

import pytest

from tests.fix.index import written

_ROOT: Final = """
from typing import Self

class Root:
    label: str = "root"

    def copy(self) -> Self:
        return self

    def size(self) -> int:
        return 1

    def again(self) -> "Root":
        return Root()

    def hidden(self) -> int:
        return 1

    def which(self) -> int:
        return 1
"""
_MID: Final = """
from pkg.base import Root

class Mid(Root):
    hidden = None
"""
_SIDE: Final = """
from pkg.base import Root

class Side(Root):
    def which(self) -> str:
        return "side"
"""
_FRAME: Final = """
from json import JSONDecoder

from pkg.base import Root
from pkg.mid import Mid
from pkg.side import Side

def mark(cls):
    return cls

@mark
class Frame(Mid, Side):
    def own(self) -> int:
        return 2

class Mixed(JSONDecoder, Root):
    pass
"""
_USE: Final = """
from pkg.frame import Frame, Mixed

def f(frame: Frame, mixed: Mixed) -> None:
    own = frame.own()
    copied = frame.copy()
    sized = frame.size()
    labelled = frame.label
    hid = frame.hidden()
    which = frame.which()
    unseen = mixed.size()
    named = frame.again()
    print(own, copied, sized, labelled, hid, which, unseen, named)

class Sub(Frame):
    def go(self) -> None:
        mine = self.size()
        print(mine)
"""


def test_a_method_on_a_base_in_a_third_file_is_followed(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """In Python's order, `Self` the receiver's class; not past a name bound before or a base out of sight."""
    written.package(
        tmp_path,
        (("__init__", ""), ("base", _ROOT), ("mid", _MID), ("side", _SIDE), ("frame", _FRAME), ("use", _USE)),
    )
    assert written.fixes(tmp_path, capsys) == {
        "own": "int",
        "copied": "Frame",
        "sized": "int",
        "labelled": "str",
        "hid": None,  # `Mid` binds it first, untyped
        "which": "str",  # `Frame`, `Mid`, `Side`, `Root`: `Side`'s, as Python's order has it
        "unseen": None,  # `JSONDecoder` comes first, and may have one
        "named": "Root",  # the class it names, not the receiver's
        "mine": "int",
    }


_TYPING: Final = """
from typing import TypeVar

FrameT = TypeVar("FrameT")
OtherT = TypeVar("OtherT")
"""
_GROUPED: Final = """
from typing import Generic, Self, TypeVar

from pkg.typing import FrameT, OtherT

T = TypeVar("T")

class Base(Generic[T]):
    obj: T

    def first(self) -> T:
        raise NotImplementedError

    def maybe(self) -> "T | None":
        return None

    def count(self) -> int:
        return 1

    def copy(self) -> Self:
        return self

class GroupBy(Base[FrameT]):
    def apply(self) -> FrameT:
        raise NotImplementedError

    def pair(self) -> "tuple[FrameT, int]":
        raise NotImplementedError

    def other(self) -> OtherT:
        raise NotImplementedError
"""
_FRAMES: Final = """
class Frame:
    pass
"""
_GENERIC: Final = """
from pkg.frames import Frame
from pkg.grouped import GroupBy

class FrameGroupBy(GroupBy[Frame]):
    def own(self) -> int:
        return 1

class OpenGroupBy(GroupBy):
    pass
"""
_GROUPS: Final = """
from pkg.generic import FrameGroupBy, OpenGroupBy

def f(grouped: FrameGroupBy, bare: OpenGroupBy) -> None:
    applied = grouped.apply()
    paired = grouped.pair()
    firsts = grouped.first()
    maybe = grouped.maybe()
    held = grouped.obj
    counted = grouped.count()
    copied = grouped.copy()
    other = grouped.other()
    unbound = bare.apply()
    sized = bare.count()
    print(applied, paired, firsts, maybe, held, counted, copied, other, unbound, sized)
"""


def test_a_generic_base_in_another_file_is_bound_by_the_subclass(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`FrameGroupBy(GroupBy[Frame])`: `GroupBy`'s imported `FrameT`, and `Base`'s `T` by it, are `Frame`."""
    written.package(
        tmp_path,
        (
            ("__init__", ""),
            ("typing", _TYPING),
            ("grouped", _GROUPED),
            ("frames", _FRAMES),
            ("generic", _GENERIC),
            ("use", _GROUPS),
        ),
    )
    assert written.fixes(tmp_path, capsys) == {
        "applied": "Frame",
        "paired": "tuple[Frame, int]",
        "firsts": "Frame",  # `Base[FrameT]`: `T` is `FrameT`, which is `Frame`
        "maybe": "Frame | None",
        "held": "Frame",
        "counted": "int",
        "copied": "FrameGroupBy",
        "other": None,  # a type variable no class binds
        "unbound": None,  # `GroupBy` bare: `FrameT` has no argument
        "sized": "int",  # naming none of them
    }


_ODD_BASES: Final = """
from typing import Generic, Self, TypeVar

from elsewhere import Thing as NotVar
from pkg.typing import FrameT

T = TypeVar("T")
U = TypeVar("U")

class Pair(Generic[T, U]):
    pass

class Odd(Pair[FrameT, NotVar]):
    def get(self) -> FrameT:
        raise NotImplementedError

class Again(Generic[FrameT]):
    def again(self) -> Self:
        return self

def make() -> type[Again]:
    return Again
"""
_ODD_CLASSES: Final = """
from pkg.frames import Frame
from pkg.odd import Again, Odd, make

class OddFrames(Odd[Frame, Frame]):
    pass

class AgainFrames(Again[Frame]):
    pass

class Made(Again[Frame], make()[Frame]):
    pass
"""
_ODD_USE: Final = """
from pkg.classes import AgainFrames, Made, OddFrames

def f(odd: OddFrames, again: AgainFrames, made: Made) -> None:
    got = odd.get()
    repeated = again.again()
    remade = made.again()
    print(got, repeated, remade)
"""


def test_a_generic_base_the_index_cant_bind_types_only_what_names_no_parameter(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A parameter imported that isn't a type variable, or a base that isn't a class subscripted: unbound."""
    written.package(
        tmp_path,
        (
            ("__init__", ""),
            ("typing", _TYPING),
            ("frames", _FRAMES),
            ("odd", _ODD_BASES),
            ("classes", _ODD_CLASSES),
            ("use", _ODD_USE),
        ),
    )
    assert written.fixes(tmp_path, capsys) == {
        "got": None,  # `NotVar` is a class: `Odd`'s parameters aren't read
        "repeated": "AgainFrames",  # `Self` alone: nothing to bind
        "remade": None,  # a computed base is out of sight
    }


_SHARED: Final = """
from typing import Self

class Top:
    def copy(self) -> Self:
        return self

    def size(self) -> int:
        return 1

class Left(Top):
    pass

class Right(Top):
    pass

class Both(Left, Right):
    pass

class Side(Top):
    pass

def make():
    return object
"""
_UNDER: Final = """
from pkg.shared import Both, Side, Top, make

class Under(Both):
    pass

class Made(make(), Top):
    pass

class Crossed(Top, Side):
    pass
"""
_USING: Final = """
from pkg.under import Crossed, Made, Under

def f(under: Under, made: Made, crossed: Crossed) -> None:
    copied = under.copy()
    computed = made.size()
    inconsistent = crossed.size()
    print(copied, computed, inconsistent)
"""


def test_a_line_python_cant_order_or_see_past_types_nothing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A computed base ends the line, a base order Python refuses has none; bases sharing one are followed."""
    written.package(tmp_path, (("__init__", ""), ("shared", _SHARED), ("under", _UNDER), ("use", _USING)))
    assert written.fixes(tmp_path, capsys) == {
        "copied": "Under",  # `Top`'s `Self`, through `Both`'s two lines to it
        "computed": None,
        "inconsistent": None,  # `Top` before `Side`, which is under it: a `TypeError` to Python
    }


# An installed package declaring its types: `Case` takes `Root`'s members in its own file; `Held` is
# generic. And one declaring none.
_KIT: Final = {
    "kit/py.typed": "",
    "kit/__init__.py": "from kit.cases import Case as Case, Held as Held\n",
    "kit/cases.py": """
        from typing import Generic, TypeVar

        T = TypeVar("T")

        class Client:
            def go(self) -> int: ...

        class Root:
            client: Client
            def size(self) -> int: ...

        class Case(Root):
            def own(self) -> str: ...

        class Held(Generic[T]):
            def size(self) -> int: ...
    """,
    "loose/__init__.py": "class Loose:\n    def size(self) -> int:\n        return 1\n",
}
_BASES: Final = """
from kit import Case, Held
from loose import Loose

class Base(Case):
    def mine(self) -> bytes:
        return b""

class HeldBase(Held[int]):
    pass

class LooseBase(Loose):
    pass
"""
_CASES: Final = """
from pkg.base import Base, HeldBase, LooseBase

class Sub(Base):
    def go(self) -> None:
        client = self.client
        went = self.client.go()
        sized = self.size()
        owned = self.own()
        mine = self.mine()
        print(client, went, sized, owned, mine)

def f(base: Base, held: HeldBase, loose: LooseBase) -> None:
    other = base.size()
    generic = held.size()
    untyped = loose.size()
    print(other, generic, untyped)
"""


def test_an_installed_class_that_declares_its_types_ends_the_line(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Under a checked file's base, its members are the subclass's: not a generic one's, nor an untyped's."""
    written.site(tmp_path, _KIT, monkeypatch)
    checked: Path = tmp_path / "project"
    written.package(checked, (("__init__", ""), ("base", _BASES), ("use", _CASES)))
    assert written.fixes(checked, capsys) == {
        "client": "Client",
        "went": "int",
        "sized": "int",  # `Root`'s, which `Case`'s file gives it
        "owned": "str",
        "mine": "bytes",
        "other": "int",
        "generic": None,  # its parameters aren't read
        "untyped": None,
    }


_FAR: Final = """
class Far:
    def far(self) -> int:
        return 1

    def keys(self) -> int:
        return 1
"""
_TABLES: Final = """
from pkg.far import Far

def make():
    return dict

class Table(dict, Far):
    pass

class Front(Far, dict):
    pass

class Failed(ValueError, Far):
    pass

list = make()

class Shadowed(list, Far):
    pass
"""
_WIDE: Final = """
from pkg.tables import Failed, Front, Shadowed, Table

class Wide(Table):
    def run(self) -> None:
        mine = self.far()
        print(mine)

def f(table: Table, wide: Wide, front: Front, failed: Failed, shadowed: Shadowed) -> None:
    far = table.far()
    own = table.keys()
    under = wide.far()
    first = front.keys()
    raised = failed.far()
    unseen = shadowed.far()
    print(far, own, under, first, raised, unseen)
"""


def test_a_builtin_base_in_another_file_is_passed_for_what_no_builtin_has(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A base in a third file, after `dict` or an exception: what the builtin has itself stays its own."""
    written.package(tmp_path, (("__init__", ""), ("far", _FAR), ("tables", _TABLES), ("use", _WIDE)))
    assert written.fixes(tmp_path, capsys) == {
        "mine": "int",
        "far": "int",
        "own": None,  # `dict`'s, which comes first
        "under": "int",
        "first": "int",  # `Far` comes before `dict`
        "raised": "int",
        "unseen": None,  # the module binds `list` itself: out of sight
    }


_COMMON: Final = """
class Shared:
    def isna(self) -> int | str:
        return 0

    def size(self) -> int:
        return 1
"""
_LEFT: Final = """
from pkg.shared import Shared

class Left(Shared):
    pass
"""
_RIGHT: Final = """
from pkg.shared import Shared

class Right(Shared):
    def isna(self) -> int:
        return 0
"""
_BOTH: Final = """
from pkg.left import Left
from pkg.right import Right

class Both(Left, Right):
    def f(self) -> None:
        masked = self.isna()
        sized = self.size()
        print(masked, sized)

class Under(Both):
    def g(self) -> None:
        under = self.isna()
        print(under)
"""


def test_a_files_own_class_takes_a_member_in_its_order_across_files(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`Both(Left, Right)`, both under `Shared`: `Right`'s override before `Shared`'s, as Python has it."""
    written.package(
        tmp_path,
        (("__init__", ""), ("shared", _COMMON), ("left", _LEFT), ("right", _RIGHT), ("both", _BOTH)),
    )
    assert written.fixes(tmp_path, capsys, "both.py") == {
        "masked": "int",  # `Right`'s, not `Shared`'s through `Left`
        "sized": "int",  # `Shared`'s, which no class before it binds
        "under": "int",  # through `Both`, a class of the file's own
    }


_BACKED: Final = """
from compiled_elsewhere import Backed

from pkg.shared import Shared

class Numpy(Backed, Shared):
    def isna(self) -> int:
        return 0
"""
_STRINGS: Final = """
from pkg.left import Left
from pkg.backed import Numpy

class Strings(Left, Numpy):
    def f(self) -> None:
        masked = self.isna()
        print(masked)
"""
_OUTSIDE: Final = """
from pkg.strings import Strings

def f(strings: Strings) -> None:
    outside = strings.isna()
    print(outside)
"""


def test_an_ancestor_waits_on_a_line_a_base_out_of_sight_ends(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`Shared`, above `Left`, may be in `Numpy`'s line past `Backed`: `Numpy`'s own first, as pandas's."""
    written.package(
        tmp_path,
        (
            ("__init__", ""),
            ("shared", _COMMON),
            ("left", _LEFT),
            ("backed", _BACKED),
            ("strings", _STRINGS),
            ("use", _OUTSIDE),
        ),
    )
    assert written.fixes(tmp_path, capsys, "strings.py") == {"masked": "int"}
    assert written.fixes(tmp_path, capsys) == {"outside": "int"}
