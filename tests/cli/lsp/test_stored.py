"""`--infer-with`: the rounds kept in the hint store, and the hangs remembered beside it."""

import os
from pathlib import Path
from typing import Final

import pytest

from constricter.cli.lsp import connection, edits, remembered, stored
from constricter.fix.core.known import Offered
from constricter.fix.index.stubs.installed import cache_directory
from constricter.source.words import UTF8

_HINTS: Final = "hints"
_RECENT_ATTRIBUTE: Final = "_RECENT"

_XDG_CACHE_HOME: Final = "XDG_CACHE_HOME"
_PATH: Final = "PATH"
_TY: Final = "ty"


def test_a_stored_round_keeps_its_hints_and_hung_files(tmp_path: Path) -> None:
    """Each file's hints and edits, and the files the checker hung on, by the paths asked about."""
    found: connection.Found = {
        tmp_path / "a.py": {
            (2, 1): ("Shape", Offered("Shape", ("from shapes import Shape",))),
            (3, 5): ("int", None),
        },
        tmp_path / "b.py": {},
    }
    hung: frozenset[Path] = frozenset({tmp_path / "b.py"})
    stored.store("round", tmp_path, found, hung)
    assert stored.load("round", tmp_path, found) == (found, hung)
    assert stored.load("other", tmp_path, found) is None


def test_a_stored_round_unread_of_late_is_removed(tmp_path: Path) -> None:
    """Writing a round removes the entries no run has read for longer than they're kept."""
    stored.store("old", tmp_path, {}, frozenset())
    stored.store("recent", tmp_path, {}, frozenset())
    entries: Path = cache_directory().with_name(_HINTS)
    os.utime(entries / "old.json", (0, 0))
    stored.store("round", tmp_path, {}, frozenset())
    assert sorted(path.name for path in entries.iterdir()) == ["recent.json", "round.json"]


def test_a_rounds_key_rests_on_the_code_that_writes_its_hints(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """`edits`, which writes what the store keeps, as well as the code that asks."""
    code: Path = tmp_path / "edits.py"
    _ = code.write_text("before\n", encoding=UTF8)
    monkeypatch.setattr(edits, "__file__", str(code))
    files: dict[Path, str] = {tmp_path / "a.py": "x = 1\n"}
    before: str = stored.key(_TY, ["ty", "server"], tmp_path, files)
    _ = code.write_text("after\n", encoding=UTF8)
    assert stored.key(_TY, ["ty", "server"], tmp_path, files) != before


def test_a_rounds_key_rests_on_the_python_first_on_the_path(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """The one basedpyright asks for its packages, whatever `VIRTUAL_ENV` names."""
    files: dict[Path, str] = {tmp_path / "a.py": "x = 1\n"}
    before: str = stored.key(_TY, ["ty", "server"], tmp_path, files)
    name: str
    for name in ("python3", "python", "python.exe"):
        _ = (tmp_path / name).write_text("", encoding=UTF8)
        (tmp_path / name).chmod(0o755)
    monkeypatch.setenv(_PATH, os.pathsep.join((str(tmp_path), os.environ.get(_PATH, os.defpath))))
    assert stored.key(_TY, ["ty", "server"], tmp_path, files) != before


def test_a_hang_is_remembered_by_the_checker_and_the_text(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Not for another checker's executable or another text; nothing's kept where the cache can't be."""
    server: Path = tmp_path / "server"
    _ = server.write_text("", encoding=UTF8)
    assert not remembered.hung("a", [str(server)], "x = 1\n")
    remembered.remember("a", [str(server)], "x = 1\n")
    assert remembered.hung("a", [str(server)], "x = 1\n")
    assert not remembered.hung("a", [str(server)], "x = 2\n")
    assert not remembered.hung("a", [str(tmp_path / "gone")], "x = 1\n")
    _ = server.write_text("newer", encoding=UTF8)
    assert not remembered.hung("a", [str(server)], "x = 1\n")
    monkeypatch.setenv(_XDG_CACHE_HOME, str(server))  # a file: nothing can be made under it
    remembered.remember("a", [str(server)], "x = 3\n")
    assert not remembered.hung("a", [str(server)], "x = 3\n")


def test_a_hang_is_remembered_by_the_checkers_version(tmp_path: Path) -> None:
    """Where its environment has its distribution: not again for an install of the same version."""
    server: Path = tmp_path / "env" / "bin" / "a-server"
    server.parent.mkdir(parents=True)
    _ = server.write_text("", encoding=UTF8)
    installed: Path = tmp_path / "env" / "lib" / "python3.14" / "site-packages" / "a-1.0.dist-info"
    installed.mkdir(parents=True)
    remembered.remember("a", [str(server)], "x = 1\n")
    _ = server.write_text("written again", encoding=UTF8)
    assert remembered.hung("a", [str(server)], "x = 1\n")
    _ = installed.rename(installed.with_name("a-1.1.dist-info"))
    assert not remembered.hung("a", [str(server)], "x = 1\n")


def test_a_hang_is_remembered_by_the_files_path_of_late(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Whatever the file holds since, for `_RECENT` seconds; not another path's."""
    server: Path = tmp_path / "server"
    _ = server.write_text("", encoding=UTF8)
    path: Path = tmp_path / "m.py"
    remembered.remember("a", [str(server)], "x = 1\n", path)
    assert remembered.hung("a", [str(server)], "x: int = 1\n", path)
    assert not remembered.hung("a", [str(server)], "x: int = 1\n", tmp_path / "n.py")
    assert not remembered.hung("a", [str(server)], "x: int = 1\n")
    monkeypatch.setattr(remembered, _RECENT_ATTRIBUTE, -1.0)  # long ago, past a coarse clock (Windows')
    assert not remembered.hung("a", [str(server)], "x: int = 1\n", path)
    assert remembered.hung("a", [str(server)], "x = 1\n", path)
