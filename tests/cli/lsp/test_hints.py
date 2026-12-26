"""`--infer-with`: the language-server conversation, and the command's rounds of fixes with hints."""

import contextlib
import json
import os
import shutil
import signal
import subprocess  # `ps`, to tell the fake server's pid is still its own
import sys
import textwrap
from collections.abc import Callable, Mapping
from pathlib import Path
from typing import Final, TypeAlias

import pytest

from constricter.cli import command as cli
from constricter.cli import rounds
from constricter.cli.lsp import connection, guard, hints, protocol
from constricter.cli.options import Options
from constricter.fix.core.known import Hints, Offered
from constricter.source.words import UTF8
from tests.cli.lsp.fakes import command_running, fake
from tests.cli.sources import FAKE_SERVER

_ASK: Final = "ask"
_AVAILABLE_MEMORY: Final = "available_memory"
_BATCH_ATTRIBUTE: Final = "_BATCH"
_BEHAVIOUR: Final = "behaviour"
_CLINGY: Final = "clingy"
_CRASH: Final = "crash"
_DEAF: Final = "deaf"
_DIFF_OPTION: Final = "--diff"
_EXIT: Final = "exit"
_FAIL: Final = "fail"
_FAKE_SERVER_HUNG: Final = "FAKE_SERVER_HUNG"
_FAKE_SERVER_PID: Final = "FAKE_SERVER_PID"
_HINTS_ATTRIBUTE: Final = "hints"
_LANGSERVER: Final = "basedpyright-langserver"
_MOST_ABANDONED_ATTRIBUTE: Final = "_MOST_ABANDONED"
_NOT_INSTALLED: Final = "basedpyright isn't installed"
_PAST_END: Final = "past-end"
_SHOW_FIXES_OPTION: Final = "--show-fixes"
_SILENT: Final = "silent"
_START_ATTRIBUTE: Final = "_start"
_STUBBORN: Final = "stubborn"
_SWAP: Final = "swap"

_COMMAND: Final = "command"
_FIX_OPTION: Final = "--fix"
_GRACE_ATTRIBUTE: Final = "GRACE"
_QUIET: Final = "-q"
_TIMEOUT_ATTRIBUTE: Final = "_TIMEOUT"
_UNSAFE_FIXES_OPTION: Final = "--unsafe-fixes"
_WHICH: Final = "which"

# Each starts `--jobs` workers of its own: one at a time, where the tests run at once (`pytest -n`).
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")

_Found: TypeAlias = dict[Path, tuple[Hints, ...]]
_Asks: TypeAlias = Callable[[hints.Session, Mapping[Path, str]], _Found]
_CHECKER: Final = "basedpyright"
_IMPATIENT: Final = 2.0  # seconds a hang is waited out: a server on a slow machine still starts within it
_TY: Final = "ty"


def _session_hints(tmp_path: Path, text: str, checker: str = _CHECKER) -> Hints:
    """Ask a session of `checker` for one file's hints.

    Returns:
      Them.

    """
    path: Path = tmp_path / "hinted.py"
    session: hints.Session
    with hints.Session([checker], tmp_path) as session:
        return session.hints({path: text})[path][0]


def test_a_hint_is_keyed_by_where_its_name_ends(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A position in UTF-16 code units becomes `ast`'s UTF-8 byte column, past any wide character."""
    fake(monkeypatch, _ASK, _PAST_END)
    text: str = 's = "😀é"; x = 1  # hint: int\ny = 2  # parts: list[str]\nz = 3  # kinds: bytes\n'
    found: Hints = _session_hints(tmp_path, text)
    assert found.checker == _CHECKER
    assert found.types == {
        (1, len('s = "😀é"; x'.encode())): "int",
        (2, 1): "list[str]",
        (3, 1): "bytes",
    }


def test_utf8_positions_are_taken_as_they_are(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server that negotiates UTF-8 positions counts bytes already."""
    fake(monkeypatch, UTF8)
    text: str = 's = "😀"; x = 1  # hint: int\n'
    assert _session_hints(tmp_path, text).types == {(1, len('s = "😀"; x'.encode())): "int"}


def test_a_hints_edits_are_read_with_it(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """What a hint's edits would write comes with it: the annotation, and the imports its names take."""
    fake(monkeypatch)
    text: str = (
        "from shapes import make\n"
        "x = make()  # edits: Shape @ 0:23 , Shape\n"
        "y = make()  # edits: Counter[str] => collections.Counter[str] @ import collections\n"
        "z = make()  # edits: int\n"
    )
    found: Hints = _session_hints(tmp_path, text)
    assert found.types == {(2, 1): "Shape", (3, 1): "Counter[str]", (4, 1): "int"}
    assert found.offered == {
        (2, 1): Offered("Shape", ("from shapes import Shape",)),
        (3, 1): Offered("collections.Counter[str]", ("import collections",)),
    }


def test_a_file_asked_about_again_is_changed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The second time a file is asked about, its new text replaces the old: its hints follow it."""
    fake(monkeypatch)
    path: Path = tmp_path / "again.py"
    session: hints.Session
    with hints.Session([_CHECKER], tmp_path) as session:
        assert session.hints({path: "x = 1  # hint: int\n"})[path][0].types == {(1, 1): "int"}
        assert session.hints({path: "x: int = 1  # hint: int\n"})[path][0].types == {}


def _no_servers(_files: Mapping[Path, str], checkers: list[hints.Checker]) -> None:
    """Stand in for `hints._start` where no server may be started: none is needed."""
    assert not checkers


def test_a_round_asked_before_is_read_from_the_store(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """The same files, settings and checker: no server is started. A changed file is asked about."""
    fake(monkeypatch)
    path: Path = tmp_path / "hinted.py"  # as `_session_hints` asks
    text: str = "from shapes import make\nx = make()  # edits: Shape @ 0:23 , Shape\n"
    _ = (tmp_path / "pyproject.toml").write_text("[project]\n", encoding=UTF8)
    first: Hints = _session_hints(tmp_path, text)
    assert first.types == {(2, 1): "Shape"}
    session: hints.Session
    patched: pytest.MonkeyPatch
    with monkeypatch.context() as patched:
        patched.setattr(hints, _START_ATTRIBUTE, _no_servers)
        assert _session_hints(tmp_path, text) == first
        with hints.Session([_CHECKER], tmp_path) as session:  # by a path relative to the workspace
            patched.chdir(tmp_path)
            assert session.hints({Path("hinted.py"): text})[Path("hinted.py")][0] == first
    assert _session_hints(tmp_path, text.replace("Shape", "Box")).types == {(2, 1): "Box"}
    _ = (tmp_path / "pyproject.toml").write_text("[project]\nname = 'other'\n", encoding=UTF8)
    with monkeypatch.context() as patched:
        patched.setattr(hints, _START_ATTRIBUTE, _no_servers)
        with pytest.raises(AssertionError):  # the settings changed: asked again
            _ = _session_hints(tmp_path, text)
    with hints.Session([_CHECKER], tmp_path, how=hints.Asking(kept=False)) as session:
        assert session.hints({path: text})[path][0] == first
    with monkeypatch.context() as patched:
        patched.setattr(hints, _START_ATTRIBUTE, _no_servers)
        with (
            hints.Session([_CHECKER], tmp_path, how=hints.Asking(kept=False)) as session,
            pytest.raises(AssertionError),
        ):
            _ = session.hints({path: text})


@pytest.mark.parametrize(
    ("behaviour", "message"),
    [
        ("fail", "failed `textDocument/inlayHint`: it broke"),
        ("exit", "exited while answering `textDocument/inlayHint`"),
        ("truncate", "exited while answering `textDocument/inlayHint`"),
        ("always-modified", "failed `textDocument/inlayHint`: dropped 6 times"),
    ],
)
def test_a_failing_server_stops_the_run(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    behaviour: str,
    message: str,
) -> None:
    """An error, an exit or no answer at all is an error: silently hinting nothing would mislead.

    A server whose heap isn't capped (not Node's): one that is may exit past its cap.
    """
    fake(monkeypatch, behaviour)
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, _IMPATIENT)
    with pytest.raises(protocol.HintError, match=message):
        _ = _session_hints(tmp_path, "x = 1  # hint: int\n", _TY)


def test_a_file_a_restarted_server_hangs_on_again_has_no_hints(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A hung server is restarted and asked about each unanswered file alone; one it hangs on again is left.

    The rest keep their hints, the file is never asked about again, and one it hangs on only once,
    the restarted server answers.
    """
    fake(monkeypatch)
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, _IMPATIENT)
    monkeypatch.setenv(_FAKE_SERVER_HUNG, str(tmp_path / "hung"))
    hung: Path = tmp_path / "hung.py"
    once: Path = tmp_path / "once.py"
    files: dict[Path, str] = {
        tmp_path / "fine.py": "x = 1  # hint: int\n",
        hung: "y = 1  # hint: int\n# hang\n",
        once: "z = 1  # hint: str\n# hang once\n",
    }
    session: hints.Session
    with hints.Session([_CHECKER], tmp_path) as session:
        found: dict[Path, tuple[Hints, ...]] = session.hints(files)
        assert {path: each.types for path, (each,) in found.items()} == {
            tmp_path / "fine.py": {(1, 1): "int"},
            hung: {},
            once: {(1, 1): "str"},
        }
        assert session.abandoned == [(_CHECKER, hung)]
        started: connection.Connection = session.checkers[0].servers[0]
        assert session.hints({hung: files[hung]})[hung][0].types == {}
        assert session.checkers[0].servers[0] is started  # not asked: it would have hung again
    # Nor in a later run, while the file and the checker are as they were.
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, 60.0)
    later: hints.Session
    with hints.Session([_CHECKER], tmp_path) as later:
        assert later.hints({hung: files[hung]})[hung][0].types == {}
        assert later.abandoned == [(_CHECKER, hung)]
        assert later.hints({once: "z = 1  # hint: str\n"})[once][0].types == {(1, 1): "str"}


def test_a_checker_that_hangs_on_too_many_files_stops_the_run(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A server that hangs on every file, each alone, is broken: the run stops."""
    fake(monkeypatch, _SILENT)
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, _IMPATIENT)
    monkeypatch.setattr(hints, _MOST_ABANDONED_ATTRIBUTE, 1)
    files: dict[Path, str] = {tmp_path / f"m{n}.py": "x = 1  # hint: int\n" for n in range(2)}
    session: hints.Session
    with (
        hints.Session([_CHECKER], tmp_path) as session,
        pytest.raises(protocol.HintError, match=r"hung on 2 file\(s\), each asked about alone"),
    ):
        _ = session.hints(files)


@pytest.mark.parametrize(_BEHAVIOUR, ["modified", "cancelled"])
def test_a_request_the_server_dropped_is_asked_again(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    behaviour: str,
) -> None:
    """A request dropped as later files open (ty's "content modified", pyrefly's cancel) is asked again."""
    fake(monkeypatch, behaviour)
    assert _session_hints(tmp_path, "x = 1  # hint: int\n").types == {(1, 1): "int"}


def test_a_hint_without_edits_says_where_its_classes_are_defined(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A hint with no edits (pyrefly's, for a loop's target) names each class's file in its label's parts."""
    fake(monkeypatch)
    shapes: Path = tmp_path / "shapes.py"
    text: str = f"x = make()  # located: dict[str, Shape] @ Shape={shapes} @ str=/stubs/builtins.pyi\n"
    found: Hints = _session_hints(tmp_path, text)
    assert found.types == {(1, 1): "dict[str, Shape]"}
    assert found.offered == {(1, 1): Offered("dict[str, Shape]", ("from shapes import Shape",))}


def test_a_server_that_wont_stop_is_killed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server ignoring `shutdown` is killed once it's had time to answer."""
    fake(monkeypatch, _STUBBORN)
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, _IMPATIENT)
    assert _session_hints(tmp_path, "x = 1  # hint: int\n").types == {(1, 1): "int"}


def test_a_stopped_server_is_shut_down_quietly(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server stopped for a restart that failed is still the session's: shutting it down is no error."""
    fake(monkeypatch)
    server: connection.Connection = connection.Connection(hints.command(_CHECKER), tmp_path)
    server.close(graceful=False)
    server.close()


def test_a_server_that_cant_start_is_an_error(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A missing executable, or one that can't be run, is an error naming what's needed."""

    def nowhere(*_args: object, **_kwargs: object) -> None:
        return None

    patched: pytest.MonkeyPatch
    with monkeypatch.context() as patched:
        patched.setattr(shutil, _WHICH, nowhere)
        with pytest.raises(
            protocol.HintError,
            match="needs `basedpyright-langserver`, which isn't installed",
        ):
            _ = hints.Session([_CHECKER], tmp_path)
    monkeypatch.setattr(hints, _COMMAND, command_running(str(tmp_path / "missing")))
    with pytest.raises(protocol.HintError, match="couldn't be started"):
        _ = _session_hints(tmp_path, "x = 1\n")
    fake(monkeypatch, _CRASH)
    with pytest.raises(protocol.HintError, match="exited while answering `initialize`"):
        _ = _session_hints(tmp_path, "x = 1\n")
    fake(monkeypatch, _DEAF)
    with pytest.raises(protocol.HintError, match="exited while answering `initialize`"):
        _ = _session_hints(tmp_path, "x = 1\n")


def test_a_server_that_closes_its_input_is_an_error(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Writing to a server that has gone is an error, not a crash."""
    fake(monkeypatch)
    session: hints.Session
    with hints.Session([_CHECKER], tmp_path) as session:
        _ = session.hints({tmp_path / "one.py": "x = 1\n"})
        running: connection.Connection = session.checkers[0].servers[0]
        running.process.kill()
        _ = running.process.wait()
        with pytest.raises(protocol.HintError, match="exited"):
            running.notify(_EXIT, None)


def test_every_checker_is_asked_in_the_order_named(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """Each file gets one set of hints per checker, in the order they were named."""
    fake(monkeypatch)
    path: Path = tmp_path / "both.py"
    session: hints.Session
    with hints.Session(["ty", _CHECKER], tmp_path) as session:
        found: tuple[Hints, ...] = session.hints({path: "x = 1  # hint: int\n"})[path]
    assert [(each.checker, each.types) for each in found] == [
        ("ty", {(1, 1): "int"}),
        (_CHECKER, {(1, 1): "int"}),
    ]


def test_files_are_shared_among_servers_and_stay_with_theirs(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """Many files are shared among a checker's servers, a file staying with its own the next time."""
    fake(monkeypatch)
    monkeypatch.setattr(hints, _AVAILABLE_MEMORY, lambda: 64 << 30)  # plenty, whatever the machine has
    files: dict[Path, str] = {tmp_path / f"m{n}.py": f"x{n} = 1  # hint: int\n" * (n + 1) for n in range(40)}
    session: hints.Session
    with hints.Session([_CHECKER, "pyrefly"], tmp_path, servers=8) as session:
        found: dict[Path, tuple[Hints, ...]] = session.hints(files)
        pyright: hints.Checker = session.checkers[0]
        first: dict[Path, int] = dict(pyright.assigned)
        some: dict[Path, str] = dict(list(files.items())[:3])
        again: dict[Path, tuple[Hints, ...]] = session.hints(some)
        # pyrefly's are stale, started anew: one is enough for three files.
        assert [len(checker.servers) for checker in session.checkers] == [2, 1]
        assert set(first.values()) <= {0, 1}  # whichever was free took each batch
        assert pyright.assigned == first
    assert [len(found[path][0].types) for path in files] == [text.count("\n") for text in files.values()]
    assert again.keys() == some.keys()


def test_the_checker_is_found_beside_this_python(monkeypatch: pytest.MonkeyPatch) -> None:
    """Off `PATH`, the server is looked for beside the interpreter (an unactivated venv's)."""
    seen: list[str | None] = []

    def which(name: str, path: str | None = None) -> str | None:
        seen.append(path)
        return None if path is None else f"{path}/{name}"

    monkeypatch.setattr(shutil, _WHICH, which)
    assert hints.command(_TY) == [f"{Path(sys.executable).parent}/ty", "server"]
    assert seen == [None, str(Path(sys.executable).parent)]


def _fixed(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    source: str,
    *options: str,
) -> tuple[int, str, str]:
    """Run the command over one file, with the fake checker's hints.

    Returns:
      Its exit status, its output, and the file's text afterwards.

    """
    path: Path = tmp_path / "module.py"
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    status: int = cli.main(["--infer-with", _CHECKER, "--level=suffocate", *options, str(path)])
    return status, capsys.readouterr().out, path.read_text(encoding=UTF8)


def test_fix_repeats_while_the_hints_change(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Fixing changes what a checker infers: a file a round changed is asked about and fixed again.

    `b`'s hint comes only once the file has changed, as a checker's can once `a` is annotated: the
    second round fixes it, the third changes nothing, and the rounds stop.
    """
    fake(monkeypatch)
    source: str = """
    def f(q) -> None:
        a = q.make()  # hint: int
        b = a.thing()  # round 2: str
        c = q.other()  # hint: Box
    """
    status: int
    output: str
    text: str
    status, output, text = _fixed(tmp_path, capsys, source, _FIX_OPTION, _UNSAFE_FIXES_OPTION, _QUIET)
    assert status == cli.EXIT_FOUND
    left: str = "LVA001 local variable 'c'"  # `Box` means nothing in this file: never used
    assert left in output
    fixed: list[str] = ["    a: int = q.make()  # hint: int", "    b: str = a.thing()  # round 2: str"]
    assert text.splitlines()[2:4] == fixed


def test_every_file_is_asked_again_once_a_round_changes_one(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A file the first round left alone is asked about again once another's fix is written.

    `uses.py`'s hint comes only once `made.py`'s `a` is annotated, as a checker's can: the second
    round asks about every file, and fixes it.
    """
    fake(monkeypatch)
    made: str = "def f(q) -> None:\n    a = q.make()  # hint: int\n"
    _ = (tmp_path / "made.py").write_text(made, encoding=UTF8)
    uses: Path = tmp_path / "uses.py"
    _ = uses.write_text("def g(q) -> None:\n    b = q.thing()  # once a: str\n", encoding=UTF8)
    options: list[str] = ["--infer-with", _CHECKER, "--fix", "--unsafe-fixes", "--jobs=1", "-q"]
    assert cli.main([*options, str(tmp_path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
    fixed: str = "    b: str = q.thing()  # once a: str\n"
    assert fixed in uses.read_text(encoding=UTF8)


@JOBS
def test_fix_stops_after_its_last_round(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """However long the hints keep changing, a file is fixed at most four times; checked together.

    Every round's hints bring another fix here: the fifth's is left, reported.
    """
    fake(monkeypatch)
    source: str = "".join(f"def f{n}(q) -> None:\n    x = q()  # round {n}: int\n" for n in range(1, 6))
    paths: list[Path] = [tmp_path / "one.py", tmp_path / "two.py"]
    path: Path
    for path in paths:
        _ = path.write_text(source, encoding=UTF8)
    options: list[str] = ["--infer-with", _CHECKER, "--fix", "--unsafe-fixes", "--jobs=2", "-q"]
    assert cli.main([*options, *[str(path) for path in paths]]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.count("LVA001") == len(paths)
    for path in paths:
        assert path.read_text(encoding=UTF8).count("x: int = q()") == rounds.HINT_ROUNDS


def test_a_file_checked_again_within_a_round_has_its_hints_moved(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """A file in a cycle is checked again once the other's returns are known, its own fixes written.

    The round's hints were asked on the text before those fixes: `yy`'s hint sits where `zz` is
    once `m` and `n` are declared above, and `zz` must not take it.
    """
    fake(monkeypatch)
    first: str = """
    from b import f


    def pair() -> tuple[int, str]:
        return 1, "a"


    def g():
        return 1


    def run(q):
        x = f()
        m, n = pair()
        zz = q.other()
        w = 1
        yy = q.make()  # hint: int
        return x, m, n, zz, w, yy
    """
    second: str = "import a\n\n\ndef f():\n    return a.g()\n"
    _ = (tmp_path / "a.py").write_text(textwrap.dedent(first), encoding=UTF8, newline="\n")
    _ = (tmp_path / "b.py").write_text(second, encoding=UTF8, newline="\n")
    options: list[str] = ["--infer-with", _CHECKER, "--fix", "--unsafe-fixes", "--jobs=1", "-q"]
    assert cli.main([*options, str(tmp_path)]) == cli.EXIT_FOUND
    text: str = (tmp_path / "a.py").read_text(encoding=UTF8)
    fixed: str = "    x: int = f()\n    m: int\n    n: str\n    m, n = pair()\n    zz = q.other()\n"
    hinted: str = "    yy: int = q.make()  # hint: int\n"
    assert fixed in text
    assert hinted in text


def test_hints_are_guesses_only_unsafe_fixes_apply(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A hint's fix is a guess: `--show-fixes` names the checker, and plain `--fix` leaves it."""
    fake(monkeypatch)
    source: str = "def f(q) -> None:\n    a = q.make()  # hint: int\n"
    output: str
    text: str
    shown: str = "fix 'a': `int`, from basedpyright's inferred type [checker] (a guess: --unsafe-fixes)"
    _, output, text = _fixed(tmp_path, capsys, source, _SHOW_FIXES_OPTION)
    assert shown in output
    _, _, text = _fixed(tmp_path, capsys, source, _FIX_OPTION, _QUIET)
    assert text == source
    added: str = "+    a: int = q.make()  # hint: int"
    _, output, _ = _fixed(tmp_path, capsys, source, _DIFF_OPTION, _UNSAFE_FIXES_OPTION)
    assert added in output


def test_a_class_a_hints_edit_imports_is_imported_for_type_checking(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A hint naming a checked file's class the file doesn't bind is fixed, with the import its edit names.

    One naming what isn't a class there (the checker shows a module by its name) is left.
    """
    fake(monkeypatch)
    shapes: str = "sizes = 3\nclass Shape: ...\ndef make(q):\n    return q.shape\n"
    _ = (tmp_path / "shapes.py").write_text(shapes, encoding=UTF8)
    source: str = """
    from shapes import make

    def f(q) -> None:
        a = make(q)  # edits: Shape @ 1:23 , Shape
        b = make(q)  # edits: sizes @ 1:23 , sizes
    """
    user: Path = tmp_path / "user.py"
    _ = user.write_text(textwrap.dedent(source), encoding=UTF8)
    options: list[str] = ["--infer-with", _CHECKER, "--fix", "--unsafe-fixes", "--jobs=1", "-q"]
    assert cli.main([*options, str(tmp_path)]) == cli.EXIT_FOUND
    left: str = "user.py:9:5: error: LVA001 local variable 'b'"  # where it is once `a`'s import is added
    assert left in capsys.readouterr().out
    fixed: list[str] = [
        "",
        "from shapes import make",
        "from typing import TYPE_CHECKING",
        "if TYPE_CHECKING:",
        "    from shapes import Shape",
        "",
        "def f(q) -> None:",
        "    a: Shape = make(q)  # edits: Shape @ 1:23 , Shape",
        "    b = make(q)  # edits: sizes @ 1:23 , sizes",
    ]
    assert user.read_text(encoding=UTF8).splitlines() == fixed


def test_a_failing_checker_is_the_commands_error(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The checker's failure is reported, and the run exits 2."""
    fake(monkeypatch, _FAIL)
    path: Path = tmp_path / "module.py"
    _ = path.write_text("x = 1\n", encoding=UTF8)
    assert cli.main(["--infer-with", _CHECKER, str(path)]) == cli.EXIT_ERROR
    expected: str = (
        f"constricter: error: {Path(sys.executable).name} failed `textDocument/inlayHint`: it broke\n"
    )
    assert capsys.readouterr().err == expected


def test_a_file_the_checker_hung_on_is_the_commands_warning(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A file left without hints is named on standard error; the run goes on, its status the check's."""
    fake(monkeypatch)
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, _IMPATIENT)
    path: Path = tmp_path / "module.py"
    _ = path.write_text("x: int = 1\n# hang\n", encoding=UTF8)
    assert cli.main(["--infer-with", _CHECKER, str(path)]) == cli.EXIT_CLEAN
    warning: str = f"constricter: warning: {_CHECKER} hung on {path} twice: no hints for it\n"
    assert capsys.readouterr().err == warning


def test_a_round_read_from_the_store_is_the_commands_note(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A second run on the same text reads its round from the store, and says so."""
    fake(monkeypatch)
    path: Path = tmp_path / "module.py"
    _ = path.write_text("x: int = 1\n", encoding=UTF8)
    assert cli.main(["--infer-with", _CHECKER, str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().err
    assert cli.main(["--infer-with", _CHECKER, str(path)]) == cli.EXIT_CLEAN
    note: str = (
        f"constricter: note: {_CHECKER}'s hints for 1 of 1 rounds were read from the store"
        " (`--infer-fresh` asks again)\n"
    )
    assert capsys.readouterr().err == note
    assert cli.main(["--infer-with", _CHECKER, "--infer-fresh", str(path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().err


def test_only_files_it_can_read_are_asked_about(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A notebook, standard input, or a file that can't be decoded isn't sent to the checker."""
    asked: list[Path] = []
    monkeypatch.setattr(hints, _COMMAND, command_running(sys.executable, str(FAKE_SERVER)))
    original: _Asks = hints.Session.hints

    def recorded(self: hints.Session, files: Mapping[Path, str]) -> dict[Path, tuple[Hints, ...]]:
        asked.extend(files)
        return original(self, files)

    monkeypatch.setattr(hints.Session, _HINTS_ATTRIBUTE, recorded)
    notebook: Path = tmp_path / "book.ipynb"
    _ = notebook.write_text(json.dumps({"cells": [], "metadata": {}, "nbformat": 4}), encoding=UTF8)
    broken: Path = tmp_path / "broken.py"
    _ = broken.write_bytes(b"x = '\xff'\n")
    plain: Path = tmp_path / "plain.py"
    _ = plain.write_text("x = 1\n", encoding=UTF8)
    _ = cli.main(["--infer-with", _CHECKER, "-q", str(tmp_path)])
    assert asked == [plain]
    _ = capsys.readouterr()


def test_baseline_and_coverage_dont_ask(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Hints change what `--fix` offers, never what's reported or counted: no checker is started."""
    monkeypatch.setattr(hints, _COMMAND, command_running(str(tmp_path / "missing")))
    path: Path = tmp_path / "module.py"
    _ = path.write_text("def f() -> None:\n    x = 1\n", encoding=UTF8)
    assert cli.main(["--infer-with", _CHECKER, "--coverage", str(path)]) == cli.EXIT_CLEAN
    baseline: Path = tmp_path / "baseline.json"
    assert (
        cli.main(["--infer-with", _CHECKER, "--write-baseline", "--baseline", str(baseline), str(path)]) == 0
    )
    _ = capsys.readouterr()


def test_infer_with_is_a_setting(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`infer-with` in `[tool.constricter]` names a checker; anything else is an error."""
    monkeypatch.chdir(tmp_path)
    pyproject: Path = tmp_path / "pyproject.toml"
    checker: str = "ty"
    _ = pyproject.write_text(f'[tool.constricter]\ninfer-with = "{checker}"\n', encoding=UTF8)
    assert Options.parse([]).infer_with == (checker,)
    _ = pyproject.write_text(
        '[tool.constricter]\ninfer-with = ["ty", "basedpyright", "ty"]\n',
        encoding=UTF8,
    )
    assert Options.parse([]).infer_with == (checker, _CHECKER)  # each once, as `--infer-with` gives it
    assert Options.parse(["--infer-with", "basedpyright, ty,basedpyright"]).infer_with == (_CHECKER, checker)
    wrong: str
    for wrong in ('"pytype"', '["ty", "pytype"]', "[]", "1"):
        _ = pyproject.write_text(f"[tool.constricter]\ninfer-with = {wrong}\n", encoding=UTF8)
        with pytest.raises(SystemExit):
            _ = Options.parse([])
    pyproject.unlink()
    with pytest.raises(SystemExit):
        _ = Options.parse(["--infer-with", "ty,pytype"])


@pytest.mark.skipif(shutil.which(_LANGSERVER) is None, reason=_NOT_INSTALLED)
def test_basedpyright_types_what_constricter_cant(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The real thing: basedpyright's hints type a stat result, and a literal union, widened."""
    monkeypatch.chdir(tmp_path)
    source: str = """
    import os


    def f(p: str, n: int) -> None:
        u = os.stat(p)
        m = None if n else 1
    """
    output: str
    text: str
    _, output, text = _fixed(tmp_path, capsys, source, _FIX_OPTION, _UNSAFE_FIXES_OPTION, _QUIET)
    assert not output
    fixed: list[str] = ["    u: os.stat_result = os.stat(p)", "    m: int | None = None if n else 1"]
    assert text.splitlines()[-2:] == fixed


def test_a_guard_that_wont_exit_is_killed(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server that ignores every request, and a guard still giving it its grace: the guard is killed.

    That leaves the server (its input ended): the last resort, when shutting down takes too long.
    """
    fake(monkeypatch, _STUBBORN, _CLINGY)
    monkeypatch.setattr(guard, _GRACE_ATTRIBUTE, 30.0)  # the guard's, as it's started
    pid_file: Path = tmp_path / "server.pid"
    monkeypatch.setenv(_FAKE_SERVER_PID, str(pid_file))
    session: hints.Session
    with hints.Session(["ty"], tmp_path) as session:
        _ = session.hints({tmp_path / "x.py": "x = 1\n"})
        running: connection.Connection = session.checkers[0].servers[0]
        monkeypatch.setattr(guard, _GRACE_ATTRIBUTE, 0.1)  # constricter's wait for it, as it's shut down
        monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, 0.2)
    assert running.process.returncode != 0
    pid: int = int(pid_file.read_text(encoding=UTF8))
    if _fake_server(pid):  # else it has gone, or ends its linger by itself where `ps` can't tell
        with contextlib.suppress(ProcessLookupError):  # it may have gone already, its output broken
            os.kill(pid, signal.SIGTERM)


def _fake_server(pid: int) -> bool:
    """Check that `pid` is still the fake server's: above 1, not this process, running `fake_server`.

    Its pid file's number is signalled only then: the server may have gone, and its id be another's.

    Returns:
      Whether it is, as `ps` says (POSIX); not where `ps` can't tell.

    """
    ps: str | None = shutil.which("ps")
    if pid <= 1 or pid == os.getpid() or ps is None:  # no `ps`: Windows
        return False
    found: subprocess.CompletedProcess[str] = subprocess.run(
        [ps, "-p", str(pid), "-o", "command="],
        capture_output=True,
        text=True,
        check=False,
    )
    return FAKE_SERVER.name in found.stdout


def test_answers_that_come_out_of_order_are_kept(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """A server may answer a later request first: that answer waits for its turn."""
    fake(monkeypatch, _SWAP)
    # A batch each: the second's asked before the first's answered.
    monkeypatch.setattr(hints, _BATCH_ATTRIBUTE, 1)
    files: dict[Path, str] = {
        tmp_path / "a.py": "a = 1  # hint: int\n",
        tmp_path / "b.py": "b = 1  # hint: str\n",
    }
    session: hints.Session
    with hints.Session([_CHECKER], tmp_path) as session:
        found: dict[Path, tuple[Hints, ...]] = session.hints(files)
    assert [found[path][0].types for path in files] == [{(1, 1): "int"}, {(1, 1): "str"}]
