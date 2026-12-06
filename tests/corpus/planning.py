"""The order a run's steps start in, planned by a solver from what each took in the last runs.

A run's steps on its corpora are a resource-constrained project: each holds CPUs and memory for so
long, the machine has so many of both, a suite's tests hold its port and each of its checkouts holds
one step at a time, and a step waits for those whose records it reads (`suite_steps.needs`). OR-Tools'
CP-SAT schedules that, each step's seconds as the last runs measured them (`sizing.before`), and
the CPUs and memory the runner will hold for it (`sizing.Plan.wanted`), so the plan is one it can
keep; each step's planned start is its rank, and of the steps that could start, the
one ranked first does (`sizing.Slots.take`). A step no run has measured on its corpus (a corpus or
a step new to the run's output) is planned for the median seconds of the corpora that ran it in its
corpus's set by size and time (`_SETS`), or else of all that ran it; one none ran has no rank: the
runner's rules order it (`sizing`). Where OR-Tools isn't installed, nothing is planned.
"""

import importlib
import importlib.util
import math
import statistics
from collections.abc import Callable, Mapping, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

from tests.corpus import catalog, pipeline, sizing, stages, suite_checkouts, suite_steps
from tests.corpus.pipeline import Job, Store
from tests.corpus.run_config import DEV, Run, directory
from tests.corpus.trees import Tree

_END: Final = "end"
_ORTOOLS: Final = "ortools"
_ORTOOLS_SAT_PYTHON_CP_MODEL: Final = "ortools.sat.python.cp_model"

if TYPE_CHECKING:
    import types

    from ortools.sat.python import cp_model

_SECONDS: Final = 20.0  # the most the solver takes before the run starts
_WORKERS: Final = 2  # its threads: the run's steps are what the machine is for
_TENTHS: Final = 10  # memory in tenths of a gigabyte: the solver's demands are whole numbers
# `corpora.toml`'s sets of the corpora by their size and their time, each corpus in one.
_SETS: Final = ("fast-small", "fast-large", "slow-small", "slow-large")


class _Step:  # pylint: disable=too-few-public-methods
    """One step to plan: its corpus and name, what it takes, and the steps it waits for."""

    def __init__(self, corpus: str, name: str, wanted: sizing.Wanted, after: frozenset[str]) -> None:
        """Keep what's planned of it: what the runner holds for it (`wanted`), for its last run's seconds."""
        self.corpus: str = corpus
        self.name: str = name
        self.seconds: int = max(1, math.ceil(wanted.seconds))
        self.cpus: int = max(1, wanted.cpus)
        self.memory: int = math.ceil(wanted.memory / sizing.GIB * _TENTHS)
        self.after: frozenset[str] = after


def ranks(
    run: Run,
    entries: Sequence[catalog.Entry],
    plan: sizing.Plan,
    chosen: Callable[[str], bool] | None = None,
) -> dict[tuple[str, str], float]:
    """Plan the order the run's steps start in, where OR-Tools is installed.

    Only the steps the last runs measured are planned, and of a run in stages only the steps of the
    stage this execution runs (`chosen`): the others start once it has ended. The timed steps, which
    run alone at the end, are not (but with `timing-beside`, when they're steps as any other).

    Returns:
      Each planned step's start, in seconds, by its corpus's name and its own; none where nothing is
      planned.

    """
    if importlib.util.find_spec(_ORTOOLS) is None:
        return {}
    steps: list[_Step] = _measured(run, entries, plan, chosen or stages.every)
    return _solved(steps, plan.cpus, plan.memory, {entry.name: entry.port for entry in entries if entry.port})


def _measured(
    run: Run,
    entries: Sequence[catalog.Entry],
    plan: sizing.Plan,
    chosen: Callable[[str], bool],
) -> list[_Step]:
    """List the `chosen` steps of the run on `entries` to plan, each with those it waits for.

    Each as `plan` sizes it: the CPUs and the memory the runner will hold for it, not what it used;
    one no run measured on its corpus, for what its like corpora took (`like`).

    Returns:
      Them.

    """
    found: list[_Step] = []
    known: catalog.Catalog = catalog.load()
    entry: catalog.Entry
    for entry in entries:
        job: Job = Job(run, Store(Path()), Tree(entry.name, entry.version, Path(), suite=entry.suite), DEV)
        names: list[str] = [name for name in pipeline.steps(run) if name not in sizing.held_last(run)]
        names += list(suite_steps.waiting(job)) if entry.suite is not None else []
        needs: dict[str, frozenset[str]] = suite_steps.needs(job) if entry.suite is not None else {}
        name: str
        for name in names:
            if (name == pipeline.TESTS_RELEASED and not run.steps.tests_released) or not chosen(name):
                continue  # an earlier run's, most likely, or another stage's: not run
            seconds: float | None = (
                None
                if (directory(entry.name), name) in plan.before
                else like(plan.before, entry.name, name, known)
            )
            if (directory(entry.name), name) in plan.before or seconds is not None:
                wanted: sizing.Wanted = plan.wanted(job.tree, name, heavy=entry.heavy)
                found.append(
                    _Step(
                        entry.name,
                        name,
                        wanted._replace(seconds=seconds or wanted.seconds),
                        needs.get(name, frozenset()),
                    ),
                )
    return found


def _solved(
    steps: Sequence[_Step],
    cpus: int,
    memory: int,
    ports: Mapping[str, str],
) -> dict[tuple[str, str], float]:
    """Schedule `steps` on `cpus` CPUs and `memory` bytes with CP-SAT, the shortest it finds in `_SECONDS`.

    Returns:
      Each step's start in that schedule; none where it found none.

    """
    sat: types.ModuleType = importlib.import_module(_ORTOOLS_SAT_PYTHON_CP_MODEL)
    model: cp_model.CpModel = cast("type[cp_model.CpModel]", sat.CpModel)()
    starts: dict[tuple[str, str], cp_model.IntVar] = _modelled(model, steps, (cpus, memory), ports)
    solver: cp_model.CpSolver = cast("type[cp_model.CpSolver]", sat.CpSolver)()
    solver.parameters.max_time_in_seconds = _SECONDS
    solver.parameters.num_workers = _WORKERS
    solved: frozenset[cp_model.CpSolverStatus] = frozenset(
        {cast("cp_model.CpSolverStatus", sat.OPTIMAL), cast("cp_model.CpSolverStatus", sat.FEASIBLE)},
    )
    if solver.solve(model) not in solved:
        return {}
    return {key: float(solver.value(start)) for key, start in starts.items()}


def _modelled(
    model: "cp_model.CpModel",
    steps: Sequence[_Step],
    machine: tuple[int, int],
    ports: Mapping[str, str],
) -> dict[tuple[str, str], "cp_model.IntVar"]:
    """Lay `steps` out in `model` on the `machine`'s CPUs and bytes, the shortest end its objective.

    Returns:
      Each step's start, by its corpus's name and its own.

    """
    horizon: int = sum(step.seconds for step in steps) + 1
    starts: dict[tuple[str, str], cp_model.IntVar] = {}
    intervals: dict[tuple[str, str], cp_model.IntervalVar] = {}
    step: _Step
    for step in steps:
        key: tuple[str, str] = (step.corpus, step.name)
        starts[key] = model.new_int_var(0, horizon, f"{key}")
        intervals[key] = model.new_fixed_size_interval_var(starts[key], step.seconds, f"{key}")
    seconds: dict[tuple[str, str], int] = {(step.corpus, step.name): step.seconds for step in steps}
    end: cp_model.IntVar = model.new_int_var(0, horizon, _END)
    for step in steps:
        _ = model.add(end >= starts[step.corpus, step.name] + step.seconds)
        name: str
        for name in step.after & {other for corpus, other in starts if corpus == step.corpus}:
            _ = model.add(
                starts[step.corpus, step.name] >= starts[step.corpus, name] + seconds[step.corpus, name],
            )
    held: int = machine[1] * _TENTHS // sizing.GIB
    _ = model.add_cumulative(
        list(intervals.values()),
        [min(step.cpus, machine[0]) for step in steps],
        machine[0],
    )
    _ = model.add_cumulative(list(intervals.values()), [min(step.memory, held) for step in steps], held)
    bound: dict[str, list[cp_model.IntervalVar]] = {}
    for step in steps:
        if suite_checkouts.binds(step.name) and step.corpus in ports:
            bound.setdefault(ports[step.corpus], []).append(intervals[step.corpus, step.name])
    each: list[cp_model.IntervalVar]
    for each in bound.values():
        _ = model.add_no_overlap(each)
    model.minimize(end)
    return starts


def behind(
    names: Sequence[str],
    needs: Mapping[str, frozenset[str]],
    locks: Callable[[str], frozenset[str]],
) -> dict[str, int]:
    """Count, for each of a corpus's steps, the steps waiting for it: what a first run knows of its length.

    The longest line of `names` that wait for it (`needs`), itself included, and the others of
    `names` taking one of its `locks` (a suite checkout or port), which run one after another with
    it. Of steps as long as each other by what was measured (a first run's, none), the runner starts
    the one with the most first (`sizing.Slots.take`). Replayed on `alt-fresh-11-20-2026-1845`,
    nothing measured, that order ends in 5.3 minutes where the run's took 6.4 and the solver's
    shortest is 4.9 (`scripts/start_order.py`).

    Returns:
      Each step's count, by its name.

    """
    among: frozenset[str] = frozenset(names)
    later: dict[str, list[str]] = {name: [] for name in names}
    name: str
    for name in names:
        each: str
        for each in needs.get(name, frozenset()) & among:
            later[each].append(name)
    held: dict[str, frozenset[str]] = {name: locks(name) for name in names}
    found: dict[str, int] = {}

    def line(step: str) -> int:
        if step not in found:
            found[step] = 0  # a cycle, were there one, ends here
            sharing: int = sum(1 for other in names if other != step and held[step] & held[other])
            found[step] = 1 + max((line(each) for each in later[step]), default=0) + sharing
        return found[step]

    for name in names:
        _ = line(name)
    return found


def like(
    before: Mapping[tuple[str, str], sizing.Before],
    corpus: str,
    step: str,
    known: catalog.Catalog,
) -> float | None:
    """Estimate a step's seconds on a corpus no run measured it on, from the corpora that ran it.

    Those in the corpus's set by size and time (`_SETS`, of `known`'s sets), or else every one.

    Returns:
      Their median seconds; `None` where none ran it.

    """
    sets: dict[str, str] = {directory(name): each for each in _SETS for name in known.sets.get(each, [])}
    ran: dict[str, float] = {folder: each.seconds for (folder, name), each in before.items() if name == step}
    group: str | None = sets.get(directory(corpus))
    alike: list[float] = [seconds for folder, seconds in ran.items() if group and sets.get(folder) == group]
    return statistics.median(alike or list(ran.values())) if ran else None
