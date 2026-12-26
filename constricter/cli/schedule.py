"""Checking files in `order.plan`'s order: each after the modules whose unannotated functions it calls.

A component (files calling each other's functions) is checked once all it comes after have settled,
knowing what their functions return; then, while their `return`s change what its files import, its
files are checked again, up to `CYCLE_ROUNDS` times, before it settles; each resumes its last check
(see `checker._resumed`), which is kept till then. With worker processes, a component starts as
soon as it can, rather than in lockstep with the others, each file by whichever worker is free the
first time and by that worker from then on.
"""

import contextlib
import heapq
import pickle
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass, field
from pathlib import Path
from typing import Final, NamedTuple, cast

from constricter.cli import collecting
from constricter.cli.reading import READ_ERRORS, read_text
from constricter.cli.runs import CheckRun, CoverageRun, FileRun, shifted
from constricter.cli.workers import Again, Answering, Asked, File, Telling, Told, Workers, first_done
from constricter.empty import Empty
from constricter.fix.core.known import Hints, Observed, Outside, Returns
from constricter.fix.index import (
    callers,
    linked,
    order,
    project,
)
from constricter.fix.index.across import outside, whole
from constricter.fix.index.modules import Memo
from constricter.rules import checker
from constricter.source import parsed

CYCLE_ROUNDS: Final = 3  # how many times to check again files calling each other's functions
_PY: Final = ".py"  # a module's file: what a check keeps a tree for (not a notebook's)


class Rounds(NamedTuple):
    """How a check stands to the files' earlier ones.

    `merge` joins a file's two rounds' runs (`None`: the later one's stands). `kept`: the last runs
    of those whose text is as it was then, by index: each is checked only if it knows anything else
    from outside now, else that run is its own. `first`: the run's first round, whose kept checks
    no resume will start from are forgotten as soon as that's known (see `_Planned.forgotten`).
    """

    merge: Callable[[FileRun, FileRun], FileRun] | None = None
    kept: Mapping[int, FileRun] = Empty()
    first: bool = False


@dataclass
class _Resumes:
    """The modules a resume may start from, and what each waits on before that's known.

    Those whose open functions a checked file calls (`callers.calling`), each with: `callers`, those
    files, by index (itself among them where it calls its own); `waiting`, the modules not yet
    checked for good of it and them; `at`, its file. `calls`: the modules each one's settling tells.
    """

    callers: dict[str, list[int]] = field(default_factory=dict[str, list[int]])
    waiting: dict[str, set[str]] = field(default_factory=dict[str, set[str]])
    at: dict[str, int] = field(default_factory=dict[str, int])
    calls: dict[str, list[str]] = field(default_factory=dict[str, list[str]])

    @classmethod
    def of(cls, modules: project.Index, plan: order.Plan) -> "_Resumes":
        """Find them among the files `plan` orders: each with its callers, all checked here.

        Returns:
          Them; not one a file this check doesn't have calls (or one of several files of a name).

        """
        at: dict[str, int] = {name: index for index, name in plan.names.items()}
        found: _Resumes = cls()
        name: str
        calling: frozenset[str]
        for name, calling in callers.calling(modules).items():
            if name in at and calling <= at.keys():
                found.at[name] = at[name]
                found.callers[name] = [at[caller] for caller in sorted(calling)]
                found.waiting[name] = {*calling, name}
                caller: str
                for caller in sorted(found.waiting[name]):
                    found.calls.setdefault(caller, []).append(name)
        return found

    def settled(self, names: Sequence[str]) -> list[str]:
        """Note the modules `names` checked for good.

        Returns:
          The modules that waited on them and wait on nothing more: whether they resume is known.

        """
        ready: list[str] = []
        name: str
        for name in names:
            called: str
            for called in self.calls.pop(name, ()):  # each module settles once
                left: set[str] = self.waiting[called]
                left.discard(name)
                if not left:
                    del self.waiting[called]
                    ready.append(called)
        return ready


def forget_kept(path: Path) -> None:
    """Free the tree and check kept for `path`'s text (see `parsed.keep`): no resume will start from it."""
    if path.suffix != _PY:
        return
    kept: parsed.Kept | None = None
    with contextlib.suppress(*READ_ERRORS):
        kept = parsed.take(read_text(path))
    if kept is not None:
        checker.forget(kept[0])


class _Planned:
    """What checking the files in order has found so far, and the index as it grows."""

    def __init__(
        self,
        paths: Sequence[Path],
        modules: project.Index,
        hinted: Mapping[Path, tuple[Hints, ...]],
        rounds: Rounds,
    ) -> None:
        """Plan checking `paths` with `modules` and their hints, after `rounds`."""
        self.paths: Sequence[Path] = paths
        self.hinted: Mapping[Path, tuple[Hints, ...]] = hinted
        self.plan: order.Plan = order.plan(modules, paths)
        self.modules: project.Index = modules._replace(rechecked=self.plan.rechecked())
        self.runs: dict[int, FileRun] = {}
        self.earlier: Rounds = rounds
        self.given: dict[int, Outside] = {}  # what each file was last checked knowing
        self.rounds: list[int] = [0] * len(self.plan.components)
        self.resumes: _Resumes = _Resumes.of(modules, self.plan) if rounds.first else _Resumes()

    def start(self, component: int) -> dict[int, Outside]:
        """Find what the component's files are to be checked knowing, now that it can start.

        Returns:
          Each file's; not a kept one's (see `checked`) that knows what it was last checked knowing.

        """
        given: dict[int, Outside] = self._known(component)
        self.given.update(given)
        return {
            at: known
            for at, known in given.items()
            if at not in self.earlier.kept or _WORKER.given.get(self.paths[at]) != known
        }

    def _known(self, component: int) -> dict[int, Outside]:
        """Find what each of the component's files knows from outside it now (see `outside`).

        Returns:
          Each one's.

        """
        return {
            at: outside(self.modules, self.paths[at], self.hints_of(at))
            for at in self.plan.components[component]
        }

    def hints_of(self, at: int) -> Mapping[Path, tuple[Hints, ...]]:
        """Find file `at`'s hints, at their places in its text as this round's fixes have left it.

        A file in a cycle is checked again within the round, its earlier checks' fixes written: the
        hints were asked on the text before them (see `runs.shifted`).

        Returns:
          What `outside` reads: the round's hints, the file's moved past the lines its checks added.

        """
        run: FileRun | None = self.runs.get(at)  # this round's checks of it, joined (see `runs.merged`)
        path: Path = self.paths[at]
        if not isinstance(run, CheckRun) or not run.rounds or path not in self.hinted:
            return self.hinted
        return {path: tuple(shifted(found, run.rounds) for found in self.hinted[path])}

    def record(self, component: int, found: Mapping[int, FileRun]) -> dict[str, Returns]:
        """Record what a round of the component's files found, and what its functions return.

        Returns:
          What each checked module's functions return now, by its name.

        """
        merge: Callable[[FileRun, FileRun], FileRun] | None = self.earlier.merge
        at: int
        run: FileRun
        for at, run in found.items():
            self.runs[at] = merge(self.runs[at], run) if merge and at in self.runs else run
        returned: dict[str, Returns] = {
            self.plan.names[at]: run.returned
            for at, run in found.items()
            if at in self.plan.names and not isinstance(run, CoverageRun)
        }
        self.modules = linked.with_returned(self.modules, returned)
        self.rounds[component] += 1
        return returned

    def forgotten(self, component: int) -> list[int]:
        """Find the files whose kept check no resume will start from, now the component has settled.

        A module's check is kept for a resume where a checked file calls its open functions
        (`callers.calling`); the resume is for those the calls type a parameter of (`callers.parameters`).
        Once the module and every file calling it are checked, what they pass says: a module none of
        their calls types is forgotten here, its kept tree and check freed, where the rest of the
        round would hold them (`forget_kept`). A cycle's file kept for its rounds alone is forgotten
        as the cycle settles.

        Returns:
          Their indexes in the paths.

        """
        files: list[int] = self.plan.components[component]
        names: list[str] = [self.plan.names[at] for at in files if at in self.plan.names]
        found: list[int] = []
        name: str
        for name in self.resumes.settled(names):
            runs: list[FileRun] = [self.runs[at] for at in self.resumes.callers[name]]
            observed: list[Observed] = [run.calls for run in runs if isinstance(run, CheckRun)]
            if name not in callers.parameters(observed, self.modules):
                found.append(self.resumes.at[name])
        resumed: frozenset[int] = frozenset(self.resumes.at.values())
        if len(files) > 1:
            found.extend(at for at in files if at not in resumed)
        return found

    def settled(self, component: int) -> bool:
        """Check whether the component has no more rounds to run: one file, or `CYCLE_ROUNDS` done.

        Returns:
          Whether it is.

        """
        return len(self.plan.components[component]) == 1 or self.rounds[component] > CYCLE_ROUNDS

    def settle(self, component: int, found: Mapping[int, FileRun]) -> dict[int, Outside]:
        """Record a round (see `record`), and find what to check again, in this process.

        Returns:
          Those of its files to check again, each with what it's to know now; none once it's settled.

        """
        _ = self.record(component, found)
        if self.settled(component):
            return {}
        again: dict[int, Outside] = {
            at: known
            for at, known in self._known(component).items()
            if known.returned != self.given[at].returned
        }
        self.given.update(again)
        return again


def checked(
    paths: Sequence[Path],
    check: Callable[[Path, Outside], FileRun],
    pool: Workers | None,
    known: tuple[project.Index, Mapping[Path, tuple[Hints, ...]]],
    rounds: Rounds,
) -> tuple[list[FileRun], project.Index]:
    """Check `paths` in order (see `order.plan`), in `pool`'s workers or this process.

    `known`: the index and each file's hints; `rounds`: how this check stands to earlier ones.

    Returns:
      What each file found, and the index, with what their functions return.

    """
    # Before the order is planned: the workers take the index while this process plans.
    telling: Telling = [] if pool is None else pool.telling(know, sent(known[0]))
    planned: _Planned = _Planned(paths, known[0], known[1], rounds)
    if pool is None:
        component: int
        for component in range(len(planned.plan.components)):
            _in_process(planned, check, component, planned.start(component))
            at: int
            for at in planned.forgotten(component):
                forget_kept(planned.paths[at])
    else:
        _Pooled(planned, check, pool).run(telling)
    runs: list[FileRun] = [planned.runs.get(at) or planned.earlier.kept[at] for at in range(len(paths))]
    return runs, planned.modules


def _in_process(
    planned: _Planned,
    check: Callable[[Path, Outside], FileRun],
    component: int,
    todo: Mapping[int, Outside],
) -> None:
    """Check a component's files here (`todo`: each with what it's to know), round by round."""
    runs: dict[int, FileRun] = {}
    at: int
    given: Outside
    for at, given in todo.items():
        runs[at] = check(planned.paths[at], given)
        collecting.sweep()
    _WORKER.given.update((planned.paths[at], given) for at, given in todo.items())
    if todo:
        _in_process(planned, check, component, planned.settle(component, runs))


@dataclass
class _Worker:
    """What a worker process knows: the index it was sent, and what each of its files last knew.

    A run checking alone keeps the latter here too: its files' checks, round after round.
    """

    modules: project.Index = field(default_factory=lambda: project.Index({}, []))
    given: dict[Path, Outside] = field(default_factory=dict[Path, Outside])


@dataclass
class _News:
    """What each recorded round's modules return, and how much of it each worker has been told.

    `gone`: the files of each worker whose kept check it's to forget, till it's next asked
    (see `_Planned.forgotten`).
    """

    returned: list[dict[str, Returns]]
    told: list[int]
    gone: list[list[Path]]

    def forgotten(self, worker: int) -> list[Path]:
        """Gather the files a worker is to forget, which it's told now.

        Returns:
          Them.

        """
        found: list[Path] = self.gone[worker]
        self.gone[worker] = []
        return found

    def since(self, worker: int) -> dict[str, Returns]:
        """Gather what a worker hasn't been told yet, which it's told now.

        Returns:
          Each such module's returns, the latest of each.

        """
        news: dict[str, Returns] = {}
        last: int = self.told[worker]
        each: dict[str, Returns]
        for each in self.returned[last:]:
            news.update(each)
        self.told[worker] = len(self.returned)
        return news


_WORKER: Final = _Worker()


def sent(modules: project.Index) -> bytes:
    """Pickle the index for the workers: once, for them all, each then reading it at the same time.

    Returns:
      It, without what it keeps worked out, which each worker works out for itself.

    """
    return pickle.dumps(modules._replace(memo=None), pickle.HIGHEST_PROTOCOL)


def know(index: Told) -> None:
    """Take the index (see `sent`), in a worker process: what it works its files' `Outside` out from.

    And work out what every file asks of it whole (`across.whole`): the worker's first check would,
    a third of a second on the standard library that everything after its file in the order waited
    on, where being told takes none of the round (see `checked`).
    """
    _WORKER.modules = cast("project.Index", pickle.loads(index))._replace(memo=Memo())
    whole(_WORKER.modules)


def rechecking(names: frozenset[str]) -> bytes:
    """Pickle the modules a check may check again (see `order.Plan.rechecked`), for the workers.

    Returns:
      Them, as `recheck` takes them.

    """
    return pickle.dumps(names, pickle.HIGHEST_PROTOCOL)


def recheck(names: Told) -> None:
    """Take the modules a check may check again (see `rechecking`), in a worker process.

    The index it was told (`know`) is the one before the order was planned.
    """
    _WORKER.modules = _WORKER.modules._replace(rechecked=cast("frozenset[str]", pickle.loads(names)))


def forget() -> None:
    """Forget what each file was last checked knowing, as a run starts: its workers are new."""
    _WORKER.given.clear()


def check_asked(check: Callable[[Path, Outside], FileRun], asked: Asked) -> list[FileRun | None]:
    """Check a worker's files, each knowing what the worker's index says of it now.

    Returns:
      What each found; `None` for one left unchecked, knowing what it last did (see `Again`).

    """
    files: Sequence[File]
    returned: Mapping[str, Returns]
    again: Again
    forgotten: Sequence[Path]
    files, returned, again, forgotten = asked
    gone: Path
    for gone in forgotten:
        forget_kept(gone)
    _WORKER.modules = linked.with_returned(_WORKER.modules, returned)
    found: list[FileRun | None] = []
    path: Path
    hints: tuple[Hints, ...]
    for path, hints in files:
        known: Outside = outside(_WORKER.modules, path, {path: hints} if hints else {})
        last: Outside | None = _WORKER.given.get(path)
        if last is not None and (
            (again is Again.RETURNED and known.returned == last.returned)
            or (again is Again.OUTSIDE and known == last)
        ):
            found.append(None)
            continue
        _WORKER.given[path] = known
        found.append(check(path, known))
        collecting.sweep()
    return found


class _Pooled:  # pylint: disable=too-many-instance-attributes
    """Checking files in the workers, in `order.plan`'s order: each component once all it follows settle.

    A file no worker has checked goes to whichever is free, one at a time, those the longest chain
    of components waits on first (`urgency`); from then on it's that worker's (`Workers.owner`),
    which keeps its check for a resume. Each worker has the index, and works out what its files
    know from outside as it reaches them: it's told what the checked modules' functions return
    since it was last asked, and which of its files' kept checks to forget (`_News`).
    """

    def __init__(self, planned: _Planned, check: Callable[[Path, Outside], FileRun], pool: Workers) -> None:
        """Plan the order: what each component waits for, what follows it, and how much waits on it."""
        self.planned: _Planned = planned
        self.check: Callable[[Path, Outside], FileRun] = check
        self.pool: Workers = pool
        self.waiting: list[int] = [len(after) for after in planned.plan.after]  # components still to settle
        self.followers: list[list[int]] = [[] for _ in planned.plan.components]
        component: int
        after: frozenset[int]
        for component, after in enumerate(planned.plan.after):
            callee: int
            for callee in after:
                self.followers[callee].append(component)
        self.left: list[int] = [0] * len(planned.plan.components)  # each component's files being checked
        self.found: dict[int, dict[int, FileRun]] = {}  # what they've found so far
        self.active: dict[Answering, tuple[int, list[int]]] = {}  # each busy worker, and what it's checking
        self.news: _News = _News([], [0] * len(pool.shares), [[] for _ in pool.shares])
        self.free: set[int] = set(range(len(pool.shares)))  # the workers checking nothing
        # Each worker's own files to check, a batch at a time, and those no worker has yet: a heap,
        # the most urgent first.
        self.own: list[list[tuple[int, int, Again]]] = [[] for _ in pool.shares]
        self.ready: list[tuple[int, int]] = []
        # The bytes of each component's longest chain of followers, itself first, a component by
        # its largest file: components come callees first, so a follower is always a later one.
        self.urgency: list[int] = [0] * len(planned.plan.components)
        for component in reversed(range(len(self.urgency))):
            self.urgency[component] = max(pool.size(at) for at in planned.plan.components[component]) + max(
                (self.urgency[follower] for follower in self.followers[component]),
                default=0,
            )

    def run(self, telling: Telling) -> None:
        """Check every file: start what waits for nothing, then whatever each answer lets start.

        `telling`: the workers taking the index as it was before the order was planned (see `know`),
        which they're told the rest of here (`recheck`).
        """
        self.pool.wait(telling)
        self.pool.tell(recheck, rechecking(self.planned.modules.rechecked))
        self.submit(
            [
                at
                for component, count in enumerate(self.waiting)
                if not count
                for at in self.planned.plan.components[component]
            ],
            again=False,
        )
        self._hand_out()
        done: set[Answering]
        for done in iter(self._done, None):
            first: list[int] = []
            again: list[int] = []
            future: Answering
            for future in done:
                worker: int
                files: list[int]
                worker, files = self.active.pop(future)
                self.free.add(worker)
                at: int
                run: FileRun | None
                for at, run in zip(files, future.result(), strict=True):
                    todo: tuple[list[int], bool] = self._answered(at, run)
                    (again if todo[1] else first).extend(todo[0])
            self.submit(first, again=False)
            self.submit(again, again=True)
            self._hand_out()

    def _done(self) -> set[Answering] | None:
        """Wait for a worker's answer.

        Returns:
          Those that have answered; `None` once none is checking anything.

        """
        return first_done(self.active) if self.active else None

    def submit(self, files: Sequence[int], *, again: bool) -> None:
        """Queue `files` (by index) to check: each for its worker, or for any where none has it yet.

        `again`: only those whose imports return something else now. Otherwise a kept file (see
        `checked`) only if it knows anything else from outside now.
        """
        kept: Mapping[int, FileRun] = self.planned.earlier.kept
        at: int
        for at in files:
            component: int = self.planned.plan.of[at]
            self.left[component] += 1
            worker: int | None
            if (worker := self.pool.owner(at)) is None:
                heapq.heappush(self.ready, (-self.urgency[component], at))
            else:
                how: Again = Again.RETURNED if again else Again.OUTSIDE if at in kept else Again.NO
                heapq.heappush(self.own[worker], (-self.urgency[component], at, how))

    def _hand_out(self) -> None:
        """Ask each free worker for its next files: its own next batch, else the most urgent file none has."""
        paths: Sequence[Path] = self.planned.paths
        worker: int
        for worker in sorted(self.free):
            each: list[int]
            how: Again
            if self.own[worker]:
                at: int
                _, at, how = heapq.heappop(self.own[worker])
                each = [at]
            elif self.ready:
                each, how = [heapq.heappop(self.ready)[1]], Again.NO
                self.pool.claim(each[0], worker)
            else:
                continue
            self.free.discard(worker)
            given: list[File] = [(paths[at], self.planned.hints_of(at).get(paths[at], ())) for at in each]
            asked: Asked = (given, self.news.since(worker), how, self.news.forgotten(worker))
            self.active[self.pool.ask(worker, check_asked, self.check, asked)] = (worker, each)

    def _answered(self, at: int, run: FileRun | None) -> tuple[list[int], bool]:
        """Record what file `at` found (`None`: left unchecked); its component's round done, settle it.

        Returns:
          The files to check next, and whether again (the component's, where their imports return
          anew) or for the first time (those of the components it let start).

        """
        component: int = self.planned.plan.of[at]
        if run is not None:
            self.found.setdefault(component, {})[at] = run
        self.left[component] -= 1
        if self.left[component]:
            return [], False
        found: dict[int, FileRun]
        # None found: every file's imports return what they did, and the component's settled.
        if found := self.found.pop(component, {}):
            self.news.returned.append(self.planned.record(component, found))
            if not self.planned.settled(component):
                return list(self.planned.plan.components[component]), True
        gone: int
        for gone in self.planned.forgotten(component):
            self.news.gone[self.pool.owners[self.planned.paths[gone]]].append(self.planned.paths[gone])
        started: list[int] = []
        follower: int
        for follower in self.followers[component]:
            self.waiting[follower] -= 1
            if not self.waiting[follower]:
                started.extend(self.planned.plan.components[follower])
        return started, False
