"""The runner's sizing: what a step is given, and its queue for the machine (`sizing.Slots`)."""

import math
import threading
import time
from pathlib import Path
from typing import IO, Final

import pytest

from constricter.cli.lsp import hints
from constricter.source.words import UTF8
from tests.corpus import catalog, hinted_memory, pipeline, planning, sizing
from tests.corpus.pipeline import FIX_UNSAFE, INFER_TRACE, INFER_UNION
from tests.corpus.run_config import Run, parse
from tests.corpus.trees import Tree

_BESIDE: Final = "_BESIDE"

_BIG: Final = "big"
_CELERY: Final = "celery"
_DASK: Final = "dask"
_INFER_BASEDPYRIGHT: Final = "infer-basedpyright"
_INFER_MYPY: Final = "infer-mypy"
_INFER_TY: Final = "infer-ty"
_PATIENCE: Final = "_PATIENCE"
_TESTS_INFER_UNION: Final = "tests-infer-union"
_TESTS_UNION: Final = "tests-union"

_RUNNING: Final = "running big: 2 CPUs"  # in the queue's report
_KEPT: Final = "what's free is kept for"


def _waiting(slots: sizing.Slots, count: int) -> bool:
    """Wait for `count` steps to be waiting for `slots`, 5 seconds at most.

    Returns:
      Whether they are.

    """
    for _ in range(500):
        if len(slots.waiting) >= count:
            return True
        time.sleep(0.01)
    return False


def _started(
    slots: sizing.Slots,
    wanted: sizing.Wanted,
    locks: tuple[threading.Lock, ...],
    into: list[str],
) -> None:
    held: int = slots.take(wanted, locks)
    into.append(f"{wanted.lasting:g}")
    slots.give(held, 0, locks)


def _ranked(slots: sizing.Slots, wanted: sizing.Wanted, rank: float, into: list[str]) -> None:
    held: int = slots.take(wanted, (), f"{wanted.lasting:g}", rank)
    into.append(f"{wanted.lasting:g}")
    slots.give(held, 0, (), f"{wanted.lasting:g}")


def test_a_step_held_back_holds_back_none_after_it(monkeypatch: pytest.MonkeyPatch) -> None:
    """A long one kept waiting for one past its patience doesn't keep a brief one from starting."""
    monkeypatch.setattr(sizing, _PATIENCE, 0.0)
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 0))
    started: list[str] = []
    waits: list[sizing.Wanted] = [
        sizing.Wanted(3, 0, 3.0),  # doesn't fit: what's free is kept for it
        sizing.Wanted(1, 0, 2.0, seconds=600.0),  # lasts longer, fits, but is kept waiting
        sizing.Wanted(1, 0, 1.0, seconds=20.0),  # brief: starts
    ]
    threads: list[threading.Thread] = []
    count: int
    wanted: sizing.Wanted
    for count, wanted in enumerate(waits, 1):
        threads.append(threading.Thread(target=_started, args=(slots, wanted, (), started), daemon=True))
        threads[-1].start()
        assert _waiting(slots, count) or started
    threads[-1].join(5)
    assert started == ["1"]
    slots.give(held)
    each: threading.Thread
    for each in threads:
        each.join()
    assert sorted(started) == ["1", "2", "3"]


def test_a_step_going_before_a_kept_one_isnt_kept_for_it(monkeypatch: pytest.MonkeyPatch) -> None:
    """Past its patience, one ranked after a small long step that fits doesn't hold it back."""
    monkeypatch.setattr(sizing, _PATIENCE, 0.0)
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 0))
    started: list[str] = []
    waits: list[tuple[sizing.Wanted, float]] = [
        (sizing.Wanted(3, 0, 3.0), 2.0),  # doesn't fit: what's free is kept for it from those after it
        (sizing.Wanted(1, 0, 2.0, seconds=600.0), 1.0),  # planned first: starts
        (sizing.Wanted(1, 0, 4.0, seconds=600.0), math.inf),  # lasts longer, but isn't planned: kept
    ]
    threads: list[threading.Thread] = []
    count: int
    wanted: sizing.Wanted
    rank: float
    for count, (wanted, rank) in enumerate(waits, 1):
        threads.append(threading.Thread(target=_ranked, args=(slots, wanted, rank, started), daemon=True))
        threads[-1].start()
        assert _waiting(slots, count) or started
    threads[1].join(5)
    threads[2].join(0.3)
    assert started == ["2"]
    slots.give(held)
    each: threading.Thread
    for each in threads:
        each.join()
    assert sorted(started) == ["2", "3", "4"]


def test_of_steps_no_run_measured_the_one_with_more_behind_it_starts_first() -> None:
    """Both lasting 0 and unranked: the one more of its corpus's steps wait for goes first."""
    slots: sizing.Slots = sizing.Slots(2, 10)
    held: int = slots.take(sizing.Wanted(2, 0))
    started: list[str] = []

    def take(name: str, after: int) -> None:
        got: int = slots.take(sizing.Wanted(2, 0), (), name, math.inf, after)
        started.append(name)
        slots.give(got, 0, (), name)

    threads: list[threading.Thread] = []
    count: int
    name: str
    after: int
    for count, (name, after) in enumerate((("few", 1), ("many", 9)), 1):
        threads.append(threading.Thread(target=take, args=(name, after), daemon=True))
        threads[-1].start()
        assert _waiting(slots, count)
    slots.give(held)
    each: threading.Thread
    for each in threads:
        each.join()
    assert started == ["many", "few"]


def test_a_steps_count_behind_it_follows_its_waits_and_its_locks() -> None:
    """The longest line waiting for it, itself counted, and the others taking a lock it takes."""
    needs: dict[str, frozenset[str]] = {
        "traced": frozenset({"fix"}),
        "tests-a": frozenset({"traced"}),
        "tests-b": frozenset({"fix"}),
        "tests": frozenset({"tests-a", "tests-b"}),
    }
    names: list[str] = ["fix", "census", "traced", "tests-a", "tests-b", "tests"]
    run0: frozenset[str] = frozenset({"run0"})
    locks: dict[str, frozenset[str]] = {"tests-a": run0, "tests-b": run0, "tests": run0}
    counted: dict[str, int] = planning.behind(names, needs, lambda name: locks.get(name, frozenset()))
    # `tests`: itself and the two sharing `run0`; `tests-a`: itself, `tests`'s 3, and its two sharers.
    assert counted == {"fix": 8, "census": 1, "traced": 7, "tests-a": 6, "tests-b": 6, "tests": 3}


def test_a_port_is_taken_as_its_step_starts() -> None:
    """Not held while it waits: another step goes on meanwhile, and one wanting the port waits for it."""
    slots: sizing.Slots = sizing.Slots(4, 10)
    port: threading.Lock = threading.Lock()
    held: int = slots.take(sizing.Wanted(1, 0), (port,))
    started: list[str] = []
    second: threading.Thread = threading.Thread(
        target=_started,
        args=(slots, sizing.Wanted(1, 0, 2.0), (port,), started),
        daemon=True,
    )
    second.start()
    assert _waiting(slots, 1)
    _started(slots, sizing.Wanted(1, 0, 1.0), (), started)
    assert started == ["1"]
    slots.give(held, 0, (port,))
    second.join(5)
    assert started == ["1", "2"]
    assert not port.locked()


def test_a_step_that_ends_before_a_kept_one_could_start_starts(monkeypatch: pytest.MonkeyPatch) -> None:
    """Beside one past its patience, a step ending before what's running frees enough for it; no longer."""
    monkeypatch.setattr(sizing, _PATIENCE, 0.0)
    monkeypatch.setattr(sizing, _BESIDE, 0.0)
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 0, seconds=600.0), (), _BIG)
    started: list[str] = []
    waits: list[sizing.Wanted] = [
        sizing.Wanted(3, 0, 3.0),  # waits for `big`, which ends in 600s
        sizing.Wanted(1, 0, 2.0, seconds=900.0),  # would end after it: kept waiting
        sizing.Wanted(1, 0, 1.0, seconds=60.0),  # ends before it: starts
    ]
    threads: list[threading.Thread] = []
    count: int
    wanted: sizing.Wanted
    for count, wanted in enumerate(waits, 1):
        threads.append(threading.Thread(target=_started, args=(slots, wanted, (), started), daemon=True))
        threads[-1].start()
        assert _waiting(slots, count) or started
    threads[-1].join(5)
    assert started == ["1"]
    report: str = "\n".join(slots.report())
    assert _RUNNING in report
    assert _KEPT in report
    slots.give(held, 0, (), _BIG)
    each: threading.Thread
    for each in threads:
        each.join()
    assert sorted(started) == ["1", "2", "3"]


def test_a_suite_traced_by_its_script_is_one_process(tmp_path: Path) -> None:
    """Its tests' workers aren't kept for it: it's given what any other step is."""
    celery: catalog.Entry = catalog.load().entries[_CELERY]
    assert celery.suite is not None
    suite: catalog.Suite = celery.suite._replace(script=("runtests.py",))
    plan: sizing.Plan = sizing.Plan(parse({"run": {"jobs": 2}}), 8, 64 * sizing.GIB, {})
    tree: Tree = Tree(_CELERY, "1", tmp_path, tmp_path, suite=suite)
    assert plan.wanted(tree, pipeline.TRACED) == sizing.Wanted(2, sizing.GIB * 3 // 10)


def test_an_unmeasured_part_takes_its_kinds_largest_measured_one(tmp_path: Path) -> None:
    """Not the whole step's record, which holds little more than reading its parts'."""
    entry: catalog.Entry = catalog.load().entries[_CELERY]
    assert entry.suite is not None
    tree: Tree = Tree(_CELERY, "1", tmp_path, tmp_path, suite=entry.suite)
    released: sizing.Before = sizing.Before(5.0, 300.0, 6 * sizing.GIB, 8)
    reading: sizing.Before = sizing.Before(0.5, 0.2, sizing.GIB // 32, 8)
    plan: sizing.Plan = sizing.Plan(
        parse({}),
        16,
        64 * sizing.GIB,
        {("celery", "tests"): reading, ("celery", "tests-released"): released},
    )
    measured: sizing.Plan = plan._replace(before={("celery", "tests-union"): released})
    union: sizing.Wanted = plan.wanted(tree, _TESTS_INFER_UNION)
    assert (union.cpus, union.memory) == (
        measured.wanted(tree, _TESTS_UNION).cpus,
        measured.wanted(tree, _TESTS_UNION).memory,
    )
    assert union.cpus > 1


def test_an_unmeasured_union_takes_its_largest_checkers_memory(tmp_path: Path) -> None:
    """Its checkers asked in turn: the largest one's memory, the most CPUs any kept busy."""
    tree: Tree = Tree(_DASK, "1", tmp_path, tmp_path)
    run: Run = parse({"steps": {"infer-with": ["basedpyright", "ty", "pyrefly"]}})
    checkers: dict[tuple[str, str], sizing.Before] = {
        ("dask", "infer-basedpyright"): sizing.Before(4.0, 120.0, 10 * sizing.GIB),
        ("dask", "infer-ty"): sizing.Before(3.0, 60.0, 4 * sizing.GIB),
        ("dask", "infer-pyrefly"): sizing.Before(2.0, 90.0, 9 * sizing.GIB),
    }
    plan: sizing.Plan = sizing.Plan(run, 16, 64 * sizing.GIB, checkers)
    measured: sizing.Plan = plan._replace(
        before={("dask", "infer-union"): sizing.Before(4.0, 270.0, 10 * sizing.GIB)},
    )
    union: sizing.Wanted = plan.wanted(tree, INFER_UNION)
    assert (union.cpus, union.memory) == (
        measured.wanted(tree, INFER_UNION).cpus,
        measured.wanted(tree, INFER_UNION).memory,
    )
    unmeasured: sizing.Plan = plan._replace(before={})
    # None measured: its largest checker's servers (basedpyright's, a whole program each).
    assert (
        unmeasured.wanted(tree, INFER_UNION).memory
        == unmeasured.wanted(tree, _INFER_BASEDPYRIGHT).memory
        > unmeasured.wanted(tree, _INFER_TY).memory
    )


def test_an_unmeasured_check_or_fix_holds_a_share_of_its_corpus(tmp_path: Path) -> None:
    """A base and the corpus's Python bytes' share, whatever the run's `jobs`: a fix's more than a check's."""
    file: IO[str]
    with (tmp_path / "big.py").open("w", encoding=UTF8) as file:
        _ = file.truncate(10 << 20)
    tree: Tree = Tree(_DASK, "1", tmp_path, tmp_path)
    plan: sizing.Plan = sizing.Plan(parse({"run": {"jobs": 16}}), 16, 64 * sizing.GIB, {})
    base: int = sizing.GIB * 3 // 10
    assert plan.wanted(tree, pipeline.CHECK).memory == base + 250 * (10 << 20)
    assert plan.wanted(tree, FIX_UNSAFE).memory == base + 450 * (10 << 20)


def test_an_unmeasured_hinted_step_holds_its_fitted_estimate(tmp_path: Path) -> None:
    """For the corpus's files, a server a CPU, and what they import from its environment, a margin over."""
    source: Path = tmp_path / "pkg"
    source.mkdir()
    file: IO[str]
    with (source / "big.py").open("w", encoding=UTF8) as file:
        _ = file.write("import numpy\nfrom os import path\nfrom . import pkg\nimport pkg\n")
        _ = file.truncate(20 << 20)
    # Bytes, as written: text would gain a carriage return a line on Windows.
    site: Path = tmp_path / ".venv" / "lib" / "python3.14" / "site-packages"
    (site / "numpy").mkdir(parents=True)
    (site / "numpy-stubs").mkdir()
    _ = (site / "numpy" / "core.py").write_bytes(b"x = 1\n" * 1000)  # its stub's read instead
    _ = (site / "numpy" / "core.pyi").write_bytes(b"x: int\n")
    _ = (site / "numpy" / "_lib.py").write_bytes(b"y = 2\n")
    _ = (site / "numpy-stubs" / "__init__.pyi").write_bytes(b"z: int\n")
    _ = (site / "os.py").write_bytes(b"unread\n")  # the standard library's
    _ = (site / "pkg.py").write_bytes(b"unread\n")  # the tree's own
    imported: int = len(b"x: int\n") + len(b"y = 2\n") + len(b"z: int\n")
    # A Windows venv's packages are under `Lib`, with no version.
    windows: Path = tmp_path / "windows"
    (windows / "Lib" / "site-packages" / "numpy-stubs").mkdir(parents=True)
    _ = (windows / "Lib" / "site-packages" / "numpy-stubs" / "__init__.pyi").write_bytes(b"z: int\n")
    assert hinted_memory.imported(source, windows) == len(b"z: int\n")
    tree: Tree = Tree(_DASK, "1", source, source, environment=tmp_path / ".venv")
    run: Run = parse({"steps": {"infer-with": ["basedpyright", "ty"]}})
    plan: sizing.Plan = sizing.Plan(run, 16, 64 * sizing.GIB, {})
    size: int = 20 << 20
    # basedpyright's servers each hold the whole program, two of them on two CPUs; ty's share the files.
    whole: int = sizing.GIB * 157 // 100 + 225 * size * 2 + 47 * imported
    shared: int = sizing.GIB * 63 // 100 + 422 * size + 23 * imported
    assert plan.wanted(tree, _INFER_BASEDPYRIGHT).memory == int(whole * 1.25)
    assert plan.wanted(tree, _INFER_TY).memory == int(shared * 1.25)
    # The corpus's check isn't added: the estimate is the whole step's, its constricter's too.
    checked: sizing.Plan = plan._replace(before={("dask", "check"): sizing.Before(2.0, 30.0, 3 * sizing.GIB)})
    assert checked.wanted(tree, _INFER_TY).memory == int(shared * 1.25)
    # With no environment, its files alone; a step asking no checker holds the third it held before.
    bare: Tree = tree._replace(environment=None)
    assert plan.wanted(bare, _INFER_TY).memory == int((sizing.GIB * 63 // 100 + 422 * size) * 1.25)
    assert plan.wanted(tree, INFER_TRACE).memory == plan.memory // 3


def test_a_hinted_step_starts_with_as_few_cpus_as_hold_one_server_of_each_checker(tmp_path: Path) -> None:
    """Its servers then have that share of `hints.MEMORY` in whole servers; with all it wants, the default."""
    file: IO[str]
    with (tmp_path / "big.py").open("w", encoding=UTF8) as file:
        _ = file.truncate(20 << 20)
    # basedpyright's one server: 0.6 GB and 130 bytes a byte, 3.1 GiB
    one: int = (600 << 20) + 130 * (20 << 20)
    tree: Tree = Tree(_DASK, "1", tmp_path, tmp_path)
    run: Run = parse({"steps": {"infer-with": ["basedpyright", "ty"]}})
    before: dict[tuple[str, str], sizing.Before] = {
        ("dask", "infer-basedpyright"): sizing.Before(4.0, 120.0, 5 * sizing.GIB),
        ("dask", "infer-ty"): sizing.Before(4.0, 60.0, 4 * sizing.GIB),
    }
    plan: sizing.Plan = sizing.Plan(run, 16, 64 * sizing.GIB, before)
    hinted: sizing.Wanted = plan.wanted(tree, _INFER_BASEDPYRIGHT)
    assert (hinted.cpus, hinted.least, hinted.servers, hinted.server) == (4, 2, hints.MEMORY, one)
    # Half of 8 GiB holds one server, a CPU left idle: the two the CPUs and the default hold, then.
    assert (hinted.hinted(2), hinted.hinted(3), hinted.hinted(4)) == (2 * one, 2 * one, 0)
    # One that held more than that in its last run has what it held, within the default.
    held: list[sizing.Wanted] = [
        plan._replace(
            before={("dask", "infer-basedpyright"): sizing.Before(4.0, 120.0, memory * sizing.GIB)},
        ).wanted(tree, _INFER_BASEDPYRIGHT)
        for memory in (7, 10)
    ]
    assert [each.hinted(2) for each in held] == [7 * sizing.GIB, hints.MEMORY]
    assert [each.hinted(4) for each in held] == [0, 0]
    assert plan.wanted(tree, _INFER_TY).least == 1  # its servers share the files: 1.2 GiB for one
    assert plan.wanted(tree, _INFER_TY).hinted(2) == hints.MEMORY // 2  # its share, over two servers
    assert plan.wanted(tree, INFER_UNION).least == hinted.least  # its largest checker's one server
    assert (plan.wanted(tree, FIX_UNSAFE).least, plan.wanted(tree, FIX_UNSAFE).hinted(1)) == (0, 0)
    slots: sizing.Slots = sizing.Slots(4, 16 * sizing.GIB)
    _ = slots.take(sizing.Wanted(2, 0))
    assert slots.take(hinted) == hinted.least  # what's free, sooner than all it wants
    # One whose last run was long waits for all it wants: started short, it would keep that to its end.
    long: sizing.Plan = plan._replace(
        before={("dask", "infer-basedpyright"): sizing.Before(4.0, 1068.0, 5 * sizing.GIB)},
    )
    waits: sizing.Wanted = long.wanted(tree, _INFER_BASEDPYRIGHT)
    assert (waits.cpus, waits.least, waits.servers, waits.hinted(1)) == (4, 0, 0, 0)
    # mypy has no server: its one run holds its memory on any CPUs, so its step starts with all of it.
    alone: sizing.Plan = plan._replace(
        run=parse({"steps": {"infer-with": ["basedpyright", "mypy"]}}),
        before={**before, ("dask", _INFER_MYPY): sizing.Before(1.2, 60.0, 2 * sizing.GIB)},
    )
    whole: sizing.Wanted = alone.wanted(tree, _INFER_MYPY)
    assert (whole.cpus, whole.least, whole.servers, whole.memory) == (2, 0, 0, int(2 * sizing.GIB * 1.25))
    assert alone.wanted(tree, INFER_UNION).least == hinted.least  # the union's by its servers, as before
