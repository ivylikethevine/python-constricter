"""A package declaring no types: its function returning the class a `type[T]` parameter takes, a guess."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8
from tests.fix.index import written

_Json: TypeAlias = dict[str, object]
_DECLARED: Final = "declared"
_PROJECT: Final = "Project"
# No `py.typed`: `get` is read for its signature, the others aren't (a list of `T`; two overloads; a
# `T` no parameter's class gives).
SITE: Final = {
    "loosely/__init__.py": """
        import typing

        INSTANCE_TYPE = typing.TypeVar("INSTANCE")

        def _get(model, n=1, **kwargs):
            return model()

        G = get = _get

        def get(model: typing.Type[INSTANCE_TYPE], n: int = 1, **kwargs) -> INSTANCE_TYPE:
            return _get(model, n, **kwargs)

        def many(model: typing.Type[INSTANCE_TYPE]) -> list[INSTANCE_TYPE]:
            return [model()]

        @typing.overload
        def one(model: typing.Type[INSTANCE_TYPE]) -> INSTANCE_TYPE: ...
        @typing.overload
        def one(model: None) -> None: ...
        def one(model):
            return None if model is None else model()

        def loose(model, value: INSTANCE_TYPE) -> INSTANCE_TYPE:
            return value

        G = get
        H = get
        H = _get
    """,
}
USE: Final = """
from loosely import G, H, get, loose, many, one

class Project:
    pass

def f() -> None:
    got = get(Project, n=1)
    listed = many(Project)
    single = one(Project)
    kept = loose(Project, 1)
    aliased = G(Project)
    rebound = H(Project)
    print(got, listed, single, kept, aliased, rebound)
"""


ATTRIBUTED: Final = {
    "framed/__init__.py": """
        class Index:
            pass

        class Frame:
            columns: Index
            name: str = "x"

            def head(self) -> "Frame":
                return self

            @classmethod
            def from_records(cls, data) -> "Frame":
                return cls()

            @staticmethod
            def empty() -> "Frame":
                return Frame()
    """,
}
READS: Final = """
from framed import Frame

def f(frame: Frame) -> None:
    cols = frame.columns
    label = frame.name
    top = frame.head()
    missing = frame.other
    made = Frame.from_records([])
    blank = Frame.empty()
    print(cols, label, top, missing, made, blank)
"""


def test_an_untyped_packages_class_attributes_are_guesses(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`frame.columns`, declared `Index` in a package with no `py.typed`: a guess, as its methods' are.

    So are its classmethods' and staticmethods' returns, called on the class.
    """
    written.site(tmp_path, ATTRIBUTED, monkeypatch)
    use: Path = tmp_path / "project" / "use.py"
    use.parent.mkdir()
    _ = use.write_text(textwrap.dedent(READS), encoding=UTF8, newline="\n")
    _ = cli.main(["--format=json", "--jobs=1", "--unsafe-fixes", str(use)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    fixes: dict[str, _Json | None] = {
        str(result["message"]).split("'")[1]: cast("_Json | None", result["fix"]) for result in results
    }
    assert {name: None if fix is None else fix["annotation"] for name, fix in fixes.items()} == {
        "cols": "Index",  # imported for type checking
        "label": "str",
        "top": "Frame",  # a method's, as before
        "missing": None,
        "made": "Frame",
        "blank": "Frame",
    }
    assert all(fix is None or fix["unsafe"] for fix in fixes.values())
    assert [cast("_Json", fixes[name])["kinds"] for name in ("cols", "label")] == [[_DECLARED]] * 2
    assert all(
        _DECLARED in cast("list[str]", cast("_Json", fixes[name])["kinds"]) for name in ("made", "blank")
    )


def test_a_class_typed_signature_of_an_untyped_package_is_a_guess(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`get(Project)` a `Project`, as `declared`, and through `G = get`; none for its other signatures."""
    written.site(tmp_path, SITE, monkeypatch)
    use: Path = tmp_path / "project" / "use.py"
    use.parent.mkdir()
    _ = use.write_text(textwrap.dedent(USE), encoding=UTF8, newline="\n")
    _ = cli.main(["--format=json", "--jobs=1", str(use)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    fixes: dict[str, _Json | None] = {
        str(result["message"]).split("'")[1]: cast("_Json | None", result["fix"]) for result in results
    }
    each: _Json | None
    for each in (fixes["got"], fixes["aliased"]):  # `G = get`, as `get` is then: no constructor of a `G`
        assert each is not None
        assert each["annotation"] == _PROJECT
        assert each["unsafe"]
        assert _DECLARED in cast("list[str]", each["kinds"])
    # `H` bound to the untyped `_get` last.
    assert {name: fixes[name] for name in ("listed", "single", "kept", "rebound")} == dict.fromkeys(
        ("listed", "single", "kept", "rebound"),
    )
