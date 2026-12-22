"""`--jobs` workers (constricter.cli.workers): how each starts, and which files each is given."""

import concurrent.futures
import multiprocessing
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import TYPE_CHECKING, Final, TypeAlias

import pytest

from constricter.cli import collecting, command, workers
from constricter.source.words import UTF8
from tests.cli import loaded

if TYPE_CHECKING:
    from collections.abc import Callable

    from constricter.cli.runs import FileRun
    from constricter.fix.core.known import Outside

    _Check: TypeAlias = Callable[[Path, Outside], FileRun]

_GET_CONTEXT: Final = "get_context"
_PROCESSPOOLEXECUTOR: Final = "ProcessPoolExecutor"

# Each starts `--jobs` workers of its own: one at a time, where the tests run at once (`pytest -n`).
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")
_SPAWN: Final = "spawn"  # the start method whose workers import what they need themselves


def _files(root: Path, count: int) -> list[Path]:
    found: list[Path] = []
    at: int
    for at in range(count):
        path: Path = root / f"m{at}.py"
        _ = path.write_text(f"x{at}: int = {at}\n", encoding=UTF8)
        found.append(path)
    return found


@JOBS
def test_a_worker_starts_with_constricter_imported(tmp_path: Path) -> None:
    """A worker a fork server or a fork starts has constricter imported already; a spawned one doesn't."""
    pool: workers.Workers
    with workers.Workers(_files(tmp_path, 2), 2) as pool:
        found: list[bool] = [each.submit(loaded.imported, command.__name__).result() for each in pool.pools]
    assert found == [multiprocessing.get_start_method() != _SPAWN] * 2


class _Context:
    """A start method's context, as `workers` asks it: how it starts processes, and what to preload."""

    def __init__(self, method: str) -> None:
        """Start processes by `method`."""
        self.method: str = method
        self.preloaded: list[list[str]] = []

    def get_start_method(self) -> str:
        """Say how it starts a process.

        Returns:
          The method.

        """
        return self.method

    def set_forkserver_preload(self, module_names: list[str]) -> None:
        """Note what a fork server is to import."""
        self.preloaded.append(module_names)


@pytest.mark.parametrize(
    ("method", "preloaded"),
    [("forkserver", [[command.__name__]]), ("fork", []), (_SPAWN, [])],
)
def test_only_a_fork_server_is_told_to_preload_constricter(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    method: str,
    preloaded: list[list[str]],
) -> None:
    """A fork server imports constricter for its workers; a fork has it, and a spawned worker imports it."""
    context: _Context = _Context(method)
    monkeypatch.setattr(multiprocessing, _GET_CONTEXT, lambda: context)
    monkeypatch.setattr(concurrent.futures, _PROCESSPOOLEXECUTOR, ThreadPoolExecutor)
    with workers.Workers(_files(tmp_path, 1), 1):
        pass
    assert context.preloaded == preloaded


_LIB: Final = "def base():\n    return 1\n"
_APP: Final = "from lib import base\n\n\ndef use():\n    return base()\n"
_ONE: Final = "from two import second\n\n\ndef first():\n    return second()\n"
_TWO: Final = "from one import first\n\n\ndef second():\n    return 1\n\n\ndef third():\n    return first()\n"
_Asked: TypeAlias = tuple[int, list[str], workers.Again]


def test_a_file_goes_to_a_free_worker_first_and_to_that_one_from_then_on(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """One file at a time, what the longest chain waits on first; a later check is its first worker's.

    In threads here. `big.py` is the largest, `lib.py` has `app.py` waiting on it, and `one.py` and
    `two.py`, which call each other, are checked again by the workers that checked them.
    """
    sources: dict[str, str] = {
        "lib.py": _LIB,
        "app.py": f"{_APP}# {'so more waits on `lib.py` than on the two below ' * 2}\n",
        "big.py": "x: int = 1\n" * 40,
        "small.py": "y: int = 1\n",
        "one.py": _ONE,
        "two.py": _TWO,
    }
    name: str
    source: str
    for name, source in sources.items():
        _ = (tmp_path / name).write_text(source, encoding=UTF8)
    shown: list[str] = ["--show-fixes", "--unsafe-fixes", "--exit-zero", str(tmp_path)]
    assert command.main(["--jobs=1", *shown]) == 0
    serial: tuple[str, str] = capsys.readouterr()
    asked: list[_Asked] = []
    ask: Callable[..., workers.Answering] = workers.Workers.ask

    def logged(
        self: workers.Workers,
        worker: int,
        function: "Callable[[_Check, workers.Asked], list[FileRun | None]]",
        check: "_Check",
        given: workers.Asked,
    ) -> workers.Answering:
        asked.append((worker, [path.name for path, _ in given[0]], given[2]))
        return ask(self, worker, function, check, given)

    monkeypatch.setattr(workers.Workers, "ask", logged)
    monkeypatch.setattr(concurrent.futures, _PROCESSPOOLEXECUTOR, ThreadPoolExecutor)
    monkeypatch.setattr(collecting, "sweep", lambda: None)  # PyPy can't collect in two threads at once
    assert command.main(["--jobs=2", *shown]) == 0
    assert capsys.readouterr() == serial
    assert asked[:2] == [(0, ["big.py"], workers.Again.NO), (1, ["lib.py"], workers.Again.NO)]
    owners: dict[str, set[int]] = {}
    worker: int
    names: list[str]
    for worker, names, _ in asked:
        assert len(names) == 1
        owners.setdefault(names[0], set()).add(worker)
    assert sorted(owners) == sorted(sources)
    assert all(len(each) == 1 for each in owners.values())
    again: list[str] = [names[0] for _, names, how in asked if how is workers.Again.RETURNED]
    assert set(again) == {"one.py", "two.py"}


def test_a_claimed_file_is_its_workers_in_every_round(tmp_path: Path) -> None:
    """`over` asks the same workers about some of the files: each still has the ones it claimed."""
    paths: list[Path] = _files(tmp_path, 3)
    pool: workers.Workers = workers.Workers(paths, 2)
    assert [pool.owner(at) for at in range(3)] == [None, None, None]
    pool.claim(2, 1)
    some: workers.Workers = pool.over([paths[2], paths[0]])
    some.claim(1, 0)
    assert [some.owner(0), some.owner(1)] == [1, 0]
    assert [pool.owner(at) for at in range(3)] == [0, None, 1]
    assert pool.size(0) == paths[0].stat().st_size


def test_workers_start_only_where_a_run_stops_them(tmp_path: Path) -> None:
    """Outside `kept`, nothing would stop them, and the next run would be asked about this one's files."""
    with pytest.raises(RuntimeError, match="kept"):
        _ = workers.started(_files(tmp_path, 1), 1)
    assert not workers.running()
