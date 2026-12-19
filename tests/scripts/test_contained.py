"""`scripts.contained`: mutated code run in a sandbox of its own, and the runners that use it."""

import subprocess  # its `run`, replaced: nothing runs
from pathlib import Path
from typing import Final

import pytest

from constricter.source.words import UTF8
from scripts import contained, mutant_tests

_COMMAND: Final = ["python", "-m", "pytest"]
_RUN: Final = "run"
_OUT: Final = "OUT"
_SCOPE: Final = ["systemd-run", "--user", "--scope", "--quiet", "--collect"]
_BWRAP: Final = "bwrap"
_BIND: Final = "--bind"
_RO_BIND: Final = "--ro-bind"
_TMPFS: Final = "--tmpfs"
_SETENV: Final = "--setenv"
_ROOT_FOLDER: Final = "/"
_ISOLATED: Final = frozenset(
    {"--unshare-pid", "--unshare-net", "--die-with-parent", "--new-session", "--clearenv"},
)
_MUTANT: Final = "m.x_f__mutmut_1"
_ACTIVE: Final = "MUTANT_UNDER_TEST"


def _sandbox(tmp_path: Path) -> list[str]:
    return contained.wrapped(
        _COMMAND,
        cwd=tmp_path / "copy",
        places=([tmp_path / "venv"], [tmp_path / "copy"]),
        environment={_ACTIVE: _MUTANT},
        caps=(1.5, 64),
    )


def test_a_command_runs_in_its_own_namespaces_capped(tmp_path: Path) -> None:
    """A PID and network namespace, dying with its parent, in a scope capping memory, tasks and CPU."""
    command: list[str] = _sandbox(tmp_path)
    assert command[: len(_SCOPE)] == _SCOPE
    assert f"--property=MemoryMax={int(1.5 * contained.GIB)}" in command
    assert {"--property=MemorySwapMax=0", "--property=TasksMax=64"} <= set(command)
    assert set(command[command.index(_BWRAP) :]) >= _ISOLATED
    assert command[-6:] == ["--chdir", str(tmp_path / "copy"), "--", *_COMMAND]


def test_its_root_is_built_up_and_only_its_copy_writable(tmp_path: Path) -> None:
    """The system's folders and what it reads read-only, never `/`; its copy and a fresh `/tmp` writable."""
    command: list[str] = _sandbox(tmp_path)
    triples: list[tuple[str, str, str]] = list(zip(command, command[1:], command[2:], strict=False))
    bound: set[str] = {source for flag, source, _ in triples if flag in {_BIND, _RO_BIND}}
    assert _ROOT_FOLDER not in bound
    assert {source for flag, source, _ in triples if flag == _BIND} == {str(tmp_path / "copy")}
    assert (_RO_BIND, str(tmp_path / "venv"), str(tmp_path / "venv")) in triples
    assert (_RO_BIND, "/usr", "/usr") in triples
    assert command[command.index(_TMPFS) + 1] == contained.TMP


def test_it_is_given_only_its_environment(tmp_path: Path) -> None:
    """The environment cleared: what it's given, and a `PATH`, `HOME` and `TMPDIR` of its own."""
    command: list[str] = _sandbox(tmp_path)
    given: dict[str, str] = {
        command[at + 1]: command[at + 2] for at, each in enumerate(command) if each == _SETENV
    }
    assert given == {"PATH": contained.PATH, "HOME": contained.TMP, "TMPDIR": contained.TMP, _ACTIVE: _MUTANT}


def test_a_venv_is_made_from_its_home(tmp_path: Path) -> None:
    """`pyvenv.cfg`'s `home` is the interpreter's `bin`: its installation is the folder above."""
    config: Path = tmp_path / "pyvenv.cfg"
    _ = config.write_text("home = /opt/python/3.14/bin\nversion_info = 3.14\n", encoding=UTF8)
    assert contained.base(tmp_path) == Path("/opt/python/3.14")
    _ = config.write_text("version_info = 3.14\n", encoding=UTF8)
    with pytest.raises(ValueError, match="names no `home`"):
        _ = contained.base(tmp_path)


def test_a_mutants_tests_run_in_the_sandbox(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """`mutant_tests` runs each mutant's tests inside it, given the mutant's name alone."""
    ran: list[list[str]] = []

    def run(command: list[str], **_options: object) -> subprocess.CompletedProcess[str]:
        ran.append(command)
        return subprocess.CompletedProcess(command, 0, "", "")

    monkeypatch.setattr(mutant_tests, _OUT, tmp_path)
    monkeypatch.setattr(subprocess, _RUN, run)
    assert mutant_tests.tested(_MUTANT, ["tests/test_a.py"], "m", tmp_path / "env") == mutant_tests.SURVIVED
    command: list[str] = ran[0]
    assert command[: len(_SCOPE)] == _SCOPE
    assert set(command) >= _ISOLATED
    at: int = command.index(_ACTIVE)
    assert command[at - 1 : at + 2] == [_SETENV, _ACTIVE, _MUTANT]
    assert str(tmp_path / "env" / "bin" / "python") in command
