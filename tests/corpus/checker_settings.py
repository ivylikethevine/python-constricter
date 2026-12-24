"""The settings the checkers `--infer-with` starts, and a suite's pytest, read: the corpus's own.

A checker or pytest with no settings in its workspace reads the nearest above it, and a suite's
checkout and a fix's copy lie under this project, whose settings name its own source, environment
and Python, and hold pytest to this project's tests (`testpaths`, `--strict-config`, warnings as
errors). mypy, which `--infer-with` runs, reads its own settings in the copy the same way: the
project's plugins are named there.
"""

import tomllib
from pathlib import Path
from typing import IO, Final, TypeAlias, cast

from constricter.source.words import UTF8

_TOOL: Final = "tool"

# Each checker: its settings file, what an empty one holds, and the `pyproject.toml` tables that
# are its settings too.
_CHECKERS: Final = (
    ("pyrightconfig.json", "{}\n", ("pyright", "basedpyright")),
    ("pyrefly.toml", "", ("pyrefly",)),
    ("ty.toml", "", ("ty",)),
)
_PROJECT: Final = "pyproject.toml"
_Table: TypeAlias = dict[str, object]  # a table of a `pyproject.toml`, as `tomllib` reads it
_Value: TypeAlias = object  # any of a table's values: a table, an array, a string, a number, a date
_PYTEST_TOOL: Final = "pytest"  # its `pyproject.toml` tables: `[tool.pytest]`, `[tool.pytest.ini_options]`
_PYTEST_INI: Final = "pytest.ini"
# The other files pytest reads its settings from in a folder, and the section that makes one its
# (none: the file is, even empty).
_PYTEST_FILES: Final = (
    (_PYTEST_INI, ""),
    (".pytest.ini", ""),
    ("pytest.toml", ""),
    (".pytest.toml", ""),
    ("tox.ini", "[pytest]"),
    ("setup.cfg", "[tool:pytest]"),
)
# The other files mypy reads its settings from in a folder, in its order, and the section that makes
# one its (none: the file is). It reads the first, so a folder with none is given `_MYPY_INI`: an
# empty one is no settings, where a file with no `[mypy]` section is a warning.
_MYPY_TOOL: Final = "mypy"
_MYPY_INI: Final = "mypy.ini"
_MYPY_EMPTY: Final = "[mypy]\n"
_MYPY_SECTION: Final = "[mypy]"
_MYPY_FILES: Final = ((_MYPY_INI, ""), (".mypy.ini", ""), ("setup.cfg", _MYPY_SECTION))
# The settings a copy of a checkout takes with its files (`launch.copied`).
FILES: Final = (_PROJECT, *(name for name, _, _ in _CHECKERS), *(name for name, _ in _MYPY_FILES))


def own(root: Path) -> list[str]:
    """Keep each checker to `root`'s settings: an empty file of its own, where it has none there.

    A `pyproject.toml` is a checker's only where it holds that checker's table: pyrefly and ty pass
    over one with mypy's or Pyright's alone. mypy's are any of its files (`_MYPY_FILES`) too, a
    `setup.cfg` where it has mypy's section.

    Returns:
      The names of the files written.

    """
    tools: frozenset[str] = _tools(root / _PROJECT)
    written: list[str] = []
    name: str
    empty: str
    tables: tuple[str, ...]
    for name, empty, tables in _CHECKERS:
        if not (root / name).exists() and not tools.intersection(tables):
            _ = (root / name).write_text(empty, encoding=UTF8)
            written.append(name)
    if _MYPY_TOOL not in tools and not any(
        (root / each).is_file() and (not section or _has_section(root / each, section))
        for each, section in _MYPY_FILES
    ):
        _ = (root / _MYPY_INI).write_text(_MYPY_EMPTY, encoding=UTF8)
        written.append(_MYPY_INI)
    return written


def settled(root: Path) -> None:
    """Keep each checker and pytest to checkout `root`'s settings; git is told to pass over each file.

    The checkers as `own` does; pytest by an empty `pytest.ini` where the checkout has no settings of
    pytest's, whose tests then run as with no settings at all, not under this project's.
    """
    name: str
    for name in (*own(root), *_pytest_own(root)):
        stream: IO[str]
        with (root / ".git" / "info" / "exclude").open("a", encoding=UTF8) as stream:
            _ = stream.write(f"/{name}\n")


def _pytest_own(root: Path) -> list[str]:
    """Give `root` an empty `pytest.ini`, where none of the files pytest reads in it is pytest's.

    Returns:
      The name of the file written, or none.

    """
    if _PYTEST_TOOL in _tools(root / _PROJECT):
        return []
    name: str
    section: str
    for name, section in _PYTEST_FILES:
        if (root / name).is_file() and (not section or _has_section(root / name, section)):
            return []
    _ = (root / _PYTEST_INI).write_text("[pytest]\n", encoding=UTF8)
    return [_PYTEST_INI]


def _has_section(path: Path, section: str) -> bool:
    """Check whether an ini file has `section`'s header (`[pytest]`).

    Returns:
      Whether it does; not for a file that can't be read.

    """
    try:
        text: str = path.read_text(encoding=UTF8)
    except (OSError, ValueError):  # a `UnicodeDecodeError` is a `ValueError`
        return False
    return any(line.strip() == section for line in text.splitlines())


def _tools(project: Path) -> frozenset[str]:
    """Name the tools a `pyproject.toml` holds settings for.

    Returns:
      Each `[tool.NAME]` table's name; none for a file that isn't there, or isn't TOML.

    """
    try:
        text: str = project.read_text(encoding=UTF8)
    except (OSError, ValueError):  # a `UnicodeDecodeError` is a `ValueError`
        return frozenset()
    try:
        read: _Table = tomllib.loads(text)
    except tomllib.TOMLDecodeError:
        return frozenset()
    tables: _Value = read.get(_TOOL)  # a table, where the file is as TOML's tools write it
    return frozenset(cast("_Table", tables)) if isinstance(tables, dict) else frozenset()
