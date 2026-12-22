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

        def get(model: typing.Type[INSTANCE_TYPE], n: int = 1, **kwargs) -> INSTANCE_TYPE:
            return model()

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
    """,
}
USE: Final = """
from loosely import G, get, loose, many, one

class Project:
    pass

def f() -> None:
    got = get(Project, n=1)
    listed = many(Project)
    single = one(Project)
    kept = loose(Project, 1)
    aliased = G(Project)
    print(got, listed, single, kept, aliased)
"""


def test_a_class_typed_signature_of_an_untyped_package_is_a_guess(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`get(Project)` a `Project`, as `declared`; none for its other signatures."""
    written.site(tmp_path, SITE, monkeypatch)
    use: Path = tmp_path / "project" / "use.py"
    use.parent.mkdir()
    _ = use.write_text(textwrap.dedent(USE), encoding=UTF8, newline="\n")
    _ = cli.main(["--format=json", "--jobs=1", str(use)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    fixes: dict[str, _Json | None] = {
        str(result["message"]).split("'")[1]: cast("_Json | None", result["fix"]) for result in results
    }
    got: _Json | None = fixes["got"]
    assert got is not None
    assert got["annotation"] == _PROJECT
    assert got["unsafe"]
    assert _DECLARED in cast("list[str]", got["kinds"])
    # `G = get` is a function under a class's name: no constructor of a `G`.
    assert {name: fixes[name] for name in ("listed", "single", "kept", "aliased")} == dict.fromkeys(
        ("listed", "single", "kept", "aliased"),
    )
