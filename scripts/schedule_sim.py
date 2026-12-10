"""Replay finished corpus runs' steps under other schedules, to see which ends soonest and how near the best.

  local/.venv/bin/python -m scripts.schedule_sim FOLDER... [--cpus 16] [--memory 36] [--given] [--sweep]
      [--timing-beside] [--unmeasured] [--new CORPUS]...

Reads every step's record of each run folder given (its report's, else `records/`;
`tests.corpus.archive`): its seconds, CPU seconds and peak memory as measured, and when it started.
A step needs its average CPUs (`cpu / seconds`, at least 1) and its peak memory with the runner's
25% margin; with `--given`, what the runner gave it. Its order within a corpus is the runner's:
`traced` after `fix-unsafe`; `infer-trace` after `traced`; `tests` and `types` after every fix; a
suite's `tests` and `traced` one at a time per port; `timing` and `profile` last, one at a time,
alone.

For each run it prints how long it took, the least any schedule could take (`bounds`), and how long
each order replays in. `--sweep` searches the runner's settings, its order, `_PATIENCE` and
`_BESIDE`, for the ones that end soonest over every run given together.

`--unmeasured` adds the runner's order with nothing measured, the steps taken as they came; `--new
CORPUS` replays the run with that corpus new to its output, its steps unranked (after every ranked
one, as the runner takes them), and planned for its group's seconds (`tests.corpus.planning.like`).

`--timing-beside` replays the timed steps as steps like any other (the run file's `timing-beside`),
not one after another alone at the end.
"""

import argparse
import functools
import heapq
import itertools
import operator
import statistics
import sys
import tomllib
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Final, NamedTuple, Protocol, TypeAlias, cast
from unittest import mock

from tests.corpus import archive, catalog, run_config, sizing, suite_checkouts, suite_steps
from tests.corpus.archive import Record
from tests.corpus.pipeline import TYPES, Job, Store
from tests.corpus.trees import Tree

APPEND: Final = "append"
AT_ONCE: Final = "--at-once"  # `schedule_solve`'s and `start_order`'s: a suite's fixed test runs at once
AT_ONCE_METAVAR: Final = "CORPUS=N"
CPUS_OPTION: Final = "--cpus"
MEMORY_HELP: Final = "gigabytes the steps share"
MEMORY_OPTION: Final = "--memory"
_AT_LEAST: Final = "at least, by "
_BESIDE_HELP: Final = "the timed steps as any other, not alone at the end"
_BESIDE_OPTION: Final = "--timing-beside"
_BY: Final = ", "
_CPUS: Final = "cpus"
_FOLDERS: Final = "folders"
_GIVEN_HELP: Final = "steps hold what the runner gave them"
_GIVEN_OPTION: Final = "--given"
_KEPT: Final = "kept"
_MEMORY: Final = "memory"
_NEW_BY: Final = " new, "
_NEW_HELP: Final = "a corpus new to the output: its steps unranked, and estimated"
_NEW_OPTION: Final = "--new"
_RUNS: Final = "runs"
_SECONDS: Final = "seconds"
_STORE_TRUE: Final = "store_true"
_SWEEP_HELP: Final = "search the runner's settings"
_SWEEP_OPTION: Final = "--sweep"
_UNMEASURED_HELP: Final = "also the runner's order with nothing measured"
_UNMEASURED_OPTION: Final = "--unmeasured"

if TYPE_CHECKING:
    from datetime import datetime

_ROOT: Final = Path(__file__).resolve().parents[1]
_CORPORA: Final = _ROOT / "tests" / "corpus" / "corpora.toml"
TIMED: Final = {"timing", "profile"}  # emptied by `--timing-beside`
_SUITE: Final = frozenset({"tests", "traced"})  # and a part of the tests: each binds the suite's port
_MARGIN: Final = 1.25
_MOST_CPUS: Final = 16  # the most CPUs a step's average is taken to use
PATIENCE: Final = 300.0  # the runner's: a step waits so long before what's free is kept for it
BESIDE: Final = 300.0  # and a step whose last run took so long at most starts beside it
QUEUED: Final = "as queued, nothing measured"  # the order `--unmeasured` adds
CURRENT: Final = "longest chain"  # the runner's own order
_GROUPS: Final = ("slow-large", "slow-small", "fast-large", "fast-small")
_TESTS: Final = "tests"
_TRACED: Final = "traced"
_RELEASED: Final = "released"
_INFER_TRACE: Final = "infer-trace"
_FROM: Final = "from"  # in a step's record: the earlier run it was taken from
_PORT: Final = "port"
_UNRANKED: Final = 1e12  # past any ranked step's key
_PLACE: Final = 1e9  # a corpus's place in the run, over any start within it
_GROUP: Final = 1e6  # a group's rank, over any chain's seconds
_MINUTE: Final = 60


@dataclass
class Step:
    """One step as recorded."""

    corpus: str
    name: str
    seconds: float
    cpus: int
    memory: float
    started: float
    cpu: float = 0.0  # its CPU seconds
    group: str = ""
    after: set[str] = field(default_factory=set[str])  # this corpus's steps it waits for


class Machine(NamedTuple):
    """What the steps share: CPUs, and gigabytes of memory."""

    cpus: int
    memory: float


Key: TypeAlias = Callable[[Step], float]
Setting: TypeAlias = tuple[float, str, float | None, float]  # minutes summed, order, patience, beside
Name: TypeAlias = tuple[str, str]  # a step's corpus and name
Lock: TypeAlias = tuple[str, str]  # a checkout's corpus and name, or `port` and a port


class Holds(Protocol):  # pylint: disable=too-few-public-methods
    """What a replay holds a run's steps to beside the machine: their locks, and the steps run last."""

    last: frozenset[str]

    def locks(self, step: Step) -> tuple[Lock, ...]:
        """Name the locks a step holds as it runs."""
        raise NotImplementedError


class Kept:
    """What the runner keeps of a run's steps beside the machine's CPUs and memory: its file's."""

    def __init__(self, folder: Path, at_once: dict[str, int] | None = None) -> None:
        """Read the run file in `folder`, and each of its suites' jobs as the run made them.

        `at_once`: a suite's fixed test runs side by side, by its corpus, where not its catalog's.
        """
        self.run: run_config.Run = run_config.read(folder / "run.toml")
        known: catalog.Catalog = catalog.load()
        names: list[str] = known.names(list(self.run.include), list(self.run.minus))
        self.entries: dict[str, catalog.Entry] = {
            run_config.directory(name): known.entry(name) for name in names
        }
        corpus: str
        count: int
        for corpus, count in (at_once or {}).items():
            entry: catalog.Entry = self.entries[corpus]
            if entry.suite is not None:
                self.entries[corpus] = entry._replace(suite=entry.suite._replace(at_once=count))
        self.jobs: dict[str, Job] = {
            corpus: Job(
                self.run,
                Store(folder),
                Tree(entry.name, entry.version, Path(), suite=entry.suite),
                run_config.DEV,
            )
            for corpus, entry in self.entries.items()
            if entry.suite is not None
        }
        # The runs a step's wait may hang on (`suite_steps.earlier`) are those before this one.
        # Each of their reports is read once, not once a suite.
        before: datetime = run_config.started(folder)
        runs: Callable[[Path], list[Path]] = archive.runs

        def earlier(output: Path) -> list[Path]:
            return [each for each in runs(output) if run_config.started(each) < before]

        with (
            mock.patch.object(archive, _RUNS, earlier),
            mock.patch.object(archive, _KEPT, functools.cache(archive.kept)),
        ):
            self.needs: dict[str, dict[str, frozenset[str]]] = {
                corpus: suite_steps.needs(job) for corpus, job in self.jobs.items()
            }
        self.last: frozenset[str] = sizing.held_last(self.run)

    def waits(self, steps: list[Step]) -> None:
        """Give each step the steps of its corpus the runner starts it after (`Runner._versioned`)."""
        step: Step
        for step in steps:
            step.after = set(self.needs.get(step.corpus, {}).get(step.name, frozenset()))

    def locks(self, step: Step) -> tuple[Lock, ...]:
        """Name the locks a step holds as it runs (`Runner.locks`): its checkouts', and its tests' port's.

        Returns:
          Them; none for a step of no seconds, which never started.

        """
        entry: catalog.Entry | None = self.entries.get(step.corpus)
        if entry is None or not step.seconds:
            return ()
        job: Job | None = self.jobs.get(step.corpus)
        held: list[Lock] = (
            [(step.corpus, each) for each in suite_checkouts.checkouts(job, step.name)]
            if job is not None
            else []
        )
        if suite_checkouts.binds(step.name) and entry.port:
            held.append((_PORT, str(entry.port)))
        return tuple(held)


def at_once_of(given: list[str]) -> dict[str, int]:
    """Read `--at-once` options, each `CORPUS=N`.

    Returns:
      Each corpus's count.

    """
    return {name: int(count) for name, _, count in (each.partition("=") for each in given)}


def _step(corpus: str, name: str, record: Record, given: str | None) -> Step:
    """Read a step's record: what it used, or with `given` ("", "cpus" or "memory") what it was given.

    Returns:
      The step, waiting for nothing yet.

    """
    used: Record = cast("Record", record.get("used") or {})
    seconds: float = float(cast("float", used["seconds"]))
    cpu: float = float(cast("float", used.get("cpu", 0)))
    cpus: int = max(1, min(_MOST_CPUS, round(cpu / seconds)))
    memory: float = float(cast("float", used.get("memory", 0))) * _MARGIN
    gave: Record = cast("Record", used.get("given") or {})
    if given is not None and gave:
        cpus = int(cast("int", gave["cpus"])) if given in {"", _CPUS} else cpus
        memory = float(cast("float", gave["memory"])) if given in {"", _MEMORY} else memory
    return Step(corpus, name, seconds, cpus, memory, float(cast("float", used.get("started", 0))), cpu)


def _waits(step: Step, own: set[str]) -> set[str]:
    """Name the steps of its corpus a step waits for, of those its corpus ran (`own`).

    Returns:
      Them.

    """
    fixes: set[str] = {name for name in own if name.startswith(("fix-", "infer-"))}
    kind: str
    part: str
    kind, _, part = step.name.partition("-")
    split: bool = f"{kind}-{_RELEASED}" in own  # a run that splits a suite's tests and checks into parts
    if step.name == _TRACED:
        return {"fix-unsafe"} & own
    if step.name == _INFER_TRACE:
        return {_TRACED} & own
    if step.name in {_TESTS, TYPES}:
        parted: set[str] = {name for name in own if name.startswith(f"{step.name}-")}
        return parted if split else fixes | ({_TRACED} & own)
    if kind in {_TESTS, TYPES} and part and part != _RELEASED:
        made: str = _TRACED if part == _INFER_TRACE else part
        return {made, f"{kind}-{_RELEASED}"} & own
    return set()


def read(folder: Path, *, given: bool = False, only: str = "", taken: bool = False) -> list[Step]:
    """Read a run's steps, each with the steps of its corpus it waits for.

    With `given`, a step holds the CPUs and memory the runner gave it, not what it used; `only`
    ("cpus" or "memory") takes that one of them alone, to see which the run lost time to. With
    `taken`, the tests as released an earlier run's record stood for are kept too, as a step of no
    seconds that holds nothing and started at 0 (what waits for it then waits for what it waited
    for), and a step whose record names that run (`tests`) is read as it ran.

    Returns:
      The steps.

    """
    steps: list[Step] = []
    corpus: str
    name: str
    record: Record
    for (corpus, _, name), record in sorted(archive.kept(folder).items()):
        used: Record = cast("Record", record.get("used") or {})
        if taken and _FROM in record and name == f"{_TESTS}-{_RELEASED}":
            steps.append(Step(corpus, name, 0.0, 0, 0.0, 0.0))
        # Taken from an earlier run, not run here.
        elif used.get(_SECONDS) and (_FROM not in record or taken):
            steps.append(_step(corpus, name, record, only if given else None))
    names: dict[str, set[str]] = {}
    step: Step
    for step in steps:
        names.setdefault(step.corpus, set()).add(step.name)
    for step in steps:
        step.after = _waits(step, names[step.corpus])
    return steps


def binds(name: str) -> bool:
    """Check whether a step runs a suite's tests, which bind its port: the traced, the tests, a part.

    Returns:
      Whether it does.

    """
    return name in _SUITE or name.startswith(f"{_TESTS}-")


def _corpora() -> Record:
    return cast("Record", tomllib.loads(_CORPORA.read_text(encoding="utf-8")))


def groups(steps: list[Step]) -> None:
    """Name each step's corpus's group of size and time, as `corpora.toml`'s sets have it."""
    sets: dict[str, list[str]] = cast("dict[str, list[str]]", _corpora()["sets"])
    by: dict[str, str] = {
        name.replace(" ", "-"): group for group in reversed(_GROUPS) for name in sets.get(group, [])
    }
    step: Step
    for step in steps:
        step.group = by.get(step.corpus, "")


def ports() -> dict[str, str]:
    """Name each corpus's suite's port, where it binds one.

    Returns:
      Them, by the corpus's directory.

    """
    entries: dict[str, Record] = cast("dict[str, Record]", _corpora()["corpus"])
    return {name.replace(" ", "-"): str(entry[_PORT]) for name, entry in entries.items() if _PORT in entry}


def chain(steps: list[Step], seconds: dict[int, float] | None = None) -> dict[int, float]:
    """Find each step's seconds with the longest line of its corpus's steps waiting for it.

    `seconds`: a step's seconds as the order takes them, where not its own.

    Returns:
      Them, by the step's `id`.

    """
    memo: dict[int, float] = {}
    took: dict[int, float] = seconds or {}

    def length(step: Step) -> float:
        if id(step) not in memo:
            later: list[Step] = [
                other for other in steps if other.corpus == step.corpus and step.name in other.after
            ]
            own: float = took.get(id(step), step.seconds)
            memo[id(step)] = own + max((length(other) for other in later), default=0.0)
        return memo[id(step)]

    step: Step
    for step in steps:
        _ = length(step)
    return memo


def bounds(steps: list[Step], machine: Machine) -> dict[str, float]:
    """Find the least time any schedule could take, by each of what limits it, in seconds.

    Its longest chain of steps that wait for each other; its CPU seconds over every CPU; its
    memory held over its seconds, over the memory shared; each before the timed steps, which
    follow one another alone.

    Returns:
      Each, by what limits it.

    """
    work: list[Step] = [step for step in steps if step.name not in TIMED]
    timed: float = sum(step.seconds for step in steps if step.name in TIMED)
    longest: dict[int, float] = chain(work)
    return {
        "chain": max(longest.values(), default=0.0) + timed,
        "cpu": sum(step.cpu for step in work) / machine.cpus + timed,
        "memory": sum(step.memory * step.seconds for step in work) / machine.memory + timed,
    }


class _Replay:
    """A replay under way: what's free, the ports bound, the steps running and those done."""

    def __init__(self, machine: Machine, port: dict[str, str]) -> None:
        self.port: dict[str, str] = port
        self.cpus: int = machine.cpus
        self.memory: float = machine.memory
        self.bound: set[str] = set()
        self.done: dict[str, set[str]] = {}
        self.running: list[tuple[float, int, Step]] = []
        self.now: float = 0.0
        self.ready_at: dict[int, float] = {}

    def start(self, waiting: list[Step], patience: float | None, beside: float) -> None:
        """Start each ready step that fits, in `waiting`'s order.

        With `patience`, a step that has waited so many seconds and doesn't fit keeps every other
        from starting, as the runner does, but those lasting `beside` seconds at most.
        """
        held: bool = False
        step: Step
        for step in list(waiting):
            if not step.after <= self.done.get(step.corpus, set()):
                continue
            _ = self.ready_at.setdefault(id(step), self.now)
            fits: bool = step.cpus <= self.cpus and step.memory <= self.memory
            busy: bool = binds(step.name) and self.port.get(step.corpus) in self.bound
            if fits and not busy and (not held or step.seconds <= beside):
                waiting.remove(step)
                self.cpus -= step.cpus
                self.memory -= step.memory
                if binds(step.name) and step.corpus in self.port:
                    self.bound.add(self.port[step.corpus])
                heapq.heappush(self.running, (self.now + step.seconds, id(step), step))
            elif patience is not None and not fits and self.now - self.ready_at[id(step)] >= patience:
                held = True

    def end(self) -> None:
        """End the running step that ends first, freeing what it held."""
        ended: Step
        self.now, _, ended = heapq.heappop(self.running)
        self.cpus += ended.cpus
        self.memory += ended.memory
        if binds(ended.name) and ended.corpus in self.port:
            self.bound.discard(self.port[ended.corpus])
        self.done.setdefault(ended.corpus, set()).add(ended.name)


def simulate(
    steps: list[Step],
    machine: Machine,
    key: Key,
    *,
    patience: float | None,
    beside: float = 0.0,
) -> float:
    """Run the steps on the machine's CPUs and memory, the ready one with the least `key` first.

    `patience` and `beside` as the runner holds steps (`_Replay.start`).

    Returns:
      When the last ends, in seconds, the timed steps after it one at a time.

    """
    replay: _Replay = _Replay(machine, ports())
    waiting: list[Step] = sorted((step for step in steps if step.name not in TIMED), key=key)
    for _ in range(len(waiting) + 1):  # each round but the last ends a step
        replay.start(waiting, patience, beside)
        if not replay.running:
            break  # all ended, or what's left can never fit
        replay.end()
    return replay.now + sum(step.seconds for step in steps if step.name in TIMED)


def arrival(folder: Path, steps: list[Step]) -> dict[int, float]:
    """Place each step as the runner queues it with nothing measured: its corpus's in the run, then its start.

    The runner starts every corpus's steps side by side in the run's order of its corpora, and with
    no step's seconds known takes the waiting ones as they came (`sizing.Slots`): a step's place is its
    corpus's in the run file's `include`, then its start within its corpus.

    Returns:
      Each step's place, by its `id`.

    """
    said: Record = cast("Record", tomllib.loads((folder / "run.toml").read_text(encoding="utf-8")))
    include: list[str] = cast("list[str]", cast("Record", said.get("corpora", {})).get("include", []))
    names: list[str] = [name.replace(" ", "-") for name in catalog.load().names(list(include))]
    place: dict[str, int] = {name: index for index, name in enumerate(names)}
    return {id(step): place.get(step.corpus, len(names)) * _PLACE + step.started for step in steps}


def estimated(steps: list[Step], corpus: str) -> dict[int, float]:
    """Plan each of a corpus's steps' seconds as the runner does for a corpus new to its output.

    The median of the same step's on the corpora of its group, or else on every other corpus
    (`tests.corpus.planning.like`); 0 where none ran it.

    Returns:
      Them, by the step's `id`.

    """
    found: dict[int, float] = {}
    step: Step
    for step in steps:
        if step.corpus != corpus:
            continue
        ran: list[Step] = [other for other in steps if other.name == step.name and other.corpus != corpus]
        alike: list[float] = [other.seconds for other in ran if step.group and other.group == step.group]
        found[id(step)] = statistics.median(alike or [other.seconds for other in ran]) if ran else 0.0
    return found


def orders(steps: list[Step], queued: dict[int, float] | None = None) -> dict[str, Key]:
    """Name the orders a waiting step may be taken in, each a key the least of which goes first.

    `queued`: each step's `arrival`, for the order of a run with nothing measured.

    Returns:
      Each order's key, by its name.

    """
    longest: dict[int, float] = chain(steps)
    rank: dict[str, int] = {group: index for index, group in enumerate((*_GROUPS, ""))}
    found: dict[str, Key] = {QUEUED: lambda step: queued[id(step)]} if queued else {}
    ranked: dict[str, Key] = {
        CURRENT: lambda step: -longest[id(step)],
        "longest step": lambda step: -step.seconds,
        "most memory": lambda step: -step.memory,
        "most CPU seconds": lambda step: -step.cpu,
        "slow-large group": lambda step: rank[step.group] * _GROUP - longest[id(step)],
        "shortest step": lambda step: step.seconds,
    }
    return found | ranked


def sweep(runs: list[list[Step]], machine: Machine) -> list[Setting]:
    """Replay every run under each order, patience and beside, summing their seconds.

    Returns:
      Each setting's seconds over every run, the order's name, its patience and its beside, least first.

    """
    found: list[Setting] = []
    patiences: tuple[float | None, ...] = (None, 120.0, 300.0, 600.0, 900.0)
    besides: tuple[float, ...] = (0.0, 60.0, 120.0, 300.0, 600.0)
    name: str
    patience: float | None
    beside: float
    for name, patience, beside in itertools.product(orders(runs[0]), patiences, besides):
        if patience is None and beside:
            continue  # nothing is kept waiting to start beside
        total: float = sum(
            simulate(steps, machine, orders(steps)[name], patience=patience, beside=beside) for steps in runs
        )
        found.append((total, name, patience, beside))
    return sorted(found, key=operator.itemgetter(0))


def replayed(folder: Path, steps: list[Step], machine: Machine, *, unmeasured: bool) -> list[str]:
    """Say how long a run took, its bounds, and how long each order replays it in.

    Returns:
      The lines to print.

    """
    first: float = min(step.started for step in steps)
    recorded: float = max(step.started + step.seconds for step in steps) - first
    used: float = sum(step.cpu for step in steps) / (recorded * machine.cpus)
    said: list[str] = [
        f"{folder.name}: {len(steps)} steps, {machine.cpus} CPUs, {machine.memory:g} GB",
        f"  {'recorded':<44} {recorded / _MINUTE:6.1f} min, {used:.0%} of its CPU seconds",
    ]
    said += [
        f"  {_AT_LEAST + limit:<44} {seconds / _MINUTE:6.1f} min"
        for limit, seconds in bounds(steps, machine).items()
    ]
    queued: dict[int, float] | None = arrival(folder, steps) if unmeasured else None
    name: str
    key: Key
    for name, key in orders(steps, queued).items():
        said += _ordered(steps, machine, name, key)
    return said


def _ordered(steps: list[Step], machine: Machine, name: str, key: Key) -> list[str]:
    """Say how long an order replays the run in, held as the runner holds steps and backfilled.

    Returns:
      A line each.

    """
    # With nothing measured no step's seconds are known, so none starts beside one kept waiting.
    beside: float = 0.0 if name == QUEUED else BESIDE
    said: list[str] = []
    patience: float | None
    waited: float
    how: str
    for patience, waited, how in ((PATIENCE, beside, "the runner's"), (None, 0.0, "backfilled")):
        minutes: float = simulate(steps, machine, key, patience=patience, beside=waited) / _MINUTE
        said.append(f"  {name + _BY + how:<44} {minutes:6.1f} min")
    return said


def _unranked(corpus: str, longest: dict[int, float]) -> Key:
    return lambda step: _UNRANKED + step.started if step.corpus == corpus else -longest[id(step)]


def _planned(guessed: dict[int, float]) -> Key:
    return lambda step: -guessed[id(step)]


def renewed(steps: list[Step], machine: Machine, corpora: list[str]) -> list[str]:
    """Say how long the run replays in with each corpus new to its output: unranked, then by its group.

    Returns:
      The lines to print.

    """
    longest: dict[int, float] = chain(steps)
    said: list[str] = []
    corpus: str
    for corpus in corpora:
        guessed: dict[int, float] = chain(steps, estimated(steps, corpus))
        how: str
        key: Key
        for how, key in (("unranked", _unranked(corpus, longest)), ("by its group", _planned(guessed))):
            minutes: float = simulate(steps, machine, key, patience=PATIENCE, beside=BESIDE) / _MINUTE
            said.append(f"  {corpus + _NEW_BY + how:<44} {minutes:6.1f} min")
    return said


def best(runs: list[list[Step]], machine: Machine) -> list[str]:
    """Say the five settings that end soonest over every run, and the runner's own.

    Returns:
      The lines to print.

    """
    found: list[Setting] = sweep(runs, machine)
    current: Setting = next(each for each in found if each[1:] == (CURRENT, PATIENCE, BESIDE))
    return [f"best over {len(runs)} run(s), minutes summed:"] + [
        f"  {name:<18} patience {patience!s:>6} beside {beside:>5.0f}  {total / _MINUTE:6.1f} min"
        for total, name, patience, beside in (*found[:5], current)
    ]


def replays() -> argparse.ArgumentParser:
    """Make the options of a script that replays runs: their folders, the machine, `--given`.

    Returns:
      The parser, for the script to add its own.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument(_FOLDERS, type=Path, nargs="+")
    _ = parser.add_argument(CPUS_OPTION, type=int, default=16)
    _ = parser.add_argument(MEMORY_OPTION, type=float, default=36.0, help=MEMORY_HELP)
    _ = parser.add_argument(_GIVEN_OPTION, action=_STORE_TRUE, help=_GIVEN_HELP)
    return parser


def main(argv: list[str]) -> int:
    """Print each run's minutes, its bounds and its orders'; with `--sweep`, the best settings.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = replays()
    _ = parser.add_argument(_SWEEP_OPTION, action=_STORE_TRUE, help=_SWEEP_HELP)
    _ = parser.add_argument(
        _BESIDE_OPTION,
        action=_STORE_TRUE,
        help=_BESIDE_HELP,
    )
    _ = parser.add_argument(
        _UNMEASURED_OPTION,
        action=_STORE_TRUE,
        help=_UNMEASURED_HELP,
    )
    _ = parser.add_argument(
        _NEW_OPTION,
        action=APPEND,
        default=[],
        help=_NEW_HELP,
    )
    args: argparse.Namespace = parser.parse_args(argv)
    if cast("bool", args.timing_beside):
        TIMED.clear()
    machine: Machine = Machine(cast("int", args.cpus), cast("float", args.memory))
    runs: list[list[Step]] = []
    folder: Path
    for folder in cast("list[Path]", args.folders):
        steps: list[Step] = read(folder, given=cast("bool", args.given))
        groups(steps)
        runs.append(steps)
        said: list[str] = replayed(folder, steps, machine, unmeasured=cast("bool", args.unmeasured))
        said += renewed(steps, machine, cast("list[str]", args.new))
        line: str
        for line in said:
            print(line)
    if cast("bool", args.sweep):
        for line in best(runs, machine):
            print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
