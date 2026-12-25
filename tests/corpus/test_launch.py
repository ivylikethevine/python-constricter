"""A fix's copy of a corpus: the checkers `--infer-with` starts read the copy's settings and environment."""

import os
import shlex
import venv
from pathlib import Path
from types import SimpleNamespace
from typing import Final

import pytest

from constricter.cli.lsp import protocol
from constricter.source.words import UTF8
from tests.corpus import catalog, checker_settings, corpus_suite, launch
from tests.corpus.run_config import CHECKERS, DEV
from tests.corpus.trees import Tree

_CHECKER: Final = "checker"
_POSIX_LAYOUT: Final = "a suite's environment is laid out as POSIX's"

_AWS_CONFIG_FILE: Final = "AWS_CONFIG_FILE"
_AWS_PROFILE: Final = "AWS_PROFILE"
_COMPLETED: Final = "_completed"
_UV: Final = "UV"

_XDG_CACHE_HOME: Final = "XDG_CACHE_HOME"

_NO_PACKAGE: Final = "no such package"
_PATH: Final = "PATH"
_PKG: Final = "pkg"

_PYREFLY: Final = "pyrefly.toml"
_PYRIGHT: Final = "pyrightconfig.json"
_TY: Final = "ty.toml"
_MYPY: Final = "mypy.ini"
_SETUP: Final = "setup.cfg"
_EVERY: Final = [_PYRIGHT, _PYREFLY, _TY, _MYPY]
# What each checker's empty settings file holds.
_EMPTIES: Final = {_PYRIGHT: "{}\n", _PYREFLY: "", _TY: "", _MYPY: "[mypy]\n"}
_PROJECT: Final = "pyproject.toml"
_PYTEST_INI: Final = "pytest.ini"
_EMPTY_PYTEST: Final = "[pytest]\n"  # the `pytest.ini` a checkout with no pytest settings is given
_WINDOWS: Final = "nt"  # `os.name`'s
_OWN: Final = "[rules]\n"  # a checkout's own settings for ty
_EMPTY: Final = "{}\n"  # an empty `pyrightconfig.json`
# Settings above a copy, as this project's are above a run's: each checker sent to another environment.
_ABOVE: Final = """\
[tool.pyrefly]
python-interpreter-path = "elsewhere/bin/python"

[tool.ty.environment]
python = "elsewhere"
"""
_ABOVE_PYRIGHT: Final = '{"venvPath": ".", "venv": "elsewhere"}\n'
# A package only the copy's environment has, and a call of it no fix types without a checker's hint.
_PACKAGE: Final = "class Thing:\n    pass\n\n\ndef make() -> Thing:\n    return Thing()\n"
_CALLING: Final = (
    "import onlythere\n\n\ndef made():\n    thing = (lambda: onlythere.make())()\n    return thing\n"
)
_HINTED: Final = "+    thing: onlythere.Thing = (lambda: onlythere.make())()\n"


@pytest.mark.parametrize(
    ("project", "written"),
    [
        (None, _EVERY),
        ("[tool.mypy]\nstrict = true\n", [_PYRIGHT, _PYREFLY, _TY]),
        ('[tool.pyright]\ntypeCheckingMode = "basic"\n\n[tool.ty.rules]\n', [_PYREFLY, _MYPY]),
        ("[tool.basedpyright]\n\n[tool.pyrefly]\n", [_TY, _MYPY]),
        ("[tool\n", _EVERY),
        ("tool = 1\n", _EVERY),
    ],
    ids=[
        "none",
        "mypy's",
        "Pyright's and ty's",
        "basedpyright's and pyrefly's",
        "unparsed",
        "no table",
    ],
)
def test_a_checker_with_no_settings_of_its_own_is_given_empty_ones(
    tmp_path: Path,
    project: str | None,
    written: list[str],
) -> None:
    """By the `pyproject.toml`'s tables, a table under a tool's too; once: its own file is left as it is."""
    if project is not None:
        _ = (tmp_path / _PROJECT).write_text(project, encoding=UTF8)
    assert checker_settings.own(tmp_path) == written
    assert [(tmp_path / name).read_text(encoding=UTF8) for name in written] == [
        _EMPTIES[name] for name in written
    ]
    assert not checker_settings.own(tmp_path)


@pytest.mark.parametrize(
    ("name", "text", "given"),
    [
        (_MYPY, "", False),
        (".mypy.ini", "", False),
        (_SETUP, "[mypy]\nstrict = True\n", False),
        (_SETUP, "[metadata]\nname = pkg\n", True),
    ],
    ids=["mypy.ini", ".mypy.ini", "setup.cfg's with mypy's", "setup.cfg's alone"],
)
def test_a_folder_with_mypys_settings_in_a_file_of_its_own_is_given_none(
    tmp_path: Path,
    name: str,
    text: str,
    given: bool,  # ruff: ignore[boolean-type-hint-positional-argument]  # a parameter pytest fills in
) -> None:
    """Any of the files mypy reads, a `setup.cfg` where it has mypy's section: else an empty `mypy.ini`."""
    _ = (tmp_path / name).write_text(text, encoding=UTF8)
    assert (_MYPY in checker_settings.own(tmp_path)) is given


@pytest.mark.parametrize(
    ("name", "text", "given"),
    [
        (None, "", True),
        (_PROJECT, "[tool.mypy]\nstrict = true\n", True),
        (_PROJECT, '[tool.pytest.ini_options]\naddopts = "-ra"\n', False),
        (_PROJECT, '[tool.pytest]\naddopts = ["-ra"]\n', False),
        ("tox.ini", "[tox]\nenvlist = py3\n", True),
        ("tox.ini", "[tox]\n\n[pytest]\naddopts = -ra\n", False),
        ("setup.cfg", "[metadata]\nname = pkg\n", True),
        ("setup.cfg", "[tool:pytest]\naddopts = -ra\n", False),
        (_PYTEST_INI, "", False),
        (".pytest.ini", "", False),
        ("pytest.toml", "", False),
        (".pytest.toml", "", False),
    ],
    ids=[
        "none",
        "another tool's pyproject",
        "pyproject's ini options",
        "pyproject's own table",
        "tox's alone",
        "tox's with pytest's",
        "setup.cfg's alone",
        "setup.cfg's with pytest's",
        "an empty pytest.ini",
        "an empty .pytest.ini",
        "an empty pytest.toml",
        "an empty .pytest.toml",
    ],
)
def test_a_checkout_with_no_pytest_settings_is_given_empty_ones(
    tmp_path: Path,
    name: str | None,
    text: str,
    given: bool,  # ruff: ignore[boolean-type-hint-positional-argument]  # a parameter pytest fills in
) -> None:
    """Where none of the files pytest reads in its folder is pytest's, not this project's above it."""
    (tmp_path / ".git" / "info").mkdir(parents=True)
    if name is not None:
        _ = (tmp_path / name).write_text(text, encoding=UTF8)
    checker_settings.settled(tmp_path)
    excluded: list[str] = (tmp_path / ".git" / "info" / "exclude").read_text(encoding=UTF8).splitlines()
    assert (f"/{_PYTEST_INI}" in excluded) is given
    if given:
        assert (tmp_path / _PYTEST_INI).read_text(encoding=UTF8) == _EMPTY_PYTEST
    checker_settings.settled(tmp_path)  # once: the file it wrote is pytest's
    assert (tmp_path / ".git" / "info" / "exclude").read_text(encoding=UTF8).splitlines() == excluded


def test_a_copy_keeps_its_checkouts_settings_and_is_given_the_rest(tmp_path: Path) -> None:
    """A checkout's files are copied as they are; an sdist's copy, which has none, is given every one."""
    checkout: Path = tmp_path / "checkout"
    (checkout / "pkg").mkdir(parents=True)
    _ = (checkout / "pkg" / "__init__.py").write_text("", encoding=UTF8)
    _ = (checkout / _PROJECT).write_text("[tool.pyright]\n", encoding=UTF8)
    _ = (checkout / _TY).write_text(_OWN, encoding=UTF8)
    _ = (checkout / _SETUP).write_text("[mypy]\nstrict = True\n", encoding=UTF8)
    where: launch.Place = launch.copied(Tree(_PKG, "1", checkout / "pkg", checkout), tmp_path / "copy")[0]
    assert sorted(path.name for path in where.cwd.iterdir()) == ["pkg", _PROJECT, _PYREFLY, _SETUP, _TY]
    assert (where.cwd / _TY).read_text(encoding=UTF8) == _OWN
    where = launch.copied(Tree(_PKG, "1", checkout / "pkg"), tmp_path / "sdist")[0]
    assert sorted(path.name for path in where.cwd.iterdir()) == sorted(["pkg", *_EVERY])
    assert (where.cwd / _PYRIGHT).read_text(encoding=UTF8) == _EMPTY
    # And the files its suite names, which its settings read: one it has, under its folder.
    (checkout / "docs").mkdir()
    _ = (checkout / "docs" / "VERSION").write_text(_OWN, encoding=UTF8)
    suite: catalog.Suite = catalog.Suite("", "1", "pkg", (), (), copied=("docs/VERSION", "none.md"))
    where = launch.copied(Tree(_PKG, "1", checkout / "pkg", checkout, suite=suite), tmp_path / "named")[0]
    assert sorted(path.name for path in where.cwd.iterdir()) == [
        "docs",
        "pkg",
        _PROJECT,
        _PYREFLY,
        _SETUP,
        _TY,
    ]
    assert (where.cwd / "docs" / "VERSION").read_text(encoding=UTF8) == _OWN


def test_a_runs_path_starts_with_its_environments_python_alone(tmp_path: Path) -> None:
    """Then this Python's directory, where the checkers are: not the environment's own, with its tools."""
    place: launch.Place = launch.Place(tmp_path, tmp_path / "pkg", tmp_path / "env")
    tools: str = str(Path(launch.python(DEV)).parent)
    assert launch.environment(place)[_PATH].split(os.pathsep)[0] == tools  # no Python there: not installed
    python: Path = tmp_path / "env" / "bin" / "python"
    python.parent.mkdir(parents=True)
    _ = python.write_text("", encoding=UTF8)
    _ = (python.parent / "ty").write_text("", encoding=UTF8)
    first: str
    second: str
    first, second = launch.environment(place)[_PATH].split(os.pathsep)[:2]
    assert second == tools
    assert sorted(path.name for path in Path(first).iterdir()) == ["python", "python3"]
    assert f"exec {shlex.quote(str(python))} " in (Path(first) / "python3").read_text(encoding=UTF8)
    assert launch.environment(place)[_PATH].split(os.pathsep)[0] == first  # as it is: not written again
    assert launch.environment(place._replace(environment=None))[_PATH].split(os.pathsep)[0] == tools


def test_a_corpus_with_no_checkout_is_given_an_environment_once(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A venv, then what it requires; again only when that changes, or a command failed."""
    ran: list[list[str]] = []
    status: list[int] = [0]

    def completed(args: list[str], cwd: Path) -> SimpleNamespace:
        ran.append(args[1:])
        (cwd / ".venv").mkdir(exist_ok=True)
        return SimpleNamespace(returncode=status[0], stdout="", stderr=_NO_PACKAGE)

    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    assert corpus_suite.own_environment(tmp_path, ()) == tmp_path / ".venv"
    assert ran == [list(catalog.VENV)]
    assert corpus_suite.own_environment(tmp_path, ()) == tmp_path / ".venv"
    assert len(ran) == 1
    _ = corpus_suite.own_environment(tmp_path, ("pkg==1", "other"))
    assert ran[1:] == [list(catalog.VENV), ["pip", "install", "-q", "pkg==1", "other"]]
    status[0] = 1
    with pytest.raises(RuntimeError, match=_NO_PACKAGE):
        _ = corpus_suite.own_environment(tmp_path, ("pkg==2",))
    status[0] = 0
    _ = corpus_suite.own_environment(tmp_path, ("pkg==2",))
    assert ran[-1] == ["pip", "install", "-q", "pkg==2"]


@pytest.mark.skipif(os.name == _WINDOWS, reason=_POSIX_LAYOUT)
def test_a_suites_commands_see_none_of_the_users_aws_settings(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """No `AWS_` variable of theirs, and no file: botocore reads `~/.aws` where none is named."""
    monkeypatch.setenv(_AWS_PROFILE, "client")
    monkeypatch.setenv(_AWS_CONFIG_FILE, str(tmp_path / "config"))
    python: Path = tmp_path / ".venv" / "bin" / "python"
    python.parent.mkdir(parents=True)
    _ = python.write_text("#!/bin/sh\nenv | grep ^AWS_ | sort > seen\n", encoding=UTF8)
    python.chmod(0o755)
    monkeypatch.setenv(_UV, str(python))
    _ = corpus_suite.installed(tmp_path)
    seen: list[str] = (tmp_path / "seen").read_text(encoding=UTF8).splitlines()
    assert seen == [f"AWS_CONFIG_FILE={os.devnull}", f"AWS_SHARED_CREDENTIALS_FILE={os.devnull}"]


@pytest.mark.skipif(os.name == _WINDOWS, reason=_POSIX_LAYOUT)
@pytest.mark.parametrize(_CHECKER, CHECKERS)
def test_a_checker_in_a_copy_reads_its_settings_and_its_environments_packages(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    checker: str,
) -> None:
    """The real thing, under a project whose settings name another environment, as a run's copy is.

    The hint is of a type only the copy's environment holds: a checker reading the settings above,
    or asking the Python first on this process's path, doesn't know it.
    """
    if not protocol.runs(checker):
        pytest.skip(f"{checker} isn't installed")
    above: Path = tmp_path / "above"
    checkout: Path = above / "checkout"
    (checkout / "pkg").mkdir(parents=True)
    _ = (above / _PROJECT).write_text(_ABOVE, encoding=UTF8)
    _ = (above / _PYRIGHT).write_text(_ABOVE_PYRIGHT, encoding=UTF8)
    _ = (checkout / _PROJECT).write_text("[tool.mypy]\nstrict = true\n", encoding=UTF8)
    _ = (checkout / "pkg" / "calling.py").write_text(_CALLING, encoding=UTF8)
    venv.create(above / "elsewhere", symlinks=True)
    venv.create(checkout / ".venv", symlinks=True)
    package: Path = next((checkout / ".venv" / "lib").glob("*/site-packages")) / "onlythere"
    package.mkdir(parents=True)
    _ = (package / "__init__.py").write_text(_PACKAGE, encoding=UTF8)
    _ = (package / "py.typed").write_text("", encoding=UTF8)  # mypy reads no package without it
    monkeypatch.setenv(_XDG_CACHE_HOME, str(tmp_path / "cache"))
    tree: Tree = Tree(_PKG, "1", checkout / "pkg", checkout, checkout / ".venv")
    where: launch.Place = launch.copied(tree, above / "copy")[0]
    ran: launch.Ran = launch.run(DEV, where, ["--diff", "--unsafe-fixes", f"--infer-with={checker}"], 1)
    assert _HINTED in ran.output, ran.errors
