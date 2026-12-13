"""The corpus runner's own parts that need no corpus: its run file, and how it runs and sizes its steps."""

import getpass
import json
import os
import shutil
import threading
import time
import tomllib
from datetime import UTC, datetime
from pathlib import Path
from types import SimpleNamespace
from typing import Final, cast

import pytest

from constricter import Level, recording
from constricter.source.words import UTF8
from tests.corpus import __main__ as runner
from tests.corpus import catalog, corpus_suite, launch, pipeline, resume, scopes, sizing, suite_steps, trees
from tests.corpus.catalog import PYTEST, Suite
from tests.corpus.pipeline import FIX_UNSAFE, INFER_TRACE, TESTS_RELEASED, Record, Store
from tests.corpus.recorded import SHARE, USED
from tests.corpus.run_config import CERTAIN, CSV, DEV, FACTS, LIKELY, Run, Steps, outside, parse, read_command
from tests.corpus.trees import Tree

_CHECKERS: Final = "checkers"
_FIXED: Final = "fixed"
_FORMAT_JSON: Final = "--format=json"
_INFER_FRESH: Final = "infer-fresh"
_NO_GITIGNORE_OPTION: Final = "--no-gitignore"
_PARSER: Final = "parser"
_PATCH_SUFFIX: Final = ".patch"
_SYSTEMD_RUN: Final = "systemd-run"

_ASCII: Final = "ascii"
_AVAILABLE: Final = "available"
_CGROUPS: Final = "_CGROUPS"
_CONSTRICTER_SOURCE_PARSED_MEMORY: Final = "constricter.source.parsed.memory"
_FOUND: Final = "found"
_GIT: Final = "_git"
_OPTIONS_2: Final = "OPTIONS"
_OS_CPU_COUNT: Final = "os.cpu_count"
_PATIENCE: Final = "_PATIENCE"
_PROC: Final = "_PROC"
_RESET: Final = "reset"
_STEP: Final = "step"
_WHICH: Final = "which"

_APP_SLICE_TERMINAL_SCOPE: Final = "app.slice/terminal.scope"
_CELERY: Final = "celery"
_COMPLETED: Final = "_completed"
_INFER_TY: Final = "infer-ty"
_LINUX: Final = "linux"
_OPTIONS: Final = "options"
_OUTPUT_OPTION: Final = "--output"
_PANDAS: Final = "pandas"
_RC_DEV: Final = "rc+dev"
_RUN: Final = "run"
_SHUTIL_WHICH: Final = "shutil.which"
_SUBPROCESS_RUN: Final = "subprocess.run"
_SYS_PLATFORM: Final = "sys.platform"
_TAKEN: Final = "taken"
_TESTS_FIX_CERTAIN: Final = "tests-fix-certain"
_WORKERS: Final = "workers"

_SLICED: Final = "--slice=constricter-corpus.slice"  # `systemd-run`'s, for a run with a share
_SET: Final = "set-property"  # `systemctl`'s, setting the slice's limits
_BASE: Final = "base"  # a version that names another Python
_PYREFLY: Final = "pyrefly"
_WINDOWS: Final = "nt"  # `os.name`'s


def test_a_run_file_is_read_with_defaults_for_what_it_leaves_out() -> None:
    """Each table's keys are read; a key, a format or a fix this doesn't know is an error."""
    assert parse({}) == Run()
    run: Run = parse(
        {
            "run": {
                "label": "0.3.6-rc.1",
                "output": "out",
                "versions": ["0.3.1", DEV],
                "formats": [CSV],
                "jobs": 4,
                "at-once": 2,
                "options": ["--vague", "0"],
            },
            "corpora": {"include": ["pydantic"]},
            "steps": {
                "check": False,
                "fix": ["unsafe"],
                "coverage": False,
                "infer-with": ["ty"],
                "census": False,
            },
        },
    )
    assert run == Run(
        "0.3.6-rc.1",
        Path("out"),
        ("0.3.1", DEV),
        (CSV,),
        4,
        ("pydantic",),
        Steps(check=False, fix=("unsafe",), coverage=False, infer=("ty",), census=False),
        at_once=2,
        options=("--vague", "0"),
    )

    assert [run.recorded(version) for version in run.versions] == ["0.3.1", "0.3.6-rc.1+dev"]
    assert run.recorded(f"{_BASE}=local/base/bin/python") == _BASE
    with pytest.raises(ValueError, match=r"\[steps\] lint"):
        _ = parse({"steps": {"lint": True}})
    with pytest.raises(ValueError, match="checker 'mypy'"):
        _ = parse({"steps": {"infer-with": ["mypy"]}})
    with pytest.raises(ValueError, match=r"\[publish\] where"):
        _ = parse({"publish": {"where": "x"}})
    with pytest.raises(ValueError, match="format 'html'"):
        _ = parse({"run": {"formats": ["html"]}})
    with pytest.raises(ValueError, match="fix 'all'"):
        _ = parse({"steps": {"fix": ["all"]}})


def test_a_runs_options_go_to_every_constricter_command(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A run file's `options` (`["--vague", "0"]`) follow a step's own, once the run is configured."""
    monkeypatch.setattr(launch, _OPTIONS_2, [])
    place: launch.Place = launch.Place(tmp_path, tmp_path / "pkg", None)
    vague: list[str] = ["--vague", "0"]
    assert vague[0] not in launch.command(DEV, place, ["--format=json"], 1)
    launch.configure(vague)
    words: list[str] = launch.command(DEV, place, ["--format=json"], 1)
    assert words[words.index(_FORMAT_JSON) + 1 : words.index(_NO_GITIGNORE_OPTION)] == vague


def test_a_step_waits_for_the_cpus_and_the_memory_it_wants() -> None:
    """One that fits starts beside those running; one that wants all the memory runs alone."""
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 6))
    assert (held, slots.free, slots.held) == (2, 2, 6)
    second: int = slots.take(sizing.Wanted(2, 4))
    assert sizing.Slots(4, 10).take(sizing.Wanted(9, 0)) == slots.cpus  # more CPUs than there are: every one
    started: threading.Event = threading.Event()

    def alone() -> None:
        slots.give(slots.take(sizing.Wanted(1, 10)), 10)
        started.set()

    waiting: threading.Thread = threading.Thread(target=alone, daemon=True)
    waiting.start()
    assert not started.wait(0.2)
    slots.give(held, 6)
    assert not started.wait(0.2)
    slots.give(second, 4)
    assert started.wait(5)
    waiting.join()
    assert (slots.free, slots.held, slots.running) == (4, 0, 0)
    assert parse({"run": {"suite-seconds": 900, "suite-workers": 4, "cpus": 8, "memory": 12}})[-8:-3] == (
        900,
        4,
        8,
        12.0,
        0,
    )
    switched: Record = {
        "tests-hinted": False,
        "every-level": True,
        "tests-released": False,
        "tests-union": False,
    }
    asked: Steps = parse({"steps": switched}).steps
    assert (asked.tests_hinted, asked.every_level, asked.tests_released, asked.tests_union) == (
        False,
        True,
        False,
        False,
    )
    assert (Steps().tests_hinted, Steps().every_level, Steps().tests_released) == (True, False, True)
    assert Steps().tests_union


def test_a_suites_tests_start_with_half_the_cpus_they_want_and_take_whats_free() -> None:
    """With as much memory for each CPU as they wanted, the more they hold."""
    slots: sizing.Slots = sizing.Slots(8, 16)
    first: int = slots.take(sizing.Wanted(5, 5))
    held: int = slots.take(sizing.Wanted(8, 16, least=2))
    assert (held, slots.share(8, 16, held)) == (3, 6)
    assert (slots.free, slots.held) == (0, 11)
    slots.give(held, 6)
    slots.give(first, 5)
    assert slots.take(sizing.Wanted(8, 16, least=2)) == slots.cpus


def test_a_suites_parts_run_side_by_side(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """As many at once as it has workers, each with one process; their outcomes added up."""
    tests: tuple[str, ...] = (*catalog.PYTEST, "-n", catalog.WORKERS)
    suite: catalog.Suite = catalog.Suite("", "", "", (), tests, parts=("a", "b", "c"))
    both: threading.Barrier = threading.Barrier(2, timeout=5)  # two of them at once, or it breaks
    ran: list[list[str]] = []

    def workers(_suite: catalog.Suite) -> int:
        return both.parties

    def completed(args: list[str], *_args: object, **_options: object) -> SimpleNamespace:
        ran.append(args)
        if len(ran) <= both.parties:
            _ = both.wait()
        return SimpleNamespace(stdout="1 passed in 0.1s", stderr="")

    monkeypatch.setattr(corpus_suite, _WORKERS, workers)
    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    assert corpus_suite.tested(tmp_path, suite, None, None).counts == {"passed": 3}
    assert sorted(command[-1] for command in ran) == ["a", "b", "c"]
    assert all(command[len(catalog.PYTEST) : len(catalog.PYTEST) + 2] == ["-n", "1"] for command in ran)


def test_a_suites_parts_are_traced_side_by_side(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Each writing a trace of its own, merged into the suite's in the parts' order, then removed."""
    suite: catalog.Suite = catalog.Suite("", "", "", (), catalog.PYTEST, parts=("a", "b", "c"))
    both: threading.Barrier = threading.Barrier(2, timeout=5)  # two of them at once, or it breaks
    ran: list[list[str]] = []

    def workers(_suite: catalog.Suite) -> int:
        return both.parties

    def reset(_root: Path, _suite: catalog.Suite) -> None:
        pass

    def completed(args: list[str], *_args: object, **_options: object) -> SimpleNamespace:
        ran.append(args)
        if len(ran) <= both.parties:
            _ = both.wait()
        output: str = args[args.index(_OUTPUT_OPTION) + 1]
        if args[-1] != suite.parts[-1]:  # a part killed before it wrote its trace
            entry: recording.Entry = {"path": "m.py", "bindings": {"1": {"x": [args[-1]]}}}
            trace: recording.Found = {"version": recording.VERSION, "files": {"d": entry}, "modules": {}}
            recording.write(tmp_path / output, trace)
        return SimpleNamespace(stdout="1 passed in 0.1s", stderr="")

    monkeypatch.delenv(corpus_suite.TRACER_VARIABLE, raising=False)
    monkeypatch.setattr(corpus_suite, _WORKERS, workers)
    monkeypatch.setattr(corpus_suite, _RESET, reset)
    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    assert corpus_suite.traced(tmp_path, suite) == (
        "3 passed",
        corpus_suite.Outcome({"passed": 3}, frozenset()),
    )
    outputs: list[str] = sorted(command[command.index(_OUTPUT_OPTION) + 1] for command in ran)
    assert len(set(outputs)) == len(suite.parts)
    merged: recording.Found = cast(
        "recording.Found",
        json.loads((tmp_path / corpus_suite.TRACE_FILE).read_text(encoding="utf-8")),
    )
    assert merged[recording.FILES]["d"][recording.BINDINGS] == {"1": {"x": ["a", "b"]}}
    assert sorted(path.name for path in (tmp_path / ".venv").iterdir()) == [
        "corpus-suite-path",
        "corpus-suite-trace.json",
    ]


def test_a_steps_record_says_when_it_started_and_how_long_it_waited(tmp_path: Path) -> None:
    """With its control group's count, the workers its tests took, and a line in the run's log."""
    run: Run = parse({})
    store: Store = Store(tmp_path)
    plan: sizing.Plan = sizing.Plan(run, 8, 16 * sizing.GIB, {})
    slots: sizing.Slots = sizing.Slots(8, 16)
    running: runner.Running = runner.Running(run, store, plan, slots, None, {}, threading.Semaphore(), {})
    job: pipeline.Job = pipeline.Job(run, store, Tree(_CELERY, "1", tmp_path), DEV)
    store.write(_CELERY, job.recorded, pipeline.TESTS, {"scope": {"cpu": 30.0, "memory": 2 * sizing.GIB}})
    took: tuple[float, float] = (12.0, 60.0)
    before: float = time.time()
    assert running.recorded(job, pipeline.TESTS, sizing.Wanted(4, 8 * sizing.GIB), scopes.Used(1.0, 1), took)
    record: Record | None = store.read(_CELERY, job.recorded, pipeline.TESTS)
    assert record is not None
    assert scopes.SCOPE not in record
    used: Record = cast("Record", record["used"])
    assert before - 61 <= cast("float", used.pop("started")) <= time.time() - 59
    assert used == {
        "by": scopes.SCOPE,
        "waited": 12.0,
        "seconds": 60.0,
        "cpu": 30.0,
        "memory": 2.0,
        "given": {"cpus": 4, "memory": 8.0},
        "alone": False,
        "workers": 4,
    }
    said: str = (tmp_path / "runner.log").read_text(encoding=UTF8)
    assert said.endswith(": tests: 60s, 30 CPU seconds, 2.0 GB (given 4 CPUs, 8.0 GB; waited 12s)\n")


def test_steps_on_one_checkout_take_one_lock(tmp_path: Path) -> None:
    """Each step asks for its checkouts' locks anew; a checkout's is the same one every time."""
    run: Run = parse({"steps": {"fix": ["certain"], "tests": True}})
    plan: sizing.Plan = sizing.Plan(run, 8, 16 * sizing.GIB, {})
    store: Store = Store(tmp_path)
    running: runner.Running = runner.Running(
        run,
        store,
        plan,
        sizing.Slots(8, 16),
        None,
        {},
        threading.Semaphore(),
        {},
    )
    suite: Suite = Suite("https://example.invalid/a", "1", "src/a", (), PYTEST)
    job: pipeline.Job = pipeline.Job(run, store, Tree(_CELERY, "1", tmp_path, tmp_path, suite=suite), DEV)
    entry: catalog.Entry = catalog.load().entry(_CELERY)
    first: list[threading.Lock] = running.locks(entry, job, _TESTS_FIX_CERTAIN)
    assert first
    assert running.locks(entry, job, _TESTS_FIX_CERTAIN) == first


def test_a_fix_copies_a_trees_stubs_with_its_python_files(tmp_path: Path) -> None:
    """Beside a source or alone, from the directories a check walks; only the Python files are to compile."""
    root: Path = tmp_path / "tree" / "pkg"
    name: str
    for name in ("__init__.py", "both.py", "both.pyi", "_fast.pyi", "ext/__init__.pyi", "build/left.pyi"):
        (root / name).parent.mkdir(parents=True, exist_ok=True)
        _ = (root / name).write_text("", encoding=UTF8)
    where: launch.Place
    valid: list[Path]
    where, valid = launch.copied(Tree("pkg", "1", root), tmp_path / "copy")
    assert where.target == tmp_path / "copy" / "pkg"
    assert sorted(path.relative_to(where.target).as_posix() for path in where.target.rglob("*.py*")) == [
        "__init__.py",
        "_fast.pyi",
        "both.py",
        "both.pyi",
        "ext/__init__.pyi",
    ]
    assert sorted(path.name for path in valid) == ["__init__.py", "both.py"]


def test_a_runs_facts_are_written_as_toml_values() -> None:
    """Numbers stay numbers, floats among them, as TOML reads them back."""
    facts: Record = {"label": 'a "b"', "jobs": 4, "seconds": 1.5, "dry": False, "versions": ["dev"]}
    assert tomllib.loads(resume.facts_toml(facts)) == facts


def test_a_corpus_that_cant_be_had_is_said_as_it_fails(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """In the run's output and its log at once, not only in its last lines; the run goes on without it."""
    run: Run = parse({})
    store: Store = Store(tmp_path)
    plan: sizing.Plan = sizing.Plan(run, 8, 16 * sizing.GIB, {})
    running: runner.Running = runner.Running(
        run,
        store,
        plan,
        sizing.Slots(8, 16),
        None,
        {},
        threading.Semaphore(),
        {},
    )
    failure: str = "pandas: uv sync failed:\nFileNotFoundError: meson-python-native-file.ini"

    def found(_entry: catalog.Entry, **_options: bool) -> Tree:
        raise RuntimeError(failure)

    monkeypatch.setattr(trees, _FOUND, found)
    why: str = f"pandas: not found: {failure}"
    assert running.measured(catalog.load().entry(_PANDAS)) == (None, [why])
    assert capsys.readouterr().err == f"{why}\n"
    assert (tmp_path / "runner.log").read_text(encoding=UTF8).endswith(f" {why}\n")


def _waited(slots: sizing.Slots) -> bool:
    """Wait for a step to be waiting for `slots`, 5 seconds at most.

    Returns:
      Whether one is.

    """
    for _ in range(500):
        if slots.waiting:
            return True
        time.sleep(0.01)
    return False


def test_a_step_that_waited_long_has_whats_free_kept_for_it(monkeypatch: pytest.MonkeyPatch) -> None:
    """None after it starts, though it fits, but one whose last run took `_BESIDE` seconds at most."""
    monkeypatch.setattr(sizing, _PATIENCE, 0.0)
    slots: sizing.Slots = sizing.Slots(4, 10)
    held: int = slots.take(sizing.Wanted(2, 0))
    started: list[str] = []

    def step(name: str, cpus: int, seconds: float = 0.0) -> None:
        slots.give(slots.take(sizing.Wanted(cpus, 0, seconds=seconds)))
        started.append(name)

    threads: dict[str, threading.Thread] = {
        name: threading.Thread(target=step, args=(name, cpus, seconds), daemon=True)
        for name, cpus, seconds in (("large", 3, 0), ("small", 1, 0), ("long", 1, 600), ("brief", 1, 20))
    }
    threads["large"].start()
    assert _waited(slots)
    name: str
    for name in ("small", "long", "brief"):
        threads[name].start()
    threads["brief"].join(5)
    threads["small"].join(0.3)
    assert started == ["brief"]
    slots.give(held)
    each: threading.Thread
    for each in threads.values():
        each.join()
    assert sorted(started) == ["brief", "large", "long", "small"]
    assert (slots.free, slots.running) == (4, 0)


def test_a_running_steps_hold_follows_what_it_uses() -> None:
    """Unmeasured, it gives back what it isn't using; measured, it keeps its last run's, or takes more."""
    plan: sizing.Plan = sizing.Plan(parse({}), 8, 16 * sizing.GIB, {})
    unmeasured: sizing.Wanted = sizing.Wanted(4, 8 * sizing.GIB)
    assert plan.fitted(unmeasured, (4, 8 * sizing.GIB), 0.4, sizing.GIB) == (1, 2 * sizing.GIB)
    assert plan.fitted(unmeasured, (1, 2 * sizing.GIB), 5.2, 7 * sizing.GIB) == (6, int(8.75 * sizing.GIB))
    measured: sizing.Wanted = unmeasured._replace(measured=True)
    assert plan.fitted(measured, (4, 8 * sizing.GIB), 0.4, sizing.GIB) == (4, 8 * sizing.GIB)
    assert plan.fitted(measured, (4, 8 * sizing.GIB), 20.0, 8 * sizing.GIB) == (8, 10 * sizing.GIB)
    alone: tuple[int, int] = (8, 4 * sizing.GIB)
    assert plan.fitted(sizing.Wanted(8, 4 * sizing.GIB), alone, 1.0, sizing.GIB) == alone
    slots: sizing.Slots = sizing.Slots(8, 16)
    now: tuple[int, int] = slots.resize((slots.take(sizing.Wanted(4, 8)), 8), (6, 12))
    assert (now, slots.free, slots.held) == ((6, 12), 2, 12)
    slots.give(*now)
    assert (slots.free, slots.held) == (8, 0)


def _grouped(root: Path, process: str, group: str, counts: tuple[str, str] | None = None) -> None:
    """Put a process in a control group under `root`, which counts `cpu.stat` and `memory.peak`."""
    (root / "proc" / process).mkdir(parents=True)
    said: str = f"1:name=systemd:/other\n0::/{group}\n"  # a hybrid hierarchy's line first
    _ = (root / "proc" / process / "cgroup").write_text(said, encoding=_ASCII)
    if counts is not None:
        folder: Path = root / "cgroup" / group
        folder.mkdir(parents=True)
        _ = (folder / "cpu.stat").write_text(f"usage_usec {counts[0]}\nuser_usec 1\n", encoding=_ASCII)
        _ = (folder / "memory.peak").write_text(f"{counts[1]}\n", encoding=_ASCII)


def test_a_scope_is_counted_by_its_control_group(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Its CPU seconds and peak memory, as it runs and once it ends; not the runner's group's."""
    monkeypatch.setattr(scopes, _PROC, tmp_path / "proc")
    monkeypatch.setattr(scopes, _CGROUPS, tmp_path / "cgroup")
    _grouped(tmp_path, "self", _APP_SLICE_TERMINAL_SCOPE, ("9000000", str(8 * sizing.GIB)))
    _grouped(tmp_path, "42", "app.slice/run-42.scope", ("2500000", str(sizing.GIB)))
    _grouped(tmp_path, "43", "app.slice/run-43.scope")
    assert scopes.counted(scopes.group(42)) == scopes.Used(2.5, sizing.GIB)
    assert scopes.counted(scopes.group(43)) is None
    assert scopes.group(44) is None
    watched: scopes.Grouped = scopes.Grouped()
    watched.watch(42)
    watched.watch(44)
    assert watched.seen(42) == scopes.Used(2.5, sizing.GIB)
    (tmp_path / "proc" / "42" / "cgroup").unlink()  # it ended: what was last read stands
    assert watched.used(42) == scopes.Used(2.5, sizing.GIB)
    _grouped(tmp_path, "44", _APP_SLICE_TERMINAL_SCOPE)  # not moved to a scope of its own yet
    assert watched.used(44) == scopes.Used()


def test_a_step_starts_in_a_scope_only_where_one_is_counted(monkeypatch: pytest.MonkeyPatch) -> None:
    """Where `systemd-run` starts a scope whose control group counts it; nowhere else."""
    installed: list[str] = []
    started: list[list[str]] = []

    def which(name: str) -> str | None:
        return f"/usr/bin/{name}" if installed else None

    def probed(command: list[str], **_: object) -> SimpleNamespace:
        started.append(command)
        return SimpleNamespace(returncode=len(started) - 1)  # the first probe's scope counts it

    monkeypatch.setattr(_SYS_PLATFORM, _LINUX)
    monkeypatch.setattr(_SHUTIL_WHICH, which)
    monkeypatch.setattr(_SUBPROCESS_RUN, probed)
    assert not scopes.scope(Path())
    installed.append(_SYSTEMD_RUN)
    scope: tuple[str, ...] = scopes.scope(Path())
    assert scope[:3] == ("systemd-run", "--user", "--scope")
    assert started[0][: len(scope)] == list(scope)
    assert isinstance(scopes.watcher(scoped=True), scopes.Grouped)
    assert not scopes.scope(Path())


def test_a_run_takes_a_share_of_the_machine(monkeypatch: pytest.MonkeyPatch) -> None:
    """Its CPUs and its memory, no more than so much of what's free; refused past the whole of it."""
    monkeypatch.setattr(_OS_CPU_COUNT, lambda: 16)
    monkeypatch.setattr(sizing, _AVAILABLE, lambda: 40 * sizing.GIB)
    monkeypatch.setattr(_CONSTRICTER_SOURCE_PARSED_MEMORY, lambda: 60 * sizing.GIB)
    shared: Run = parse({"run": {"share": 75, "output": "."}})
    assert (
        runner.commanded(Run(), read_command(["--share", "75"], run_file=False)).share
        == shared.share
        == SHARE
    )
    plan: sizing.Plan = sizing.plan(shared, Path(), Path())
    assert (plan.cpus, plan.memory) == (12, 32 * sizing.GIB)  # 45 GB is 75%: 80% of the free 40 holds less
    halved: sizing.Plan = sizing.plan(shared._replace(share=25), Path(), Path())
    assert (halved.cpus, halved.memory) == (4, 15 * sizing.GIB)
    whole: sizing.Plan = sizing.plan(Run(output=Path()), Path(), Path())
    assert (whole.cpus, whole.memory) == (16, 32 * sizing.GIB)
    wrong: int | str
    for wrong in (101, -1, True, "75"):
        with pytest.raises(ValueError, match="share must be a percent"):
            _ = parse({"run": {"share": wrong}})


def test_a_runs_steps_are_held_to_its_share_in_a_slice(monkeypatch: pytest.MonkeyPatch) -> None:
    """Of the CPUs and memory its plan has, where systemd sets them; else only sized to it."""
    asked: list[list[str]] = []
    refused: list[bool] = []

    def run(command: list[str], **_options: object) -> SimpleNamespace:
        asked.append(command)
        if refused and _SET in command:
            raise OSError
        return SimpleNamespace(returncode=0)

    def which(name: str) -> str:
        return f"/usr/bin/{name}"

    monkeypatch.setattr(_SYS_PLATFORM, _LINUX)
    monkeypatch.setattr(_SHUTIL_WHICH, which)
    monkeypatch.setattr(_SUBPROCESS_RUN, run)
    plan: sizing.Plan = sizing.Plan(parse({"run": {"share": 75}}), 12, 32 * sizing.GIB, {})
    scope: tuple[str, ...] = scopes.scope(Path(), plan)
    assert scope[-1] == _SLICED
    assert asked[-1][-2:] == ["CPUQuota=1200%", f"MemoryHigh={32 * sizing.GIB}"]
    refused.append(True)
    assert _SLICED not in scopes.scope(Path(), plan)


def test_a_check_at_suffocate_counts_every_level() -> None:
    """A level chooses the codes it reports and which are errors: the rest of a check is the same."""
    entries: list[Record] = [
        {"code": "LVA001", "severity": "error"},
        {"code": "LVA002", "severity": "error"},
        {"code": "LVA005", "severity": "error"},
    ]
    counted: list[list[int]] = [pipeline.counted(entries, level) for level in (None, *Level)]
    assert counted == [[3, 0], [0, 2], [1, 2], [2, 1], [3, 0]]
    made: list[Record] = [
        {"kinds": ["call"], "unsafe": False},
        {"kinds": ["call"], "unsafe": False},
        {"kinds": ["constructor"], "unsafe": True, "likely": True},
        {"kinds": ["copy", "returned"], "unsafe": True, "likely": False},
    ]
    assert pipeline.sets(made) == {
        "call": {"certain": 2},
        "constructor": {"likely": 1},
        "copy+returned": {"guess": 1},
    }


def test_a_fix_whose_constricter_crashed_fails_its_step(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """With its traceback logged and no patch; one without an option it was given still has a record."""
    root: Path = tmp_path / "pkg"
    root.mkdir()
    _ = (root / "a.py").write_text("x = 1\n", encoding=UTF8)
    job: pipeline.Job = pipeline.Job(parse({}), Store(tmp_path / "out"), Tree(_PANDAS, "1", root), DEV)
    crashed: str = "Traceback (most recent call last):\n  ...\nKeyError: PosixPath('a.py')\n"
    ran: list[launch.Ran] = [launch.Ran("", crashed, 1, 1.0)]

    def faked(_version: str, _where: launch.Place, _options: list[str], _jobs: int) -> launch.Ran:
        return ran[0]

    monkeypatch.setattr(launch, _RUN, faked)
    step: str = "infer-basedpyright"
    with pytest.raises(RuntimeError, match=f"{step} crashed \\(1\\): Traceback"):
        _ = pipeline.fix(job, step, ["--infer-with=basedpyright"])
    assert job.store.logged(_PANDAS, job.recorded, step).read_text(encoding=UTF8) == crashed
    assert not job.store.path(_PANDAS, job.recorded, step, _PATCH_SUFFIX).exists()
    with pytest.raises(RuntimeError, match="the check at suffocate crashed"):
        _ = pipeline.census(job)
    ran[0] = launch.Ran("", "usage: constricter ...\nerror: unrecognized arguments\n", 2, 1.0)
    job.store.path(_PANDAS, job.recorded, step).parent.mkdir(parents=True)  # as the runner makes it
    assert pipeline.fix(job, step, ["--infer-with=basedpyright"])[_FIXED] is None


def test_a_hinted_fix_started_short_gives_its_servers_its_memory(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`--infer-memory` from its environment, its fix and its second pass both; no other fix is given it."""
    root: Path = tmp_path / "pkg"
    root.mkdir()
    _ = (root / "a.py").write_text("x = 1\n", encoding=UTF8)
    job: pipeline.Job = pipeline.Job(parse({}), Store(tmp_path / "out"), Tree(_PANDAS, "1", root), DEV)
    job.store.path(_PANDAS, job.recorded, "x").parent.mkdir(parents=True)
    asked: list[list[str]] = []

    def faked(_version: str, _where: launch.Place, options: list[str], _jobs: int) -> launch.Ran:
        asked.append(options)
        return launch.Ran("[]", "", 0, 1.0)

    monkeypatch.setattr(launch, _RUN, faked)
    monkeypatch.setenv(pipeline.INFER_MEMORY, "2.50")
    _ = pipeline.fix(job, _INFER_TY, ["--unsafe-fixes", "--infer-with=ty"])
    memory: str = "--infer-memory=2.50"
    assert [memory in options for options in asked] == [True, True, False]  # the fix, `--diff`, `--coverage`
    asked.clear()
    _ = pipeline.fix(job, FIX_UNSAFE, ["--unsafe-fixes"])
    assert not any(memory in options for options in asked)
    monkeypatch.delenv(pipeline.INFER_MEMORY)
    asked.clear()
    _ = pipeline.fix(job, _INFER_TY, ["--unsafe-fixes", "--infer-with=ty"])
    assert not any(memory in options for options in asked)


def test_infer_fresh_asks_a_hinted_fixs_checkers_again(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`infer-fresh` gives `--infer-fresh` to a hinted fix and its second pass, recorded; no other fix."""
    root: Path = tmp_path / "pkg"
    root.mkdir()
    _ = (root / "a.py").write_text("x = 1\n", encoding=UTF8)
    run: Run = parse({"steps": {"infer-with": ["ty"], "infer-fresh": True}})
    job: pipeline.Job = pipeline.Job(run, Store(tmp_path / "out"), Tree(_PANDAS, "1", root), DEV)
    job.store.path(_PANDAS, job.recorded, "x").parent.mkdir(parents=True)
    asked: list[list[str]] = []

    def faked(_version: str, _where: launch.Place, options: list[str], _jobs: int) -> launch.Ran:
        asked.append(options)
        return launch.Ran("[]", "", 0, 1.0)

    monkeypatch.setattr(launch, _RUN, faked)
    fresh: str = "--infer-fresh"
    hinted: Record = pipeline.fix(job, _INFER_TY, ["--unsafe-fixes", "--infer-with=ty"])
    assert [fresh in options for options in asked] == [True, True, False]  # the fix, `--diff`, `--coverage`
    assert hinted[_OPTIONS] == ["--fix", "--unsafe-fixes", "--infer-with=ty", fresh]
    asked.clear()
    assert pipeline.fix(job, FIX_UNSAFE, ["--unsafe-fixes"])[_OPTIONS] == ["--fix", "--unsafe-fixes"]
    assert not any(fresh in options for options in asked)
    asked.clear()
    stale: pipeline.Job = job._replace(run=parse({"steps": {"infer-with": ["ty"]}}))
    _ = pipeline.fix(stale, _INFER_TY, ["--infer-with=ty"])
    assert not any(fresh in options for options in asked)
    assert not Steps().infer_fresh
    assert resume.run_facts(run, datetime(2026, 11, 22, tzinfo=UTC))[_INFER_FRESH] is True


def test_a_traced_run_finds_constricter_alone(tmp_path: Path) -> None:
    """Its path has a directory with the package linked, not this checkout's root and its `tests`."""
    first: Path = corpus_suite.tracer_path(tmp_path)
    assert [each.name for each in first.iterdir()] == ["constricter"]
    assert (first / "constricter" / "trace.py").is_file()
    assert corpus_suite.tracer_path(tmp_path) == first


def test_a_suites_unmeasured_tests_start_on_a_steps_cpus(tmp_path: Path) -> None:
    """Where they'd wait for half the machine's; measured, if not by their workers, they still do."""
    celery: catalog.Entry = catalog.load().entries[_CELERY]
    assert celery.suite is not None
    tree: Tree = Tree(_CELERY, "1", tmp_path, tmp_path, suite=celery.suite)
    plan: sizing.Plan = sizing.Plan(parse({"run": {"jobs": 2}}), 8, 64 * sizing.GIB, {})
    assert plan.wanted(tree, pipeline.TESTS) == sizing.Wanted(6, int(6 * 4.6 * sizing.GIB), least=2)
    legacy: sizing.Plan = plan._replace(
        before={("celery", pipeline.TESTS): sizing.Before(2.5, 10.0, sizing.GIB)},
    )
    assert legacy.wanted(tree, pipeline.TESTS).least == plan.cpus // 2


def test_a_step_is_given_what_it_took_in_the_last_run(tmp_path: Path) -> None:
    """Its CPUs and its memory, a margin over; unmeasured, by what it is; the timed ones, every CPU."""
    known: catalog.Catalog = catalog.load()
    celery: catalog.Entry = known.entries[_CELERY]
    assert celery.suite is not None
    assert not celery.heavy
    assert (celery.suite.most, celery.suite.worker_memory) == (len(celery.suite.parts), 4.6)
    tree: Tree = Tree(_CELERY, "1", tmp_path, tmp_path, suite=celery.suite)
    Store(tmp_path / "earlier").write(_CELERY, _RC_DEV, pipeline.TESTS, {"used": USED | {"workers": 2}})
    Store(tmp_path / "earlier").write(_CELERY, _RC_DEV, pipeline.CHECK, {})
    # A part that read another's outcome ran no tests: it sizes nothing.
    Store(tmp_path / "earlier").write(
        _CELERY,
        _RC_DEV,
        _TESTS_FIX_CERTAIN,
        {"implied": "infer-union", "used": USED | {"workers": 2}},
    )
    before: dict[tuple[str, str], sizing.Before] = sizing.before(tmp_path, tmp_path / "this")
    assert before == {("celery", pipeline.TESTS): sizing.Before(2.5, 10.0, int(9.5 * sizing.GIB), 2)}
    assert not sizing.before(tmp_path, tmp_path / "earlier")
    plan: sizing.Plan = sizing.Plan(parse({"run": {"jobs": 2}}), 8, 16 * sizing.GIB, before)
    # A suite's tests: a worker each for as many as half the run's memory holds, each worker's memory
    # as in the last run, on the CPUs they kept busy then, a margin over; fewer CPUs, fewer workers.
    roomy: sizing.Plan = plan._replace(memory=64 * sizing.GIB)
    measured: sizing.Wanted = roomy.wanted(tree, pipeline.TESTS)
    assert measured == sizing.Wanted(
        4,
        int(9.5 * sizing.GIB * 1.25 * 6 / 2),
        10.0,
        measured=True,
        least=4,
        seconds=10.0,
        workers=6,
    )
    assert (measured.started(4), measured.started(2), sizing.Wanted(3, 0).started(3)) == (6, 3, 3)
    # As its tests', unmeasured, a CPU a worker; and its tests wait for it: their seconds are behind it.
    assert roomy.wanted(tree, pipeline.TRACED) == measured._replace(
        cpus=6,
        measured=False,
        seconds=0.0,
        workers=0,
    )
    # A record that doesn't say how many workers ran: each its `worker-memory`.
    legacy: sizing.Plan = roomy._replace(
        before={("celery", pipeline.TESTS): before["celery", pipeline.TESTS]._replace(workers=0)},
    )
    assert legacy.wanted(tree, pipeline.TESTS) == sizing.Wanted(
        6,
        int(6 * 4.6 * sizing.GIB),
        10.0,
        least=4,
        seconds=10.0,
    )
    assert plan.wanted(tree, pipeline.TYPES) == sizing.Wanted(2, 16 * sizing.GIB // 3)
    assert plan.wanted(tree, pipeline.CHECK) == sizing.Wanted(2, sizing.GIB * 3 // 10, 10.0)
    assert plan.wanted(tree._replace(suite=None), pipeline.CHECK).lasting == 0
    assert plan.wanted(tree, pipeline.TIMING).cpus == plan.cpus
    # The check and the census share one check: the one that only read it is held as the one that ran it.
    read: sizing.Before = sizing.Before(0.7, 0.4, sizing.GIB // 50)
    ran: sizing.Before = sizing.Before(2.2, 74.0, 4 * sizing.GIB)
    shared: sizing.Plan = plan._replace(
        before={("celery", pipeline.CHECK): read, ("celery", pipeline.CENSUS): ran},
    )
    assert (shared.wanted(tree, pipeline.CHECK), shared.wanted(tree, pipeline.CENSUS)) == (
        sizing.Wanted(3, 5 * sizing.GIB, 0.4, measured=True, seconds=74.0),
        sizing.Wanted(3, 5 * sizing.GIB, 74.0, measured=True, seconds=74.0),
    )
    alone: sizing.Plan = plan._replace(before={("celery", pipeline.CENSUS): ran})
    assert alone.wanted(tree, pipeline.CHECK) == sizing.Wanted(3, 5 * sizing.GIB, measured=True, seconds=74.0)
    unmeasured: sizing.Plan = plan._replace(before={})
    assert unmeasured.wanted(tree, pipeline.TESTS) == sizing.Wanted(1, int(4.6 * sizing.GIB), least=1)
    assert unmeasured.wanted(tree, pipeline.TESTS, heavy=True).memory == plan.memory
    assert plan.workers(celery.suite._replace(most=32, worker_memory=1.0)) == plan.cpus
    assert (
        plan.workers(celery.suite._replace(most=32, worker_memory=2.0)) == plan.cpus // 2
    )  # half the memory
    sized: sizing.Plan = sizing.plan(
        parse({"run": {"cpus": 3, "memory": 2, "output": "."}}),
        tmp_path,
        tmp_path,
    )
    assert (sized.cpus, sized.memory, sized.before) == (3, 2 * sizing.GIB, before)


def test_a_step_is_sized_by_a_run_of_its_own_label_first(tmp_path: Path) -> None:
    """A later run under another label sizes only the steps this label's runs didn't measure.

    Later by when each started, not by its files' times, which a checkout sets at once.
    """
    probe: Store = Store(tmp_path / "probe-10-13-2026-0900")
    probe.write(_CELERY, _RC_DEV, pipeline.TESTS, {"used": USED | {"memory": 0.1}})
    probe.write(_CELERY, _RC_DEV, pipeline.TYPES, {"used": USED})
    Store(tmp_path / "full-10-12-2026-0800").write(_CELERY, _RC_DEV, pipeline.TESTS, {"used": USED})
    os.utime(tmp_path / "full-10-12-2026-0800" / "records", (0, 0))
    older: Store = Store(tmp_path / "full-10-11-2026-0800")
    older.write(_CELERY, _RC_DEV, pipeline.TESTS, {"used": USED | {"memory": 0.2}})
    folder: str
    day: int
    for folder, day in (("full-10-12-2026-0800", 12), ("full-10-11-2026-0800", 11)):
        started: str = f'started = "2026-10-{day}T08:00:00-07:00"\n'
        _ = (tmp_path / folder / FACTS).write_text(started, encoding=UTF8)
    labelled: dict[tuple[str, str], sizing.Before] = sizing.before(
        tmp_path,
        tmp_path / "full-10-13-2026-1000",
    )
    assert labelled["celery", pipeline.TESTS].memory == int(9.5 * sizing.GIB)
    assert ("celery", pipeline.TYPES) in labelled


def test_the_runs_own_folders_are_no_change_to_the_tree(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """What's under the run's output is left out, changed or untracked; an output elsewhere, nothing."""
    asked: list[tuple[str, ...]] = []

    def git(*args: str) -> str:
        asked.append(args)
        return ""

    monkeypatch.setattr(resume, _GIT, git)
    root: Path = Path(runner.__file__).resolve().parents[2]
    assert not resume.changes(root / "runs")
    beside: tuple[str, ...] = ("--", ".", ":(exclude)runs")
    assert asked == [
        ("diff", "HEAD", "--binary", *beside),
        ("ls-files", "--others", "--exclude-standard", *beside),
    ]
    assert not outside(root, root)
    assert not outside(tmp_path, root)


def test_a_kept_record_names_nothing_of_the_machine(tmp_path: Path) -> None:
    """The checkout's paths relative to it, the home folder's under `~`, its user unnamed, others kept."""
    root: Path = Path(runner.__file__).resolve().parents[2]
    given: Record = {
        "options": [str(root / "local" / "trace.json")],
        "errors": [[str(Path.home() / "lib" / "a.py"), "msg"]],
        "path": "/opt/a.py",
        "test": f"t.py::test[/tmp/pytest-of-{getpass.getuser()}/x]",
    }
    store: Store = Store(tmp_path)
    store.write("a", DEV, INFER_TRACE, given)
    assert store.read("a", DEV, INFER_TRACE) == {
        "options": [str(Path("local") / "trace.json")],
        "errors": [[str(Path("~") / "lib" / "a.py").replace("\\", "/", 1), "msg"]],
        "path": "/opt/a.py",
        "test": "t.py::test[/tmp/pytest-of-user/x]",
    }


def test_each_execution_has_a_folder_named_by_its_label_and_time() -> None:
    """`<output>/<label>-<month>-<day>-<year>-<hour><minute>`."""
    run: Run = parse({"run": {"label": "0.3.6-rc.1", "output": "data"}})
    started: datetime = datetime(2026, 10, 9, 10, 52, tzinfo=UTC)
    assert run.folder(started) == Path("data/0.3.6-rc.1-10-09-2026-1052")


def test_a_resume_carries_on_under_its_runs_label(tmp_path: Path) -> None:
    """Its folder's, whatever the run file says; a `--label` naming another stops it."""
    run: Run = parse({"run": {"label": "mega"}})
    argv: list[str] = ["mega.toml", "--resume", str(tmp_path)]
    assert resume.relabelled(run, read_command(argv), {}) == run
    earlier: Record = {"label": "0.4.0-rc.3", "started": "2026-10-18T10:10:35-07:00"}
    facts: str = 'label = "0.4.0-rc.3"\nstarted = "2026-10-18T10:10:35-07:00"\n'
    _ = (tmp_path / "facts.toml").write_text(facts, encoding=UTF8)
    assert resume.resumed_facts(read_command(argv)) == earlier
    labelled: Run = run._replace(label="0.4.0-rc.3")
    assert resume.relabelled(run, read_command(argv), earlier) == labelled
    assert resume.relabelled(labelled, read_command([*argv, "--label", "0.4.0-rc.3"]), earlier) == labelled
    with pytest.raises(SystemExit, match=r"not 'mega': leave out --label"):
        _ = resume.relabelled(run, read_command([*argv, "--label", "mega"]), earlier)


def test_a_resume_keeps_its_runs_start_and_adds_its_minutes() -> None:
    """One that ended adds nothing more; one that was stopped, from its start to its last step's end."""
    first: str = "2026-10-18T10:10:00-07:00"
    second: str = "2026-10-18T11:48:00-07:00"
    third: str = "2026-10-18T12:30:00-07:00"
    new: Record = resume.carried({"label": "x", "started": first}, {}, None)
    assert new == {"label": "x", "started": first, "running": first}
    done: Record = resume.finished(new, 74.4)
    assert done == {"label": "x", "started": first, "minutes": 74}
    again: Record = resume.carried({"label": "x", "started": second}, done, datetime.fromisoformat(third))
    assert again == {"label": "x", "started": first, "minutes": 74, "running": second}
    assert resume.finished(again, 30.0) == {"label": "x", "started": first, "minutes": 104}
    stopped: datetime = datetime.fromisoformat("2026-10-18T12:00:00-07:00")
    assert resume.carried({"started": third}, again, stopped) == {
        "started": first,
        "minutes": 86,
        "running": third,
    }
    untimed: Record = {"started": first}
    last: datetime = datetime.fromisoformat(second)
    assert resume.carried({"started": second}, untimed, last) == {
        "started": first,
        "minutes": 98,
        "running": second,
    }


def test_a_fix_is_certain_likely_or_a_guess() -> None:
    """By `--format=json`'s `unsafe` and `likely`."""
    assert pipeline.tier({"unsafe": False}) == CERTAIN
    assert pipeline.tier({"unsafe": True, "likely": True}) == LIKELY
    assert pipeline.tier({"unsafe": True, "likely": False}) == pipeline.GUESS


def test_the_tests_as_released_are_an_earlier_runs_record_where_one_may_be_taken(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Written as the step's, not run, and said in the run's output; else the step runs."""
    run: Run = parse({"steps": {"tests": True}})
    store: Store = Store(tmp_path)
    plan: sizing.Plan = sizing.Plan(run, 8, 16 * sizing.GIB, {})
    running: runner.Running = runner.Running(
        run,
        store,
        plan,
        sizing.Slots(8, 16),
        None,
        {},
        threading.Semaphore(),
        {},
    )
    job: pipeline.Job = pipeline.Job(run, store, Tree(_CELERY, "1", tmp_path), DEV)
    entry: catalog.Entry = catalog.load().entry(_CELERY)
    ran: list[str] = []
    found: Record = {"counts": {"passed": 1}, "failed": [], "from": "old", "confirmed": "traced"}

    def step(
        _self: runner.Running,
        _entry: catalog.Entry,
        _job: pipeline.Job,
        name: str,
        _behind: int,
    ) -> bool:
        ran.append(name)
        return True

    def none(_job: pipeline.Job) -> Record | None:
        return None

    def some(_job: pipeline.Job) -> Record | None:
        return found

    monkeypatch.setattr(runner.Running, _STEP, step)
    monkeypatch.setattr(suite_steps, _TAKEN, none)
    assert running.steps(entry, job, ["tests-released"]) == []
    monkeypatch.setattr(suite_steps, _TAKEN, some)
    assert running.steps(entry, job, ["tests-fix-unsafe"]) == []
    assert ran == ["tests-released", "tests-fix-unsafe"]
    assert running.steps(entry, job, ["tests-released"]) == []
    assert store.read(_CELERY, job.recorded, TESTS_RELEASED) == found
    assert ran == ["tests-released", "tests-fix-unsafe"]


def test_a_runs_facts_name_each_checkers_version_and_the_parsers(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The first line of `--version`, with the checker's name; `(not found)` where it isn't installed."""
    run: Run = parse({"steps": {"infer-with": ["ty", "pyrefly"]}})
    # A batch file on Windows: `CreateProcess` runs no shebang script.
    windows: bool = os.name == _WINDOWS
    fake: Path = tmp_path / (f"{_PYREFLY}.cmd" if windows else _PYREFLY)
    script: str = "@echo pyrefly 0.40.0\n" if windows else "#!/bin/sh\necho 'pyrefly 0.40.0'\n"
    _ = fake.write_text(script, encoding=UTF8)
    fake.chmod(0o755)

    def which(name: str, **_kwargs: object) -> str | None:
        return str(fake) if name == _PYREFLY else None

    monkeypatch.setattr(shutil, _WHICH, which)
    assert resume.checkers(run) == ["ty (not found)", "pyrefly 0.40.0"]
    facts: Record = resume.run_facts(run, datetime(2026, 10, 16, tzinfo=UTC))
    assert facts[_CHECKERS] == ["ty (not found)", "pyrefly 0.40.0"]
    assert facts[_PARSER] == corpus_suite.parser()


def test_timing_beside_frees_the_timed_steps_from_the_end() -> None:
    """With `timing-beside`, a timed step is sized as measured and held to the end by nothing."""
    run: Run = parse(tomllib.loads('[run]\nlabel = "t"\n[steps]\ntiming = 1\ntiming-beside = true\n'))
    assert run.steps.timing_beside
    assert sizing.held_last(run) == frozenset()
    assert sizing.held_last(parse(tomllib.loads('[run]\nlabel = "t"\n'))) == sizing.TIMED
