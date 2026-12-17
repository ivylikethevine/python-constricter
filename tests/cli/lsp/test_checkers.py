"""`--infer-with`'s checkers: the memory their servers get, which of them run, and the options naming them."""

import os
import shutil
import subprocess
import sys
import warnings
from pathlib import Path
from typing import Final

import pytest

from constricter import check_source
from constricter.cli.lsp import connection, hints, protocol
from constricter.cli.options import Options
from constricter.source.words import ASCII, UTF8
from tests.cli.lsp.fakes import fake

_AVAILABLE_MEMORY: Final = "available_memory"
_CHECKER: Final = "basedpyright"
_ERROR: Final = "error"
_EXECUTABLE: Final = "executable"
_MEMINFO_ATTRIBUTE: Final = "_MEMINFO"
_PYREFLY: Final = "pyrefly"
_RUN: Final = "run"
_RUNS_TARGET: Final = "constricter.cli.options.runs"
_SLOW: Final = "slow"
_SYSCONF: Final = "sysconf"
_TIMEOUT_ATTRIBUTE: Final = "_TIMEOUT"
_TY: Final = "ty"
_WHICH: Final = "which"


@pytest.mark.parametrize(
    ("asked", "available", "budget"),
    [
        (None, 64 << 30, hints.MEMORY),  # the default, where there's plenty
        (None, 6 << 30, 3 << 30),  # half what's available, where that's less
        (None, None, 0),  # nothing known: one server
        (32 << 30, 64 << 30, 32 << 30),  # asked for, and there
        (32 << 30, 16 << 30, 16 << 30),  # asked for, but only what's there
        (32 << 30, None, 32 << 30),
    ],
)
def test_a_checkers_memory_is_asked_for_or_a_sensible_share(
    asked: int | None,
    available: int | None,
    budget: int,
) -> None:
    """`--infer-memory`, within what's available; by default 8 GB, within half of it."""
    assert hints.budget(asked, available) == budget


def test_servers_are_as_many_as_fit_in_memory(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Big files take more memory a server: fewer of them fit, but one always does."""
    fake(monkeypatch)  # no checker needs installing to count its servers
    monkeypatch.setattr(hints, _AVAILABLE_MEMORY, lambda: 64 << 30)
    small: dict[Path, str] = {tmp_path / f"m{n}.py": "x = 1\n" for n in range(200)}
    big: dict[Path, str] = {tmp_path / f"m{n}.py": "x" * (1 << 20) for n in range(200)}  # 200 MB of files
    checker: hints.Checker = hints.Checker(_CHECKER, tmp_path, 8, 8 << 30)
    assert [checker.wanted(small), checker.wanted(big)] == [4, 1]
    assert hints.Checker(_CHECKER, tmp_path, 8, 1 << 20).wanted(small) == 1
    # One whose servers each hold their share of the files: their memory is counted once among them.
    sharing: hints.Checker = hints.Checker(_PYREFLY, tmp_path, 8, 40 << 30)
    tight: hints.Checker = hints.Checker(_PYREFLY, tmp_path, 8, 24 << 30)
    assert [sharing.wanted(small), sharing.wanted(big), tight.wanted(big)] == [4, 4, 1]
    assert protocol.SERVERS[_PYREFLY].fitting(1 << 30, 200 << 20) == 0


def test_available_memory_is_what_the_system_says(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Linux's `MemAvailable`; elsewhere half of all the memory there is; or nothing known."""
    meminfo: Path = tmp_path / "meminfo"
    _ = meminfo.write_text("MemTotal: 4000 kB\nMemAvailable: 3000 kB\n", encoding=ASCII)
    monkeypatch.setattr(hints, _MEMINFO_ATTRIBUTE, meminfo)
    assert hints.available_memory() == 3000 * 1024
    monkeypatch.setattr(hints, _MEMINFO_ATTRIBUTE, tmp_path / "missing")
    sizes: dict[str, int] = {"SC_PHYS_PAGES": 1000, "SC_PAGE_SIZE": 4096}
    monkeypatch.setattr(os, _SYSCONF, sizes.__getitem__, raising=False)
    assert hints.available_memory() == 1000 * 4096 // 2
    monkeypatch.delattr(os, _SYSCONF, raising=False)
    assert hints.available_memory() is None


def test_a_server_reporting_progress_is_waited_for(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server that takes longer than the timeout to answer, but reports its progress, isn't hung."""
    fake(monkeypatch, _SLOW)
    path: Path = tmp_path / "hinted.py"
    session: hints.Session
    with hints.Session([_CHECKER], tmp_path) as session:
        _ = session.hints({path: "x = 1  # hint: int\n"})  # started: starting isn't what's timed
        monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, 0.5)
        assert session.hints({path: "x = 2  # hint: str\n"})[path][0].types == {(1, 1): "str"}


def test_infer_fresh_asks_the_checkers_again() -> None:
    """`--infer-fresh`: no hints kept from an earlier run."""
    assert not Options.parse([]).infer_fresh
    assert Options.parse(["--infer-fresh"]).infer_fresh


def test_infer_memory_is_an_option_and_a_setting(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`--infer-memory GB` (`infer-memory`): what each checker's servers may use; a positive number."""
    monkeypatch.chdir(tmp_path)
    assert Options.parse([]).infer_memory is None
    assert Options.parse(["--infer-memory", "1.5"]).infer_memory == 3 << 29
    pyproject: Path = tmp_path / "pyproject.toml"
    _ = pyproject.write_text("[tool.constricter]\ninfer-memory = 32\n", encoding=UTF8)
    assert Options.parse([]).infer_memory == 32 << 30
    wrong: str
    for wrong in ("0", "-2", "lots"):
        with pytest.raises(SystemExit):
            _ = Options.parse(["--infer-memory", wrong])
    for wrong in ("0", "true", '"32"'):
        _ = pyproject.write_text(f"[tool.constricter]\ninfer-memory = {wrong}\n", encoding=UTF8)
        with pytest.raises(SystemExit):
            _ = Options.parse([])


def test_parsing_says_nothing_about_the_codes_escapes(capsys: pytest.CaptureFixture[str]) -> None:
    """An invalid escape sequence in the checked code is its own business: no warning is printed."""
    with warnings.catch_warnings():
        warnings.simplefilter(_ERROR)
        _ = check_source('def f() -> None:\n    x = "\\d"\n')
    assert not capsys.readouterr().err


def test_a_checker_that_runs_is_preferred(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A shim found first that can't run (126) gives way to one that does; with none running, the first."""
    shim: str = str(tmp_path / "shim")
    real: str = sys.executable

    def found(_name: str, path: str | None = None) -> str:
        return shim if path is None else real

    def ran(argv: list[str], **_options: object) -> subprocess.CompletedProcess[bytes]:
        return subprocess.CompletedProcess(argv, 126 if argv[0] == shim else 1)

    monkeypatch.setattr(shutil, _WHICH, found)
    monkeypatch.setattr(subprocess, _RUN, ran)
    assert protocol.executable(_TY) == real
    assert protocol.runs(_TY)
    monkeypatch.setattr(sys, _EXECUTABLE, str(tmp_path / "python"))
    real = shim
    assert protocol.executable(_TY) == shim
    assert not protocol.runs(_TY)


def test_a_checker_that_cant_be_started_or_hangs_doesnt_run(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Not installed, not executable, or no answer to `--version` within the time allowed."""
    where: list[str | None] = [None]

    def found(_name: str, path: str | None = None) -> str | None:
        return where[0] if path is None else None

    monkeypatch.setattr(shutil, _WHICH, found)
    assert protocol.executable(_CHECKER) is None
    assert not protocol.runs(_CHECKER)
    where[0] = str(tmp_path / "missing")
    assert not protocol.runs(_CHECKER)

    def hangs(argv: list[str], **_options: object) -> subprocess.CompletedProcess[bytes]:
        raise subprocess.TimeoutExpired(argv, 0)

    where[0] = sys.executable
    monkeypatch.setattr(subprocess, _RUN, hangs)
    assert not protocol.runs(_CHECKER)


def test_max_fix_fixes_everything_with_every_checker_that_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    """`--max-fix`: `--max`, `--fix --unsafe-fixes`, and each checker that runs after those named."""

    def runs(checker: str) -> bool:
        return checker == _TY

    monkeypatch.setattr(_RUNS_TARGET, runs)
    options: Options = Options.parse(["--max-fix", "x.py"])
    assert (options.mode.name, options.guesses.name, options.infer_with) == ("FIX", "ALL", (_TY,))
    assert options.checks.all_scopes
    assert Options.parse(["--max-fix", "--infer-with=ty,basedpyright", "x.py"]).infer_with == (
        "ty",
        "basedpyright",
    )
