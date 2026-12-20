"""The `constricter` command: file discovery, `# noqa`, output and exit status."""

import concurrent.futures
import gc
import io
import json
import os
import runpy
import sys
from collections.abc import Callable, Iterator
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Final, TypeAlias

import pytest

from constricter.cli import collecting, config, paths
from constricter.cli import command as cli
from constricter.offences import WIDEN_KINDS
from constricter.source.words import UTF8
from tests.cli.sources import BROKEN, DEMO, DEMO_CODES, PLAIN, written

_CODE: Final = "code"
_JOBS: Final = "jobs"
_MAIN: Final = "main"
_NESTING: Final = "nesting"
_PERCENT: Final = "percent"
_RESTORED: Final = "restored"
_TEXT: Final = "text"

_EXIT: Final = "_exit"
_PROCESSPOOLEXECUTOR: Final = "ProcessPoolExecutor"
_SCANDIR: Final = "scandir"
_STDIN: Final = "stdin"
_SWEEP: Final = "sweep"

_ARGV: Final = "argv"

_CONSTRICTER: Final = "constricter"
_SEPARATOR: Final = ": "

# Each starts `--jobs` workers of its own: one at a time, where the tests run at once (`pytest -n`).
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")

ONE_CLEAN_FILE: Final = "Found 0 error(s) and 0 warning(s) in 1 file(s).\n"
FOURTH: Final = "local variable 'fourth' is not annotated where it's first bound"
LOOP: Final = "for/match variable 'loop' is untyped; declare it before the statement"
_Entries: TypeAlias = Iterator[os.DirEntry[str]]  # what `os.scandir` lists of a directory
CLEAN: Final = """
def clean() -> None:
    fine: int = 1
"""


def test_reports_unsuppressed_offences_and_exits_1(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Unsuppressed offences print with their severity; an error exits 1."""
    broken: Path = written(tmp_path / "broken.py", BROKEN)
    assert cli.main([str(broken)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out == (
        f"{broken}:3:5: error: LVA001 {PLAIN}\n"
        f"{broken}:6:5: error: LVA001 {FOURTH}\n"
        f"{broken}:7:9: warning: LVA002 {LOOP}\n"
        "Found 2 error(s) and 1 warning(s) in 1 file(s).\n"
    )


@pytest.mark.parametrize(
    ("level", "status", "summary"),
    [
        ("relaxed", cli.EXIT_CLEAN, "Found 0 error(s) and 3 warning(s)"),
        ("0", cli.EXIT_CLEAN, "Found 0 error(s) and 3 warning(s)"),
        ("constrict", cli.EXIT_FOUND, "Found 3 error(s) and 0 warning(s)"),
    ],
)
def test_level_sets_what_is_an_error(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    level: str,
    status: int,
    summary: str,
) -> None:
    """`--level` decides which codes are errors; warnings alone exit 0."""
    broken: Path = written(tmp_path / "broken.py", BROKEN)
    assert cli.main([f"--level={level}", str(broken)]) == status
    assert capsys.readouterr().out.splitlines()[-1].startswith(summary)


def test_clean_files_exit_0_and_quiet_drops_the_summary(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A clean file exits 0; `-q` drops the summary."""
    clean: Path = written(tmp_path / "clean.py", CLEAN)
    assert cli.main([str(clean)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out == ONE_CLEAN_FILE
    assert cli.main(["-q", str(clean)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out


def test_directories_skip_hidden_and_tool_dirs_and_honour_exclude(tmp_path: Path) -> None:
    """Directory walks skip hidden and tool directories and `--exclude` globs."""
    name: str
    for name in ("a.py", "pkg/b.py", "pkg/fixtures/c.py", ".venv/d.py", "pkg/__pycache__/e.py", "venv/f.py"):
        _ = written(tmp_path / name, CLEAN)
    _ = written(tmp_path / "notes.txt", "")
    found: list[Path] = list(paths.python_files([tmp_path], ["*/fixtures/*"]))
    assert found == [tmp_path / "a.py", tmp_path / "pkg" / "b.py"]
    # A file named explicitly is checked even where a directory walk would skip it.
    assert list(paths.python_files([tmp_path / ".venv" / "d.py"])) == [tmp_path / ".venv" / "d.py"]
    assert not list(paths.python_files([tmp_path / "a.py"], ["a.py"]))


def test_exclude_also_skips_a_directory_by_name(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`--exclude` prunes a walk by directory name too, like the built-in skip list: none is entered."""
    name: str
    for name in ("a.py", "pkg/b.ipynb", "pkg/generated/deep/c.py", ".venv/lib/d.py"):
        _ = written(tmp_path / name, CLEAN)
    entered: list[Path] = []
    scandir: Callable[[str], _Entries] = os.scandir

    def listed(directory: str) -> _Entries:
        entered.append(Path(directory))
        return scandir(directory)

    monkeypatch.setattr(os, _SCANDIR, listed)
    found: list[Path] = list(paths.python_files([tmp_path], ["generated"]))
    assert found == [tmp_path / "a.py", tmp_path / "pkg" / "b.ipynb"]
    assert sorted(entered) == [tmp_path, tmp_path / "pkg"]


def test_defaults_to_the_current_directory(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """With no paths it checks the current directory."""
    _ = written(tmp_path / "clean.py", CLEAN)
    monkeypatch.chdir(tmp_path)
    assert cli.main([]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out == ONE_CLEAN_FILE


def test_unparsable_files_exit_2(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """An unparsable file is reported on stderr and exits 2; the rest are still checked."""
    bad: Path = written(tmp_path / "bad.py", "def (:\n")
    broken: Path = written(tmp_path / "broken.py", BROKEN)
    assert cli.main([str(bad), str(broken)]) == cli.EXIT_ERROR
    out: str
    err: str
    out, err = capsys.readouterr()
    assert err.startswith(f"{bad}: error: ")
    assert out.endswith("Found 2 error(s) and 1 warning(s) in 2 file(s).\n")


@pytest.mark.usefixtures(_RESTORED)
def test_runs_as_a_module(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`python -m constricter` runs the command, and leaves with its status without the interpreter's exit.

    Nor is the collector turned on again for it (see `collecting.by_hand`).
    """
    monkeypatch.setattr(sys, _ARGV, ["constricter", str(written(tmp_path / "clean.py", CLEAN))])
    left: list[int] = []
    monkeypatch.setattr(os, _EXIT, left.append)
    gc.enable()
    _ = runpy.run_module(_CONSTRICTER, run_name="__main__")
    assert not gc.isenabled()
    assert left == [cli.EXIT_CLEAN]
    assert capsys.readouterr().out.startswith("Found 0")


def test_type_comments_flag(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--type-comments` counts `x = 1  # type: int` as annotated."""
    typed: Path = written(tmp_path / "typed.py", "def f() -> None:\n    x = 1  # type: int\n")
    assert cli.main(["-q", str(typed)]) == cli.EXIT_FOUND
    assert cli.main(["-q", "--type-comments", str(typed)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out.count("LVA001") == 1


def _pyproject(directory: Path, text: str) -> None:
    _ = (directory / "pyproject.toml").write_text(text, encoding=UTF8, newline="\n")


def test_pyproject_sets_the_defaults(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The nearest `pyproject.toml`'s `[tool.constricter]` sets the defaults; flags still win."""
    _pyproject(
        tmp_path,
        """
[tool.constricter]
level = "constrict"
exclude = ["skipped.py"]
type-comments = true
all-scopes = true
""",
    )
    source: str = (
        "LIMIT = 1\ndef f(items: list[int]) -> None:\n  x = 1  # type: int\n  for y in items:\n    pass\n"
    )
    _ = written(tmp_path / "pkg" / "checked.py", source)
    _ = written(tmp_path / "pkg" / "skipped.py", "def f() -> None:\n  z = 1\n")
    monkeypatch.chdir(tmp_path / "pkg")
    assert cli.main(["."]) == cli.EXIT_FOUND
    out: str = capsys.readouterr().out
    assert [(line.split(_SEPARATOR)[1], line.split(_SEPARATOR)[2][:6]) for line in out.splitlines()[:-1]] == [
        ("error", "LVA004"),
        ("error", "LVA002"),
    ]
    assert out.endswith("Found 2 error(s) and 0 warning(s) in 1 file(s).\n")
    assert cli.main(["--level=0", "."]) == cli.EXIT_CLEAN


def test_pyproject_level_can_be_a_number(tmp_path: Path) -> None:
    """`level` takes a number too."""
    _pyproject(tmp_path, "[tool.constricter]\nlevel = 3\n")
    assert config.config_defaults(tmp_path) == {"level": "3"}


def test_pyproject_memory_is_any_positive_number(tmp_path: Path) -> None:
    """`infer-memory` takes one gigabyte, or a fraction of one."""
    _pyproject(tmp_path, "[tool.constricter]\ninfer-memory = 1\n")
    assert config.config_defaults(tmp_path) == {"infer_memory": 1.0}
    _pyproject(tmp_path, "[tool.constricter]\ninfer-memory = 0.5\n")
    assert config.config_defaults(tmp_path) == {"infer_memory": 0.5}


def test_widen_kinds_are_those_named_unless_all() -> None:
    """`all` stands for every kind of wider type; a kind named alone is itself."""
    one: str = min(WIDEN_KINDS)
    assert config.widen_kinds([one]) == [one]
    assert config.widen_kinds([one, "all"]) == sorted(WIDEN_KINDS)
    assert len(WIDEN_KINDS) > 1


def test_no_table_or_no_pyproject_sets_nothing(tmp_path: Path) -> None:
    """A `pyproject.toml` without the table, or none at all, sets no defaults."""
    _pyproject(tmp_path, '[project]\nname = "x"\n')
    assert not config.config_defaults(tmp_path)
    assert not config.config_defaults(Path(tmp_path.anchor))


@pytest.mark.parametrize(
    _TEXT,
    [
        '[tool.constricter]\nlevel = "tight"\n',
        "[tool.constricter]\nlevel = true\n",
        '[tool.constricter]\nexclude = "x"\n',
        "[tool.constricter]\nexclude = [1]\n",
        "[tool.constricter]\nall-scopes = 1\n",
        "[tool.constricter]\ncolour = 1\n",
        "[tool.constricter]\nnesting = 0\n",
        "[tool.constricter]\nnesting = true\n",
        '[tool.constricter]\nselect = "LVA001"\n',
        '[tool.constricter]\nselect = ["XYZ"]\n',
        "[tool.constricter]\njobs = -1\n",
        "[tool.constricter]\nper-path-levels = 1\n",
        '[tool.constricter.per-path-levels]\n"t/*" = "tight"\n',
        "[tool.constricter]\nper-file-ignores = 1\n",
        '[tool.constricter.per-file-ignores]\n"t/*" = ["XYZ"]\n',
        "[tool.constricter]\nnarrower = 1\n",
        '[tool.constricter]\nbaseline = ""\n',
        "[tool.constricter]\nbaseline = 1\n",
        "[tool.constricter]\ninfer-memory = 0\n",
        "[tool.constricter]\ninfer-memory = true\n",
        '[tool.constricter.narrower]\nUserId = "str"\n',
        "[tool]\nconstricter = 1\n",
        "not toml [",
    ],
)
def test_a_bad_pyproject_exits_2(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    text: str,
) -> None:
    """An unreadable `pyproject.toml`, or a bad key or value in the table, exits 2."""
    _pyproject(tmp_path, text)
    monkeypatch.chdir(tmp_path)
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main([])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert f"{tmp_path / 'pyproject.toml'}: " in capsys.readouterr().err


def test_fix_adds_the_annotations_values_decide(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--fix` annotates what's certain in place (keeping line endings); `--unsafe-fixes` adds guesses.

    And `--likely` those of them measured to hold: a call taken to construct its class.
    """
    source: bytes = (
        b"def f() -> None:\r\n  a = 1; b = 'x'\r\n  c = []\r\n  d = 2  # noqa: LVA001\r\n  e = Path()\r\n"
    )
    path: Path = tmp_path / "fixable.py"
    _ = path.write_bytes(source)
    assert cli.main(["--fix", str(path)]) == cli.EXIT_FOUND
    assert path.read_bytes() == source.replace(b"a = 1; b = 'x'", b"a: int = 1; b: str = 'x'")
    out: str = capsys.readouterr().out
    assert out.startswith(f"{path}:3:3: error: LVA001 local variable 'c'")
    assert out.endswith(" in 1 file(s); fixed 2; 1 more with --unsafe-fixes (1 with --likely).\n")
    assert cli.main(["--diff", "--likely", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.rstrip().endswith("+  e: Path = Path()")
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(path)]) == cli.EXIT_FOUND
    assert path.read_bytes().endswith(b"  e: Path = Path()\r\n")
    _ = capsys.readouterr()
    assert cli.main(["--fix", str(path)]) == cli.EXIT_FOUND  # only `c = []` is left, and it can't be fixed
    assert capsys.readouterr().out.endswith("Found 1 error(s) and 0 warning(s) in 1 file(s); fixed 0.\n")
    assert cli.fix_file(path, []) == 0


# What a run's second round writes over `key = None`, once `keys` is typed by what fills it.
_LATE: Final = "    key: bytes | None = None\n    keys: list[bytes] = []\n"


def test_fix_checks_a_file_again_after_a_fix_made_late(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A name bound from one typed late is typed in the same run: a second pass is left nothing.

    `keys` is typed by what fills it once its function is read, after the loop over it; `key`, first
    `None`, takes that loop's type in the run's next round.
    """
    source: str = (
        "def f(held: dict[bytes, float]) -> None:\n"
        "    key = None\n"
        "    keys = []\n"
        "    for key, _ in held.items():\n"
        "        keys.append(key)\n"
        "    for key in keys:\n"
        "        del held[key]\n"
    )
    path: Path = written(tmp_path / "late.py", source)
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(path)]) == cli.EXIT_CLEAN
    fixed: str = path.read_text(encoding=UTF8)
    assert _LATE in fixed
    _ = capsys.readouterr()
    assert cli.main(["--diff", "--unsafe-fixes", "-q", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    plain: Path = written(tmp_path / "plain.py", "def g() -> None:\n    n = 1\n")
    assert cli.main(["--fix", "-q", str(plain)]) == cli.EXIT_CLEAN


# What `--likely` writes in one run: a likely guess, then what rests on it alone.
_RESTING: Final = "    thing: Thing = Thing()\n    held: Thing | None = thing"


def test_fix_likely_checks_a_file_again_after_writing_a_guess(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """What rests on a likely guess and on no other is certain once it's declared: in the same run."""
    source: str = (
        "class Thing: ...\n\n\n"
        "def f(flag: bool) -> None:\n"
        "    thing = Thing()\n"
        "    held = thing if flag else None\n"
    )
    path: Path = written(tmp_path / "likely.py", source)
    assert cli.main(["--fix", "--likely", "-q", str(path)]) == cli.EXIT_CLEAN
    assert _RESTING in path.read_text(encoding=UTF8)
    _ = capsys.readouterr()
    assert cli.main(["--diff", "--likely", "-q", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out


def test_relaxed_hides_vague_and_nested_annotations(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """LVA005 and LVA006 aren't reported at `relaxed`; `--nesting` sets LVA006's depth."""
    path: Path = written(tmp_path / "vague.py", "def f() -> None:\n  x: list[list[Any]] = []\n")
    assert cli.main(["-q", "--level=relaxed", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    assert cli.main(["-q", "--nesting=2", str(path)]) == cli.EXIT_CLEAN
    printed: list[str] = capsys.readouterr().out.splitlines()
    assert [line.split(_SEPARATOR)[2][:6] for line in printed] == ["LVA005", "LVA006"]


@pytest.mark.parametrize(_NESTING, ["0", "x", "-1"])
def test_a_bad_nesting_exits_2(nesting: str, capsys: pytest.CaptureFixture[str]) -> None:
    """`--nesting` takes a whole number of at least 1."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main([f"--nesting={nesting}"])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert capsys.readouterr().err.endswith(f"expected a whole number of at least 1, not {nesting!r}\n")


def test_pyproject_nesting(tmp_path: Path) -> None:
    """`nesting` in `[tool.constricter]` takes a whole number of at least 1."""
    _pyproject(tmp_path, "[tool.constricter]\nnesting = 3\n")
    assert config.config_defaults(tmp_path) == {"nesting": 3}


ALL_BASELINED: Final = "Found 0 error(s) and 0 warning(s) in 1 file(s); 3 baselined.\n"


@pytest.mark.parametrize(_CODE, ["LVA001", "LVA002", "LVA003", "LVA004", "LVA005", "LVA006"])
def test_explain_prints_each_code(code: str, capsys: pytest.CaptureFixture[str]) -> None:
    """`--explain` prints a code's message, rationale and levels, then exits 0."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(["--explain", code])
    assert exit_info.value.code == cli.EXIT_CLEAN
    out: str = capsys.readouterr().out
    assert out.startswith(f"{code}: ")
    assert out.rstrip().endswith("suffocate: error")


def test_explain_prints_a_traced_runs_code(capsys: pytest.CaptureFixture[str]) -> None:
    """LVA016 is no check's: its rationale, then what reports it, and how a line passes it over."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(["--explain", "LVA016"])
    assert exit_info.value.code == cli.EXIT_CLEAN
    out: str = capsys.readouterr().out
    marked: str = "# noqa: LVA016"
    assert out.startswith("LVA016: an annotation a traced run's value differed from")
    assert marked in out
    assert out.rstrip().endswith("reported by `python -m constricter.trace --check` alone")


def test_statistics_counts_each_code(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--statistics` prints a count per code instead of each offence."""
    path: Path = written(tmp_path / "demo.py", DEMO)
    assert cli.main(["--statistics", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines() == [
        "    2  LVA001  error",
        "    1  LVA002  warning",
        "Found 2 error(s) and 1 warning(s) in 1 file(s).",
    ]


_STUBBED: str = """
import xmltodict
from xmltodict import unparse
import zz_no_stubs_anywhere

def f() -> None:
    parsed = xmltodict.parse("")
    again = xmltodict.parse("")
    written = unparse({})
    other = zz_no_stubs_anywhere.load()
    print(parsed, again, written, other)
"""


def test_statistics_names_the_stub_packages_that_would_type_calls(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`--statistics` and `--show-fixes` count the calls left without a fix by the stub set covering them."""
    path: Path = written(tmp_path / "stubbed.py", _STUBBED)
    named: list[str] = [
        "Stub packages that would type calls left without a fix:",
        "    3  types-xmltodict",
    ]
    assert cli.main(["--statistics", str(path)]) == cli.EXIT_FOUND
    out: list[str] = capsys.readouterr().out.splitlines()
    assert out[1:3] == named
    assert cli.main(["--show-fixes", "-q", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines()[-2:] == named
    assert cli.main(["-q", str(path)]) == cli.EXIT_FOUND
    assert named[0] not in capsys.readouterr().out


def test_select_and_ignore(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--select` keeps only matching codes or prefixes; `--ignore` drops them."""
    path: Path = written(tmp_path / "demo.py", DEMO)
    assert cli.main(["-q", "--select", "lva002", str(path)]) == cli.EXIT_CLEAN
    assert [line.split(_SEPARATOR)[2][:6] for line in capsys.readouterr().out.splitlines()] == ["LVA002"]
    assert cli.main(["-q", "--select", "LVA00", "--ignore", "LVA001,LVA002", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out


def test_pyproject_select_and_ignore(tmp_path: Path) -> None:
    """`select` and `ignore` in `[tool.constricter]` take lists of codes."""
    _pyproject(tmp_path, '[tool.constricter]\nselect = ["LVA001"]\nignore = ["LVA002"]\n')
    assert config.config_defaults(tmp_path) == {"select": ["LVA001"], "ignore": ["LVA002"]}


def test_a_select_matching_no_code_exits_2(capsys: pytest.CaptureFixture[str]) -> None:
    """A code or prefix that matches no code is an error."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(["--select", "LVA001,XYZ"])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert capsys.readouterr().err.endswith("no code starts with XYZ\n")


def test_diff_prints_the_fixes_and_changes_nothing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`--diff` prints what `--fix` would change, exits 1 if anything would, and writes nothing."""
    path: Path = written(tmp_path / "demo.py", DEMO)
    assert cli.main(["--diff", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out == (
        f"--- {path}\n+++ {path}\n@@ -1,5 +1,6 @@\n"
        " def f(items: list[int]) -> None:\n-  a = 1\n+  a: int = 1\n"
        "   b = []\n+  c: int\n   for c in items:\n     pass\n"
    )
    assert path.read_text(encoding=UTF8) == DEMO
    clean: Path = written(tmp_path / "clean.py", CLEAN)
    assert cli.main(["--diff", str(clean)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    bad: Path = written(tmp_path / "bad.py", "def (:\n")
    assert cli.main(["--diff", str(bad)]) == cli.EXIT_ERROR


def test_fix_and_diff_cant_be_combined(capsys: pytest.CaptureFixture[str]) -> None:
    """`--fix --diff` is an error."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(["--fix", "--diff"])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert capsys.readouterr().err.endswith(
        "--fix, --diff, --write-baseline and --coverage can't be combined\n",
    )


def test_per_path_levels(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`per-path-levels` sets the level for files matching a glob; the first match wins."""
    _pyproject(tmp_path, '[tool.constricter.per-path-levels]\n"tests/*" = "relaxed"\n"*.py" = 2\n')
    _ = written(tmp_path / "tests" / "demo.py", DEMO)
    _ = written(tmp_path / "src" / "demo.py", DEMO)
    monkeypatch.chdir(tmp_path)
    assert cli.main(["--statistics", "tests"]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out.splitlines()[:2] == ["    2  LVA001  warning", "    1  LVA002  warning"]
    assert cli.main(["--statistics", "src"]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines()[:2] == ["    2  LVA001  error", "    1  LVA002  error"]


MAXED: Final = "X = 1\n\n\ndef f():\n    y = 2\n    return y\n"


def test_max_is_the_strictest_check(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`--max`: `suffocate` over `per-path-levels`, every scope, the opt-in LVA012; not in pyproject."""
    _pyproject(tmp_path, '[tool.constricter.per-path-levels]\n"*.py" = "relaxed"\n')
    _ = written(tmp_path / "demo.py", MAXED)
    monkeypatch.chdir(tmp_path)
    assert cli.main(["--statistics", "--max", "demo.py"]) == cli.EXIT_FOUND
    assert set(capsys.readouterr().out.splitlines()[:3]) == {
        "    1  LVA001  error",
        "    1  LVA004  error",
        "    1  LVA012  error",
    }
    _pyproject(tmp_path, "[tool.constricter]\nmax = true\n")
    with pytest.raises(SystemExit):
        _ = cli.main(["demo.py"])


@JOBS
@pytest.mark.parametrize(_JOBS, ["2", "0"])
def test_jobs_check_files_in_parallel_in_order(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    jobs: str,
) -> None:
    """`--jobs` checks files in parallel, and reports them in the same order as one at a time."""
    name: str
    for name in ("a.py", "b.py", "c.py"):
        _ = written(tmp_path / name, DEMO)
    _ = written(tmp_path / "bad.py", "def (:\n")
    assert cli.main(["--jobs=1", str(tmp_path)]) == cli.EXIT_ERROR
    serial: tuple[str, str] = capsys.readouterr()
    assert cli.main([f"--jobs={jobs}", str(tmp_path)]) == cli.EXIT_ERROR
    assert capsys.readouterr() == serial


_HALVED: Final = "fix 'half': `int`"  # by its callers' arguments: a second round's


@JOBS
def test_jobs_check_a_file_again_by_the_worker_that_checked_it(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A file its callers type the parameters of is checked again where it was first: as one at a time."""
    _ = written(tmp_path / "called.py", "def scaled(size):\n    half = size\n    return half\n")
    _ = written(
        tmp_path / "caller.py",
        "from called import scaled\n\n\ndef f() -> None:\n    a = scaled(2)\n",
    )
    _ = written(tmp_path / "other.py", "from called import scaled\n\nb = scaled(3)\n")
    shown: list[str] = ["--show-fixes", "--unsafe-fixes", "--all-scopes", str(tmp_path)]
    assert cli.main(["--jobs=1", *shown]) == cli.EXIT_FOUND
    serial: tuple[str, str] = capsys.readouterr()
    assert _HALVED in serial[0]
    assert cli.main(["--jobs=2", *shown]) == cli.EXIT_FOUND
    assert capsys.readouterr() == serial


def test_jobs_workers_index_and_check_their_own_shares(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Each worker indexes its share of the files, then checks it, with the trees it kept: in threads here."""
    name: str
    for name in ("a.py", "b.py", "c.py"):
        _ = written(tmp_path / name, DEMO)
    (tmp_path / "gone.py").symlink_to(tmp_path / "nowhere.py")  # no size to share it out by
    assert cli.main(["--jobs=1", "--diff", str(tmp_path)]) == cli.EXIT_ERROR
    serial: tuple[str, str] = capsys.readouterr()
    monkeypatch.setattr(concurrent.futures, _PROCESSPOOLEXECUTOR, ThreadPoolExecutor)
    monkeypatch.setattr(collecting, _SWEEP, lambda: None)  # PyPy can't collect in two threads at once
    assert cli.main(["--jobs=2", "--diff", str(tmp_path)]) == cli.EXIT_ERROR
    assert capsys.readouterr() == serial


def test_pyproject_jobs_and_per_path_levels(tmp_path: Path) -> None:
    """`jobs` takes 0 and up; `per-path-levels` maps globs to levels."""
    _pyproject(
        tmp_path,
        '[tool.constricter]\njobs = 0\n[tool.constricter.per-path-levels]\n"t/*" = "Strict"\n',
    )
    assert config.config_defaults(tmp_path) == {"jobs": 0, "per_path_levels": {"t/*": "strict"}}


def test_importing_the_main_module_doesnt_run_the_command() -> None:
    """`--jobs` workers import `constricter.__main__`; that mustn't run the command again."""
    assert runpy.run_module(_CONSTRICTER, run_name="__mp_main__")[_MAIN] is cli.main


def test_baseline_reports_only_new_offences(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`--write-baseline` records every offence; `--baseline` then reports only ones beyond it."""
    path: Path = written(tmp_path / "src" / "demo.py", DEMO)
    file: Path = tmp_path / "baseline.json"
    assert cli.main(["--baseline", str(file), "--write-baseline", str(path)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out == f"Wrote 3 offence(s) to {file}.\n"
    assert json.loads(file.read_text(encoding=UTF8)) == {
        "version": 1,
        "offences": {"src/demo.py": {"LVA001 a": 1, "LVA001 b": 1, "LVA002 c": 1}},
    }
    assert cli.main(["--baseline", str(file), str(path)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out == ALL_BASELINED
    # Lines moving doesn't matter; a new offence, even of a baselined name, does.
    _ = path.write_text("\n\n" + DEMO + "  a = 2\n  e = 3\n", encoding=UTF8, newline="\n")
    monkeypatch.chdir(tmp_path / "src")  # paths are relative to the baseline, not the directory
    assert cli.main(["-q", "--baseline", str(file), "demo.py"]) == cli.EXIT_FOUND
    assert [line.split(_SEPARATOR)[2] for line in capsys.readouterr().out.splitlines()] == [
        "LVA001 local variable 'e' is not annotated where it's first bound",
    ]


def test_baseline_from_pyproject_is_relative_to_it(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`baseline` in `[tool.constricter]` is a path relative to that pyproject.toml."""
    _pyproject(tmp_path, '[tool.constricter]\nbaseline = "ci/baseline.json"\n')
    (tmp_path / "ci").mkdir()
    _ = written(tmp_path / "pkg" / "demo.py", DEMO)
    monkeypatch.chdir(tmp_path / "pkg")
    assert cli.main(["--write-baseline", "."]) == cli.EXIT_CLEAN
    assert (tmp_path / "ci" / "baseline.json").is_file()
    _ = capsys.readouterr()
    assert cli.main(["-q", "."]) == cli.EXIT_CLEAN


@pytest.mark.parametrize(
    ("args", "error"),
    [
        (["--write-baseline", "--fix", "--baseline=x.json"], "can't be combined"),
        (["--baseline=missing.json"], "can't read the baseline"),
        (["--baseline=bad.json"], "not a constricter baseline"),
        (["--baseline=counts.json"], "not a constricter baseline"),
    ],
)
def test_baseline_errors_exit_2(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    args: list[str],
    error: str,
) -> None:
    """A missing or malformed baseline, or `--write-baseline` without a file, exits 2."""
    _ = (tmp_path / "bad.json").write_text('{"version": 2, "offences": {}}', encoding=UTF8)
    _ = (tmp_path / "counts.json").write_text(
        '{"version": 1, "offences": {"a.py": {"LVA001 x": true}}}',
        encoding=UTF8,
    )
    monkeypatch.chdir(tmp_path)
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(args)
    assert exit_info.value.code == cli.EXIT_ERROR
    assert error in capsys.readouterr().err


def test_the_default_baseline_file(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Without `--baseline`, `constricter-baseline.json` next to pyproject.toml is written and used."""
    _pyproject(tmp_path, '[project]\nname = "x"\n')
    _ = written(tmp_path / "pkg" / "demo.py", DEMO)
    monkeypatch.chdir(tmp_path / "pkg")
    assert cli.main(["-q", "."]) == cli.EXIT_FOUND  # no baseline yet: everything is reported
    assert cli.main(["--write-baseline", "."]) == cli.EXIT_CLEAN
    assert (tmp_path / "constricter-baseline.json").is_file()
    _ = capsys.readouterr()
    assert cli.main(["."]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out.endswith("; 3 baselined.\n")


def test_a_baseline_can_have_comments(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A hand-edited baseline may have comments and trailing commas (JSONC)."""
    path: Path = written(tmp_path / "demo.py", DEMO)
    file: Path = tmp_path / "baseline.json"
    _ = file.write_text(
        (
            '{\n  "version": 1, // hand-edited\n'
            '  "offences": {"demo.py": {"LVA001 a": 1, "LVA001 b": 1,},},\n}\n'
        ),
        encoding=UTF8,
    )
    assert cli.main(["-q", "--baseline", str(file), str(path)]) == cli.EXIT_CLEAN
    assert [line.split(_SEPARATOR)[2][:6] for line in capsys.readouterr().out.splitlines()] == ["LVA002"]


def test_coverage_reports_the_typed_share(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--coverage` prints each file's and the total typed share; `--format=json` too."""
    demo: Path = written(tmp_path / "demo.py", DEMO)
    clean: Path = written(tmp_path / "clean.py", CLEAN)
    assert cli.main(["--coverage", str(tmp_path)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out == (
        f"{clean}: 1/1 typed (100.0%)\n{demo}: 0/3 typed (0.0%)\nTotal: 1/4 typed (25.0%) in 2 file(s).\n"
    )
    assert cli.main(["--coverage", "--format=json", str(demo)]) == cli.EXIT_CLEAN
    assert json.loads(capsys.readouterr().out) == {
        "typed": 0,
        "total": 3,
        "widened": 0,
        "percent": 0.0,
        "files": [{"path": str(demo), "typed": 0, "total": 3, "widened": 0, "percent": 0.0}],
    }


def test_fail_under_sets_the_exit_status(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--fail-under PCT` implies `--coverage`, and exits 1 below PCT; an unparsable file exits 2."""
    _ = written(tmp_path / "demo.py", DEMO)
    _ = written(tmp_path / "clean.py", CLEAN)
    assert cli.main(["--fail-under=25", str(tmp_path)]) == cli.EXIT_CLEAN
    assert cli.main(["--fail-under=25.1", str(tmp_path)]) == cli.EXIT_FOUND
    _ = written(tmp_path / "bad.py", "def (:\n")
    assert cli.main(["--coverage", str(tmp_path)]) == cli.EXIT_ERROR
    assert capsys.readouterr().err.startswith(f"{tmp_path / 'bad.py'}: error: ")


@pytest.mark.parametrize(_PERCENT, ["-1", "101", "half"])
def test_a_bad_fail_under_exits_2(percent: str, capsys: pytest.CaptureFixture[str]) -> None:
    """`--fail-under` takes a percentage from 0 to 100."""
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main([f"--fail-under={percent}"])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert capsys.readouterr().err.endswith(f"expected a percentage from 0 to 100, not {percent!r}\n")


def _stdin(monkeypatch: pytest.MonkeyPatch, text: str) -> None:
    monkeypatch.setattr(sys, _STDIN, io.StringIO(text))


def test_stdin_is_checked_under_its_filename(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`-` reads standard input, reported under `--stdin-filename` (default `-`)."""
    _stdin(monkeypatch, DEMO)
    assert cli.main(["-q", "--stdin-filename", "app.py", "-"]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.startswith("app.py:2:3: error: LVA001 local variable 'a'")
    _stdin(monkeypatch, DEMO)
    assert cli.main(["-q", "-"]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.startswith("-:2:3: error:")


def test_stdin_fix_prints_the_fixed_source(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`--fix` on standard input prints the fixed source instead of a report; `--diff` diffs it."""
    _stdin(monkeypatch, DEMO)
    assert cli.main(["--fix", "-"]) == cli.EXIT_FOUND  # `b = []` is left, an error
    assert capsys.readouterr().out == DEMO.replace("  a = 1", "  a: int = 1").replace(
        "  for c",
        "  c: int\n  for c",
    )
    _stdin(monkeypatch, DEMO)
    assert cli.main(["--diff", "--stdin-filename", "app.py", "-"]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.startswith("--- app.py\n+++ app.py\n")


def test_stdin_notebook_and_errors(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A `.ipynb` stdin filename reads a notebook; `-` must be the only path; bad input exits 2."""
    _stdin(monkeypatch, '{"cells": [{"cell_type": "code", "source": "def f() -> None:\\n  x = 1\\n"}]}')
    assert cli.main(["-q", "--stdin-filename", "nb.ipynb", "-"]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.startswith("nb.ipynb:cell 1:2:3: error:")
    _stdin(monkeypatch, "def (:\n")
    assert cli.main(["--coverage", "-"]) == cli.EXIT_ERROR
    assert capsys.readouterr().err.startswith("-: error: ")
    exit_info: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exit_info:
        _ = cli.main(["-", "src"])
    assert exit_info.value.code == cli.EXIT_ERROR
    assert capsys.readouterr().err.endswith("`-` (standard input) must be the only path\n")


def test_exit_zero_and_output_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--exit-zero` exits 0 despite errors (not for unreadable files); `--output-file` gets the report."""
    demo: Path = written(tmp_path / "demo.py", DEMO)
    report: Path = tmp_path / "report.txt"
    assert cli.main(["--exit-zero", "--output-file", str(report), str(demo)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    assert report.read_text(encoding=UTF8).endswith("Found 2 error(s) and 1 warning(s) in 1 file(s).\n")
    bad: Path = written(tmp_path / "bad.py", "def (:\n")
    assert cli.main(["--exit-zero", str(bad)]) == cli.EXIT_ERROR


def test_per_file_ignores(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`per-file-ignores` drops codes (or prefixes) for files matching a glob."""
    _pyproject(tmp_path, '[tool.constricter.per-file-ignores]\n"tests/*" = ["LVA001"]\n')
    _ = written(tmp_path / "tests" / "demo.py", DEMO)
    monkeypatch.chdir(tmp_path)
    assert cli.main(["--statistics", "-q", "tests"]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out.split() == ["1", *DEMO_CODES[2:], "warning"]
    assert config.config_defaults(tmp_path) == {"per_file_ignores": {"tests/*": ["LVA001"]}}
