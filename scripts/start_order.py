"""Replay a finished corpus run's steps under the runner's holds in other start orders.

  local/.venv/bin/python -m scripts.start_order FOLDER [--cpus 16] [--memory 36] [--at-once CORPUS=N]...

What order a first run could start its steps in. Each step holds what the runner gave it
(`schedule_sim.read --given`) for the seconds it took, waits for the steps it waits for
(`suite_steps.needs`, as `schedule_sim.Kept` reads them) and takes the locks the runner gives it
(its checkouts, its tests' port). Whenever a step ends, the steps waiting that fit start, in the
order's turn, as `sizing.Slots.take` starts them without its patience rule. Each order is a key; the
least goes first:

- `as run`: the step's start in the run, which gives back the run's own order;
- `longest line, measured`: the seconds of the step and the longest line of its corpus's steps
  waiting for it, as the run measured them: what the runner's `lasting` ranks by once a run measured
  every step;
- `steps behind it`: what a first run knows without a measurement, how many steps of its corpus wait
  for it, all the way down, a suite's tests sharing a checkout counted one after another: the
  runner's own count (`tests.corpus.planning.behind`), its order among steps none measured;
- `set, then steps behind it`: the corpus's set by size and time in `corpora.toml`, slow-large first,
  then as above.

`--at-once` gives a suite that many fixed test runs side by side, where its catalog entry doesn't.
Writes nothing; a second on 16CPU/60GB.
"""

import argparse
import heapq
import sys
import tomllib
from collections.abc import Callable
from pathlib import Path
from typing import Final, TypeAlias, cast

from scripts import schedule_sim
from scripts.schedule_sim import (
    APPEND,
    AT_ONCE,
    AT_ONCE_METAVAR,
    CPUS_OPTION,
    MEMORY_HELP,
    MEMORY_OPTION,
    Holds,
    Kept,
    Lock,
    Machine,
    Name,
    Step,
    at_once_of,
)
from tests.corpus import planning

_FOLDER: Final = "folder"

_SETS: Final = ("slow-large", "slow-small", "fast-large", "fast-small")
_CORPORA: Final = Path(__file__).resolve().parents[1] / "tests" / "corpus" / "corpora.toml"
_GROUP: Final = 1e6  # a set's rank, over any step's count
_MINUTE: Final = 60

Key: TypeAlias = Callable[[Step], float]


class _Replay:
    """A replay under way: what's free, the locks held, the steps running and those done."""

    def __init__(self, kept: Holds, machine: Machine) -> None:
        self.kept: Holds = kept
        self.machine: Machine = machine
        self.cpus: int = machine.cpus
        self.memory: float = machine.memory
        self.held: set[Lock] = set()
        self.done: set[Name] = set()
        self.running: list[tuple[float, int, Step]] = []
        self.now: float = 0.0

    def start(self, waiting: list[Step], names: set[Name]) -> None:
        """Start each step in `waiting` whose waits ended and whose locks are free, in its order, that fits.

        A step needing more than the machine has takes all of it, once nothing runs.
        """
        step: Step
        for step in list(waiting):
            needed: set[Name] = {(step.corpus, name) for name in step.after} & names
            locks: set[Lock] = set(self.kept.locks(step))
            cpus: int = min(step.cpus, self.machine.cpus)
            memory: float = min(step.memory, self.machine.memory)
            fits: bool = cpus <= self.cpus and memory <= self.memory
            if needed <= self.done and not locks & self.held and (fits or not self.running):
                waiting.remove(step)
                self.cpus -= cpus
                self.memory -= memory
                self.held |= locks
                heapq.heappush(self.running, (self.now + step.seconds, id(step), step))

    def end(self) -> None:
        """End the running step that ends first, freeing what it held."""
        ended: Step
        self.now, _, ended = heapq.heappop(self.running)
        self.cpus += min(ended.cpus, self.machine.cpus)
        self.memory += min(ended.memory, self.machine.memory)
        self.held -= set(self.kept.locks(ended))
        self.done.add((ended.corpus, ended.name))


def replay(steps: list[Step], kept: Holds, machine: Machine, key: Key) -> float:
    """Start the steps as the runner would in the order `key` gives, each for its recorded seconds.

    Returns:
      When the last ends, in seconds, the timed steps after it one at a time.

    """
    work: list[Step] = [step for step in steps if step.name not in kept.last]
    names: set[Name] = {(step.corpus, step.name) for step in work}
    waiting: list[Step] = sorted(work, key=key)
    running: _Replay = _Replay(kept, machine)
    for _ in range(len(work) + 1):  # each round but the last ends a step
        running.start(waiting, names)
        if not running.running:
            break  # all ended, or what's left waits on what never ran
        running.end()
    return running.now + sum(step.seconds for step in steps if step.name in kept.last)


def _by_corpus(steps: list[Step]) -> dict[str, list[Step]]:
    by: dict[str, list[Step]] = {}
    step: Step
    for step in steps:
        by.setdefault(step.corpus, []).append(step)
    return by


def longest(steps: list[Step]) -> dict[int, float]:
    """Find each step's seconds and the longest line of its corpus's steps waiting for it, as recorded.

    Returns:
      It, by the step's `id`.

    """
    found: dict[int, float] = {}
    by: dict[str, list[Step]] = _by_corpus(steps)

    def length(step: Step) -> float:
        if id(step) not in found:
            found[id(step)] = 0.0  # a cycle, were there one, ends here
            later: list[Step] = [other for other in by[step.corpus] if step.name in other.after]
            found[id(step)] = step.seconds + max((length(other) for other in later), default=0.0)
        return found[id(step)]

    step: Step
    for step in steps:
        _ = length(step)
    return found


def counted(steps: list[Step], kept: Holds) -> dict[int, float]:
    """Count each step's steps behind it as the runner does (`tests.corpus.planning.behind`).

    Returns:
      It, by the step's `id`.

    """
    found: dict[int, float] = {}
    own: list[Step]
    for own in _by_corpus(steps).values():
        named: dict[str, Step] = {step.name: step for step in own}

        def locks(name: str, named: dict[str, Step] = named) -> frozenset[str]:
            return frozenset("/".join(lock) for lock in kept.locks(named[name]))

        counts: dict[str, int] = planning.behind(
            list(named),
            {name: frozenset(step.after) for name, step in named.items()},
            locks,
        )
        found |= {id(named[name]): float(count) for name, count in counts.items()}
    return found


def orders(steps: list[Step], kept: Holds) -> dict[str, Key]:
    """Name the orders to replay the run in, each a key the least of which starts first.

    Returns:
      Each order's key, by its name.

    """
    sets: dict[str, list[str]] = cast(
        "dict[str, list[str]]",
        tomllib.loads(_CORPORA.read_text(encoding="utf-8"))["sets"],
    )
    group: dict[str, int] = {
        name.replace(" ", "-"): rank for rank, each in enumerate(_SETS) for name in sets.get(each, [])
    }
    lines: dict[int, float] = longest(steps)
    behind: dict[int, float] = counted(steps, kept)
    return {
        "as run": lambda step: step.started,
        "longest line, measured": lambda step: -lines[id(step)],
        "steps behind it": lambda step: -behind[id(step)],
        "set, then steps behind it": lambda step: (
            group.get(step.corpus, len(_SETS)) * _GROUP - behind[id(step)]
        ),
    }


def replayed(folder: Path, machine: Machine, at_once: dict[str, int]) -> list[str]:
    """Replay the run in each order.

    Returns:
      The lines to print: its minutes as recorded, then in each order.

    """
    kept: Kept = Kept(folder, at_once)
    steps: list[Step] = schedule_sim.read(folder, given=True, taken=True)
    kept.waits(steps)
    ran: list[Step] = [step for step in steps if step.seconds]
    first: float = min(step.started for step in ran)
    recorded: float = max(step.started + step.seconds for step in ran) - first
    size: str = f"{len(ran)} steps, {machine.cpus} CPUs, {machine.memory:g} GB"
    said: list[str] = [
        f"{folder.name}: {size}, at once {at_once or '-'}",
        f"  {'recorded':<28} {recorded / _MINUTE:5.1f} min",
    ]
    said += [
        f"  {name:<28} {replay(steps, kept, machine, key) / _MINUTE:5.1f} min"
        for name, key in orders(steps, kept).items()
    ]
    return said


def main(argv: list[str]) -> int:
    """Print the run's minutes as recorded, and as replayed in each order.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument(_FOLDER, type=Path)
    _ = parser.add_argument(CPUS_OPTION, type=int, default=16)
    _ = parser.add_argument(MEMORY_OPTION, type=float, default=36.0, help=MEMORY_HELP)
    _ = parser.add_argument(AT_ONCE, action=APPEND, default=[], metavar=AT_ONCE_METAVAR)
    args: argparse.Namespace = parser.parse_args(argv)
    machine: Machine = Machine(cast("int", args.cpus), cast("float", args.memory))
    line: str
    for line in replayed(cast("Path", args.folder), machine, at_once_of(cast("list[str]", args.at_once))):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
