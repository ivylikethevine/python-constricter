"""`constricter.trace`'s hooks: what a recorder is told by a tracer, a monitor or the function itself."""

import inspect
import json
import runpy
import sys
import threading
from functools import partial
from pathlib import Path
from types import CodeType, FrameType
from typing import TYPE_CHECKING, Final, NamedTuple, TypeAlias, cast

import pytest

from constricter import recording, trace
from constricter.overrides import override
from constricter.source.words import UTF8
from tests.traces import (
    ONE,
    OUTPUT,
    Bindings,
    Files,
    Found,
    Tracing,
    bound_files,
    bound_locals,
    line_of,
    sha256_of,
    whole_files,
)

_CALL: Final = "call"
_EXCEPTION: Final = "exception"
_LINE: Final = "line"
_OPCODE: Final = "opcode"
_RETURN: Final = "return"
_RUN_FIXTURE: Final = "run"
_VERSION_KEY: Final = "version"

_GETFRAME: Final = "_getframe"
_MODULES: Final = "modules"
_QUIET_ATTRIBUTE: Final = "_QUIET"
_READ_BYTES: Final = "read_bytes"

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from types import FunctionType

# A script whose functions call a hook where the interpreter would report to a recorder: `tell` on a
# line it arrives at, `leave` as it returns, `fail` before it raises.
_STEPS: Final = """
def same(function):
    return function


class Odd(metaclass=type("Raising", (type,), {"__module__": property(lambda cls: [][0])})):
    pass


@same
def bound(tell, leave, value):
    held = (tell(), value)[1]
    held = (tell(), [held])[1]
    other = (
        tell(),
        tell(),
        1.5,
    )[2]
    if other: flag = bool(tell())
    leave()


def spun(tell, leave, values):
    while values:
        each = (tell(), values.pop())[1]
        tell()
    for item in (tell(), "ab")[1]: last = item
    leave()


def failed(tell, leave, fail):
    first = (tell(), 1)[1]
    try:
        first = (tell(), fail(), int("x"))[2]
    except ValueError:
        tell()
    leave()


def suspended(tell, leave):
    held = (tell(), 1)[1]
    leave()
    yield held


def scoped(tell, leave, values):
    def inner():
        deep = 1
        return deep

    doubled = (tell(), [each * 2 for each in values])[1]
    leave()
    return inner


def begun(tell):
    began = tell()
    return began


def shared(tell, leave):
    global elsewhere
    elsewhere = (tell(), 1)[1]
    leave()


def nameless(tell):
    return tell(), (lambda: tell())()
"""
# Functions returning a value, an empty container (saying nothing), falling off their end, binding no
# name, a generator (not recorded), and a class whose module can't be read (its function dropped).
_RETURNING: Final = """
def same(value):
    return value


def empty(value):
    return []


def early(value):
    if value:
        return 1
    print(value)


def doubled(value):
    doubled = value * 2
    return value * 2


def counting(value):
    yield value


class Nowhere(metaclass=type("Raising", (type,), {"__module__": property(lambda cls: [][0])})):
    pass
def odd():
    return Nowhere


same(1)
same("a")
empty(1)
early(1)
early(0)
doubled(2)
list(counting(1))
odd()
"""
_RUN_PATH: Final = "<run_path>"  # the name `runpy.run_path` runs a file under
_HELD: Final = "    held = (tell(), value)[1]"
_HELD_AGAIN: Final = "    held = (tell(), [held])[1]"
_OTHER: Final = "    other = ("
_FLAG: Final = "    if other: flag = bool(tell())"
_EACH: Final = "        each = (tell(), values.pop())[1]"
_ITEM: Final = '    for item in (tell(), "ab")[1]: last = item'
_RETURNED: Final = "Monitor.returned"  # the hook that tells as `sys.monitoring` does of a return
_Hook: TypeAlias = "Callable[[], object]"
_Callback: TypeAlias = "Callable[..., object]"
_Functions: TypeAlias = "Mapping[str, _Callback]"  # a script's, by name
_Asked: TypeAlias = list[tuple[object, ...]]
_Sentinel: TypeAlias = object  # `sys.monitoring.DISABLE`'s type


class _Hooks(NamedTuple):
    """What a recorded function calls: at a line, as it returns, and before it raises."""

    tell: _Hook
    leave: _Hook
    fail: _Hook


class _Events:  # pylint: disable=too-few-public-methods
    """A `sys.monitoring.events`."""

    LINE: int = 1
    PY_RETURN: int = 2
    PY_START: int = 4
    RAISE: int = 8


class _Monitoring:
    """A `sys.monitoring` that lists what it's asked."""

    DISABLE: _Sentinel = "disable"
    events: trace.Events = _Events()

    def __init__(self, taken: int = 1) -> None:
        """Have another tool hold the first `taken` ids a monitor asks of."""
        self.asked: _Asked = []
        self.taken: int = taken

    def get_tool(self, tool_id: int, /) -> str | None:
        """Name the tool that has an id.

        Returns:
          One, for the first `taken` ids a monitor asks of.

        """
        self.asked.append(("get", tool_id))
        return "other" if len(self.asked) <= self.taken else None

    def use_tool_id(self, tool_id: int, name: str, /) -> None:
        """List a tool's id claimed."""
        self.asked.append(("use", tool_id, name))

    def free_tool_id(self, tool_id: int, /) -> None:
        """List a tool's id given up."""
        self.asked.append(("free", tool_id))

    def register_callback(self, tool_id: int, event: int, func: "_Callback | None", /) -> None:
        """List what an event is to be reported to."""
        self.asked.append(("register", tool_id, event, func))

    def set_events(self, tool_id: int, event_set: int, /) -> None:
        """List the events chosen for every function."""
        self.asked.append(("events", tool_id, event_set))

    def set_local_events(self, tool_id: int, code: CodeType, event_set: int, /) -> None:
        """List the events chosen for one function."""
        self.asked.append(("local", tool_id, code, event_set))


def _caller() -> FrameType:
    """Find the frame of what called a hook: this function's caller's caller.

    Returns:
      It.

    """
    frame: FrameType | None = inspect.currentframe()
    assert frame is not None
    assert frame.f_back is not None
    assert frame.f_back.f_back is not None
    return frame.f_back.f_back


def _direct(recorder: recording.Recorder) -> _Hooks:
    """Make hooks that tell `recorder` themselves.

    Returns:
      Them.

    """

    def tell() -> None:
        _ = recorder.line(_caller())

    def leave() -> None:
        _ = recorder.left(_caller())

    def fail() -> None:
        recorder.raised(_caller())

    return _Hooks(tell, leave, fail)


def _traced(recorder: recording.Recorder) -> _Hooks:
    """Make hooks that tell `recorder` as `sys.settrace`'s functions do.

    Returns:
      Them.

    """
    tracer: trace.Tracer = trace.Tracer(recorder)

    def report(event: str) -> None:
        frame: FrameType = _caller()
        if tracer.entered(frame, _CALL, None) is not None:
            assert tracer.within(frame, event, None) == tracer.within

    return _Hooks(partial(report, _LINE), partial(report, _RETURN), partial(report, _EXCEPTION))


def _monitored(recorder: recording.Recorder) -> _Hooks:
    """Make hooks that tell `recorder` as `sys.monitoring`'s callbacks do.

    Returns:
      Them: each a callback itself, called from the frame its event is in.

    """
    monitor: trace.Monitor = trace.Monitor(recorder, _Monitoring())
    code: CodeType = _caller.__code__  # no callback looks at it
    return _Hooks(
        partial(monitor.line, code, 0),
        partial(monitor.returned, code, 0, None),
        partial(monitor.raised, code, 0, ValueError()),
    )


class _Run(NamedTuple):
    """A recorder of the files under a directory, hooks that tell it, and `_STEPS`'s functions there."""

    recorder: recording.Recorder
    hooks: _Hooks
    functions: _Functions
    root: Path


def _steps(path: Path) -> _Functions:
    """Write `_STEPS` to `path`, and run it.

    Returns:
      Its functions.

    """
    path.parent.mkdir(exist_ok=True)
    _ = path.write_text(_STEPS, encoding=UTF8, newline="\n")
    return cast("_Functions", runpy.run_path(str(path)))


@pytest.fixture(name=_RUN_FIXTURE, params=[_direct, _traced, _monitored])
def _recorded(request: pytest.FixtureRequest, tmp_path: Path) -> _Run:
    """Record `_STEPS`'s functions, told each way a recorder is.

    Returns:
      The run.

    """
    recorder: recording.Recorder = recording.Recorder(tmp_path)
    hooks: _Hooks = cast("Callable[[recording.Recorder], _Hooks]", request.param)(recorder)
    return _Run(recorder, hooks, _steps(tmp_path / "steps.py"), tmp_path)


def _bindings(recorder: recording.Recorder, source: str = _STEPS) -> Bindings:
    """Read what `recorder` holds of the file holding `source`: its locals' bindings, not its returns.

    Returns:
      Its bindings.

    """
    return cast("Bindings", bound_files(recorder.found())[sha256_of(source)][recording.BINDINGS])


def test_each_binding_has_what_its_statement_left(run: _Run) -> None:
    """Noted as another statement's line is reached, or the function returns."""
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, 1)
    found: Found = run.recorder.found()
    assert found[_VERSION_KEY] == recording.VERSION
    assert bound_files(found)[sha256_of(_STEPS)] == {
        "path": "steps.py",
        "bindings": {
            line_of(_STEPS, _HELD): {"held": ONE},
            line_of(_STEPS, _HELD_AGAIN): {"held": ["list[int]"]},
            line_of(_STEPS, _OTHER): {"other": ["float"]},
            line_of(_STEPS, _FLAG): {"flag": ["bool"]},
        },
    }
    assert found[_MODULES] == {_RUN_PATH: sha256_of(_STEPS)}


def test_a_loops_binding_has_every_type_it_held(run: _Run) -> None:
    """Each time round; statements sharing a line are noted together, as the line is left."""
    _ = run.functions["spun"](run.hooks.tell, run.hooks.leave, [1.5, "a", 1])
    assert _bindings(run.recorder) == {
        line_of(_STEPS, _EACH): {"each": ["float", "int", "str"]},
        line_of(_STEPS, _ITEM): {"item": ["str"], "last": ["str"]},
    }


def test_a_statement_with_nothing_new_is_no_longer_looked_at(run: _Run) -> None:
    """After 20 times in a row that add no type."""
    _ = run.functions["spun"](run.hooks.tell, run.hooks.leave, ["a", *([1] * 21)])
    assert _bindings(run.recorder)[line_of(_STEPS, _EACH)] == {"each": ONE}


def test_a_function_with_nothing_new_is_no_longer_looked_at(run: _Run) -> None:
    """After 20 returns in a row that add no type."""
    for _ in range(21):
        _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, 1)
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, "a")
    assert _bindings(run.recorder)[line_of(_STEPS, _HELD)] == {"held": ONE}


def test_a_function_that_runs_on_with_nothing_new_is_no_longer_looked_at(
    run: _Run,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """After enough lines in a row that add no type: one that loops and never returns."""
    monkeypatch.setattr(recording, _QUIET_ATTRIBUTE, 12)
    _ = run.functions["spun"](run.hooks.tell, run.hooks.leave, ["a"] + [1] * 20)
    assert _bindings(run.recorder)[line_of(_STEPS, _EACH)] == {"each": ONE}
    _ = run.functions["spun"](run.hooks.tell, run.hooks.leave, ["a"])
    assert _bindings(run.recorder)[line_of(_STEPS, _EACH)] == {"each": ONE}


def test_a_statement_an_exception_ends_says_nothing(run: _Run) -> None:
    """Its name holds what an earlier statement bound it to."""
    _ = run.functions["failed"](*run.hooks)
    assert list(_bindings(run.recorder).values()) == [{"first": ONE}]


def test_a_yield_isnt_a_return(run: _Run) -> None:
    """What the statement before it binds is noted at the next line: there's none here.

    `sys.monitoring` tells of a return alone, never of a `yield`: what it's told of is one.
    """
    assert list(cast("list[int]", run.functions["suspended"](run.hooks.tell, run.hooks.leave))) == [1]
    assert bool(bound_files(run.recorder.found())) is (_RETURNED in repr(run.hooks.leave))


def test_only_a_functions_own_names_are_noted(run: _Run) -> None:
    """Not a comprehension's, those of a function defined in it, or a global it binds."""
    _ = run.functions["shared"](run.hooks.tell, run.hooks.leave)
    assert not bound_files(run.recorder.found())
    _ = run.functions["scoped"](run.hooks.tell, run.hooks.leave, [1])
    assert list(_bindings(run.recorder).values()) == [{"doubled": ["list[int]"]}]


def test_a_value_that_cant_be_read_ends_its_functions_recording(run: _Run) -> None:
    """A class that isn't one as Python makes them: nothing of its function is written."""
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, 1)
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, cast("type", run.functions["Odd"])())
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, "a")
    assert not bound_files(run.recorder.found())


class _BlockedError(Exception):
    """What a program that forbids reading a file where it's read raises."""


_IMPORTED: Final = "tell()\n\n\ndef kept(tell, leave):\n    held = (tell(), 1)[1]\n    leave()\n"


def test_a_file_that_cant_be_read_yet_is_asked_for_again(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """What reading it raises doesn't reach the program; the next function of the file has it read."""
    recorder: recording.Recorder = recording.Recorder(tmp_path)
    hooks: _Hooks = _direct(recorder)
    functions: _Functions = _steps(tmp_path / "steps.py")
    blocked: list[type[Exception]] = [_BlockedError]
    reading: Callable[[Path], bytes] = Path.read_bytes

    def read(path: Path) -> bytes:
        if blocked:
            raise blocked.pop()
        return reading(path)

    monkeypatch.setattr(Path, _READ_BYTES, read, raising=True)
    _ = functions["bound"](hooks.tell, hooks.leave, 1)
    assert not bound_files(recorder.found())
    _ = functions["spun"](hooks.tell, hooks.leave, [1])
    assert list(bound_files(recorder.found())) == [sha256_of(_STEPS)]


def test_a_file_is_read_as_its_module_runs(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Before any call of its functions, which may come where it can't be read."""
    recorder: recording.Recorder = recording.Recorder(tmp_path)
    hooks: _Hooks = _direct(recorder)
    path: Path = tmp_path / "imported.py"
    _ = path.write_text(_IMPORTED, encoding=UTF8, newline="\n")
    functions: _Functions = cast("_Functions", runpy.run_path(str(path), {"tell": hooks.tell}))

    def read(_path: Path) -> bytes:
        raise _BlockedError

    monkeypatch.setattr(Path, _READ_BYTES, read)
    _ = functions["kept"](hooks.tell, hooks.leave)
    assert list(bound_files(recorder.found())) == [sha256_of(_IMPORTED)]


def test_an_empty_container_isnt_written(run: _Run) -> None:
    """Its binding has no type yet."""
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, [])
    assert list(_bindings(run.recorder)) == [line_of(_STEPS, _OTHER), line_of(_STEPS, _FLAG)]


def test_only_the_roots_own_functions_are_recorded(run: _Run) -> None:
    """Not another directory's, an installed package's, or a lambda's.

    Nor one whose file is gone, or no longer parses.
    """
    _ = run.recorder.line(cast("FrameType", inspect.currentframe()))
    name: str
    for name in ("site-packages/installed.py", "gone.py", "broken.py"):
        functions: _Functions = _steps(run.root / name)
        (run.root / "gone.py").unlink(missing_ok=True)
        _ = (run.root / "broken.py").write_text("def (", encoding=UTF8)
        _ = functions["bound"](run.hooks.tell, run.hooks.leave, 1)
    assert not bound_files(run.recorder.found())
    assert not run.recorder.found()[_MODULES]
    assert set(run.recorder.functions.values()) == {None}


def test_a_functions_returns_are_recorded(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """What each returns, at the line it returns from: one binding no name too; not a generator's.

    Nor an empty container's, which says nothing, nor a class's that isn't one as Python makes them
    (its function recorded no more, and the run going on).

    One that falls off its end returns `None` at its last line run.
    """
    path: Path = tmp_path / "returning.py"
    _ = path.write_text(_RETURNING, encoding=UTF8, newline="\n")
    monkeypatch.chdir(tmp_path)
    assert trace.main(["--output", OUTPUT, f"--root={tmp_path}", str(path)]) == 0
    found: Found = cast("Found", json.loads((tmp_path / OUTPUT).read_text(encoding="utf-8")))
    bindings: Bindings = cast("Bindings", whole_files(found)[sha256_of(_RETURNING)][recording.BINDINGS])
    returned: dict[str, list[str]] = {
        line: names[recording.RETURN] for line, names in bindings.items() if recording.RETURN in names
    }
    assert returned == {
        line_of(_RETURNING, "    return value"): ["int", "str"],
        line_of(_RETURNING, "        return 1"): ONE,
        line_of(_RETURNING, "    print(value)"): ["None"],
        line_of(_RETURNING, "    return value * 2"): ONE,
    }
    assert bound_locals(bindings) == {line_of(_RETURNING, "    doubled = value * 2"): {"doubled": ONE}}


def test_a_files_copies_are_one_file(run: _Run) -> None:
    """Written by its SHA-256, under the first one's path."""
    _ = run.functions["bound"](run.hooks.tell, run.hooks.leave, 1)
    _ = _steps(run.root / "copy.py")["bound"](run.hooks.tell, run.hooks.leave, "a")
    found: Files = bound_files(run.recorder.found())
    assert [entry[recording.PATH] for entry in found.values()] == ["steps.py"]
    assert _bindings(run.recorder)[line_of(_STEPS, _HELD)] == {"held": ["int", "str"]}


def test_a_monitor_asks_for_its_functions_lines(tmp_path: Path) -> None:
    """Every start and exception first, then a recorded function's lines and returns; none once stopped.

    Under the first id no tool has.
    """
    monitoring: _Monitoring = _Monitoring()
    monitor: trace.Monitor = trace.Monitor(recording.Recorder(tmp_path), monitoring)
    functions: _Functions = _steps(tmp_path / "steps.py")
    begun: CodeType = cast("FunctionType", functions["begun"]).__code__
    events: trace.Events = monitoring.events
    callbacks: list[_Callback] = [monitor.started, monitor.line, monitor.returned, monitor.raised]
    registered: list[int] = [events.PY_START, events.LINE, events.PY_RETURN, events.RAISE]
    monitor.start()
    assert monitoring.asked == [
        ("get", 4),  # taken
        ("get", 3),
        ("use", 3, "constricter"),
        *(("register", 3, event, callback) for event, callback in zip(registered, callbacks, strict=True)),
        ("events", 3, events.PY_START | events.RAISE),
    ]
    monitoring.asked.clear()
    assert functions["begun"](partial(monitor.started, begun, 0)) == monitoring.DISABLE
    # `nameless` binds no name: its returns alone are asked for, not its lines; its lambda's nothing.
    assert functions["nameless"](partial(monitor.started, begun, 0)) == (monitoring.DISABLE,) * 2
    assert monitoring.asked == [
        ("local", 3, begun, events.LINE | events.PY_RETURN),
        ("local", 3, begun, events.PY_RETURN),
    ]
    monitoring.asked.clear()
    monitor.stop()
    assert monitoring.asked == [
        ("events", 3, 0),
        ("local", 3, begun, 0),
        ("local", 3, begun, 0),
        *(("register", 3, event, None) for event in registered),
        ("free", 3),
    ]


def test_a_monitor_with_no_id_free_claims_the_first(tmp_path: Path) -> None:
    """Where another tool has each id it takes, the first: `sys.monitoring` refuses it, as any taken one."""
    monitoring: _Monitoring = _Monitoring(taken=2)
    trace.Monitor(recording.Recorder(tmp_path), monitoring).start()
    assert monitoring.asked[:3] == [("get", 4), ("get", 3), ("use", 4, "constricter")]


def test_a_monitor_tells_the_recorder_the_line_reported(tmp_path: Path) -> None:
    """The line `sys.monitoring` names, not one read again from the frame."""
    told: list[int] = []

    class _Told(recording.Recorder):
        @override
        def line(self, frame: FrameType, at: int = 0) -> bool:
            told.append(at)
            return super().line(frame, at)

    monitor: trace.Monitor = trace.Monitor(_Told(tmp_path), _Monitoring())
    _ = monitor.line(_caller.__code__, 7)
    assert told == [7]


def test_a_monitor_disables_what_isnt_recorded(tmp_path: Path) -> None:
    """A line or a return of a function that isn't, or is no longer; a line of one binding no name."""
    monitoring: _Monitoring = _Monitoring()
    monitor: trace.Monitor = trace.Monitor(recording.Recorder(tmp_path), monitoring)
    functions: _Functions = _steps(tmp_path / "steps.py")
    code: CodeType = _caller.__code__
    assert functions["begun"](partial(monitor.line, code, 0)) is None
    assert functions["begun"](partial(monitor.returned, code, 0, None)) is None
    # `nameless` binds no name: its lines aren't followed, its returns are; its lambda's neither.
    assert functions["nameless"](partial(monitor.line, code, 0)) == (monitoring.DISABLE,) * 2
    assert functions["nameless"](partial(monitor.returned, code, 0, None)) == (None, monitoring.DISABLE)


def test_a_monitor_finds_its_frames_without_sys(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A run may patch `sys._getframe`, or take it away: a callback has what it was."""
    monitoring: _Monitoring = _Monitoring()
    monitor: trace.Monitor = trace.Monitor(recording.Recorder(tmp_path), monitoring)
    functions: _Functions = _steps(tmp_path / "steps.py")
    monkeypatch.delattr(sys, _GETFRAME)
    assert functions["begun"](partial(monitor.line, _caller.__code__, 0)) is None


def test_a_tracer_traces_until_stopped(tmp_path: Path) -> None:
    """Its thread and those started; then what traced them before does."""
    before: Tracing = (sys.gettrace(), threading.gettrace())
    tracer: trace.Tracer = trace.Tracer(recording.Recorder(tmp_path))
    tracer.start()
    try:
        during: Tracing = (sys.gettrace(), threading.gettrace())
    finally:
        tracer.stop()
    assert during == (tracer.entered, tracer.entered)
    assert (sys.gettrace(), threading.gettrace()) == before
    tracer.stop()  # again: nothing changes
    assert (sys.gettrace(), threading.gettrace()) == before
    frame: FrameType | None = inspect.currentframe()
    assert frame is not None
    assert tracer.entered(frame, _CALL, None) is None
    assert tracer.within(frame, _OPCODE, None) == tracer.within


_Settrace: TypeAlias = "Callable[[FrameType, str, object], None]"  # a trace function, as set
_Retrace: TypeAlias = "Callable[[FrameType, str, object], None] | None"  # or none, as `sys.settrace` takes


def _thread_traced(_frame: FrameType, _event: str, _arg: object) -> None:
    """Trace nothing: what traced this thread before a tracer."""


def _threads_traced(_frame: FrameType, _event: str, _arg: object) -> None:
    """Trace nothing: what traced new threads before a tracer."""


def test_a_tracer_hands_back_to_what_traced_before(tmp_path: Path) -> None:
    """A debugger's or a coverage tool's trace function, this thread's and new threads' each its own."""
    # As `sys.settrace` takes them back; `None` (nothing traced) for new threads too.
    thread: _Retrace = cast("_Retrace", sys.gettrace())
    threads: _Settrace = cast("_Settrace", threading.gettrace())
    sys.settrace(_thread_traced)
    threading.settrace(_threads_traced)
    try:
        after: Tracing = _traced_and_stopped(tmp_path)
    finally:
        sys.settrace(thread)
        threading.settrace(threads)
    assert after == (_thread_traced, _threads_traced)


def _traced_and_stopped(tmp_path: Path) -> Tracing:
    """Start a tracer and stop it.

    Returns:
      What traces this thread and new threads then.

    """
    tracer: trace.Tracer = trace.Tracer(recording.Recorder(tmp_path))
    tracer.start()
    tracer.stop()
    return (sys.gettrace(), threading.gettrace())


def test_a_run_follows_by_sys_monitoring_where_there_is_one(tmp_path: Path) -> None:
    """From Python 3.12; by `sys.settrace` before."""
    follower: trace.Monitor | trace.Tracer = trace.following(recording.Recorder(tmp_path))
    assert isinstance(follower, trace.Tracer if trace.MONITORING is None else trace.Monitor)
