"""Worker processes for `--jobs`: each indexes its own share of the files, then checks it."""

import contextlib
import copy
import enum
import gc
import importlib
import mmap
import tempfile
from collections.abc import Callable, Collection, Generator, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING, BinaryIO, Final, Self, TypeAlias, cast

from constricter.cli import collecting
from constricter.cli.paths import shares, size
from constricter.cli.runs import FileRun
from constricter.fix.core.known import Hints, Outside, Returns
from constricter.fix.index import project
from constricter.source import parsed

if TYPE_CHECKING:  # slow to import, and only needed for many files
    from concurrent.futures import Future, ProcessPoolExecutor
    from multiprocessing.context import BaseContext

_BINARY: Final = "rb"
_PREFIX: Final = "constricter-"
# A worker's answers, one per file of its share: what it read (to index), and what it found.
_Reading: TypeAlias = "Future[list[project.Module | None]]"
_FIRST_COMPLETED: Final = "FIRST_COMPLETED"  # `concurrent.futures.FIRST_COMPLETED`
_Check: TypeAlias = Callable[[Path, Outside], FileRun]
File: TypeAlias = tuple[Path, tuple[Hints, ...]]


class Again(enum.Enum):
    """Which of a worker's files asked about again it checks: those whose last check knew otherwise."""

    NO = "no"  # each, whatever it was last checked knowing
    RETURNED = "returned"  # each whose imports return something else now
    OUTSIDE = "outside"  # each that knows anything else from outside now (its text as it was)


# A worker's files to check: each with its hints; what checked modules' functions return since it
# was last told; which of them it checks; and the files of its whose kept check no resume will
# start from since it was last told, to forget (see `schedule.forget`).
Asked: TypeAlias = tuple[Sequence[File], Mapping[str, Returns], Again, Sequence[Path]]
Answering: TypeAlias = "Future[list[FileRun | None]]"  # a worker's answer for the files it was asked
_Wait: TypeAlias = Callable[..., tuple[set[object], set[object]]]  # `concurrent.futures.wait`: done, and not
_FORKSERVER: Final = "forkserver"  # Python 3.14's start method on Linux
_PRELOADED: Final = ["constricter.cli.command"]  # what a fork server imports before forking a worker
_TOLD: Final = "told.pickle"  # in the workers' directory: what they're all told, once (see `Workers.tell`)
Told: TypeAlias = bytes | mmap.mmap  # what `Workers.tell` gives each worker: a file's contents, mapped
Telling: TypeAlias = "list[Future[None]]"  # the workers being told (see `Workers.telling`), one each


class Workers:
    """Worker processes, each indexing its own share of the files, then checking those it's given.

    A file's first check is any worker's (see `claim`), and every later one that worker's: the
    checks it keeps for a resume (`parsed.keep`), within its part of the budget, are its files',
    and sharing the files out anew for each round (a pool's way) would start them over.
    """

    def __init__(self, paths: Sequence[Path], jobs: int) -> None:
        """Share `paths` out among up to `jobs` workers (see `paths.shares`), to index."""
        self.paths: Sequence[Path] = paths
        self.shares: list[list[int]] = shares(paths, jobs)
        self.owners: dict[Path, int] = {}  # the worker that checked each file, a run's rounds through
        self.stack: contextlib.ExitStack = contextlib.ExitStack()
        self.pools: list[ProcessPoolExecutor] = []  # started by `__enter__`
        self.told: Path = Path()  # in a directory of their own, made by `__enter__`

    def __enter__(self) -> Self:
        """Start the workers, one process each, each with its part of the budget.

        Returns:
          Them.

        """
        _preload()
        # Before the pools: they stop first, as the stack unwinds, and the directory goes after.
        self.told = Path(self.stack.enter_context(tempfile.TemporaryDirectory(prefix=_PREFIX))) / _TOLD
        self.pools = [
            self.stack.enter_context(
                cast(
                    "type[ProcessPoolExecutor]",
                    importlib.import_module("concurrent.futures").ProcessPoolExecutor,
                )(
                    max_workers=1,
                    initializer=_started,
                    initargs=(len(self.shares),),
                ),
            )
            for _ in self.shares
        ]
        return self

    def __exit__(self, *_details: object) -> None:
        """Stop the workers."""
        self.stack.close()

    def over(self, paths: Sequence[Path]) -> Self:
        """Ask these workers about `paths` alone, some of their files: each has what it had of them.

        Returns:
          Them, each with its share of `paths`.

        """
        place: dict[Path, int] = {path: at for at, path in enumerate(paths)}
        some: Self = copy.copy(self)
        some.paths = paths
        some.shares = [
            [place[self.paths[at]] for at in share if self.paths[at] in place] for share in self.shares
        ]
        return some

    def index(self) -> project.Index:
        """Index every file, each worker its share.

        Returns:
          The index, as one process would build it.

        """
        return project.indexed(self.read())

    def read(self) -> list[project.Module | None]:
        """Read every file, each worker its share (see `project.read`).

        Returns:
          Each file's module, in their order, as one process reads them.

        """
        read: list[_Reading] = [
            pool.submit(_read_share, [self.paths[at] for at in share])
            for pool, share in zip(self.pools, self.shares, strict=True)
        ]
        found: dict[int, project.Module | None] = {}
        share: list[int]
        future: _Reading
        for share, future in zip(self.shares, read, strict=True):
            found.update(zip(share, future.result(), strict=True))
        return [found[at] for at in range(len(self.paths))]

    def tell(self, function: Callable[[Told], None], told: bytes) -> None:
        """Run `function(told)` in every worker, and wait for them all: what each is to know from then on."""
        self.wait(self.telling(function, told))

    def telling(self, function: Callable[[Told], None], told: bytes) -> Telling:
        """Start `function(told)` in every worker, which `wait` waits for: this process goes on meanwhile.

        `told` is written once, to a file each worker maps (`_mapped`): a pool would pickle it again
        on its way down each worker's pipe, every copy held at once. So one telling at a time.

        Returns:
          What each worker is doing.

        """
        _ = self.told.write_bytes(told)
        return [pool.submit(_mapped, function, self.told) for pool in self.pools]

    @staticmethod
    def wait(telling: Telling) -> None:
        """Wait for every worker to have run what `telling` started."""
        each: Future[None]
        for each in telling:
            each.result()

    def ask(
        self,
        worker: int,
        function: Callable[[_Check, Asked], list[FileRun | None]],
        check: _Check,
        asked: Asked,
    ) -> Answering:
        """Start `function(check, asked)` in one worker: its files to check, and what it's to know for them.

        Returns:
          The answer it will give.

        """
        return self.pools[worker].submit(function, check, asked)

    def owner(self, at: int) -> int | None:
        """Find the worker that has checked the file at `at` (an index in the paths), in any round.

        Returns:
          Its index; `None` for a file none has checked yet, which any may.

        """
        return self.owners.get(self.paths[at])

    def claim(self, at: int, worker: int) -> None:
        """Make the file at `at` this worker's from now on: it's about to check it first."""
        self.owners[self.paths[at]] = worker

    def size(self, at: int) -> int:
        """Size the file at `at`, as `paths.shares` does: what its check's time goes by.

        Returns:
          Its bytes.

        """
        return size(self.paths[at])


@dataclass
class _Kept:
    """A run's workers, started for its first round and asked again in each later one."""

    stack: contextlib.ExitStack | None = None
    workers: Workers | None = None


_KEPT: Final = _Kept()


@contextlib.contextmanager
def kept() -> Generator[None]:
    """Keep the workers `started` starts until the block ends: a run's rounds share them.

    A file's second check is then by the process that has its tree and how its first check ended,
    where new processes would parse it and check it whole.
    """
    stack: contextlib.ExitStack
    with contextlib.ExitStack() as stack:
        _KEPT.stack = stack
        try:
            yield
        finally:
            _KEPT.stack = _KEPT.workers = None


def running() -> bool:
    """Check whether the run's workers (see `kept`) have started: its later rounds are theirs to check.

    Returns:
      Whether they have.

    """
    return _KEPT.workers is not None


def started(paths: Sequence[Path], jobs: int) -> Workers:
    """Start workers for `paths`, or ask the run's (see `kept`) about these of their files.

    Returns:
      The workers.

    Raises:
      RuntimeError: Outside `kept`, which would neither stop them nor forget them for the next run.

    """
    if _KEPT.stack is None:
        message: str = "workers start only inside `kept()`, which stops them"
        raise RuntimeError(message)
    if _KEPT.workers is not None:
        return _KEPT.workers.over(paths)
    _KEPT.workers = _KEPT.stack.enter_context(Workers(paths, jobs))
    return _KEPT.workers


def first_done(pending: Collection[Answering]) -> set[Answering]:
    """Wait for any of `pending` to finish.

    Returns:
      Those that have.

    """
    wait: _Wait = cast("_Wait", importlib.import_module("concurrent.futures").wait)
    return cast("set[Answering]", wait(pending, return_when=_FIRST_COMPLETED)[0])


def _preload() -> None:
    """Have a fork server import constricter, its tables read, before it forks a worker.

    Its own default imports a script's `__main__` alone: under `python -m constricter` each worker
    would import constricter itself as it starts. Once the server runs, this changes nothing; a
    forked worker has the parent's imports, and a spawned one imports its own whatever this says.
    """
    get_context: Callable[[], BaseContext] = cast(
        "Callable[[], BaseContext]",
        importlib.import_module("multiprocessing").get_context,
    )
    context: BaseContext = get_context()
    if context.get_start_method() == _FORKSERVER:
        context.set_forkserver_preload(_PRELOADED)


def _mapped(function: Callable[[Told], None], told: Path) -> None:
    """Run `function` on the contents of the file `told`, mapped, in a worker (see `Workers.tell`).

    What it's told is then frozen, as what it indexed is (`collecting.indexed`): the collection
    after its next file looked through all of it, an eighth of a second for the standard
    library's index, before that file's answer.
    """
    file: BinaryIO
    mapped: mmap.mmap
    with told.open(_BINARY) as file, mmap.mmap(file.fileno(), 0, access=mmap.ACCESS_READ) as mapped:
        function(mapped)
    collecting.indexed()


def _started(processes: int) -> None:
    """Start a worker: its share of the kept trees' budget, and the collector off (see `collecting`)."""
    parsed.budget(processes)
    gc.disable()


def _read_share(paths: Sequence[Path]) -> list[project.Module | None]:
    """Index a worker's share of the files (see `project.read`).

    Returns:
      Each file's module, or `None`.

    """
    found: list[project.Module | None] = [project.read(path) for path in paths]
    collecting.indexed()
    return found
