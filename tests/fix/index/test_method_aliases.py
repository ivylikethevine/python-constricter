"""A method a class body binds to another method's name (`agg = aggregate`), in its own file and another."""

from pathlib import Path
from typing import Final

import pytest

from tests.fix.index import written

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


def test_an_alias_of_a_method_is_the_method(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Bound after the `def`, once: its declared return, `Self` the receiver's class, a property's too."""
    written.package(tmp_path, (("__init__", ""), ("frame", _FRAME), ("use", _USE)))
    assert written.fixes(tmp_path, capsys) == {
        "aggregated": "int",
        "cloned": "Sub",
        "early": None,  # bound before `later` is: a `NameError` in the class body
        "again": None,  # bound again to `None`
        "length": "int",
        "summed": "str",  # in its own file
    }
