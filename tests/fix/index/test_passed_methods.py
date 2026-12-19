"""A method under another module's decorator typed to give the function back: its return types its calls."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8

_Json: TypeAlias = dict[str, object]

_DECORATORS: Final = """
from collections.abc import Callable
from typing import Any, TypeVar

F = TypeVar("F", bound=Callable[..., Any])

def keep(func: F) -> F:
    return func

def deprecate(version: str) -> Callable[[F], F]:
    def decorate(func: F) -> F:
        return func
    return decorate

class Appender:
    def __init__(self, doc: str) -> None:
        self.doc = doc

    def __call__(self, func: F) -> F:
        return func

def opaque(func):
    def wrapper(*args):
        return str(func(*args))
    return wrapper
"""
_FRAME: Final = """
from pkg.deco import Appender, deprecate, keep, opaque

class Frame:
    @keep
    def kept(self) -> int:
        return 1

    @deprecate("1.0")
    def deprecated(self) -> str:
        return ""

    @Appender("doc")
    def appended(self) -> bytes:
        return b""

    @opaque
    def wrapped(self) -> float:
        return 1.0

class Sub(Frame):
    pass

class Override(Frame):
    def deprecated(self):
        return 1

class Declared(Frame):
    def deprecated(self) -> str:
        return ""

class Mixin:
    pass

class Plain(Mixin):
    pass

class Combo(Plain, Mixin, Exception):
    pass
"""
_USE: Final = """
from pkg.frame import Frame, Override, Sub

def f(frame: Frame, sub: Sub, override: Override) -> None:
    kept = frame.kept()
    deprecated = frame.deprecated()
    appended = frame.appended()
    wrapped = frame.wrapped()
    inherited = sub.deprecated()
    overridden = override.deprecated()
    print(kept, deprecated, appended, wrapped, inherited, overridden)
"""


def _write(path: Path, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")


def test_a_method_under_a_decorator_giving_it_back_is_typed_by_its_return(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Bare, a factory's, a class's instance's; a subclass in its file too; not one that wraps it."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("deco", _DECORATORS), ("frame", _FRAME), ("use", _USE)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    _ = cli.main(["--format=json", "--jobs=1", str(tmp_path / "pkg")])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    found: dict[str, str | None] = {
        str(result["message"]).split("'")[1]: None
        if result["fix"] is None
        else cast("str", cast("_Json", result["fix"])["annotation"])
        for result in results
        if str(result["path"]).endswith("use.py")
    }
    assert found == {
        "kept": "int",
        "deprecated": "str",
        "appended": "bytes",
        "wrapped": None,
        "inherited": "str",
        "overridden": "int",  # its own, by its `return`, not `Frame`'s `str`
    }
