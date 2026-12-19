"""A checked file's class's members declared on a base in a third file, in its method resolution order."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8

_Json: TypeAlias = dict[str, object]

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


def _write(path: Path, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")


def _fixes(root: Path, capsys: pytest.CaptureFixture[str]) -> dict[str, str | None]:
    """Check `root` in one process.

    Returns:
      Each name `use.py` binds, and its fix's annotation.

    """
    _ = cli.main(["--format=json", "--jobs=1", str(root)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    return {
        str(result["message"]).split("'")[1]: None
        if result["fix"] is None
        else cast("str", cast("_Json", result["fix"])["annotation"])
        for result in results
        if str(result["path"]).endswith("use.py")
    }


def test_a_method_on_a_base_in_a_third_file_is_followed(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """In Python's order, `Self` the receiver's class; not past a name bound before or a base out of sight."""
    name: str
    source: str
    for name, source in (
        ("__init__", ""),
        ("base", _ROOT),
        ("mid", _MID),
        ("side", _SIDE),
        ("frame", _FRAME),
        ("use", _USE),
    ):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys) == {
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
    name: str
    source: str
    for name, source in (("__init__", ""), ("shared", _SHARED), ("under", _UNDER), ("use", _USING)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys) == {
        "copied": "Under",  # `Top`'s `Self`, through `Both`'s two lines to it
        "computed": None,
        "inconsistent": None,  # `Top` before `Side`, which is under it: a `TypeError` to Python
    }
