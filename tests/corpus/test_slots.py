"""The corpus runner's hold on the machine: its steps' CPUs and memory, and its scopes and slice."""

import threading
import time
from pathlib import Path
from types import SimpleNamespace
from typing import TYPE_CHECKING, Final

import pytest

from tests.corpus import __main__ as runner
from tests.corpus import scopes, sizing
from tests.corpus.recorded import SHARE
from tests.corpus.run_config import Run, Steps, parse, read_command

if TYPE_CHECKING:
    from tests.corpus.pipeline import Record

_SYSTEMD_RUN: Final = "systemd-run"
_ASCII: Final = "ascii"
_AVAILABLE: Final = "available"
_CGROUPS: Final = "_CGROUPS"
_CONSTRICTER_SOURCE_PARSED_MEMORY: Final = "constricter.source.parsed.memory"
_OS_CPU_COUNT: Final = "os.cpu_count"
_PATIENCE: Final = "_PATIENCE"
_PROC: Final = "_PROC"
_APP_SLICE_TERMINAL_SCOPE: Final = "app.slice/terminal.scope"
_LINUX: Final = "linux"
_SHUTIL_WHICH: Final = "shutil.which"
_SUBPROCESS_RUN: Final = "subprocess.run"
_SYS_PLATFORM: Final = "sys.platform"
_SLICED: Final = "--slice=constricter-corpus.slice"  # `systemd-run`'s, for a run with a share
_SET: Final = "set-property"  # `systemctl`'s, setting the slice's limits


def test_a_step_waits_for_the_cpus_and_the_memory_it_wants() -> None:
    """One that fits starts beside those running; one that wants all the memory runs alone."""
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 6))
    assert (held, slots.free, slots.held) == (2, 2, 6)
    second: int = slots.take(sizing.Wanted(2, 4))
    assert sizing.Slots(4, 10).take(sizing.Wanted(9, 0)) == slots.cpus  # more CPUs than there are: every one
    started: threading.Event = threading.Event()

    def alone() -> None:
        slots.give(slots.take(sizing.Wanted(1, 10)), 10)
        started.set()

    waiting: threading.Thread = threading.Thread(target=alone, daemon=True)
    waiting.start()
    assert not started.wait(0.2)
    slots.give(held, 6)
    assert not started.wait(0.2)
    slots.give(second, 4)
    assert started.wait(5)
    waiting.join()
    assert (slots.free, slots.held, slots.running) == (4, 0, 0)
    assert parse({"run": {"suite-seconds": 900, "suite-workers": 4, "cpus": 8, "memory": 12}})[-8:-3] == (
        900,
        4,
        8,
        12.0,
        0,
    )
    switched: Record = {
        "tests-hinted": False,
        "every-level": True,
        "tests-released": False,
        "tests-union": False,
    }
    asked: Steps = parse({"steps": switched}).steps
    assert (asked.tests_hinted, asked.every_level, asked.tests_released, asked.tests_union) == (
        False,
        True,
        False,
        False,
    )
    assert (Steps().tests_hinted, Steps().every_level, Steps().tests_released) == (True, False, True)
    assert Steps().tests_union


def test_a_suites_tests_start_with_half_the_cpus_they_want_and_take_whats_free() -> None:
    """With as much memory for each CPU as they wanted, the more they hold."""
    slots: sizing.Slots = sizing.Slots(8, 16)
    first: int = slots.take(sizing.Wanted(5, 5))
    held: int = slots.take(sizing.Wanted(8, 16, least=2))
    assert (held, slots.share(8, 16, held)) == (3, 6)
    assert (slots.free, slots.held) == (0, 11)
    slots.give(held, 6)
    slots.give(first, 5)
    assert slots.take(sizing.Wanted(8, 16, least=2)) == slots.cpus


def _waited(slots: sizing.Slots) -> bool:
    """Wait for a step to be waiting for `slots`, 5 seconds at most.

    Returns:
      Whether one is.

    """
    for _ in range(500):
        if slots.waiting:
            return True
        time.sleep(0.01)
    return False


def test_a_step_that_waited_long_has_whats_free_kept_for_it(monkeypatch: pytest.MonkeyPatch) -> None:
    """None after it starts, though it fits, but one whose last run took `_BESIDE` seconds at most."""
    monkeypatch.setattr(sizing, _PATIENCE, 0.0)
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 0))
    started: list[str] = []

    def step(name: str, cpus: int, seconds: float = 0.0) -> None:
        slots.give(slots.take(sizing.Wanted(cpus, 0, seconds=seconds)))
        started.append(name)

    threads: dict[str, threading.Thread] = {
        name: threading.Thread(target=step, args=(name, cpus, seconds), daemon=True)
        for name, cpus, seconds in (("large", 3, 0), ("small", 1, 0), ("long", 1, 600), ("brief", 1, 20))
    }
    threads["large"].start()
    assert _waited(slots)
    name: str
    for name in ("small", "long", "brief"):
        threads[name].start()
    threads["brief"].join(5)
    threads["small"].join(0.3)
    assert started == ["brief"]
    slots.give(held)
    each: threading.Thread
    for each in threads.values():
        each.join()
    assert sorted(started) == ["brief", "large", "long", "small"]
    assert (slots.free, slots.running) == (4, 0)


def test_a_running_steps_hold_follows_what_it_uses() -> None:
    """Unmeasured, it gives back what it isn't using; measured, it keeps its last run's, or takes more."""
    plan: sizing.Plan = sizing.Plan(parse({}), 8, 16 * sizing.GIB, {})
    unmeasured: sizing.Wanted = sizing.Wanted(4, 8 * sizing.GIB)
    assert plan.fitted(unmeasured, (4, 8 * sizing.GIB), 0.4, sizing.GIB) == (1, 2 * sizing.GIB)
    assert plan.fitted(unmeasured, (1, 2 * sizing.GIB), 5.2, 7 * sizing.GIB) == (6, int(8.75 * sizing.GIB))
    measured: sizing.Wanted = unmeasured._replace(measured=True)
    assert plan.fitted(measured, (4, 8 * sizing.GIB), 0.4, sizing.GIB) == (4, 8 * sizing.GIB)
    assert plan.fitted(measured, (4, 8 * sizing.GIB), 20.0, 8 * sizing.GIB) == (8, 10 * sizing.GIB)
    alone: tuple[int, int] = (8, 4 * sizing.GIB)
    assert plan.fitted(sizing.Wanted(8, 4 * sizing.GIB), alone, 1.0, sizing.GIB) == alone
    slots: sizing.Slots = sizing.Slots(8, 16)
    now: tuple[int, int] = slots.resize((slots.take(sizing.Wanted(4, 8)), 8), (6, 12))
    assert (now, slots.free, slots.held) == ((6, 12), 2, 12)
    slots.give(*now)
    assert (slots.free, slots.held) == (8, 0)


def _grouped(root: Path, process: str, group: str, counts: tuple[str, str] | None = None) -> None:
    """Put a process in a control group under `root`, which counts `cpu.stat` and `memory.peak`."""
    (root / "proc" / process).mkdir(parents=True)
    said: str = f"1:name=systemd:/other\n0::/{group}\n"  # a hybrid hierarchy's line first
    _ = (root / "proc" / process / "cgroup").write_text(said, encoding=_ASCII)
    if counts is not None:
        folder: Path = root / "cgroup" / group
        folder.mkdir(parents=True)
        _ = (folder / "cpu.stat").write_text(f"usage_usec {counts[0]}\nuser_usec 1\n", encoding=_ASCII)
        _ = (folder / "memory.peak").write_text(f"{counts[1]}\n", encoding=_ASCII)


def test_a_scope_is_counted_by_its_control_group(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Its CPU seconds and peak memory, as it runs and once it ends; not the runner's group's."""
    monkeypatch.setattr(scopes, _PROC, tmp_path / "proc")
    monkeypatch.setattr(scopes, _CGROUPS, tmp_path / "cgroup")
    _grouped(tmp_path, "self", _APP_SLICE_TERMINAL_SCOPE, ("9000000", str(8 * sizing.GIB)))
    _grouped(tmp_path, "42", "app.slice/run-42.scope", ("2500000", str(sizing.GIB)))
    _grouped(tmp_path, "43", "app.slice/run-43.scope")
    assert scopes.counted(scopes.group(42)) == scopes.Used(2.5, sizing.GIB)
    assert scopes.counted(scopes.group(43)) is None
    assert scopes.group(44) is None
    watched: scopes.Grouped = scopes.Grouped()
    watched.watch(42)
    watched.watch(44)
    assert watched.seen(42) == scopes.Used(2.5, sizing.GIB)
    (tmp_path / "proc" / "42" / "cgroup").unlink()  # it ended: what was last read stands
    assert watched.used(42) == scopes.Used(2.5, sizing.GIB)
    _grouped(tmp_path, "44", _APP_SLICE_TERMINAL_SCOPE)  # not moved to a scope of its own yet
    assert watched.used(44) == scopes.Used()


def test_a_step_starts_in_a_scope_only_where_one_is_counted(monkeypatch: pytest.MonkeyPatch) -> None:
    """Where `systemd-run` starts a scope whose control group counts it; nowhere else."""
    installed: list[str] = []
    started: list[list[str]] = []

    def which(name: str) -> str | None:
        return f"/usr/bin/{name}" if installed else None

    def probed(command: list[str], **_: object) -> SimpleNamespace:
        started.append(command)
        return SimpleNamespace(returncode=len(started) - 1)  # the first probe's scope counts it

    monkeypatch.setattr(_SYS_PLATFORM, _LINUX)
    monkeypatch.setattr(_SHUTIL_WHICH, which)
    monkeypatch.setattr(_SUBPROCESS_RUN, probed)
    assert not scopes.scope(Path())
    installed.append(_SYSTEMD_RUN)
    scope: tuple[str, ...] = scopes.scope(Path())
    assert scope[:3] == ("systemd-run", "--user", "--scope")
    assert started[0][: len(scope)] == list(scope)
    assert isinstance(scopes.watcher(scoped=True), scopes.Grouped)
    assert not scopes.scope(Path())


def test_a_run_takes_a_share_of_the_machine(monkeypatch: pytest.MonkeyPatch) -> None:
    """Its CPUs and its memory, no more than so much of what's free; refused past the whole of it."""
    monkeypatch.setattr(_OS_CPU_COUNT, lambda: 16)
    monkeypatch.setattr(sizing, _AVAILABLE, lambda: 40 * sizing.GIB)
    monkeypatch.setattr(_CONSTRICTER_SOURCE_PARSED_MEMORY, lambda: 60 * sizing.GIB)
    shared: Run = parse({"run": {"share": 75, "output": "."}})
    assert (
        runner.commanded(Run(), read_command(["--share", "75"], run_file=False)).share
        == shared.share
        == SHARE
    )
    plan: sizing.Plan = sizing.plan(shared, Path(), Path())
    assert (plan.cpus, plan.memory) == (12, 32 * sizing.GIB)  # 45 GB is 75%: 80% of the free 40 holds less
    halved: sizing.Plan = sizing.plan(shared._replace(share=25), Path(), Path())
    assert (halved.cpus, halved.memory) == (4, 15 * sizing.GIB)
    whole: sizing.Plan = sizing.plan(Run(output=Path()), Path(), Path())
    assert (whole.cpus, whole.memory) == (16, 32 * sizing.GIB)
    wrong: int | str
    for wrong in (101, -1, True, "75"):
        with pytest.raises(ValueError, match="share must be a percent"):
            _ = parse({"run": {"share": wrong}})


def test_a_runs_steps_are_held_to_its_share_in_a_slice(monkeypatch: pytest.MonkeyPatch) -> None:
    """Of the CPUs and memory its plan has, where systemd sets them; else only sized to it."""
    asked: list[list[str]] = []
    refused: list[bool] = []

    def run(command: list[str], **_options: object) -> SimpleNamespace:
        asked.append(command)
        if refused and _SET in command:
            raise OSError
        return SimpleNamespace(returncode=0)

    def which(name: str) -> str:
        return f"/usr/bin/{name}"

    monkeypatch.setattr(_SYS_PLATFORM, _LINUX)
    monkeypatch.setattr(_SHUTIL_WHICH, which)
    monkeypatch.setattr(_SUBPROCESS_RUN, run)
    plan: sizing.Plan = sizing.Plan(parse({"run": {"share": 75}}), 12, 32 * sizing.GIB, {})
    scope: tuple[str, ...] = scopes.scope(Path(), plan)
    assert scope[-1] == _SLICED
    assert asked[-1][-2:] == ["CPUQuota=1200%", f"MemoryHigh={32 * sizing.GIB}"]
    refused.append(True)
    assert _SLICED not in scopes.scope(Path(), plan)
