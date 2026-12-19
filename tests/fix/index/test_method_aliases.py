"""A method a class body binds to another method's name (`agg = aggregate`), in its own file and another."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8

_Json: TypeAlias = dict[str, object]

_FRAME: Final = """
from typing import Self

class Frame:
    def aggregate(self) -> int:
        return 1

    agg = aggregate

    def copy(self) -> Self:
        return self

    clone = copy

    early = later

    def later(self) -> int:
        return 1

    def twice(self) -> int:
        return 1

    again = twice
    again = None

    @property
    def size(self) -> int:
        return 1

    length = size

class Sub(Frame):
    pass
"""
_USE: Final = """
from pkg.frame import Frame, Sub

def f(frame: Frame, sub: Sub) -> None:
    aggregated = frame.agg()
    cloned = sub.clone()
    early = frame.early()
    again = frame.again()
    length = frame.length
    print(aggregated, cloned, early, again, length)

class Local:
    def total(self) -> str:
        return ""

    sum = total

    def go(self) -> None:
        summed = self.sum()
        print(summed)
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


def test_an_alias_of_a_method_is_the_method(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Bound after the `def`, once: its declared return, `Self` the receiver's class, a property's too."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("frame", _FRAME), ("use", _USE)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys) == {
        "aggregated": "int",
        "cloned": "Sub",
        "early": None,  # bound before `later` is: a `NameError` in the class body
        "again": None,  # bound again to `None`
        "length": "int",
        "summed": "str",  # in its own file
    }
