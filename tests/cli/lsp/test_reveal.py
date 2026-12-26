"""`--infer-with=mypy`: its types asked for with `reveal_type`, through each file's shadow."""

import json
import os
import shutil
import subprocess  # stood in for, where a test says which mypy runs
import sys
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.cli.lsp import hints, protocol, reveal
from constricter.cli.options import Options
from constricter.fix.core.known import Hints, Offered
from constricter.source.words import UTF8
from tests.cli.lsp.fakes import MYPY, fake_mypy

_BEHAVIOUR: Final = "behaviour"
_COMMAND: Final = "command"
_LOG: Final = "FAKE_MYPY_LOG"
_NOT_INSTALLED: Final = "mypy isn't installed beside this Python"
_REVEALED_INT: Final = "x = 1  # reveals: builtins.int\n"
_RUN: Final = "run"
_RUNS_TARGET: Final = "constricter.cli.options.runs"
_TIMEOUT_ATTRIBUTE: Final = "_TIMEOUT"
_USER: Final = "user.py"
_VIRTUAL_ENV: Final = "VIRTUAL_ENV"
_WHICH: Final = "which"
_INT: Final = "int"
_ONE: Final = (1, 1)
_HANG: Final = "hang"
_BLOCK: Final = "block"
_CRASH: Final = "crash"
_COULDNT: Final = "mypy couldn't check the files (exit status 2)"
_BLOCKED: Final = "\n  broken.py:1: error: invalid syntax  [syntax]"
_INTERNAL: Final = "\n  user.py:1: error: INTERNAL ERROR -- Please try using mypy master"
_ASSERTION: Final = "\n  AssertionError: no such node"
_SHOWN: Final = "fix 'a': `Shape`, from mypy's inferred type [checker]"
_SHOWN_SET: Final = "fix 'a': `set[str]`, from mypy's inferred type [checker]"

_Found: TypeAlias = dict[Path, tuple[Hints, ...]]


def _asked(tmp_path: Path, sources: dict[str, str], *checkers: str) -> _Found:
    """Ask a session of `checkers` (mypy alone, by default) about `sources`, each written under `tmp_path`.

    Returns:
      Each file's hints, by its name there.

    """
    files: dict[Path, str] = {}
    name: str
    source: str
    for name, source in sources.items():
        path: Path = tmp_path / name
        path.parent.mkdir(parents=True, exist_ok=True)
        files[path] = textwrap.dedent(source)
        _ = path.write_text(files[path], encoding=UTF8)
    session: hints.Session
    with hints.Session(list(checkers) or [MYPY], tmp_path) as session:
        return session.hints(files)


def test_a_reveal_follows_each_plain_assignment_with_its_lines_to_itself() -> None:
    """After its last line, indented as it is: not one sharing a line, nor any other kind of binding."""
    source: str = (
        "x = 1\n"
        "def f(q):\n"
        "    é = q.make(\n"
        "        1,\n"
        "    )  # made\n"
        "    a = 1; b = 2\n"
        "    if q: c = 3\n"
        "    g: int = 4\n"
        "    q.h = 5\n"
        "    i = j = 6\n"
        "    return é\n"
    )
    shadow: reveal.Shadow | None = reveal.shadowed(source)
    assert shadow is not None
    lines: list[str] = [*source.split("\n")]
    lines.insert(5, "    reveal_type(é)")
    lines.insert(1, "reveal_type(x)")
    assert shadow.text.decode(UTF8).split("\n") == lines
    assert shadow.places == {2: _ONE, 7: (3, 4 + len("é".encode(UTF8)))}
    assert shadow.again == {}


def test_a_reveal_follows_an_unpacking_and_starts_the_body_of_a_loop_or_a_with() -> None:
    """Each name unpacked to after the statement; a loop's and a `with`'s before their body's first line.

    Before its decorators, indented as it is; not where the body shares its header's line, nor
    where a backslash carries the header on.
    """
    source: str = (
        "def f(q):\n"
        "    a, (b, *c) = q\n"
        "    for d, e in q:\n"
        "        print(d)\n"
        "    with q as g, q.h() as (i, j), q:\n"
        "        @q\n"
        "        def k(): ...\n"
        "    for m in q: pass\n"
        "    q.n, q[0] = q\n"
        "async def n(q):\n"
        "    async for o in q:\n"
        "        pass\n"
        "    async with q as p:\n"
        "        pass\n"
        "    for r in q: \\\n"
        "        pass\n"
    )
    shadow: reveal.Shadow | None = reveal.shadowed(source)
    assert shadow is not None
    lines: list[str] = [*source.split("\n")]
    lines.insert(13, "        reveal_type(p)")
    lines.insert(11, "        reveal_type(o)")
    lines[5:5] = [f"        reveal_type({name})" for name in "gij"]
    lines[3:3] = [f"        reveal_type({name})" for name in "de"]
    lines[2:2] = [f"    reveal_type({name})" for name in "abc"]
    assert shadow.text.decode(UTF8).split("\n") == lines
    assert sorted(shadow.places.values()) == [
        (2, 5),
        (2, 9),
        (2, 13),
        (3, 9),
        (3, 12),
        (5, 15),
        (5, 28),
        (5, 31),
        (11, 15),
        (13, 21),
    ]
    assert shadow.again == {}


def test_a_name_only_compared_tested_formatted_or_looked_into_is_passed_nowhere() -> None:
    """Any other read passes it on: an argument, a returned or copied value, an operand."""
    source: str = (
        "def f(q):\n"
        "    a = q.a\n"
        "    b = q.b\n"
        "    c = q.c\n"
        "    d = q.d\n"
        "    e = q.e\n"
        "    g = q.g\n"
        "    h = q.h\n"
        "    if a == 'x' or not b:\n"
        "        assert c, f'{c}'\n"
        "    while d.strip():\n"
        "        d[0]\n"
        "    i = e\n"
        "    print(g if q else 1)\n"
        "    return h + 'x'\n"
    )
    shadow: reveal.Shadow | None = reveal.shadowed(source)
    assert shadow is not None
    # `e`, `g` and `h`: copied, an argument and an operand; `i` is read nowhere.
    assert shadow.passed == {(6, 5), (7, 5), (8, 5)}


def test_a_loops_target_bound_again_is_read_on_its_headers_lines() -> None:
    """An error on a later loop's header leaves the name no hint; one inside its body says nothing of it."""
    source: str = "for a in (\n    1,\n):\n    pass\nfor a in '':\n    b = 1\n    c = 2\n"
    shadow: reveal.Shadow | None = reveal.shadowed(source)
    assert shadow is not None
    assert shadow.again == {6: frozenset({(1, 5), (5, 5)})}


def test_a_name_with_an_error_where_its_assigned_again_has_no_hint(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A name is typed by its scope's first assignment: an error on any line of another leaves it none.

    Not an error on the first, nor one on another scope's assignment to a name spelled the same.
    """
    fake_mypy(monkeypatch)
    source: str = """\
    a = {}  # reveals: builtins.dict[builtins.str, None]
    if a:
        a = {
            "b": 1,  # errors
        }  # reveals: builtins.dict[builtins.str, None]
    c = 1  # errors  # reveals: builtins.int
    c = 2  # reveals: builtins.int
    def f(q):
        a = q.a  # reveals: builtins.int
        d = 1  # reveals: builtins.int
        d = ""; e = 2  # errors
    def g(q):
        d = q.d  # reveals: builtins.str
    def h(q):
        k = q.k  # reveals: builtins.int
        k = q.f(k)  # errors: arg-type  # reveals: builtins.int
        m = q.m  # reveals: builtins.int
        m = [q]  # errors: list-item  # reveals: builtins.int
        n = q.n  # reveals: builtins.int
        n = q  # errors: -  # reveals: builtins.int
    """
    shadow: reveal.Shadow | None = reveal.shadowed(textwrap.dedent(source))
    assert shadow is not None
    both: frozenset[tuple[int, int]] = frozenset({_ONE, (3, 5)})
    assert shadow.again == {
        4: both,
        5: both,
        6: both,
        10: frozenset({(6, 1), (7, 1)}),
        17: frozenset({(10, 5), (11, 5)}),
        24: frozenset({(15, 5), (16, 5)}),
        28: frozenset({(17, 5), (18, 5)}),
        32: frozenset({(19, 5), (20, 5)}),
    }
    found: Hints = _asked(tmp_path, {_USER: source})[tmp_path / _USER][0]
    # `k`'s error is its argument's, not the assignment's; `n`'s has no code, and may be either.
    assert found.types == {
        (6, 1): _INT,
        (7, 1): _INT,
        (9, 5): _INT,
        (13, 5): "str",
        (15, 5): _INT,
        (16, 5): _INT,
    }


@pytest.mark.parametrize(
    "source",
    ["def f(:\n", "import os\n", "# -*- coding: ascii -*-\nx = 'é'\n", "# coding: nothing\nx = 1\n"],
)
def test_a_file_mypy_couldnt_read_or_with_nothing_to_reveal_has_no_shadow(source: str) -> None:
    """One that doesn't parse, binds no name plainly, or can't be written in the encoding it declares."""
    assert reveal.shadowed(source) is None


def test_a_shadow_is_written_in_the_encoding_the_file_declares() -> None:
    """A shadow is read by its declaration, as the file would be."""
    latin: str = "latin-1"
    shadow: reveal.Shadow | None = reveal.shadowed("# -*- coding: latin-1 -*-\nx = 'é'\n")
    assert shadow is not None
    assert shadow.text == "# -*- coding: latin-1 -*-\nx = 'é'\nreveal_type(x)\n".encode(latin)


def test_what_mypy_reveals_is_each_names_hint(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Keyed by where the name ends, its class's module offered; run in the workspace, writing nothing.

    A name revealed as two types has no hint, nor one whose type isn't an annotation; a
    `reveal_type` of the file's own is nobody's.
    """
    fake_mypy(monkeypatch)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    source: str = """\
    x = make()  # reveals: shapes.models.Shape
    def f(q):
        y = q.n  # reveals: builtins.int
        z = q.m
        reveal_type(z)
        w = q.k  # reveals: T`-1 ;; builtins.str
        v = q.j  # reveals: builtins.int ;; builtins.str ;; builtins.int
    """
    found: Hints = _asked(tmp_path, {_USER: source})[tmp_path / _USER][0]
    assert found.checker == MYPY
    assert found.types == {_ONE: "Shape", (3, 5): _INT, (4, 5): "Any"}
    assert found.offered == {_ONE: Offered("Shape", ("from shapes.models import Shape",))}
    logged: dict[str, list[str]] = cast("dict[str, list[str]]", json.loads(log.read_text(encoding=UTF8)))
    assert Path(logged["cwd"][0]).resolve() == tmp_path.resolve()
    flags: list[str] = logged["argv"]
    assert {"--check-untyped-defs", "--no-incremental", f"--cache-dir={os.devnull}"} <= set(flags)
    assert {"--no-install-types", "--interactive", "--show-traceback"} <= set(flags)
    assert flags[-1].startswith("@")
    assert sorted(each.name for each in tmp_path.iterdir()) == ["log.json", _USER]


def test_only_files_mypy_can_take_together_are_asked_about(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Not a notebook, a file that doesn't parse or reveals nothing, nor a module name's second file.

    One that doesn't parse is read as an empty file, where an import leads mypy to it.
    """
    fake_mypy(monkeypatch, "columns")
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    sources: dict[str, str] = {
        "a/conftest.py": _REVEALED_INT,
        "b/conftest.py": _REVEALED_INT,
        "notes.ipynb": _REVEALED_INT,
        "empty.py": "import os\n",
        "broken.py": "x = (\n",
    }
    found: _Found = _asked(tmp_path, sources)
    assert {path.relative_to(tmp_path).as_posix(): each[0].types for path, each in found.items()} == {
        "a/conftest.py": {_ONE: _INT},
        "b/conftest.py": {},
        "notes.ipynb": {},
        "empty.py": {},
        "broken.py": {},
    }
    logged: dict[str, list[str]] = cast("dict[str, list[str]]", json.loads(log.read_text(encoding=UTF8)))
    root: Path = tmp_path.resolve()
    assert logged["sources"] == [str(root / "a" / "conftest.py")]
    assert logged["empty"] == [str(root / "broken.py")]


def test_a_file_that_doesnt_parse_is_hidden_in_the_rounds_after(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A later round asks about fewer files, which import it still: after a round read from the store too."""
    fake_mypy(monkeypatch)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    user: Path = tmp_path / _USER
    broken: Path = tmp_path / "broken.py"
    turn: int
    for turn in range(2):
        session: hints.Session
        with hints.Session([MYPY], tmp_path) as session:
            _ = session.hints({user: _REVEALED_INT, broken: "x = (\n"})
            _ = session.hints({user: f"y = {turn}\n"})
            assert session.reused == [(MYPY, 1, 2)][:turn]
        logged: dict[str, list[str]] = cast("dict[str, list[str]]", json.loads(log.read_text(encoding=UTF8)))
        assert logged["empty"] == [str(broken.resolve())]


def test_mypy_isnt_run_with_nothing_to_reveal(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A round of files with no plain assignment starts nothing, a file that doesn't parse among them."""
    fake_mypy(monkeypatch)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    sources: dict[str, str] = {"empty.py": "import os\n", "broken.py": "x = (\n"}
    assert _asked(tmp_path, sources)[tmp_path / "empty.py"][0].types == {}
    assert not log.exists()


def test_a_round_mypy_was_asked_before_is_read_from_the_store(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Its hints are kept as any checker's: the same files and settings don't run it again."""
    fake_mypy(monkeypatch)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    path: Path = tmp_path / _USER
    session: hints.Session
    with hints.Session([MYPY], tmp_path) as session:
        first: Hints = session.hints({path: _REVEALED_INT})[path][0]
    log.unlink()
    with hints.Session([MYPY], tmp_path) as session:
        assert session.hints({path: _REVEALED_INT})[path][0] == first
        assert session.reused == [(MYPY, 1, 1)]
    assert not log.exists()


def test_mypy_is_asked_beside_the_servers(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Named with a language server's checker, each gives its hints, in the order named."""
    fake_mypy(monkeypatch)
    checker: str = "ty"
    source: str = "x = 1  # reveals: builtins.bool  # hint: int\n"
    found: tuple[Hints, ...] = _asked(tmp_path, {_USER: source}, checker, MYPY)[tmp_path / _USER]
    assert [(each.checker, each.types) for each in found] == [(checker, {_ONE: _INT}), (MYPY, {_ONE: "bool"})]


@pytest.mark.parametrize(
    (_BEHAVIOUR, "why"),
    [
        ("fail", f'{_COULDNT}:\n  pyproject.toml: error: Error importing plugin "nowhere"'),
        (_BLOCK, f"{_COULDNT}:{_BLOCKED}"),
        (_CRASH, f"{_COULDNT}:{_INTERNAL}\n  Traceback (most recent call last):{_ASSERTION}"),
        (_HANG, "mypy didn't finish within 1 seconds"),
    ],
)
def test_a_run_mypy_cant_finish_costs_its_hints_alone(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    behaviour: str,
    why: str,
) -> None:
    """Exit status 2, or too long a run: the other checker's hints are used, and the session says why.

    As mypy said it: on standard error, then what it printed that reveals no type. It isn't run
    for the rounds after, and the round isn't kept.
    """
    fake_mypy(monkeypatch, behaviour)
    monkeypatch.setattr(reveal, _TIMEOUT_ATTRIBUTE, 0.6 if behaviour == _HANG else 60.0)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    checker: str = "ty"
    path: Path = tmp_path / _USER
    source: str = "x = 1  # hint: int\n"
    session: hints.Session
    with hints.Session([checker, MYPY], tmp_path) as session:
        first: tuple[Hints, ...] = session.hints({path: source})[path]
        assert [(each.checker, each.types) for each in first] == [(checker, {_ONE: _INT}), (MYPY, {})]
        log.unlink()
        assert session.hints({path: "y = 2  # hint: int\n"})[path][1].types == {}
        assert not log.exists()
        assert session.unfinished == [(MYPY, why)]
    with hints.Session([MYPY], tmp_path) as session:
        _ = session.hints({path: source})
        assert session.reused == []
    assert log.exists()


def test_an_error_keeps_the_last_lines_mypy_printed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """All it said on standard error, and the end of what it printed, where a traceback's cause is."""
    fake_mypy(monkeypatch, _CRASH)
    monkeypatch.setattr(reveal, "_SAID", 1)
    raised: pytest.ExceptionInfo[protocol.UnfinishedError]
    with pytest.raises(protocol.UnfinishedError) as raised:
        _ = reveal.found(hints.command(MYPY), tmp_path, {tmp_path / _USER: _REVEALED_INT}, set())
    assert str(raised.value) == f"{_COULDNT}:{_INTERNAL}{_ASSERTION}"


def test_the_command_says_which_checker_gave_no_hints(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A warning, with what mypy said; the fixes that need no hint of its are made."""
    fake_mypy(monkeypatch, _BLOCK)
    monkeypatch.chdir(tmp_path)
    user: Path = tmp_path / _USER
    _ = user.write_text("def f(q) -> None:\n    a = q.shape\n    b = 1\n", encoding=UTF8)
    options: list[str] = ["--infer-with", MYPY, "--unsafe-fixes", "--jobs=1", "--fix", "-q", "."]
    assert cli.main(options) == cli.EXIT_FOUND
    assert f"constricter: warning: mypy gave no hints: {_COULDNT}:{_BLOCKED}\n" in capsys.readouterr().err
    assert user.read_text(encoding=UTF8).splitlines()[1:] == ["    a = q.shape", "    b: int = 1"]


def test_a_mypy_that_cant_be_started_stops_the_command(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """An executable that isn't there when it's run."""
    missing: str = str(tmp_path / "missing")

    def command(_checker: str) -> list[str]:
        return [missing]

    monkeypatch.setattr(hints, _COMMAND, command)
    with pytest.raises(protocol.HintError, match="couldn't be started"):
        _ = _asked(tmp_path, {_USER: _REVEALED_INT})


def test_a_class_mypy_names_in_full_is_imported_for_type_checking(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The fix is a guess, by mypy's inferred type, its import the module mypy printed the class in."""
    fake_mypy(monkeypatch)
    monkeypatch.chdir(tmp_path)
    shapes: str = "class Shape: ...\n"
    _ = (tmp_path / "shapes.py").write_text(shapes, encoding=UTF8)
    user: Path = tmp_path / _USER
    source: str = "import os\n\ndef f(q) -> None:\n    a = q.shape  # reveals: shapes.Shape\n"
    _ = user.write_text(source, encoding=UTF8)
    options: list[str] = ["--infer-with", MYPY, "--unsafe-fixes", "--jobs=1"]
    assert cli.main([*options, "--show-fixes", "."]) == cli.EXIT_FOUND
    assert _SHOWN in capsys.readouterr().out
    assert cli.main([*options, "--fix", "-q", "."]) == cli.EXIT_CLEAN
    fixed: list[str] = [
        "import os",
        "from typing import TYPE_CHECKING",
        "if TYPE_CHECKING:",
        "    from shapes import Shape",
        "",
        "def f(q) -> None:",
        "    a: Shape = q.shape  # reveals: shapes.Shape",
    ]
    assert user.read_text(encoding=UTF8).splitlines() == fixed


def test_a_union_of_hundreds_mypy_reveals_is_a_hint_like_another(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A set of 400 literals, as mypy prints matplotlib's `rcParams` keys, is a set of their type."""
    fake_mypy(monkeypatch)
    monkeypatch.chdir(tmp_path)
    keys: str = " | ".join(f"Literal['{number}']" for number in range(400))
    user: Path = tmp_path / _USER
    source: str = f"def f(q) -> None:\n    a = q.keys  # reveals: builtins.set[{keys}]\n"
    _ = user.write_text(source, encoding=UTF8)
    options: list[str] = ["--infer-with", MYPY, "--unsafe-fixes", "--jobs=1", "--show-fixes", "."]
    assert cli.main(options) == cli.EXIT_FOUND
    assert _SHOWN_SET in capsys.readouterr().out


def test_mypy_is_looked_for_in_the_projects_environment_first(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Its plugins are that environment's: `VIRTUAL_ENV`'s, then the working directory's `.venv`."""
    seen: list[str | None] = []

    def which(name: str, path: str | None = None) -> str | None:
        seen.append(path)
        return None if path is None else f"{path}/{name}"

    def ran(argv: list[str], **_options: object) -> subprocess.CompletedProcess[bytes]:
        return subprocess.CompletedProcess(argv, 0)

    monkeypatch.setattr(shutil, _WHICH, which)
    monkeypatch.setattr(subprocess, _RUN, ran)
    monkeypatch.chdir(tmp_path)
    active: Path = tmp_path / "active"
    monkeypatch.setenv(_VIRTUAL_ENV, str(active))
    local: Path = Path.cwd() / ".venv"
    own: list[Path] = [active / "bin", active / "Scripts", local / "bin", local / "Scripts"]
    assert hints.command(MYPY) == [f"{os.pathsep.join(str(each) for each in own)}/{MYPY}"]
    beside: str = str(Path(sys.executable).parent)
    assert seen == [os.pathsep.join(str(each) for each in own), None, beside]
    monkeypatch.delenv(_VIRTUAL_ENV)
    seen.clear()
    _ = hints.command(MYPY)
    assert seen == [os.pathsep.join(str(each) for each in own[2:]), None, beside]


def test_a_mypy_from_elsewhere_reads_the_projects_environments_packages(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Told its Python; not where the mypy run is beside that Python, or no environment has one."""
    fake_mypy(monkeypatch)
    log: Path = tmp_path / "log.json"
    monkeypatch.setenv(_LOG, str(log))
    monkeypatch.chdir(tmp_path)
    option: str = "--python-executable"

    def told(environment: Path | None, source: str) -> list[str]:
        if environment is None:
            monkeypatch.delenv(_VIRTUAL_ENV, raising=False)
        else:
            monkeypatch.setenv(_VIRTUAL_ENV, str(environment))
        _ = _asked(tmp_path, {_USER: source})
        argv: list[str] = cast("dict[str, list[str]]", json.loads(log.read_text(encoding=UTF8)))["argv"]
        return [each for each in argv if each.startswith(option)]

    elsewhere: Path = tmp_path / "elsewhere" / "bin" / "python"
    elsewhere.parent.mkdir(parents=True)
    _ = elsewhere.write_text("", encoding=UTF8)
    assert told(elsewhere.parent.parent, "x = 1\n") == [f"{option}={elsewhere}"]
    assert told(Path(sys.executable).parent.parent, "x = 2\n") == []  # the fake runs beside this Python
    assert told(None, "x = 3\n") == []


def test_max_fix_asks_mypy_where_it_runs(monkeypatch: pytest.MonkeyPatch) -> None:
    """As a language server that runs: after them, or where it's named."""
    found: set[str] = {"basedpyright", "ty", "pyrefly", MYPY}

    def runs(checker: str) -> bool:
        return checker in found

    monkeypatch.setattr(_RUNS_TARGET, runs)
    servers: tuple[str, ...] = ("basedpyright", "ty", "pyrefly")
    assert Options.parse(["--max-fix", "x.py"]).infer_with == (*servers, MYPY)
    assert Options.parse(["--max-fix", "--infer-with=mypy", "x.py"]).infer_with == (MYPY, *servers)
    found.discard(MYPY)
    assert Options.parse(["--max-fix", "x.py"]).infer_with == servers


@pytest.mark.skipif(shutil.which(MYPY, path=str(Path(sys.executable).parent)) is None, reason=_NOT_INSTALLED)
def test_mypy_types_what_constricter_cant(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The real thing: an enum's member is its class, and a named tuple made by a call its own."""
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv(_VIRTUAL_ENV, raising=False)
    source: str = """\
    from collections import namedtuple
    from enum import Enum


    class Color(Enum):
        RED = 1


    Point = namedtuple("Point", "x y")


    def f() -> None:
        c = Color.RED
        w = Point(1, 2)
    """
    path: Path = tmp_path / "module.py"
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8)
    assert cli.main(["--infer-with", MYPY, "--fix", "--unsafe-fixes", "-q", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    fixed: list[str] = ["    c: Color = Color.RED", "    w: Point = Point(1, 2)"]
    assert path.read_text(encoding=UTF8).splitlines()[-2:] == fixed


@pytest.mark.skipif(shutil.which(MYPY, path=str(Path(sys.executable).parent)) is None, reason=_NOT_INSTALLED)
def test_what_mypy_reads_its_own_way_is_no_hint_or_a_marked_one(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The real thing, over its rounds.

    A hint read through a name the round before guessed is `unseen`. None for an alias of
    literals of a name passed on (one only compared has its literals' type), for a name mypy has
    an error on where it's assigned again, nor for a raised name whose type variable it narrowed
    to an exception.
    """
    monkeypatch.chdir(tmp_path)
    monkeypatch.delenv(_VIRTUAL_ENV, raising=False)
    source: str = """\
    from typing import Generic, Literal, TypeAlias, TypeVar, overload

    T = TypeVar("T")
    Side: TypeAlias = Literal["left", "right"]


    class Box(Generic[T]):
        @overload
        def pick(self, key: int) -> T: ...
        @overload
        def pick(self, key: str) -> str: ...
        def pick(self, key):
            return key

        def batch(self) -> list[T]:
            return []

        def retried(self) -> None:
            first = None
            r: T
            for r in self.batch():
                if isinstance(r, Exception):
                    first = first or r
            if first:
                raise first


    class Repos:
        @property
        def boxes(self) -> Box[int]:
            return Box()

        @property
        def sides(self) -> Box[Side]:
            return Box()


    def make():
        return Repos()


    def f(q) -> None:
        repos = make()
        picked = repos.boxes.pick(1)
        chosen = repos.sides.pick(1)
        print(chosen)
        kept = repos.sides.pick(2)
        if kept == "left":
            print(q)
        info = {"version": None}
        if q:
            info = {"version": "1"}
    """
    path: Path = tmp_path / "module.py"
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8)
    options: list[str] = ["--infer-with", MYPY, "--fix", "--unsafe-fixes", "--show-fixes", "--all-scopes"]
    assert cli.main([*options, str(path)]) == cli.EXIT_FOUND
    said: list[str] = [line.partition(": ")[2] for line in capsys.readouterr().out.splitlines()]
    assert said[:-1] == [
        "error: LVA001 local variable 'first' is not annotated where it's first bound",
        "error: LVA001 local variable 'chosen' is not annotated where it's first bound",
        "error: LVA001 local variable 'info' is not annotated where it's first bound",
        "fixed 'repos': `Repos`, from `make`'s `return`s [constructor, returned]",
        "fixed 'picked': `int`, from mypy's inferred type [checker, unseen]",
        "fixed 'kept': `str`, from mypy's inferred type [checker, unseen]",
    ]
