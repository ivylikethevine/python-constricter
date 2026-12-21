"""An installed package's private class a method returns, written as its nearest public base."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.fix.index import project, publics
from constricter.source.words import UTF8
from tests.fix.index import written

_Json: TypeAlias = dict[str, object]
_PUBLIC: Final = "public"
_BASE: Final = "Base"
_HELPER: Final = "Helper"
# A package declaring its types: `Client.get` returns `_Patched`, kept to `web.client`, under
# `_Inner`, under the public `Base`; `_Lone` has no public base, `_Twice` two bases.
SITE: Final = {
    "web/py.typed": "",
    "web/__init__.py": "",
    "web/response.py": """
        class Base:
            status: int

        class Other:
            pass
    """,
    "web/client.py": """
        from web._impl import Kept
        from web.response import Base, Other

        class _Inner(Base):
            raw: str

        class _Patched(_Inner):
            def json(self) -> dict[str, int]: ...

        class _Lone:
            pass

        class _Twice(Base, Other):
            pass

        class _Deep1(Base): ...
        class _Deep2(_Deep1): ...
        class _Deep3(_Deep2): ...
        class _Deep4(_Deep3): ...
        class _Deep5(_Deep4): ...

        class _Hidden(Kept): ...

        class Client:
            def get(self) -> _Patched: ...
            def lone(self) -> _Lone: ...
            def twice(self) -> _Twice: ...
            def deep(self) -> _Deep5: ...
            def hidden(self) -> _Hidden: ...
    """,
    "web/_impl.py": "class Kept:\n    pass\n",
}
USE: Final = """
from web.client import Client

def f(c: Client) -> None:
    got = c.get()
    print(got.status)
    read = c.get()
    print(read.json())
    inner = c.get()
    print(inner.raw)
    lone = c.lone()
    twice = c.twice()
    deep = c.deep()
    hidden = c.hidden()
    print(got, read, inner, lone, twice, deep, hidden)

top = Client().get()
"""
# A file binding the base's name itself can't write it; a checked file's class is its own.
TAKEN: Final = """
from helpers import make
from web.client import Client

Base = None

def g(c: Client) -> None:
    other = c.get()
    made = make()
    print(other, made)
"""
HELPERS: Final = "class Helper:\n    pass\n\ndef make() -> Helper:\n    return Helper()\n"
_NONE: Final = ("read", "inner", "lone", "twice", "deep", "hidden", "top")


def test_a_private_class_is_written_as_its_public_base_where_nothing_else_is_read(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A guess; none where the function reads what a private class adds, nor at a module's level."""
    written.site(tmp_path, SITE, monkeypatch)
    checked: Path = tmp_path / "project"
    checked.mkdir()
    _ = (checked / "use.py").write_text(textwrap.dedent(USE), encoding=UTF8, newline="\n")
    _ = (checked / "taken.py").write_text(textwrap.dedent(TAKEN), encoding=UTF8, newline="\n")
    _ = (checked / "helpers.py").write_text(HELPERS, encoding=UTF8, newline="\n")
    _ = cli.main(["--format=json", "--jobs=1", "--all-scopes", str(checked)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    fixes: dict[str, _Json | None] = {
        str(result["message"]).split("'")[1]: cast("_Json | None", result["fix"]) for result in results
    }
    got: _Json | None = fixes["got"]
    assert got is not None
    assert got["annotation"] == _BASE
    assert got["unsafe"]
    assert _PUBLIC in cast("list[str]", got["kinds"])
    assert {name: fixes[name] for name in (*_NONE, "other")} == dict.fromkeys((*_NONE, "other"))
    made: _Json | None = fixes["made"]
    assert made is not None
    assert made["annotation"] == _HELPER


def test_a_file_the_index_lacks_has_none() -> None:
    """Standard input's, or a notebook's: it can write nothing from another module."""
    assert not publics.publics(project.index([]), Path("absent.py"), {})
