"""Find the shortest schedule of finished corpus runs' steps with a solver, beside how long each took.

  local/.venv/bin/python -m scripts.schedule_solve FOLDER... [--cpus 16] [--memory 36]
      [--given [--only cpus|memory]] [--seconds 60] [--staged [--pauses SECONDS]]
      [--at-once CORPUS=N]... [--starts N]

The runs' steps as `schedule_sim.read` has them (each's seconds, CPUs and memory as measured, or as
the runner gave them with `--given`), scheduled by OR-Tools' CP-SAT (the `corpus` group's) as a
resource-constrained project under what the runner itself keeps: the steps' CPUs and memory each
held within the machine's at every moment (`AddCumulative`), a suite's tests one at a time per
port, a suite's checkouts one step at a time each (`suite_checkouts.checkouts`, as the runner locks
them), and each step after those it waits for, by `suite_steps.needs` of the run's own file, read
as the run read it: of the runs before it alone. The tests as released an earlier run's record
stood for are a step of no seconds, so what waits for them still waits for the traced tests that
confirmed it. The timed steps follow, one at a time, alone, unless the run file's `timing-beside`
runs them as any other. Prints, for each run, how long it took, the shortest schedule found and
the bound the solver proved, the order its first steps start in, and what of that model the run
itself broke (`broken`): with `--given` nothing, where the model is the runner's.

`--staged` holds each of the runner's built-in stages to start once the one before it has ended, as
a run in stages does; `--pauses` leaves the seconds between them out of the recorded time.
`--at-once` gives a suite that many fixed test runs side by side, each on a checkout of its own,
where its catalog entry doesn't. `--starts` prints the steps the run ended on, each started after the
one before it (`critical`), and the N it started latest against the schedule, with both starts. About
the `--seconds` given for each run, 2 workers on 16CPU/60GB.
"""

import argparse
import importlib
import itertools
import math
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Final, NamedTuple, cast

from scripts import schedule_sim
from scripts.schedule_sim import AT_ONCE, AT_ONCE_METAVAR, Holds, Kept, Lock, Machine, Name, Step, at_once_of
from tests.corpus import stages

_APPEND: Final = "append"
_AT_ONCE_HELP: Final = "a suite's fixed test runs at once"
_END: Final = "end"
_LATEST_TITLE: Final = "  started latest against the schedule (start in the run, in the schedule):"
_ONLY_HELP: Final = "with --given: that alone"
_ONLY_OPTION: Final = "--only"
_PAUSES_HELP: Final = "seconds between the stages, left out of recorded"
_PAUSES_OPTION: Final = "--pauses"
_SECONDS_HELP: Final = "the most the solver takes on each run"
_SECONDS_OPTION: Final = "--seconds"
_STAGED_HELP: Final = "each built-in stage after the one before it"
_STAGED_OPTION: Final = "--staged"
_STARTS_HELP: Final = "the N steps the run started latest, beside"
_STARTS_OPTION: Final = "--starts"
_STORE_TRUE: Final = "store_true"

if TYPE_CHECKING:
    import types

    from ortools.sat.python import cp_model

_TENTHS: Final = 10  # memory in tenths of a gigabyte: the solver's demands are whole numbers
SLACK: Final = 1.0  # seconds a recorded start may come before what it waits for ends: both are rounded
_MINUTE: Final = 60
_FIRST: Final = 12  # the steps whose starts are printed
_BREAKS: Final = 20  # the model's holds the run broke that are printed
_SAT: Final = "ortools.sat.python.cp_model"  # imported as it's used: the `corpus` group has it


class Solved(NamedTuple):
    """A schedule: its seconds, the least the solver proved, and each step's start in it."""

    seconds: float
    least: float
    starts: dict[Name, int]


def staged(steps: list[Step]) -> dict[Name, int]:
    """Find the stage each step runs in, by the built-in stages' order: its own, or a later one it waits for.

    Returns:
      Each step's stage, as its index in `stages.BUILT_IN`.

    """
    order: dict[str, int] = {name: index for index, (name, _) in enumerate(stages.BUILT_IN)}
    found: dict[Name, int] = {
        (step.corpus, step.name): order[stages.stage_of(step.name, stages.BUILT_IN)] for step in steps
    }
    # A step needing another stage's record runs in that one (`stages.runnable`): passed on along a
    # line of steps waiting for each other, no longer than the steps.
    for _ in range(len(steps) + 1):
        changed: bool = False
        step: Step
        for step in steps:
            key: Name = (step.corpus, step.name)
            needed: list[int] = [
                found[step.corpus, name] for name in step.after if (step.corpus, name) in found
            ]
            if needed and max(needed) > found[key]:
                found[key], changed = max(needed), True
        if not changed:
            break
    return found


def _ends(steps: list[Step]) -> dict[Name, float]:
    """Find when each step ended; one of no seconds when the last it waits for did.

    Returns:
      Them, by the step's corpus and name.

    """
    by: dict[Name, Step] = {(step.corpus, step.name): step for step in steps}
    ends: dict[Name, float] = {}

    def end(step: Step) -> float:
        key: Name
        if (key := (step.corpus, step.name)) not in ends:
            waited: list[float] = [
                end(by[step.corpus, name]) for name in step.after if (step.corpus, name) in by
            ]
            ends[key] = step.started + step.seconds if step.seconds else max(waited, default=0.0)
        return ends[key]

    step: Step
    for step in steps:
        _ = end(step)
    return ends


def _early(steps: list[Step], ends: dict[Name, float]) -> list[str]:
    """Say each step that started before a step it waits for ended.

    Returns:
      A line each.

    """
    return [
        f"{step.corpus}/{step.name} started {ends[step.corpus, name] - step.started:.0f}s before {name} ended"
        for step in steps
        if step.seconds
        for name in sorted(step.after)
        if (step.corpus, name) in ends and step.started + SLACK < ends[step.corpus, name]
    ]


def _shared(steps: list[Step], kept: Holds, ends: dict[Name, float]) -> list[str]:
    """Say each step that took a lock before the step holding it freed it.

    Returns:
      A line each.

    """
    holding: dict[Lock, list[Step]] = {}
    step: Step
    for step in steps:
        lock: Lock
        for lock in kept.locks(step):
            holding.setdefault(lock, []).append(step)
    found: list[str] = []
    held: list[Step]
    for lock, held in holding.items():
        ordered: list[Step] = sorted(held, key=lambda step: step.started)
        found += [
            _freed(first, second, lock, ends[first.corpus, first.name])
            for first, second in itertools.pairwise(ordered)
            if second.started + SLACK < ends[first.corpus, first.name]
        ]
    return found


def _freed(first: Step, second: Step, lock: Lock, end: float) -> str:
    early: float = end - second.started
    held: str = f"{first.corpus}/{first.name} freed {'/'.join(lock)}"
    return f"{second.corpus}/{second.name} started {early:.0f}s before {held}"


def _crowded(steps: list[Step], kept: Holds, ends: dict[Name, float], machine: Machine) -> list[str]:
    """Say whether the steps running at once ever held more than the machine's CPUs or memory.

    Returns:
      A line for each they did.

    """
    beside: list[Step] = [step for step in steps if step.seconds and step.name not in kept.last]
    cpus: int = 0
    memory: float = 0.0
    step: Step
    for step in beside:
        running: list[Step] = [
            other
            for other in beside
            if other.started <= step.started < ends[other.corpus, other.name] - SLACK
        ]
        cpus = max(cpus, sum(min(other.cpus, machine.cpus) for other in running))
        memory = max(memory, sum(min(other.memory, machine.memory) for other in running))
    found: list[str] = []
    if cpus > machine.cpus:
        found.append(f"its steps held {cpus} CPUs at once, of {machine.cpus}")
    if memory > machine.memory:
        found.append(f"its steps held {memory:.1f} GB at once, of {machine.memory:g}")
    return found


def broken(steps: list[Step], kept: Holds, machine: Machine) -> list[str]:
    """Check the run as recorded against the model: what the solver is held to and the run wasn't.

    Returns:
      A line for each: a step started before one it waits for ended, two steps held a lock at once,
      or the steps running held more than the machine's CPUs or memory.

    """
    ends: dict[Name, float] = _ends(steps)
    ran: list[Step] = [step for step in steps if step.seconds]
    return [*_early(ran, ends), *_shared(ran, kept, ends), *_crowded(steps, kept, ends, machine)]


class _Model:
    """A run's steps as CP-SAT's model: each an interval, each after those it waits for."""

    def __init__(self, work: list[Step]) -> None:
        self.sat: types.ModuleType = importlib.import_module(_SAT)
        self.model: cp_model.CpModel = cast("type[cp_model.CpModel]", self.sat.CpModel)()
        self.horizon: int = math.ceil(sum(step.seconds for step in work)) + len(work) + 1
        self.starts: dict[Name, cp_model.IntVar] = {}
        self.intervals: dict[Name, cp_model.IntervalVar] = {}
        step: Step
        for step in work:
            key: Name = (step.corpus, step.name)
            self.starts[key] = self.model.new_int_var(0, self.horizon, f"start {key}")
            self.intervals[key] = self.model.new_fixed_size_interval_var(
                self.starts[key],
                math.ceil(step.seconds),
                f"{key}",
            )
        for step in work:
            name: str
            for name in step.after:
                if (step.corpus, name) in self.intervals:
                    _ = self.model.add(
                        self.starts[step.corpus, step.name] >= self.intervals[step.corpus, name].end_expr(),
                    )

    def in_stages(self, work: list[Step]) -> None:
        """Hold each built-in stage's steps to start once the stage before it has ended."""
        ends: list[cp_model.IntVar] = [
            self.model.new_int_var(0, self.horizon, f"stage {index} ends")
            for index in range(len(stages.BUILT_IN))
        ]
        key: Name
        index: int
        for key, index in staged(work).items():
            _ = self.model.add(ends[index] >= self.intervals[key].end_expr())
            if index:
                _ = self.model.add(self.starts[key] >= ends[index - 1])
        for index in range(1, len(ends)):
            _ = self.model.add(ends[index] >= ends[index - 1])

    def held(self, running: list[Step], kept: Holds, machine: Machine) -> None:
        """Hold the steps running at once within the machine's CPUs and memory, and each lock to one."""
        intervals: list[cp_model.IntervalVar] = [self.intervals[step.corpus, step.name] for step in running]
        _ = self.model.add_cumulative(
            intervals,
            [min(step.cpus, machine.cpus) for step in running],
            machine.cpus,
        )
        tenths: int = math.floor(machine.memory * _TENTHS)
        _ = self.model.add_cumulative(
            intervals,
            [min(math.ceil(step.memory * _TENTHS), tenths) for step in running],
            tenths,
        )
        locked: dict[Lock, list[cp_model.IntervalVar]] = {}
        step: Step
        for step in running:
            lock: Lock
            for lock in kept.locks(step):
                locked.setdefault(lock, []).append(self.intervals[step.corpus, step.name])
        each: list[cp_model.IntervalVar]
        for each in locked.values():
            _ = self.model.add_no_overlap(each)

    def solved(self, seconds: float, timed: float) -> Solved:
        """Minimize the last step's end, `seconds` at most.

        Returns:
          The schedule found, with the timed steps' `timed` seconds after it.

        """
        end: cp_model.IntVar = self.model.new_int_var(0, self.horizon, _END)
        last: list[cp_model.LinearExpr] = [
            cast("cp_model.LinearExpr", interval.end_expr()) for interval in self.intervals.values()
        ]
        _ = self.model.add_max_equality(end, last)
        self.model.minimize(end)
        solver: cp_model.CpSolver = cast("type[cp_model.CpSolver]", self.sat.CpSolver)()
        solver.parameters.max_time_in_seconds = seconds
        solver.parameters.num_workers = 2  # light: other runs may be measuring
        solved: frozenset[cp_model.CpSolverStatus] = frozenset(
            {
                cast("cp_model.CpSolverStatus", self.sat.OPTIMAL),
                cast("cp_model.CpSolverStatus", self.sat.FEASIBLE),
            },
        )
        if solver.solve(self.model) not in solved:
            return Solved(math.inf, solver.best_objective_bound + timed, {})
        starts: dict[Name, int] = {key: int(solver.value(start)) for key, start in self.starts.items()}
        return Solved(solver.objective_value + timed, solver.best_objective_bound + timed, starts)


def solve(
    steps: list[Step],
    kept: Holds,
    machine: Machine,
    seconds: float,
    *,
    in_stages: bool = False,
) -> Solved:
    """Schedule the steps with CP-SAT, `seconds` at most; `in_stages`, each stage after the one before.

    Returns:
      The shortest schedule found and the least the solver proved, both in seconds with the steps
      held to the end after; and each step's start in that schedule, by its corpus and name.

    """
    work: list[Step] = [step for step in steps if step.name not in kept.last]
    model: _Model = _Model(work)
    if in_stages:
        model.in_stages(work)
    model.held([step for step in work if step.seconds], kept, machine)
    return model.solved(seconds, sum(step.seconds for step in steps if step.name in kept.last))


def critical(steps: list[Step], kept: Holds) -> list[Step]:
    """Follow the run back from its last step to end: each step, the one it started after.

    That is what it waits for (`after`), or the step that last held a lock it takes, whichever
    ended last before it started; a step none ended just before started when the CPUs or memory
    were free, and the line stops there. Only a step that started strictly earlier counts, so each
    step of the line starts before the one after it and none can come twice: two steps shorter
    than `SLACK` on one lock each end within it of the other's start, and without that the walk
    went back and forth between them for ever (urllib3's two 0.2s `tests-fix-*` on
    `alt-fresh-11-22-2026-1703`).

    Returns:
      The line, first step first.

    Raises:
      RuntimeError: the line grew past the steps that ran, which strictly earlier starts rule out.

    """
    ran: list[Step] = [step for step in steps if step.seconds and step.name not in kept.last]
    by: dict[Name, Step] = {(step.corpus, step.name): step for step in ran}
    line: list[Step] = [max(ran, key=lambda step: step.started + step.seconds)]
    for _ in range(len(ran)):
        step: Step = line[-1]
        waited: list[Step | None] = [by.get((step.corpus, name)) for name in step.after]
        before: list[Step] = [other for other in waited if other is not None]
        locks: set[Lock] = set(kept.locks(step))
        before += [other for other in ran if other is not step and locks & set(kept.locks(other))]
        ended: list[Step] = [
            other
            for other in before
            if other.started < step.started and other.started + other.seconds <= step.started + SLACK
        ]
        if not ended:
            return line[::-1]
        last: Step = max(ended, key=lambda other: other.started + other.seconds)
        line.append(last)
        if step.started - (last.started + last.seconds) > SLACK:
            return line[::-1]  # it waited for the CPUs or memory after `last` ended
    message: str = f"the line back from {line[0].corpus}/{line[0].name} passed all {len(ran)} steps"
    raise RuntimeError(message)


def _starts(steps: list[Step], kept: Holds, starts: dict[Name, int], latest: int) -> list[str]:
    """Say the steps the run ended on, and the `latest` it started latest against the schedule.

    Returns:
      The lines to print, each step's start in the run and in the schedule beside it.

    """
    ran: list[Step] = [step for step in steps if step.seconds]
    first: float = min(step.started for step in ran)
    said: list[str] = [
        "  the run's last steps, each after the one before (start in the run, in the schedule):",
    ]
    step: Step
    for step in critical(steps, kept):
        planned: str = (
            f"{starts[step.corpus, step.name]:5d}s" if (step.corpus, step.name) in starts else "    -"
        )
        said.append(_started(step, step.started - first, planned))
    late: list[Step] = sorted(
        (step for step in ran if (step.corpus, step.name) in starts),
        key=lambda step: starts[step.corpus, step.name] - (step.started - first),
    )
    said.append(_LATEST_TITLE)
    said += [
        _started(step, step.started - first, f"{starts[step.corpus, step.name]:5d}s")
        for step in late[:latest]
    ]
    return said


def _started(step: Step, ran: float, planned: str) -> str:
    return f"    {step.corpus}/{step.name}: {ran:5.0f}s, {planned}, {step.seconds:.0f}s long"


def scheduled(folder: Path, args: argparse.Namespace, at_once: dict[str, int]) -> list[str]:
    """Solve one run, and say how its schedule compares with the run.

    Returns:
      The lines to print.

    """
    machine: Machine = Machine(cast("int", args.cpus), cast("float", args.memory))
    kept: Kept = Kept(folder, at_once)
    steps: list[Step] = schedule_sim.read(
        folder,
        given=cast("bool", args.given),
        only=cast("str", args.only),
        taken=True,
    )
    kept.waits(steps)
    ran: list[Step] = [step for step in steps if step.seconds]
    first: float = min(step.started for step in ran)
    recorded: float = max(step.started + step.seconds for step in ran) - first - cast("float", args.pauses)
    solved: Solved = solve(
        steps,
        kept,
        machine,
        cast("float", args.seconds),
        in_stages=cast("bool", args.staged),
    )
    order: list[str] = [
        f"{corpus}/{name}" for corpus, name in sorted(solved.starts, key=solved.starts.__getitem__)
    ]
    solver: str = f"solver {solved.seconds / _MINUTE:.1f} min, proved at least {solved.least / _MINUTE:.1f}"
    said: list[str] = [
        f"{folder.name}: {len(ran)} steps, {machine.cpus} CPUs, {machine.memory:g} GB",
        f"  recorded {recorded / _MINUTE:.1f} min; {solver}",
        f"  first to start: {', '.join(order[:_FIRST])}",
    ]
    latest: int
    if latest := cast("int", args.starts):
        said += _starts(steps, kept, solved.starts, latest)
    breaks: list[str] = broken(steps, kept, machine)
    said.append(
        f"  the run broke {len(breaks)} of the model's holds"
        + ("" if breaks else ": the model is the runner's"),
    )
    return said + [f"    {line}" for line in breaks[:_BREAKS]]


def main(argv: list[str]) -> int:
    """Print each run's minutes, its shortest schedule's, the order that starts steps in, and what it broke.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = schedule_sim.replays()
    _ = parser.add_argument(_ONLY_OPTION, choices=["cpus", "memory"], default="", help=_ONLY_HELP)
    _ = parser.add_argument(
        _SECONDS_OPTION,
        type=float,
        default=60.0,
        help=_SECONDS_HELP,
    )
    _ = parser.add_argument(
        _STAGED_OPTION,
        action=_STORE_TRUE,
        help=_STAGED_HELP,
    )
    _ = parser.add_argument(
        _PAUSES_OPTION,
        type=float,
        default=0.0,
        help=_PAUSES_HELP,
    )
    _ = parser.add_argument(
        AT_ONCE,
        action=_APPEND,
        default=[],
        metavar=AT_ONCE_METAVAR,
        help=_AT_ONCE_HELP,
    )
    _ = parser.add_argument(
        _STARTS_OPTION,
        type=int,
        default=0,
        help=_STARTS_HELP,
    )
    args: argparse.Namespace = parser.parse_args(argv)
    at_once: dict[str, int] = at_once_of(cast("list[str]", args.at_once))
    folder: Path
    for folder in cast("list[Path]", args.folders):
        line: str
        for line in scheduled(folder, args, at_once):
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
