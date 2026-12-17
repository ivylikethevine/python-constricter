"""Find the longest chain of a check's first round: the least time it could take with any number of workers.

  local/.venv/bin/python -u scripts/scratch/critical_path.py PATH [--workers 16]

Run from the checkout (as `peak_rss.py`); one process, so it runs in a sandbox. Checks PATH as
`peak_rss.py` does, timing each file's checks in the first round (a cycle's files more than once),
then lays the round's order out (`order.plan`: each component after those it calls) with each
component taking its files' time. Prints the round's seconds in one process, the longest chain
through the order and the components on it, and a simulation of the round on `--workers` workers
that take each ready component as one frees up, the largest first (the files of a component, which
call each other, run one after another here).
"""

import argparse
import heapq
import os
import sys
import time
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from constricter.cli import rounds  # noqa: E402  # from the working directory's checkout
from constricter.cli.command import main  # noqa: E402
from constricter.fix.index import order, project  # noqa: E402

seconds: dict[int, float] = {}
plans: list[order.Plan] = []
paths: list[Path] = []
checked: Callable[..., object] = rounds.schedule.checked
_SHOWN: int = 8  # the chain's components shown, from its end


def first(
    given: list[Path],
    check: Callable[..., object],
    pool: object,
    known: tuple[project.Index, object],
    *rest: object,
) -> object:
    """Time each file's checks in the first round, and keep its plan."""
    if plans:
        return checked(given, check, pool, known, *rest)
    index: dict[Path, int] = {path: at for at, path in enumerate(given)}
    paths.extend(given)
    plans.append(order.plan(known[0], given))

    def timed(path: Path, *args: object) -> object:
        start: float = time.perf_counter()
        try:
            return check(path, *args)
        finally:
            seconds[index[path]] = seconds.get(index[path], 0.0) + time.perf_counter() - start

    return checked(given, timed, pool, known, *rest)


def run() -> None:
    """Check, then lay the first round out (see the module docstring)."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument("path")
    _ = parser.add_argument("--workers", type=int, default=16)
    # The order without the edges by a method's name alone (`loose.needs`): the check's findings may
    # then differ, so this says only what those edges cost the order.
    _ = parser.add_argument("--no-method-edges", action="store_true")
    given: argparse.Namespace = parser.parse_args()
    if given.no_method_edges:
        order.loose.needs = lambda *_: set()  # type: ignore[assignment]
    rounds.schedule.checked = first
    _ = main(
        [
            "--jobs=1",
            "--level=suffocate",
            "--all-scopes",
            "--exit-zero",
            "-q",
            "--output-file",
            os.devnull,
            given.path,
        ],
        leaving=True,
    )
    plan: order.Plan = plans[0]
    cost: list[float] = [sum(seconds.get(at, 0.0) for at in files) for files in plan.components]
    # Components come callees first: each one's chain is its own time after its longest callee's.
    chain: list[float] = []
    via: list[int | None] = []
    component: int
    for component, after in enumerate(plan.after):
        longest: int | None = max(after, key=lambda each: chain[each], default=None)
        chain.append(cost[component] + (0.0 if longest is None else chain[longest]))
        via.append(longest)
    end: int = max(range(len(chain)), key=chain.__getitem__)
    print(f"{len(paths)} files, {len(plan.components)} components: {sum(cost):.1f}s in one process")
    print(f"longest chain {chain[end]:.1f}s; its last components:")
    at: int | None = end
    shown: int = 0
    while at is not None and shown < _SHOWN:
        names: str = ", ".join(paths[each].name for each in plan.components[at][:3])
        print(f"  {cost[at]:6.2f}s  {len(plan.components[at]):4} files  {names}")
        at = via[at]
        shown += 1
    # The round on so many workers: a component starts once all it comes after are done.
    waiting: list[int] = [len(after) for after in plan.after]
    followers: list[list[int]] = [[] for _ in plan.components]
    for component, after in enumerate(plan.after):
        for callee in after:
            followers[callee].append(component)
    ready: list[tuple[float, int]] = [(-cost[each], each) for each, count in enumerate(waiting) if not count]
    heapq.heapify(ready)
    running: list[tuple[float, int]] = []
    now: float = 0.0
    while ready or running:
        while ready and len(running) < given.workers:
            _, component = heapq.heappop(ready)
            heapq.heappush(running, (now + cost[component], component))
        now, component = heapq.heappop(running)
        for follower in followers[component]:
            waiting[follower] -= 1
            if not waiting[follower]:
                heapq.heappush(ready, (-cost[follower], follower))
    print(f"on {given.workers} workers: {now:.1f}s")


if __name__ == "__main__":
    run()
