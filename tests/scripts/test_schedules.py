"""The tools that replay a run's steps in other schedules: `schedule_sim`, `schedule_solve`, `start_order`."""

import dataclasses
import importlib.util
from pathlib import Path
from typing import TYPE_CHECKING, Final

import pytest

from constricter.source.words import UTF8
from scripts import schedule_sim, schedule_solve, start_order
from scripts.schedule_sim import Lock, Machine, Step
from tests.corpus.pipeline import CHECK, FIX_UNSAFE, TESTS, TESTS_RELEASED, TIMING, TRACED, TYPES
from tests.corpus.run_config import DEV
from tests.scripts.runs import record

_CHAIN: Final = "chain"
_NO_OR_TOOLS: Final = "OR-Tools isn't installed: the corpus group has it"
_TESTS_FIX_CERTAIN: Final = "tests-fix-certain"

_CPU: Final = "cpu"
_CPUS: Final = "cpus"
_FIX_CERTAIN: Final = "fix-certain"
_MEMORY: Final = "memory"
_NEW: Final = "new"
_ORTOOLS: Final = "ortools"
_PIP: Final = "pip"

if TYPE_CHECKING:
    from tests.corpus.archive import Record

_MACHINE: Final = Machine(4, 8.0)
_TWICE: Final = 2  # a step's CPU seconds over its seconds


def _step(
    name: str,
    seconds: float,
    *,
    after: set[str] | None = None,
    cpus: int = 1,
    corpus: str = "pip",
) -> Step:
    return Step(corpus, name, seconds, cpus, 1.0, 0.0, cpu=seconds * cpus, after=after or set())


def test_a_runs_steps_wait_as_the_runner_orders_them(tmp_path: Path) -> None:
    """The traced tests after `fix-unsafe`, the tests after every fix; one an earlier run gave is left out."""
    name: str
    seconds: float
    for name, seconds in (("fix-certain", 10.0), ("fix-unsafe", 20.0), ("traced", 30.0), ("tests", 5.0)):
        _ = record(
            tmp_path,
            _PIP,
            DEV,
            name,
            {"used": {"seconds": seconds, "cpu": _TWICE * seconds, "memory": 1.0}},
        )
    _ = record(tmp_path, _PIP, DEV, TYPES, {"from": "earlier", "used": {"seconds": 1.0}})
    steps: dict[str, Step] = {step.name: step for step in schedule_sim.read(tmp_path)}
    assert set(steps) == {"fix-certain", "fix-unsafe", "traced", "tests"}
    assert steps[TRACED].after == {"fix-unsafe"}
    assert steps[TESTS].after == {"fix-certain", "fix-unsafe", "traced"}
    assert steps[_FIX_CERTAIN].cpus == _TWICE
    assert steps[_FIX_CERTAIN].memory == pytest.approx(1.25)
    assert schedule_sim.binds(_TESTS_FIX_CERTAIN)
    assert not schedule_sim.binds(_FIX_CERTAIN)


def test_a_steps_given_cpus_and_memory_stand_for_what_it_used(tmp_path: Path) -> None:
    """With `given`, both; with `only`, that one alone."""
    used: Record = {
        "seconds": 10.0,
        "cpu": 10.0,
        "memory": 1.0,
        "given": {"cpus": 4, "memory": 3.0},
    }
    _ = record(tmp_path, _PIP, DEV, CHECK, {"used": used})
    given: Step = schedule_sim.read(tmp_path, given=True)[0]
    assert (given.cpus, given.memory) == (4, 3.0)
    cpus: Step = schedule_sim.read(tmp_path, given=True, only=_CPUS)[0]
    assert (cpus.cpus, round(cpus.memory, 2)) == (4, 1.25)


def test_a_released_tests_record_from_an_earlier_run_is_a_step_of_no_seconds(tmp_path: Path) -> None:
    """Kept only when asked (`taken`), so what waits for it still waits for what it waited for."""
    _ = record(tmp_path, _PIP, DEV, TESTS_RELEASED, {"from": "earlier", "used": {"seconds": 9.0}})
    assert not schedule_sim.read(tmp_path)
    taken: list[Step] = schedule_sim.read(tmp_path, taken=True)
    assert [(step.name, step.seconds) for step in taken] == [("tests-released", 0.0)]


def test_a_chain_is_a_step_and_the_longest_line_waiting_for_it() -> None:
    """The bounds: the longest chain, the CPU seconds over the CPUs, the memory over its seconds."""
    first: Step = _step(FIX_UNSAFE, 10.0)
    later: Step = _step(TRACED, 20.0, after={"fix-unsafe"})
    other: Step = _step(CHECK, 5.0, cpus=4)
    steps: list[Step] = [first, later, other]
    assert schedule_sim.chain(steps)[id(first)] == pytest.approx(30.0)
    bounds: dict[str, float] = schedule_sim.bounds(steps, _MACHINE)
    assert bounds[_CHAIN] == pytest.approx(30.0)
    assert bounds[_CPU] == pytest.approx((10.0 + 20.0 + 20.0) / 4)
    assert bounds[_MEMORY] == pytest.approx(35.0 / 8)


def test_steps_that_fit_run_side_by_side_and_those_that_wait_after() -> None:
    """Two steps of one CPU each run at once; the one waiting for another starts once it ends."""
    first: Step = _step(FIX_UNSAFE, 10.0)
    later: Step = _step(TRACED, 20.0, after={"fix-unsafe"})
    beside: Step = _step(CHECK, 25.0, corpus="tox")

    def key(step: Step) -> float:
        return step.seconds

    assert schedule_sim.simulate([first, later, beside], _MACHINE, key, patience=None) == pytest.approx(30.0)
    whole: Step = _step("whole", 5.0, cpus=4)
    assert schedule_sim.simulate([first, whole], _MACHINE, key, patience=None) == pytest.approx(15.0)
    timed: Step = _step(TIMING, 7.0)
    assert schedule_sim.simulate([first, timed], _MACHINE, key, patience=None) == pytest.approx(17.0)


def test_a_step_that_can_never_fit_ends_the_replay() -> None:
    """Five CPUs on a machine of four: what's left can never start."""
    big: Step = _step("big", 5.0, cpus=_MACHINE.cpus + 1)
    assert schedule_sim.simulate([big], _MACHINE, lambda _: 0.0, patience=None) == pytest.approx(0.0)


def test_a_step_new_to_the_output_is_planned_for_its_groups_seconds() -> None:
    """The median of the same step on the corpora of its group."""
    steps: list[Step] = [
        _step(CHECK, seconds, corpus=corpus) for corpus, seconds in (("a", 10.0), ("b", 30.0))
    ]
    new: Step = _step(CHECK, 99.0, corpus=_NEW)
    assert schedule_sim.estimated([*steps, new], _NEW) == {id(new): pytest.approx(20.0)}
    assert schedule_sim.estimated([new], _NEW) == {id(new): 0.0}
    assert set(schedule_sim.orders(steps)) >= {schedule_sim.CURRENT, "shortest step"}


def test_the_replay_prints_each_order(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """The recorded minutes, the bounds, each order the runner's way and backfilled, and the sweep."""
    name: str
    seconds: float
    for name, seconds in (("fix-unsafe", 60.0), ("traced", 120.0)):
        _ = record(
            tmp_path,
            _PIP,
            DEV,
            name,
            {"used": {"seconds": seconds, "cpu": seconds, "memory": 1.0}},
        )
    _ = (tmp_path / "run.toml").write_text('[corpora]\ninclude = ["pip"]\n', encoding=UTF8)
    assert schedule_sim.main([str(tmp_path), "--unmeasured", "--new", "pip", "--sweep"]) == 0
    printed: list[str] = [line.strip() for line in capsys.readouterr().out.splitlines()]
    starts: tuple[str, ...] = (
        "recorded",
        "at least, by chain",
        f"{schedule_sim.QUEUED}, backfilled",
        "pip new, by its group",
        "best over 1 run(s), minutes summed:",
    )
    assert [start for start in starts if not any(line.startswith(start) for line in printed)] == []


@dataclasses.dataclass
class _Kept:
    """What `schedule_sim.Kept` holds a replay to, without a run file: locks by step name, timing last."""

    held: dict[str, tuple[Lock, ...]]
    last: frozenset[str] = frozenset({"timing"})

    def locks(self, step: Step) -> tuple[Lock, ...]:
        """Give the step's locks.

        Returns:
          Them.

        """
        return self.held.get(step.name, ())


def test_steps_holding_one_lock_start_one_after_another() -> None:
    """Each order's replay: two steps on one checkout don't overlap, whatever the CPUs free."""
    kept: _Kept = _Kept({"a": (("pip", "checkout"),), "b": (("pip", "checkout"),)})
    steps: list[Step] = [_step("a", 10.0), _step("b", 10.0), _step(TIMING, 3.0)]
    assert start_order.replay(steps, kept, _MACHINE, lambda step: step.seconds) == pytest.approx(23.0)
    assert start_order.longest([_step("x", 1.0), _step("y", 2.0, after={"x"})])
    assert schedule_sim.at_once_of(["trio=7"]) == {"trio": 7}


def test_the_run_is_checked_against_what_the_model_holds() -> None:
    """A step started before the one it waits for ended, and more CPUs held at once than the machine has."""
    steps: list[Step] = [_step("a", 10.0), _step("b", 20.0), _step("c", 5.0, cpus=4, after={"a"})]
    assert schedule_solve.broken(steps, _Kept({}), _MACHINE) == [
        "pip/c started 10s before a ended",
        "its steps held 6 CPUs at once, of 4",
    ]
    ran: list[Step] = [_step("a", 10.0), Step(_PIP, "b", 5.0, 1, 1.0, 10.0, after={"a"})]
    assert [step.name for step in schedule_solve.critical(ran, _Kept({}))] == ["a", "b"]


def test_the_solver_finds_the_shortest_schedule() -> None:
    """Two steps that fit side by side end with the longer; one holding the whole machine after them."""
    if importlib.util.find_spec(_ORTOOLS) is None:
        pytest.skip(_NO_OR_TOOLS)
    steps: list[Step] = [_step("a", 10.0), _step("b", 20.0), _step("c", 5.0, cpus=4, after={"a"})]
    solved: schedule_solve.Solved = schedule_solve.solve(steps, _Kept({}), _MACHINE, 10.0)
    assert solved.seconds == pytest.approx(25.0)
    assert solved.starts["pip", "c"] >= solved.starts["pip", "a"] + steps[0].seconds
