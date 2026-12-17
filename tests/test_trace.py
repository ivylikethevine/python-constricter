"""`python -m constricter.trace`: the types a run binds its functions' locals to, recorded."""

import atexit
import importlib.util
import json
import os
import runpy
import subprocess  # runs a traced pytest, whose workers are processes of its own
import sys
import threading
from multiprocessing import util as multiprocessing_util
from pathlib import Path
from typing import TYPE_CHECKING, Final, TypeAlias, cast

import pytest

from constricter import recording, trace
from constricter.source.words import UTF8
from tests.traces import (
    ONE,
    OUTPUT,
    Bindings,
    Found,
    Tracing,
    bound_files,
    line_of,
    sha256_of,
    whole_files,
)

_MONITORED: Final = "monitored"
_NO_FORK: Final = "no `fork` on Windows"
_NO_MONITORING: Final = "no `sys.monitoring` before Python 3.12"
_NO_XDIST: Final = "pytest-xdist isn't installed"
_OWN: Final = "own"

_FINALIZE: Final = "Finalize"
_PATH: Final = "path"

_ARGV: Final = "argv"
_ENVIRON: Final = "environ"
_FORK: Final = "fork"
_GETPID: Final = "getpid"
_MODULES: Final = "modules"
_MONITORING_ATTRIBUTE: Final = "MONITORING"
_PYTHONPATH: Final = "PYTHONPATH"
_REGISTER: Final = "register"
_REGISTER_AFTER_FORK: Final = "register_after_fork"
_RUN_ATTRIBUTE: Final = "_run"
_TEMPFILE_TEMPDIR: Final = "tempfile.tempdir"
_XDIST: Final = "xdist"

if TYPE_CHECKING:
    from collections.abc import Callable

_MODULE: Final = """
import sys


class Local:
    pass


def run(argv):
    made = Local()
    count = len(argv)
    for arg in argv:
        size = len(arg)
    try:
        count = int(argv[0])
    except ValueError:
        pass
    count = str(
        count,
    )
    return made


if __name__ == "__main__":
    run(sys.argv)
    raise SystemExit(3)
"""
# A script that tells what a traced run's environment says, and writes as two of its pytest processes
# would: one killed as it wrote, and one that recorded a file `w.py`.
_CHILD: Final = """
import json
import os
from pathlib import Path

told = json.loads(os.environ["CONSTRICTER_TRACE"])
Path("told.json").write_text(json.dumps([*told, os.environ["PYTEST_PLUGINS"]]))
(Path(told[2]) / "killed.json").write_text("{")
files = {"d": {"path": "w.py", "bindings": {"1": {"x": ["int"]}}}}
(Path(told[2]) / "worker.json").write_text(json.dumps({"version": 2, "files": files, "modules": {"w": "d"}}))
"""
_WORKER: Final = {
    "version": recording.VERSION,
    "files": {"d": {"path": "w.py", "bindings": {"1": {"x": ["int"]}}}},
    "modules": {"w": "d"},
}
_WORKED: Final = "def f(x):\n    y = x\n    return y\n\n\nf(1)\n"  # what a pytest process runs
# Tests for pytest-xdist's workers to share out: `double` binds one type in each.
_TESTS: Final = """
import pytest


def double(value):
    result = value * 2
    return result


@pytest.mark.parametrize("value", [1, "a", 1.5, b"x"])
def test_double(value):
    assert double(value) == value * 2
"""
_PLUGINS: Final = "PYTEST_PLUGINS"
# A module that writes what `sys.argv` starts with as it runs.
_ARGV0: Final = "import sys\nfrom pathlib import Path\n\nPath('argv0.txt').write_text(sys.argv[0])\n"
_BESIDE: Final = "beside_the_script"  # a module in a script's folder, which it imports
_FOUND: Final = "found"  # what that module holds
# A script importing it, that writes what it found and what's first on the path.
_USES: Final = (
    f"import sys\nfrom pathlib import Path\n\nimport {_BESIDE}\n\n"
    f"Path('found.txt').write_text({_BESIDE}.VALUE)\nPath('first.txt').write_text(sys.path[0])\n"
)
# A function whose parameter is bound to what its annotation doesn't hold.
_DIFFERS: Final = "def f(x: int) -> None:\n    y = x\n\n\nf('a')\n"
# What tells a run's pytest processes, written where the test reads it.
_TELLS: Final = (
    "import os\nfrom pathlib import Path\n\nPath('told.json').write_text(os.environ['CONSTRICTER_TRACE'])\n"
)
# Code removing the folder a run's pytest processes write to.
_REMOVES_PARTS: Final = (
    "import json, os, shutil; shutil.rmtree(json.loads(os.environ['CONSTRICTER_TRACE'])[2])"
)
_AT_FORK_ATTRIBUTE: Final = "_at_fork"
_FORKING_HOOKED: Final = "constricter.trace._FORKING.hooked"
_STATUS: Final = 3  # what it exits with
_NOTHING: Final = "nothing to run"
# What a forked child registers to write its trace: at its exit, after a fork, and as a finalizer.
_Write: TypeAlias = "Callable[[Path], None]"  # a recorder's `write`
_Adds: TypeAlias = "Callable[[recording.Recorder], None]"  # what an after-fork callback is
_Written: TypeAlias = "tuple[_Write, Path]"
_AfterFork: TypeAlias = "tuple[recording.Recorder, _Adds]"
_Finalized: TypeAlias = "tuple[_Write, tuple[Path], int]"


def _module(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    """Write `_MODULE` where the run finds it, the interpreter's state restored after the test.

    Returns:
      Its path.

    """
    path: Path = tmp_path / "traced_module.py"
    _ = path.write_text(_MODULE, encoding=UTF8, newline="\n")
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(sys, _PATH, [str(tmp_path), *sys.path])
    monkeypatch.setattr(sys, _ARGV, [*sys.argv])
    return path


@pytest.mark.parametrize("target", [["-m", "traced_module"], ["traced_module.py"]])
@pytest.mark.parametrize(_MONITORED, [True, False])
def test_a_module_or_a_script_is_run_and_recorded(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    target: list[str],
    *,
    monitored: bool,
) -> None:
    """As `python` runs it, by `sys.monitoring` or `sys.settrace`; the trace is written though it exits."""
    if monitored and trace.MONITORING is None:
        pytest.skip(_NO_MONITORING)
    if not monitored:
        monkeypatch.setattr(trace, _MONITORING_ATTRIBUTE, None)
    path: Path = _module(tmp_path, monkeypatch)
    before: Tracing = (sys.gettrace(), threading.gettrace())
    exited: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exited:
        _ = trace.main(["--output", OUTPUT, f"--root={tmp_path}", *target, "a", "b"])
    assert exited.value.code == _STATUS  # the run's own
    assert (sys.gettrace(), threading.gettrace()) == before
    found: Found = cast("Found", json.loads((tmp_path / OUTPUT).read_text(encoding="utf-8")))
    assert whole_files(found)[sha256_of(_MODULE)][recording.BINDINGS] == {
        line_of(_MODULE, "    made = Local()"): {"made": ["__main__:Local"]},
        line_of(_MODULE, "    count = len(argv)"): {"count": ONE},
        line_of(_MODULE, "    for arg in argv:"): {"arg": ["str"]},
        line_of(_MODULE, "        size = len(arg)"): {"size": ONE},
        line_of(_MODULE, "    count = str("): {"count": ["str"]},
        line_of(_MODULE, "    return made"): {recording.RETURN: ["__main__:Local"]},  # what it returned
    }
    assert found[_MODULES] == {"__main__": sha256_of(path.read_text(encoding=UTF8))}


def test_what_ends_without_exiting_exits_0(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The default output is in the working directory."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text("def f():\n    x = 1\n    return x\n\n\nf()\n", encoding=UTF8, newline="\n")
    assert trace.main([path.name]) == 0
    assert (tmp_path / trace.DEFAULT).is_file()


def test_python_m_runs_the_command(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`python -m constricter.trace` reads the command line."""
    path: Path = _module(tmp_path, monkeypatch)
    monkeypatch.setattr(sys, _ARGV, ["trace", f"--output={OUTPUT}", path.name])
    monkeypatch.delitem(sys.modules, trace.__name__)  # run afresh, as `-m` does
    exited: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exited:
        _ = runpy.run_module(trace.__name__, run_name="__main__")
    assert exited.value.code == _STATUS
    assert (tmp_path / OUTPUT).is_file()


@pytest.mark.parametrize("argv", [[], ["--output", OUTPUT], ["-m"], ["-c"]])
def test_nothing_to_run_exits_2(argv: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    """With neither a script nor a module."""
    with pytest.raises(SystemExit):
        _ = trace.main(argv)
    assert _NOTHING in capsys.readouterr().err


def test_a_run_tells_its_pytest_processes_and_reads_what_they_wrote(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """By the environment, as it was once the run ends; what one didn't finish writing is passed over."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text(_CHILD, encoding=UTF8, newline="\n")
    monkeypatch.setenv(_PLUGINS, "other")
    monkeypatch.delenv(trace.ENVIRONMENT, raising=False)
    assert trace.main([path.name]) == 0
    told: list[str] = cast("list[str]", json.loads((tmp_path / "told.json").read_text(encoding="utf-8")))
    assert told[:2] == [str(os.getpid()), str(tmp_path.resolve())]
    assert told[3] == f"other,{trace.__name__}"
    assert not Path(told[2]).exists()
    assert (os.environ.get(trace.ENVIRONMENT), os.environ[_PLUGINS]) == (None, "other")
    assert json.loads((tmp_path / trace.DEFAULT).read_text(encoding=UTF8)) == _WORKER


def test_a_pytest_process_a_run_started_records_itself(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """From its first session to its last, when it writes where the run reads."""
    script: Path = tmp_path / "worked.py"
    _ = script.write_text(_WORKED, encoding=UTF8, newline="\n")
    monkeypatch.setenv(trace.ENVIRONMENT, json.dumps(["0", str(tmp_path), str(tmp_path)]))
    part: Path = tmp_path / f"{os.getpid()}.json"
    trace.pytest_configure()
    trace.pytest_configure()  # a session in a session
    try:
        _ = runpy.run_path(str(script))
    finally:
        trace.pytest_unconfigure()
        early: bool = part.exists()
        trace.pytest_unconfigure()
    assert not early
    found: Found = cast("Found", json.loads(part.read_text(encoding="utf-8")))
    assert whole_files(found)[sha256_of(_WORKED)][recording.BINDINGS] == {
        "2": {"y": ONE},
        "3": {recording.RETURN: ONE},
    }
    part.unlink()
    trace.pytest_unconfigure()  # no session left
    assert not part.exists()


@pytest.mark.parametrize(_OWN, [True, False])
def test_the_runs_own_process_isnt_recorded_again(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    *,
    own: bool,
) -> None:
    """Nor a pytest process no traced run started."""
    monkeypatch.delenv(trace.ENVIRONMENT, raising=False)
    if own:
        monkeypatch.setenv(trace.ENVIRONMENT, json.dumps([str(os.getpid()), str(tmp_path), str(tmp_path)]))
    before: Tracing = (sys.gettrace(), threading.gettrace())
    trace.pytest_configure()
    assert (sys.gettrace(), threading.gettrace()) == before
    trace.pytest_unconfigure()
    assert not list(tmp_path.iterdir())


def test_pytest_xdists_workers_are_recorded(tmp_path: Path) -> None:
    """Each records the tests it runs; the run's trace has them all."""
    if importlib.util.find_spec(_XDIST) is None:
        pytest.skip(_NO_XDIST)
    _ = (tmp_path / "test_double.py").write_text(_TESTS, encoding=UTF8, newline="\n")
    environment: dict[str, str] = {
        name: value for name, value in os.environ.items() if not name.startswith(("PYTEST_", "COV_"))
    }
    environment[_PYTHONPATH] = str(Path(trace.__file__).parent.parent)
    command: list[str] = [sys.executable, "-m", trace.__name__, "--output", OUTPUT]
    ran: subprocess.CompletedProcess[str] = subprocess.run(
        [*command, "-m", "pytest", "-q", "-n", "2", "-p", "no:cacheprovider", "test_double.py"],
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ran.returncode == 0, ran.stdout + ran.stderr
    found: Found = cast("Found", json.loads((tmp_path / OUTPUT).read_text(encoding="utf-8")))
    assert bound_files(found)[sha256_of(_TESTS)][recording.BINDINGS] == {
        line_of(_TESTS, "    result = value * 2"): {"result": ["bytes", "float", "int", "str"]},
    }


# A script forking children that bind `double`'s `result`: two `multiprocessing` workers, which leave
# by `os._exit`, and a plain child that exits through the run's own frames. The run itself binds none.
_FORKS: Final = """
import multiprocessing
import os
import sys


def double(value):
    result = value * 2
    return result


if __name__ == "__main__":
    pool = multiprocessing.get_context("fork").Pool(2)
    _ = pool.map(double, [1, "a"], chunksize=1)
    pool.close()
    pool.join()
    child = os.fork()
    if not child:
        double(1.5)
        sys.exit(0)
    _ = os.waitpid(child, 0)
"""


def test_a_runs_forked_children_are_recorded(tmp_path: Path) -> None:
    """Each records on and writes where the run reads as it ends, cleaning up none of the run's."""
    if not hasattr(os, _FORK):
        pytest.skip(_NO_FORK)
    script: Path = tmp_path / "forks.py"
    _ = script.write_text(_FORKS, encoding=UTF8, newline="\n")
    environment: dict[str, str] = {
        name: value for name, value in os.environ.items() if not name.startswith(("PYTEST_", "COV_"))
    }
    environment[_PYTHONPATH] = str(Path(trace.__file__).parent.parent)
    code: str = "import runpy; runpy.run_path('forks.py', run_name='__main__')"  # as Django's suite runs
    ran: subprocess.CompletedProcess[str] = subprocess.run(
        [sys.executable, "-m", trace.__name__, "--output", OUTPUT, "-c", code],
        cwd=tmp_path,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
    )
    assert ran.returncode == 0, ran.stdout + ran.stderr
    found: Found = cast("Found", json.loads((tmp_path / OUTPUT).read_text(encoding="utf-8")))
    assert bound_files(found)[sha256_of(_FORKS)][recording.BINDINGS] == {
        line_of(_FORKS, "    result = value * 2"): {"result": ["float", "int", "str"]},
    }


def test_code_is_run_as_python_c_runs_it(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Its arguments after `-c`, under `__main__`, the working directory first on the path."""
    _ = _module(tmp_path, monkeypatch)
    code: str = "import sys, runpy; runpy.run_path('traced_module.py', run_name='__main__')"
    exited: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exited:
        _ = trace.main(["--output", OUTPUT, f"--root={tmp_path}", "-c", code, "a", "b"])
    assert exited.value.code == _STATUS
    assert (sys.argv, sys.path[0]) == (["-c", "a", "b"], "")
    found: Found = cast("Found", json.loads((tmp_path / OUTPUT).read_text(encoding="utf-8")))
    bindings: Bindings = cast("Bindings", bound_files(found)[sha256_of(_MODULE)][recording.BINDINGS])
    assert bindings[line_of(_MODULE, "    count = len(argv)")] == {"count": ONE}


def test_code_runs_as_main(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """In globals of its own, named `__main__`, as `python -c` runs it."""
    _ = _module(tmp_path, monkeypatch)
    code: str = "from pathlib import Path; Path('name.txt').write_text(__name__)"
    assert trace.main(["--output", OUTPUT, "-c", code]) == 0
    assert (tmp_path / "name.txt").read_text(encoding=UTF8) == "__main__"


def test_a_module_sees_its_own_path_first_in_argv(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """As `python -m` has it."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text(_ARGV0, encoding=UTF8, newline="\n")
    assert trace.main(["--output", OUTPUT, "-m", "traced_module"]) == 0
    assert (tmp_path / "argv0.txt").read_text(encoding=UTF8) == str(path)


def test_a_script_imports_from_its_own_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Its folder first on the path, as `python SCRIPT` has it, wherever the run starts."""
    _ = _module(tmp_path, monkeypatch)
    folder: Path = tmp_path / "scripts"
    folder.mkdir()
    _ = (folder / f"{_BESIDE}.py").write_text(f"VALUE = {_FOUND!r}\n", encoding=UTF8, newline="\n")
    _ = (folder / "uses.py").write_text(_USES, encoding=UTF8, newline="\n")
    try:
        assert trace.main(["--output", OUTPUT, str(folder / "uses.py")]) == 0
    finally:
        _ = sys.modules.pop(_BESIDE, None)
    assert (tmp_path / "found.txt").read_text(encoding=UTF8) == _FOUND
    assert (tmp_path / "first.txt").read_text(encoding=UTF8) == str(folder.resolve())


def test_what_exits_0_leaves_by_exiting(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Unchecked, what ran left with is the run's, `SystemExit(0)` too, as `python` would."""
    _ = _module(tmp_path, monkeypatch)
    exited: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exited:
        _ = trace.main(["--output", OUTPUT, "-c", "raise SystemExit(0)"])
    assert exited.value.code == 0


def test_an_unchecked_run_holds_nothing_to_its_annotations(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A value its annotation doesn't hold is recorded, and nothing reported."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text(_DIFFERS, encoding=UTF8, newline="\n")
    assert trace.main(["--output", OUTPUT, path.name]) == 0
    assert not capsys.readouterr().out


def test_a_checked_run_tells_its_pytest_processes_to_check(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """By the environment's last word, so that each holds its values to their annotations too."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text(_TELLS, encoding=UTF8, newline="\n")
    monkeypatch.delenv(trace.ENVIRONMENT, raising=False)
    assert trace.main(["--check", path.name]) == 0
    told: list[str] = cast("list[str]", json.loads((tmp_path / "told.json").read_text(encoding=UTF8)))
    assert told[3:] == ["check"]


def test_a_run_whose_parts_are_gone_ends_as_usual(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """What ran may remove the folder its pytest processes write to: there's nothing to read, or remove."""
    _ = _module(tmp_path, monkeypatch)
    assert trace.main(["--output", OUTPUT, "-c", _REMOVES_PARTS]) == 0
    assert (tmp_path / OUTPUT).is_file()


def test_a_process_hooks_its_forks_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`os.register_at_fork` takes no hook back: one, however often the process sets who records."""
    path: Path = _module(tmp_path, monkeypatch)
    _ = path.write_text("x = 1\n", encoding=UTF8, newline="\n")
    hooked: list[Callable[[], None]] = []

    def at_fork(*, after_in_child: "Callable[[], None]") -> None:
        hooked.append(after_in_child)

    monkeypatch.setattr(_FORKING_HOOKED, False)
    monkeypatch.setattr(trace, _AT_FORK_ATTRIBUTE, at_fork)
    assert trace.main(["--output", OUTPUT, path.name]) == 0
    assert trace.main(["--output", OUTPUT, path.name]) == 0
    assert hooked == [trace.forked]


def test_a_forked_child_writes_as_it_ends(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """At its exit; a `multiprocessing` worker by its after-fork callback's finalizer; none past the run."""
    _ = _module(tmp_path, monkeypatch)
    exiting: list[_Written] = []
    after: list[_AfterFork] = []
    finalized: list[_Finalized] = []

    def exit_with(write: _Write, output: Path) -> None:
        exiting.append((write, output))

    def after_fork(held: recording.Recorder, func: _Adds) -> None:
        after.append((held, func))

    def finalize(_obj: None, write: _Write, args: tuple[Path], exitpriority: int) -> None:
        finalized.append((write, args, exitpriority))

    def child(_name: str, _kind: str) -> None:  # the run's code, as a forked child runs on in it
        trace.forked()

    monkeypatch.setattr(atexit, _REGISTER, exit_with)
    monkeypatch.setattr(multiprocessing_util, _REGISTER_AFTER_FORK, after_fork)
    monkeypatch.setattr(multiprocessing_util, _FINALIZE, finalize)
    monkeypatch.setattr(trace, _RUN_ATTRIBUTE, child)
    assert trace.main(["--output", OUTPUT, "traced_module.py"]) == 0
    trace.forked()  # past the run: nothing
    assert len(exiting) == len(after) == 1
    write: _Write
    output: Path
    write, output = exiting[0]
    assert output.name == f"{os.getpid()}.json"
    held: recording.Recorder
    func: _Adds
    held, func = after[0]
    func(held)
    assert finalized == [(write, (output,), 0)]


def test_a_forked_child_leaving_through_the_run_leaves_the_run_alone(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """It writes no trace of the run's, and the run's parts are left for the run to read."""
    _ = _module(tmp_path, monkeypatch)
    temporary: Path = tmp_path / "temporary"
    temporary.mkdir()
    real: Callable[[], int] = os.getpid

    def other() -> int:
        return real() + 1

    def child(_name: str, _kind: str) -> None:
        monkeypatch.setattr(os, _GETPID, other)

    monkeypatch.setattr(_TEMPFILE_TEMPDIR, str(temporary))
    monkeypatch.setattr(os, _ENVIRON, os.environ.copy())  # what a child leaving the run leaves set
    monkeypatch.setattr(trace, _RUN_ATTRIBUTE, child)
    assert trace.main(["--output", OUTPUT, "traced_module.py"]) == 0
    assert not (tmp_path / OUTPUT).exists()
    assert [path.name.startswith("constricter-trace-") for path in temporary.iterdir()] == [True]
