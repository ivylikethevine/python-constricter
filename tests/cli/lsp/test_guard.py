"""`constricter.cli.lsp.guard`: a type checker's server, and what it started, stopped as constricter goes."""

import io
import os
import runpy
import signal
import subprocess
import sys
import textwrap
import time
from pathlib import Path
from typing import IO, Final, TypeAlias, cast

import pytest

from constricter.cli.lsp import guard
from constricter.overrides import override
from constricter.source.words import UTF8
from tests.cli.sources import FAKE_SERVER

_BY_SIGNAL: Final = "a process is looked for by its id, with a POSIX signal"
_POSIX_GROUP: Final = "a process group is POSIX's"

_SIGKILL: Final = "SIGKILL"
_SIGNAL: Final = "signal"
_STDIN: Final = "stdin"

_ARGV: Final = "argv"

_KILLPG: Final = "killpg"
_KILLABLE: Final = "killable"
_GETPGID: Final = "getpgid"
_GETPGRP: Final = "getpgrp"
# Made-up process ids: a group's leader, a process in the caller's group, that group, one gone.
_LEADER: Final = 4_000_001
_MEMBER: Final = 4_000_002
_OWN_GROUP: Final = 4_000_003
_GONE: Final = 4_000_004
_RUN: Final = "run"
_TASKKILL: Final = "taskkill.exe"

_STATUS: Final = 3  # a server's exit status, passed on
_SLEEPS: Final = [sys.executable, "-c", "import time; time.sleep(60)"]  # a server that stays, till killed
_Ran: TypeAlias = tuple[list[str], dict[str, bool]]  # a command run, and its options


_WINDOWS: Final = "win32"
_READY: Final = b"ready\n"
_ZOMBIE: Final = "zombie"


@pytest.mark.skipif(sys.platform == _WINDOWS, reason=_BY_SIGNAL)
def test_a_server_goes_when_constricter_is_killed(tmp_path: Path) -> None:
    """Killed outright, constricter can shut nothing down: the guard kills a server that would stay."""
    pid_file: Path = tmp_path / "server.pid"
    program: str = textwrap.dedent(
        f"""
        import sys, time
        from pathlib import Path
        from constricter.cli.lsp import guard, hints
        guard.GRACE = 0.5
        hints.command = lambda _checker: [sys.executable, {str(FAKE_SERVER)!r}, "clingy"]
        with hints.Session(["ty"], Path({str(tmp_path)!r})) as session:
            session.hints({{Path({str(tmp_path / "x.py")!r}): "x = 1\\n"}})
            print("ready", flush=True)
            time.sleep(60)
        """,
    )
    environment: dict[str, str] = {**os.environ, "FAKE_SERVER_PID": str(pid_file)}
    running: subprocess.Popen[bytes]
    with subprocess.Popen(
        [sys.executable, "-c", program],
        stdout=subprocess.PIPE,
        env=environment,
    ) as running:
        output: IO[bytes] = cast("IO[bytes]", running.stdout)
        assert output.readline() == _READY
        server: int = int(pid_file.read_text(encoding=UTF8))
        running.kill()
    assert _gone(server)


def _gone(pid: int) -> bool:
    """Wait (twenty seconds at most) for process `pid` to go.

    Returns:
      Whether it went.

    """
    _: int
    for _ in range(200):
        if not _alive(pid):
            return True
        time.sleep(0.1)
    return False


def _alive(pid: int) -> bool:
    """Check whether process `pid` is running (not merely a zombie waiting for its parent).

    Returns:
      Whether it is.

    """
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    status: Path = Path(f"/proc/{pid}/status")
    try:
        return _ZOMBIE not in status.read_text(encoding=UTF8)
    except ProcessLookupError:  # gone while it was read
        return False
    except FileNotFoundError:  # gone just now (Linux), or there's no `/proc` (macOS): it's running
        return not status.parent.parent.is_dir()


def test_the_guard_passes_input_on_and_returns_the_servers_status() -> None:
    """A server that exits when its input ends does, with its own status."""
    output: io.BytesIO = io.BytesIO()
    echo: str = (
        "import sys; data = sys.stdin.buffer.read(); sys.stdout.buffer.write(data); sys.exit(len(data))"
    )
    sent: bytes = b"abc"
    assert guard.main(["5", sys.executable, "-c", echo], io.BytesIO(sent), output) == len(sent)
    assert output.getvalue() == sent


def test_the_guard_kills_a_server_that_stays() -> None:
    """A server still running a grace period after its input ends is killed."""
    script: str = "import sys, time; sys.stdin.read(); time.sleep(60)"
    assert guard.main(["0.2", sys.executable, "-c", script], io.BytesIO(b"")) != 0


def test_the_guard_stops_passing_input_to_a_server_that_has_gone() -> None:
    """Input for a server that has exited is dropped, not an error."""
    server: subprocess.Popen[bytes]
    with subprocess.Popen([sys.executable, "-c", "pass"], stdin=subprocess.PIPE) as server:
        _ = server.wait()
        guard.relay_to(io.BytesIO(b"x" * (1 << 20)), server, 1.0)
        given: IO[bytes] = cast("IO[bytes]", server.stdin)
        assert given.closed


def test_the_guard_runs_as_a_module(monkeypatch: pytest.MonkeyPatch) -> None:
    """`python -m constricter.cli.lsp.guard` exits with the server's status, ignoring interrupts."""
    monkeypatch.setattr(sys, _ARGV, ["guard", "5", sys.executable, "-c", f"raise SystemExit({_STATUS})"])
    monkeypatch.setattr(sys, _STDIN, io.TextIOWrapper(io.BytesIO(b""), encoding=UTF8))
    monkeypatch.delitem(sys.modules, guard.__name__)  # run afresh, as `-m` does
    ignored: list[int] = []

    def handle(number: int, handler: object) -> None:
        if handler is signal.SIG_IGN:
            ignored.append(number)

    monkeypatch.setattr(signal, _SIGNAL, handle)
    exited: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as exited:
        _ = runpy.run_module(guard.__name__, run_name="__main__")
    assert exited.value.code == _STATUS
    assert ignored == [signal.SIGINT]


@pytest.mark.skipif(sys.platform == _WINDOWS, reason=_POSIX_GROUP)
def test_the_guard_kills_what_the_server_started_too() -> None:
    """What a server started goes with it (a venv's `basedpyright-langserver` starts `node`)."""
    script: str = textwrap.dedent(
        """
        import subprocess, sys, time
        child = subprocess.Popen([sys.executable, "-c", "import time; time.sleep(60)"])
        sys.stdout.write(f"{child.pid}\\n")
        sys.stdout.flush()
        sys.stdin.read()
        time.sleep(60)
        """,
    )
    output: io.BytesIO = io.BytesIO()
    assert guard.main(["0.2", sys.executable, "-c", script], io.BytesIO(b""), output) != 0
    assert _gone(int(output.getvalue()))


def test_without_process_groups_the_guard_kills_the_server(monkeypatch: pytest.MonkeyPatch) -> None:
    """Where there are no process groups to kill (Windows), the server itself is killed."""
    monkeypatch.delattr(os, _KILLPG, raising=False)
    script: str = "import sys, time; sys.stdin.read(); time.sleep(60)"
    assert guard.main(["0.2", sys.executable, "-c", script], io.BytesIO(b"")) != 0


def test_without_process_groups_taskkill_ends_the_servers_tree(monkeypatch: pytest.MonkeyPatch) -> None:
    """Windows' `taskkill`, forced, over the server's tree by its id: output kept, failure not raised."""
    monkeypatch.delattr(os, _KILLPG, raising=False)
    ran: list[_Ran] = []

    def run(command: list[str], **options: bool) -> None:
        ran.append((command, options))

    monkeypatch.setattr(subprocess, _RUN, run)
    server: subprocess.Popen[bytes]
    with subprocess.Popen([sys.executable, "-c", "pass"]) as server:
        _ = server.wait()
        guard.kill(server)
    assert len(ran) == 1
    command: list[str]
    options: dict[str, bool]
    command, options = ran[0]
    assert Path(command[0]).name == _TASKKILL
    assert command[1:] == ["/F", "/T", "/PID", str(server.pid)]
    assert options == {"capture_output": True, "check": False}


def test_the_guard_ends_with_a_server_that_ends_while_constricter_is_there() -> None:
    """Its input still open, the guard exits with the server's status: its relay doesn't hold it."""
    command: list[str] = [
        sys.executable,
        guard.__file__,
        "5",
        sys.executable,
        "-c",
        f"raise SystemExit({_STATUS})",
    ]
    running: subprocess.Popen[bytes]
    with subprocess.Popen(command, stdin=subprocess.PIPE) as running:
        assert running.wait(timeout=30) == _STATUS


def test_output_for_a_constricter_gone_is_dropped() -> None:
    """The server's output, once constricter's end of it has gone, is no error of the guard's."""
    gone: _Gone = _Gone()
    assert guard.main(["5", sys.executable, "-c", "print('x')"], io.BytesIO(b""), gone) == 0
    assert gone.tried == 1  # then no more is passed on


def test_input_from_a_constricter_closed_ends_the_servers() -> None:
    """Constricter's end read once closed (`ValueError`) ends the server's input, as its end does."""
    closed: io.BytesIO = io.BytesIO(b"x")
    closed.close()
    reads: list[str] = [sys.executable, "-c", "import sys; sys.stdin.read()"]
    server: subprocess.Popen[bytes]
    with subprocess.Popen(reads, stdin=subprocess.PIPE) as server:
        guard.relay_to(closed, server, 5.0)
        assert cast("IO[bytes]", server.stdin).closed
        assert server.wait() == 0


class _Gone(io.BytesIO):
    """Constricter's end of the server's output, gone: each write tried fails."""

    def __init__(self) -> None:
        """Count the writes tried."""
        super().__init__()
        self.tried: int = 0

    @override
    def write(self, _data: object, /) -> int:
        self.tried += 1
        raise BrokenPipeError


def test_a_server_already_gone_is_not_an_error() -> None:
    """Killing a server whose process group has gone already does nothing."""
    server: subprocess.Popen[bytes]
    with subprocess.Popen([sys.executable, "-c", "pass"], start_new_session=True) as server:
        _ = server.wait()
        guard.kill(server)


def test_a_process_group_is_killed_where_there_are_groups(monkeypatch: pytest.MonkeyPatch) -> None:
    """Where there are process groups (POSIX), a running server's own is killed; one already gone is fine.

    Its group taken for one of its own (`killable`'s to judge), so it runs where there are none too.
    """
    killed: list[tuple[int, int]] = []

    def killpg(group: int, number: int) -> None:
        killed.append((group, number))
        raise ProcessLookupError

    def killable(_group: int) -> bool:
        return True

    monkeypatch.setattr(os, _KILLPG, killpg, raising=False)
    monkeypatch.setattr(signal, _SIGKILL, 9, raising=False)
    monkeypatch.setattr(guard, _KILLABLE, killable)
    server: subprocess.Popen[bytes]
    with subprocess.Popen(_SLEEPS, start_new_session=True) as server:
        guard.kill(server)
        server.kill()
    assert killed == [(server.pid, 9)]


def test_a_server_waited_for_is_never_signalled(monkeypatch: pytest.MonkeyPatch) -> None:
    """Once a server is waited for its id may be another process's: no group is killed by it."""
    killed: list[int] = []

    def killpg(group: int, _number: int) -> None:
        killed.append(group)

    monkeypatch.setattr(os, _KILLPG, killpg, raising=False)
    server: subprocess.Popen[bytes]
    with subprocess.Popen([sys.executable, "-c", "pass"], start_new_session=True) as server:
        _ = server.wait()
        guard.kill(server)
    assert not killed


@pytest.mark.skipif(sys.platform == _WINDOWS, reason=_POSIX_GROUP)
def test_only_a_group_of_its_own_is_killable() -> None:
    """Never 1 or below (every process, the caller's group, `init`), this process, or a group not its own."""
    assert not any(guard.killable(group) for group in (-1, 0, 1))
    assert not guard.killable(os.getpid())
    alone: subprocess.Popen[bytes]
    shared: subprocess.Popen[bytes]
    with (
        subprocess.Popen(_SLEEPS, start_new_session=True) as alone,
        subprocess.Popen(_SLEEPS) as shared,
    ):
        assert guard.killable(alone.pid)
        assert not guard.killable(shared.pid)  # in this process's group
        alone.kill()
        shared.kill()


def test_a_group_is_judged_by_its_leader_where_groups_are_stood_in(monkeypatch: pytest.MonkeyPatch) -> None:
    """The same checks with the groups made up, so they run where there are none (Windows) too."""
    groups: dict[int, int] = {_LEADER: _LEADER, _MEMBER: _OWN_GROUP}

    def getpgid(pid: int) -> int:
        if pid not in groups:
            raise ProcessLookupError
        return groups[pid]

    def getpgrp() -> int:
        return _OWN_GROUP

    monkeypatch.setattr(os, _GETPGID, getpgid, raising=False)
    monkeypatch.setattr(os, _GETPGRP, getpgrp, raising=False)
    assert guard.killable(_LEADER)
    assert not guard.killable(_MEMBER)  # in this process's group
    assert not guard.killable(_GONE)
    assert not any(guard.killable(group) for group in (-1, 0, 1))
    assert not guard.killable(os.getpid())
