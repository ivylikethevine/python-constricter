"""A suite's steps: each part starts once the fixes it reads are made, on checkouts of the suite's own."""

import hashlib
import json
import os
from collections.abc import Sequence
from pathlib import Path
from types import SimpleNamespace
from typing import Final, TypeAlias, cast

import pytest

from constricter.source.words import UTF8
from tests.corpus import blame, catalog, corpus_suite, jsonl, suite_checkouts, suite_checks, suite_steps
from tests.corpus.catalog import PYTEST, Suite
from tests.corpus.corpus_suite import Outcome
from tests.corpus.pipeline import FIX_UNSAFE, IMPLIED, INFER_TRACE, TESTS, TRACED, TYPES, Job, Record, Store
from tests.corpus.run_config import DEV, FACTS, Run, parse
from tests.corpus.trees import Tree

_ANNOTATION: Final = "annotation"
_ASSIGNED_LOOP: Final = "assigned+loop"
_BLACK: Final = "black"
_COPY_FILLED: Final = "copy+filled"
_ERROR: Final = "error"
_FAILED_OUTCOME: Final = "failed"
_FIX_LIKELY: Final = "fix-likely"
_ID: Final = "id"
_NAMED: Final = "named"
_NODE_SEPARATOR: Final = "::"
_OUTCOME: Final = "outcome"
_PATCH_SUFFIX: Final = ".patch"
_SKIPPED: Final = "skipped"
_TESTS_FIX_LIKELY: Final = "tests-fix-likely"
_TYPES_FIX_CERTAIN: Final = "types-fix-certain"
_TYPES_RELEASED: Final = "types-released"
_VERDICT: Final = "verdict"
_XFAILED: Final = "xfailed"

_FIX: Final = "fix"
_INSTALLED: Final = "installed"
_OUTPUT: Final = "command_output"

_CALM: Final = "calm"
_COMPLETED: Final = "_completed"
_COUNTS: Final = "counts"
_DIFFERS: Final = "differs"
_E2: Final = "e2"
_FIXED_RUN: Final = "_fixed_run"
_FIXES_JSONL_SUFFIX: Final = ".fixes.jsonl"
_FIX_CERTAIN: Final = "fix-certain"
_GONE: Final = "gone"
_INFER_BASEDPYRIGHT: Final = "infer-basedpyright"
_INFER_TY: Final = "infer-ty"
_JUNITXML_OPTION: Final = "--junitxml="
_NAME: Final = "name"
_NEW: Final = "new"
_PASSED_2: Final = "passed"
_PREPARED: Final = "prepared"
_RESET: Final = "reset"
_SAME: Final = "same"
_SAMPLES: Final = "samples"
_SECONDS: Final = "seconds"
_TESTED: Final = "tested"
_TESTS_FIX_CERTAIN: Final = "tests-fix-certain"
_TESTS_FIX_UNSAFE: Final = "tests-fix-unsafe"
_TESTS_INFER_TRACE: Final = "tests-infer-trace"
_TESTS_INFER_TY: Final = "tests-infer-ty"
_TESTS_INFER_UNION: Final = "tests-infer-union"
_TYPES_FIX_UNSAFE: Final = "types-fix-unsafe"
_V0_3_6: Final = "0.3.6"
_VARIES: Final = "varies"
_VERDICTS_JSONL_SUFFIX: Final = ".verdicts.jsonl"
_WORK: Final = "WORK"
_GIT_FAILED: Final = "fatal: unable to access 'https://example.invalid/a/'\n"  # git's error, a failed fetch

_SUITE: Final = Suite("https://example.invalid/a", "1", "src/a", (), PYTEST, (("mypy",),), at_once=2)
_PASSED: Final[Record] = {"counts": {"passed": 2}, "failed": []}
_FAILED: Final[Record] = {"counts": {"passed": 1, "failed": 1}, "failed": ["t::f"]}
_FAILING: Final = "tests/test_a.py::test_a"  # a test a run failed
_WHOLE: Final = "fix-unsafe"  # the guesses' fix step, whose run may stand for a tier's
_KEY: Final = 12  # the characters of a parser's key
_AGAIN: Final = "again"  # in a tests record: the released tests run once more
_RELEASED: Final = "tests-released"  # the released tests, every fixed run's baseline
_UNION: Final = "infer-union"  # the fix with every source at once
_TYPES_UNION: Final = "types-infer-union"  # the type checks after it
_Written: TypeAlias = list[str | int | list[int] | list[str]]  # a binding as a witness process writes it


def _job(tmp_path: Path) -> Job:
    asked: Record = {
        "fix": ["certain", "unsafe"],
        "infer-with": ["ty"],
        "traced": True,
        "tests": True,
        "types": True,
    }
    run: Run = parse({"steps": asked})
    return Job(run, Store(tmp_path), Tree("a", "1", tmp_path, tmp_path, suite=_SUITE), DEV)


def test_each_part_waits_for_what_it_reads(tmp_path: Path) -> None:
    """Its fix (the trace's, for the traced tests), its kind as released, and the part that may stand for it.

    The tests as released wait for the traced tests where an earlier run's record of them is there
    to confirm, and the run would run them.
    """
    job: Job = _job(tmp_path / "this")
    needs: dict[str, frozenset[str]] = suite_steps.needs(job)
    union: str = "tests-infer-union"
    assert needs[TRACED] == {"fix-unsafe", "infer-ty"}  # the witness is told the hints' fixes
    assert needs[_RELEASED] == frozenset()
    assert needs[_UNION] == {"traced"}
    assert needs[union] == {_UNION, _RELEASED}
    assert needs[_TYPES_UNION] == {_UNION, "types-released"}
    assert _TYPES_UNION in needs[TYPES]
    assert suite_checkouts.checkouts(job, _TYPES_UNION) == ("types",)
    assert needs[_TESTS_FIX_UNSAFE] == {"fix-unsafe", _RELEASED, "tests-infer-trace", union}
    assert needs[_TESTS_FIX_CERTAIN] == {"fix-certain", _RELEASED, "tests-fix-unsafe", union}
    assert needs[_TESTS_INFER_TRACE] == {"traced", _RELEASED, union}
    assert needs[_TESTS_INFER_TY] == {"infer-ty", _RELEASED, union}
    assert needs[_TYPES_FIX_CERTAIN] == {"fix-certain", "types-released", "types-fix-unsafe"}
    assert needs[_TYPES_FIX_UNSAFE] == {"fix-unsafe", "types-released", "types-infer-trace"}
    assert needs[TESTS] == {
        _RELEASED,
        "tests-fix-certain",
        "tests-fix-unsafe",
        "tests-infer-ty",
        "tests-infer-trace",
        union,
    }
    Store(tmp_path / "old").write("a", _V0_3_6, _RELEASED, _keyed(_PASSED))
    assert suite_steps.needs(job)[_RELEASED] == {"traced"}
    untraced: Job = job._replace(run=parse({"steps": {"tests": True, _RELEASED: False}}))
    assert suite_steps.needs(untraced)[_RELEASED] == frozenset()
    assert suite_steps.needs(untraced)[_TESTS_FIX_UNSAFE] == {"fix-unsafe", _RELEASED}
    assert _UNION not in suite_steps.needs(untraced)  # no checker: the guesses' fix is every source's
    assert _TYPES_UNION not in suite_steps.waiting(untraced)
    # With no union, nothing reads the hints' verdicts: the traced tests wait for the guesses alone.
    hinted: Job = job._replace(run=parse({"steps": {"traced": True, "infer-with": ["ty"], "tests": False}}))
    assert suite_steps.needs(hinted)[TRACED] == {"fix-unsafe"}
    unhinted: Job = job._replace(
        run=parse({"steps": {"tests": True, "infer-with": ["ty"], "tests-hinted": False}}),
    )
    assert _UNION not in suite_steps.waiting(unhinted)
    switched: Job = job._replace(
        run=parse({"steps": {"tests": True, "infer-with": ["ty"], "tests-union": False}}),
    )
    assert _UNION not in suite_steps.waiting(switched)
    assert suite_steps.needs(switched)[_TESTS_INFER_TY] == {"infer-ty", _RELEASED}


def _keyed(record: Record, environment: str = "e1") -> Record:
    """Give a released part's record the keys an earlier run's is taken by.

    Returns:
      It, at the suite's tag, read by this parser, on a checkout with `environment`.

    """
    keys: Record = {"tag": "1", "seconds": 3.0, "stopped": False, "parser": corpus_suite.parser()}
    return record | keys | {"environment": environment}


def test_each_part_has_a_checkout_of_its_kind(tmp_path: Path) -> None:
    """The tests' parts take the suite's `at_once` in turn; their whole every one, to run some again."""
    job: Job = _job(tmp_path)
    assert [suite_checkouts.checkouts(job, name)[0] for name in (_RELEASED, "tests-fix-certain")] == [
        "run0",
        "run1",
    ]
    assert suite_checkouts.checkouts(job, TESTS) == ("run0", "run1")
    assert suite_checkouts.checkouts(job, _TESTS_INFER_UNION) == ("run0",)
    assert not suite_checkouts.checkouts(job, _UNION)
    assert suite_checkouts.checkouts(job, TRACED) == ("traced",)
    assert suite_checkouts.checkouts(job, _TYPES_FIX_UNSAFE) == ("types",)
    assert not suite_checkouts.checkouts(job, TYPES)
    assert suite_checkouts.binds(_TESTS_FIX_UNSAFE)
    assert not suite_checkouts.binds(_TYPES_RELEASED)


def test_the_tests_as_released_are_an_earlier_runs(tmp_path: Path) -> None:
    """Those at the suite's tag, of any version, read by this parser, on the same checkout, latest first.

    Latest by when each run started, not by its files' times, which a checkout sets at once. Each
    says whose run it is: the run that ran them, where a run took its record from another. Not one
    stopped, nor this run's.
    """
    runs: Path = tmp_path / "runs"
    job: Job = _job(runs / "this")
    assert not suite_steps.earlier(job)
    found: Record = _keyed(_PASSED)
    written: tuple[tuple[str, str, Record], ...] = (
        ("old", "0.3.6", found),
        ("other-tag", "dev", found | {"tag": "0"}),
        ("other-parser", "dev", found | {"parser": "0"}),
        ("other-checkout", "dev", _keyed(_FAILED, _E2)),
        ("stopped", "dev", found | {"stopped": True}),
        ("copied", "dev", found | {"from": "older", "confirmed": "traced"}),
        ("this", "dev", found | {"seconds": 1.0}),
    )
    when: int
    folder: str
    version: str
    record: Record
    for when, (folder, version, record) in enumerate(written):
        Store(runs / folder).write("a", version, _RELEASED, record)
        facts: str = f'started = "2026-10-1{when}T09:00:00-07:00"\n'
        _ = (runs / folder / FACTS).write_text(facts, encoding=UTF8)
        os.utime(runs / folder / "records" / "a" / version / "tests-released.json", (10 - when, 10 - when))
    assert suite_steps.earlier(job) == [
        found | {"from": "older"},
        _keyed(_FAILED, _E2) | {"from": "other-checkout"},
        found | {"from": "old"},
    ]
    assert suite_steps.earlier(job, _E2) == [_keyed(_FAILED, _E2) | {"from": "other-checkout"}]
    # A committed run keeps its report alone, its records left out.
    reported: Path = runs / "reported"
    reported.mkdir()
    _ = (reported / FACTS).write_text('started = "2026-10-19T09:00:00-07:00"\n', encoding=UTF8)
    nested: Record = {"records": {"a": {"dev": {_RELEASED: found}}}}
    _ = (reported / "report.json").write_text(json.dumps(nested), encoding=UTF8)
    assert suite_steps.earlier(job)[0] == found | {"from": "reported"}


def test_an_earlier_runs_tests_are_taken_where_the_run_skips_them_or_the_trace_confirms_them(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """On the same checkout; the traced tests' outcome must equal the record's, where they ran."""
    runs: Path = tmp_path / "runs"
    job: Job = _job(runs / "this")

    def prepared(_job: Job, name: str) -> Path:
        return tmp_path / name

    def installed(_root: Path) -> str:
        return "e1"

    monkeypatch.setattr(suite_steps, _PREPARED, prepared)
    monkeypatch.setattr(corpus_suite, _INSTALLED, installed)
    assert suite_steps.taken(job) is None
    Store(runs / "old").write("a", _V0_3_6, _RELEASED, _keyed(_PASSED))
    assert suite_steps.taken(job) is None  # the run runs them, and nothing confirms the record
    job.store.write("a", job.recorded, TRACED, _FAILED | {"stopped": False})
    assert suite_steps.taken(job) is None
    job.store.write("a", job.recorded, TRACED, _PASSED | {"stopped": False})
    assert suite_steps.taken(job) == _keyed(_PASSED) | {"from": "old", "confirmed": "traced"}
    Store(runs / "old").write("a", _V0_3_6, _RELEASED, _keyed(_PASSED, _E2))
    assert suite_steps.taken(job) is None  # another checkout's
    skipping: Job = job._replace(run=parse({"steps": {"tests": True, _RELEASED: False}}))
    job.store.write("a", job.recorded, TRACED, _FAILED | {"stopped": False})
    Store(runs / "old").write("a", _V0_3_6, _RELEASED, _keyed(_PASSED))
    assert suite_steps.taken(skipping) == _keyed(_PASSED) | {"from": "old"}


def _witnessed(base: Path, judged: dict[tuple[str, str], list[int]]) -> None:
    """Write what a witness process judged on the traced checkout `base`: each name's counts by annotation.

    The names on the lines `_listed` gives them.
    """
    out: Path = base / ".venv" / "corpus-suite-verdicts"
    out.mkdir(parents=True, exist_ok=True)
    names: tuple[str, ...] = ("x", "y", "z", "w")
    rows: list[_Written] = [
        ["src/a/a.py", names.index(name), name, annotation, counts, []]
        for (name, annotation), counts in judged.items()
    ]
    _ = (out / "1.json").write_text(json.dumps(rows), encoding=UTF8)


def _listed(job: Job, step: str, fixes: tuple[str, ...]) -> None:
    """Keep the fixes a fix step made (`<step>.fixes.jsonl`), each named, and its patch."""
    lines: list[str] = [
        json.dumps(
            {
                "path": "a.py",
                "line": index,
                "name": name,
                "annotation": "int",
                "tier": "certain",
                "kinds": ["literal"],
                "imports": [],
            },
        )
        for index, name in enumerate(fixes)
    ]
    _ = job.store.path("a", job.recorded, step, _FIXES_JSONL_SUFFIX).write_text(
        "".join(f"{line}\n" for line in lines),
    )
    _ = job.store.path("a", job.recorded, step, _PATCH_SUFFIX).write_text("patch\n")


def test_a_part_stands_for_another_by_its_fixes_patch(tmp_path: Path) -> None:
    """The same patch, whatever its run gave; or one that holds its own and ran as released."""
    job: Job = _job(tmp_path)
    job.store.path("a", job.recorded, "x").parent.mkdir(parents=True)
    _listed(job, FIX_UNSAFE, ("a", "b"))
    _listed(job, INFER_TRACE, ("a", "b", "c"))
    _listed(job, _INFER_TY, ("a", "b"))
    _listed(job, _INFER_BASEDPYRIGHT, ("d",))
    _listed(job, _FIX_CERTAIN, ("a",))
    _listed(job, _FIX_LIKELY, ("a", "b", "c"))
    job.store.write("a", job.recorded, _TESTS_FIX_UNSAFE, _FAILED)
    job.store.write("a", job.recorded, _TESTS_INFER_TRACE, _PASSED)
    job.store.write("a", job.recorded, _TESTS_FIX_LIKELY, {"implied": "infer-trace", "patch": "same"})

    def clean(record: Record) -> bool:
        return record[_COUNTS] == _PASSED[_COUNTS]

    assert suite_checkouts.standing(job, TESTS, _FIX_CERTAIN, clean) == {
        "implied": "infer-trace",
        "patch": "within",
    }
    assert suite_checkouts.standing(job, TESTS, _INFER_TY, clean) == {
        "implied": "fix-unsafe",
        "patch": "same",
    }
    assert suite_checkouts.standing(job, TESTS, _INFER_BASEDPYRIGHT, clean) is None
    assert suite_checkouts.standing(job, TYPES, _FIX_CERTAIN, clean) is None  # no types part has run
    job.store.write("a", job.recorded, _TESTS_INFER_TRACE, _FAILED)
    assert suite_checkouts.standing(job, TESTS, _FIX_CERTAIN, clean) is None
    # The tests after every source's fixes at once stand for each fix's where they're the released tests'.
    job.store.write("a", job.recorded, _TESTS_INFER_UNION, _PASSED)
    step: str
    for step in ("fix-certain", "fix-unsafe", "infer-ty", "infer-basedpyright", "infer-trace"):
        assert suite_checkouts.standing(job, TESTS, step, clean) == {"implied": _UNION, "patch": "union"}
    assert suite_checkouts.standing(job, TYPES, _INFER_TY, clean) is None  # the type checks, never
    job.store.write("a", job.recorded, _TESTS_INFER_UNION, _FAILED)
    assert suite_checkouts.standing(job, TESTS, _FIX_CERTAIN, clean) is None
    assert suite_checkouts.standing(job, TESTS, _INFER_TY, clean) == {
        "implied": "fix-unsafe",
        "patch": "same",
    }
    bare: Job = _job(tmp_path / "bare")  # a version that lists no fixes: a tier's are the guesses'
    bare.store.write("a", bare.recorded, _TESTS_FIX_UNSAFE, _PASSED)
    assert suite_checkouts.standing(bare, TESTS, _FIX_CERTAIN, clean) == {
        "implied": "fix-unsafe",
        "patch": "within",
    }
    assert suite_checkouts.standing(bare, TESTS, _INFER_TY, clean) is None


def test_a_checkouts_environment_and_the_parser_key_a_record(tmp_path: Path) -> None:
    """A clone with no environment hashes to nothing's; the parser's key is its source's."""
    assert corpus_suite.installed(tmp_path) == hashlib.sha256(b"").hexdigest()
    assert len(corpus_suite.parser()) == _KEY
    assert corpus_suite.parser() == corpus_suite.parser()


def test_the_tests_gather_their_parts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A tier the guesses' run stands for is theirs; a fixed run that differs runs again, as released does."""
    job: Job = _job(tmp_path)
    parts: dict[str, Record] = {
        _RELEASED: _PASSED | {"tag": "1", "seconds": 3.0, "stopped": False},
        "tests-infer-union": _FAILED,
        "tests-fix-unsafe": _PASSED,
        "tests-fix-certain": {"implied": _WHOLE},
        "tests-infer-ty": _FAILED,
        "tests-infer-trace": {"implied": "infer-ty", "patch": "same"},
    }
    name: str
    record: Record
    for name, record in parts.items():
        job.store.write("a", job.recorded, name, record)
    again: list[str] = []

    def fixed_run(_job: Job, step: str, kept: str, _base: Path) -> corpus_suite.Outcome:
        again.append(f"{step}{kept}")
        return corpus_suite.Outcome({"passed": 1, "failed": 1}, frozenset({"t::f"}))

    def prepared(_job: Job, name: str) -> Path:
        return tmp_path / name

    def reset(_root: Path, _suite: Suite) -> None:
        pass

    def tested(_root: Path, _suite: Suite, _keep: Path | None, _data: Path | None) -> corpus_suite.Outcome:
        return corpus_suite.Outcome({"passed": 2}, frozenset())

    monkeypatch.setattr(suite_steps, _PREPARED, prepared)
    monkeypatch.setattr(suite_steps, _FIXED_RUN, fixed_run)
    monkeypatch.setattr(corpus_suite, _RESET, reset)
    monkeypatch.setattr(corpus_suite, _TESTED, tested)
    gathered: Record = suite_steps.tests(job)
    assert again == ["infer-ty-again"]
    assert gathered[_SECONDS] == parts[_RELEASED][_SECONDS]
    assert (gathered[_VARIES], gathered[_SAMPLES]) == (False, {})
    fixed: dict[str, Record] = cast("dict[str, Record]", gathered["fixed"])
    assert list(fixed) == ["fix-certain", "fix-unsafe", "infer-ty", "infer-trace"]
    assert fixed[_FIX_CERTAIN][IMPLIED] == _WHOLE
    assert fixed[_INFER_TY][_NEW] == ["t::f"]
    assert fixed[INFER_TRACE] == fixed[_INFER_TY] | {"implied": "infer-ty", "patch": "same"}
    union: Record = cast("Record", gathered["union"])  # ran, differed, and isn't a row of the fixed runs
    assert (union[_SAME], union[_NEW]) == (False, ["t::f"])
    # Where the tests after every fix at once were the released tests', each part is theirs.
    for name in parts:
        if name != _RELEASED:
            job.store.write("a", job.recorded, name, {"implied": _UNION, "patch": "union"})
    job.store.write("a", job.recorded, _TESTS_INFER_UNION, _PASSED)
    again.clear()
    stood: Record = suite_steps.tests(job)
    assert not again
    assert cast("Record", stood["union"])[_SAME] is True
    assert cast("dict[str, Record]", stood["fixed"])[_INFER_TY] == _PASSED | {
        "same": True,
        "new": [],
        "implied": _UNION,
        "patch": "union",
    }


_UNITED: Final = "t::u"  # a test the catalog names, failed after every fix at once alone


def test_a_test_the_catalog_names_the_union_alone_failed_is_listed_apart(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """No other run failed it, so only the union's own run can name it: not new, and no difference."""
    job: Job = _job(tmp_path)
    job = job._replace(tree=job.tree._replace(suite=_SUITE._replace(differs=((_UNITED, "its order"),))))
    name: str
    job.store.write("a", job.recorded, _RELEASED, _PASSED | {"tag": "1", "seconds": 3.0, "stopped": False})
    for name in ("tests-fix-unsafe", "tests-infer-ty", "tests-infer-trace", "tests-fix-certain"):
        job.store.write("a", job.recorded, name, _PASSED)
    job.store.write("a", job.recorded, _TESTS_INFER_UNION, _FAILED | {"failed": [_UNITED]})

    def tested(_root: Path, _suite: Suite, _keep: Path | None, _data: Path | None) -> corpus_suite.Outcome:
        return corpus_suite.Outcome({"passed": 2}, frozenset())

    monkeypatch.setattr(corpus_suite, _TESTED, tested)
    union: Record = cast("Record", suite_steps.tests(job)["union"])
    assert (union[_NEW], union[_NAMED], union[_DIFFERS]) == ([], [_UNITED], False)


def test_sqlalchemys_order_dependent_failures_are_named_as_a_run_records_them() -> None:
    """The four `test_compare.py` failures a worker given `test_metadata.py` first has, as recorded then."""
    sqlalchemy: catalog.Suite | None = catalog.load().entries["sqlalchemy"].suite
    assert sqlalchemy is not None
    recorded: frozenset[str] = frozenset(
        {  # `mega-11-16-2026-1443`'s `tests-infer-union.json`, `failed`
            "test/sql/test_compare.py::CacheKeyTest::test_cache_key",
            "test/sql/test_compare.py::CompareAndCopyTest::test_all_present",
            "test/sql/test_compare.py::CompareAndCopyTest::test_compare_labels",
            "test/sql/test_compare.py::CompareAndCopyTest::test_copy_internals",
        },
    )
    assert suite_steps.told(sqlalchemy, [Outcome({"failed": len(recorded)}, recorded)]) == recorded


_Asked: TypeAlias = tuple[str, list[str]]  # a fix step asked for, and its extra options


def test_the_union_fixes_with_every_source_at_once(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Every checker's hints in the run's order, and the trace's where the tests ran traced."""
    job: Job = _job(tmp_path)
    asked: list[_Asked] = []

    def fix(_job: Job, step: str, extra: list[str]) -> Record:
        asked.append((step, list(extra)))
        return {"fixed": 1}

    def prepared(_job: Job, name: str) -> Path:
        return tmp_path / name

    monkeypatch.setattr(suite_steps, _FIX, fix)
    monkeypatch.setattr(suite_steps, _PREPARED, prepared)
    assert suite_steps.union(job) == {"fixed": 1}
    job.store.write("a", job.recorded, TRACED, {"error": "nothing runs its tests traced"})
    assert suite_steps.union(job) == {"fixed": 1}
    job.store.write("a", job.recorded, TRACED, _PASSED | {"summary": "2 passed"})
    _listed(job, _WHOLE, ("x", "y"))
    _listed(job, _INFER_TY, ("x", "y", "z"))
    _listed(job, _UNION, ("x", "y", "z", "w"))  # `w`: the trace's, which the witness wasn't told
    judged_by_witness: dict[tuple[str, str], list[int]] = {
        ("x", "int"): [2, 0, 0],
        ("y", "int"): [1, 1, 0],
        ("z", "int"): [0, 0, 1],
    }
    _witnessed(tmp_path / "traced", judged_by_witness)
    judged: Record = suite_steps.union(job)
    assert judged == {
        "fixed": 1,
        "told": {"certain": 2},
        "held": {"certain": 1},
        "differed": {"certain": 1},
        "unasked": {"certain": 1},
    }
    lines: list[Record] = jsonl.read(job.store.path("a", job.recorded, _UNION, _VERDICTS_JSONL_SUFFIX))
    assert [(each[_NAME], each[_ANNOTATION], each[_VERDICT]) for each in lines] == [
        ("x", "int", [2, 0, 0]),
        ("y", "int", [1, 1, 0]),
        ("z", "int", [0, 0, 1]),
        ("w", "int", [0, 0, 0]),
    ]
    trace: str = str(tmp_path / "traced" / corpus_suite.TRACE_FILE)
    turn: Final = "--infer-in-turn"  # one checker's servers at a time
    assert asked == [
        (_UNION, ["--unsafe-fixes", "--infer-with", "ty", turn]),
        (_UNION, ["--unsafe-fixes", "--infer-with", "ty", turn]),
        (_UNION, ["--unsafe-fixes", "--infer-with", "ty", turn, "--infer-from", trace]),
    ]
    assert set(suite_steps.waiting(job)) >= {_UNION, "tests-infer-union", "tests"}


def test_one_fixed_run_runs_again_for_each_outcome_with_a_failure_new_or_gone(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Against every released run: this run's, the traced tests' and earlier runs' on the same checkout.

    Not one whose failures are theirs, whatever its other counts; nor the released tests, where
    another run of theirs is there.
    """
    runs: Path = tmp_path / "runs"
    job: Job = _job(runs / "this")
    skipping: Record = {"counts": {"passed": 1, "skipped": 1}, "failed": []}
    parts: dict[str, Record] = {
        _RELEASED: _keyed(_PASSED),
        "traced": _FAILED | {"stopped": False},
        "tests-fix-certain": {"implied": _WHOLE},
        "tests-fix-unsafe": _FAILED,
        "tests-infer-ty": _FAILED | {"failed": ["t::g"]},
        "tests-infer-trace": _FAILED | {"failed": ["t::g"]},
    }
    name: str
    record: Record
    for name, record in parts.items():
        job.store.write("a", job.recorded, name, record)
    Store(runs / "old").write("a", _V0_3_6, _RELEASED, _keyed(skipping))
    Store(runs / "other").write("a", _V0_3_6, _RELEASED, _keyed(_PASSED, _E2))
    again: list[str] = []

    def fixed_run(_job: Job, step: str, kept: str, _base: Path) -> corpus_suite.Outcome:
        again.append(f"{step}{kept}")
        return corpus_suite.Outcome({"passed": 2}, frozenset())

    def tested(_root: Path, _suite: Suite, _keep: Path | None, _data: Path | None) -> corpus_suite.Outcome:
        raise AssertionError

    def prepared(_job: Job, name: str) -> Path:
        return tmp_path / name

    def reset(_root: Path, _suite: Suite) -> None:
        pass

    monkeypatch.setattr(suite_steps, _PREPARED, prepared)
    monkeypatch.setattr(suite_steps, _FIXED_RUN, fixed_run)
    monkeypatch.setattr(corpus_suite, _RESET, reset)
    monkeypatch.setattr(corpus_suite, _TESTED, tested)
    gathered: Record = suite_steps.tests(job)
    assert again == ["infer-ty-again"]  # `t::f` is the traced tests' own; one run for `t::g`'s outcome
    assert gathered[_SAMPLES] == {"traced": _FAILED, "old": skipping}
    assert gathered[_VARIES] is True
    assert _AGAIN not in gathered
    fixed: dict[str, Record] = cast("dict[str, Record]", gathered["fixed"])
    assert (fixed[FIX_UNSAFE][_DIFFERS], fixed[FIX_UNSAFE][_CALM]) == (False, True)
    assert fixed[FIX_UNSAFE][_AGAIN] == []
    assert fixed[_INFER_TY][_NEW] == fixed[INFER_TRACE][_NEW] == []
    assert fixed[_INFER_TY][_AGAIN] == fixed[INFER_TRACE][_AGAIN] == [{"counts": {"passed": 2}, "failed": []}]


def test_a_fixed_runs_failures_are_the_fixs_only_if_it_has_them_both_times() -> None:
    """And no released run does; a test the catalog names is listed apart, and is no difference."""
    released: Outcome = Outcome({"passed": 9, "skipped": 1}, frozenset())
    failing: Outcome = Outcome({"passed": 8, "failed": 1, "skipped": 1}, frozenset({_FAILING}))
    other: Outcome = Outcome({"passed": 8, "failed": 1, "skipped": 1}, frozenset({"tests/test_b.py::test_b"}))
    assert suite_steps.weighed([released], [released], frozenset()) == {
        "counts": released.counts,
        "failed": [],
        "same": True,
        "new": [],
    }
    twice: Record = suite_steps.weighed([failing, failing], [released, released], frozenset())
    assert (twice[_SAME], twice[_NEW], twice[_DIFFERS]) == (False, [_FAILING], True)
    once: Record = suite_steps.weighed([failing, other], [released, released], frozenset())
    assert (once[_NEW], once[_DIFFERS], len(cast("list[Record]", once["again"]))) == ([], False, 1)
    named: Record = suite_steps.weighed([failing, failing], [released, released], frozenset({_FAILING}))
    assert (named[_NEW], named[_NAMED], named[_DIFFERS]) == ([], [_FAILING], False)
    theirs: Record = suite_steps.weighed([failing, failing], [released, failing], frozenset())
    assert (theirs[_NEW], theirs[_GONE], theirs[_DIFFERS]) == ([], [], False)
    gone: Record = suite_steps.weighed([released, released], [failing, failing], frozenset())
    assert (gone[_GONE], gone[_DIFFERS]) == ([_FAILING], True)
    skipping: Outcome = Outcome({"passed": 8, "skipped": 2}, frozenset())
    moved: Record = suite_steps.weighed([skipping, skipping], [released, released], frozenset())
    assert (moved[_DIFFERS], moved[_CALM]) == (False, False)
    black: catalog.Suite | None = catalog.load().entries[_BLACK].suite
    assert black is not None
    assert [test.rpartition(_NODE_SEPARATOR)[2] for test, _ in black.differs] == ["test_piping"]
    flaky: Outcome = Outcome({}, frozenset({"tests/test_black.py::BlackTestCase::test_piping", _FAILING}))
    whole: catalog.Suite = black._replace(differs=(("tests/test_black.py", "its tests come and go"),))
    assert suite_steps.told(black, [flaky]) == suite_steps.told(whole, [flaky]) == flaky.failed - {_FAILING}
    assert corpus_suite.read("ERROR - 2026-10-13 - logged\nFAILED tests/test_a.py::test_a - x\n").failed == {
        _FAILING,
    }


def test_a_unittest_summary_names_its_failures_and_not_its_counts() -> None:
    """Django's runner heads each failure and error; its `FAILED (failures=N, ...)` line names none."""
    output: str = (
        "FAIL: test_a (pkg.tests.Case.test_a)\nTraceback...\n\nERROR: test_b (pkg.tests.Case.test_b)\n"
        "Traceback...\n\nRan 3 tests in 0.1s\n\nFAILED (failures=1, errors=1, skipped=1)\n"
    )
    found: Outcome = corpus_suite.read(output)
    assert found.failed == {"test_a (pkg.tests.Case.test_a)", "test_b (pkg.tests.Case.test_b)"}
    assert found.counts == {"ran": 3, "failures": 1, "errors": 1, "skipped": 1}


def test_a_pytest_failure_is_named_whole_before_its_reason() -> None:
    """A parametrized id may hold a space (`test_x[a b]`); the ` - reason` after it varies between runs.

    A captured log record (its level padded to eight columns, then `logger:file:line`) names no test.
    """
    output: str = (
        "FAILED tests/test_a.py::test_x[a b] - AssertionError: 1 != 2\n"
        "ERROR tests/test_a.py::test_y - RuntimeError\nERROR - 2026-10-13 12:00:00 - pkg - a logged line\n"
        'ERROR    sphinx.util.docutils:logging.py:141 Duplicate target name: "section"\n'
        "=== 1 failed, 1 error, 2 passed in 0.10s ===\n"
    )
    found: Outcome = corpus_suite.read(output)
    assert found.failed == {"tests/test_a.py::test_x[a b]", "tests/test_a.py::test_y"}
    assert found.counts == {"failed": 1, "error": 1, "passed": 2}


_JUNIT: Final = """<?xml version="1.0" encoding="utf-8"?>
<testsuites><testsuite name="pytest" tests="5">
<testcase classname="tests.test_a" name="test_x[a b]" file="tests/test_a.py" line="3" time="0.25"/>
<testcase classname="tests.test_a.TestB" name="test_y" file="tests/test_a.py" line="9" time="0.5">
<failure message="assert 1 == 2">Traceback</failure></testcase>
<testcase classname="tests.test_a.TestB.Inner" name="test_z" file="tests/test_a.py" line="12" time="0">
<error message="RuntimeError">Traceback</error></testcase>
<testcase classname="tests.sub.test_c" name="test_s" file="tests/sub/test_c.py" line="1" time="0.01">
<skipped type="pytest.skip" message="needs a server"/></testcase>
<testcase classname="tests.sub.test_c" name="test_f" file="tests/sub/test_c.py" line="5" time="0.02">
<skipped type="pytest.xfail" message="known"/></testcase>
<testcase classname="tests.sub.test_c.TestD" name="test_m" file="../../old/run0/tests/sub/test_c.py"
 time="0"/>
</testsuite></testsuites>
"""


# Run where pytest's rootdir is above the checkout, and a method its class inherits (`file` the base's).
_ABOVE: Final = """<testsuites><testsuite name="pytest" tests="2">
<testcase classname="suites.pkg-1.2-run0.tests.test_a" name="test_x"
 file="suites/pkg-1.2-run0/tests/test_a.py" time="0"/>
<testcase classname="suites.pkg-1.2-run0.tests.test_api.TestImage" name="test_load"
 file="suites/pkg-1.2-run0/tests/validators.py" time="0"/>
</testsuite></testsuites>
"""


def test_a_junit_report_names_each_test(tmp_path: Path) -> None:
    """Each test's node id is written back from its file and the classes after it, with its outcome."""
    report: Path = tmp_path / "part0.xml"
    _ = report.write_text(_JUNIT, encoding=UTF8)
    assert corpus_suite.junit_tests(report) == [
        corpus_suite.Test("tests/test_a.py::test_x[a b]", _PASSED_2, 0.25),
        corpus_suite.Test("tests/test_a.py::TestB::test_y", _FAILED_OUTCOME, 0.5),
        corpus_suite.Test("tests/test_a.py::TestB::Inner::test_z", _ERROR, 0.0),
        corpus_suite.Test("tests/sub/test_c.py::test_s", _SKIPPED, 0.01, "needs a server"),
        corpus_suite.Test("tests/sub/test_c.py::test_f", _XFAILED, 0.02, "known"),
        # A file outside the checkout: the path a cached rewritten module was compiled at.
        corpus_suite.Test("tests/sub/test_c.py::TestD::test_m", _PASSED_2, 0.0),
    ]
    # The class names start with the checkout's own path.
    checkout: Path = tmp_path / "suites" / "pkg-1.2-run0"
    (checkout / "tests").mkdir(parents=True)
    _ = (checkout / "tests" / "test_api.py").write_text("", encoding=UTF8)
    _ = report.write_text(_ABOVE, encoding=UTF8)
    assert [test.id for test in corpus_suite.junit_tests(report, checkout)] == [
        "tests/test_a.py::test_x",
        "tests/test_api.py::TestImage::test_load",
    ]
    _ = report.write_text("<testsuites>", encoding=UTF8)
    assert not corpus_suite.junit_tests(report)
    assert not corpus_suite.junit_tests(tmp_path / "none.xml")


def test_pytests_tests_are_read_from_their_junit_reports(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A part run by pytest writes one; every part's read gives the failed tests exactly, and a line a test.

    A logged `ERROR - ...` line names no test then. A part that wrote none leaves the text to say,
    and tests pytest doesn't run write none.
    """
    suite: Suite = Suite("", "", "", (), PYTEST)
    data: Path = tmp_path / "records" / "tests-released.tests.jsonl"
    text: str = (
        "ERROR - 2026-10-13 - logged\nFAILED tests/test_a.py::test_y - x\n=== 2 failed, 3 passed in 0.1s\n"
    )
    written: list[bool] = [True]
    ran: list[list[str]] = []

    def completed(args: list[str], *_args: object, **_options: object) -> SimpleNamespace:
        ran.append(args)
        report: str = next((word for word in args if word.startswith(_JUNITXML_OPTION)), "").partition("=")[2]
        if written[0] and report:
            _ = Path(report).write_text(_JUNIT, encoding=UTF8)
        return SimpleNamespace(stdout=text, stderr="")

    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    found: Outcome = corpus_suite.tested(tmp_path, suite, None, data)
    assert ran[0][-2:] == ["-o", "junit_family=xunit1"]  # no parts: the report's words end the command
    assert found.failed == {"tests/test_a.py::TestB::test_y", "tests/test_a.py::TestB::Inner::test_z"}
    assert found.counts == {"failed": 2, "passed": 3}
    lines: list[Record] = [json.loads(line) for line in data.read_text(encoding=UTF8).splitlines()]
    assert [(line[_ID], line[_OUTCOME], line[_SECONDS]) for line in lines][:2] == [
        ("tests/test_a.py::test_x[a b]", "passed", 0.25),
        ("tests/test_a.py::TestB::test_y", "failed", 0.5),
    ]
    written[0] = False
    assert corpus_suite.tested(tmp_path, suite, None, None).failed == {"tests/test_a.py::test_y"}
    raw: Suite = Suite("", "", "", (), ("python", "-m", "unittest"))
    assert corpus_suite.tested(tmp_path, raw, None, None).failed == {"tests/test_a.py::test_y"}
    assert not any(word.startswith(_JUNITXML_OPTION) for word in ran[-1])


def test_a_failed_clone_or_submodule_fetch_says_gits_error_and_goes_no_further(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The corpus, the git command and git's output; not a settings file missing from no checkout."""
    ran: list[list[str]] = []

    def completed(args: list[str], *_args: object, **_options: object) -> SimpleNamespace:
        ran.append(list(args))
        return SimpleNamespace(returncode=128, stdout="", stderr=_GIT_FAILED)

    monkeypatch.setattr(corpus_suite, _WORK, tmp_path)
    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    with pytest.raises(RuntimeError, match=f"^a: git clone failed:\n{_GIT_FAILED}$"):
        _ = corpus_suite.checkout("a", _SUITE)
    assert [args[:2] for args in ran] == [["git", "clone"]]
    assert not (tmp_path / "a-1").exists()
    (tmp_path / "a-1" / ".git" / "info").mkdir(parents=True)  # cloned, its submodules not yet fetched
    ran.clear()
    with pytest.raises(RuntimeError, match=f"^a: git submodule failed:\n{_GIT_FAILED}$"):
        _ = corpus_suite.checkout("a", _SUITE._replace(submodules=True, install=(("pip", "install", "."),)))
    assert [args[:2] for args in ran] == [["git", "submodule"]]  # nothing installed after it


def test_tests_python_c_runs_are_traced_on_their_workers(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The code and its arguments under the tracer, the interpreter's own options before it.

    As Django's `runtests.py` runs, its workers forked: each records itself (`constricter.trace`).
    """
    code: str = "import runpy; runpy.run_path('tests/runtests.py', run_name='__main__')"
    suite: Suite = _SUITE._replace(tests=("python", "-Wall", "-c", code, "--parallel={workers}"), most=4)
    ran: list[list[str]] = []

    def reset(_root: Path, _suite: Suite) -> None:
        pass

    def completed(args: list[str], *_args: object, **_options: object) -> SimpleNamespace:
        ran.append(args)
        return SimpleNamespace(stdout="Ran 2 tests in 0.1s\n\nOK\n", stderr="")

    monkeypatch.delenv(corpus_suite.TRACER_VARIABLE, raising=False)
    monkeypatch.setattr(corpus_suite, _RESET, reset)
    monkeypatch.setattr(corpus_suite, _COMPLETED, completed)
    assert corpus_suite.traced(tmp_path, suite) is not None
    tracer: list[str] = ["-m", "constricter.trace", "--output", corpus_suite.TRACE_FILE, "--root", "."]
    workers: str = f"--parallel={corpus_suite.workers(suite)}"
    assert ran == [[str(tmp_path / ".venv" / "bin" / "python"), "-Wall", *tracer, "-c", code, workers]]
    assert not corpus_suite.traceable(_SUITE._replace(tests=("python", "runtests.py")))  # nor a script


_FILLED: Final = """def f(items, flag):
    params = {}
    for name, value in items:
        if flag:
            param = str(value)
        else:
            param = value + 1
        params[name] = param
    return params
"""
_FILLED_FIXED: Final = _FILLED.replace(
    "    params = {}\n",
    "    params: dict[str, int | float] = {}\n    name: str\n",
)


def test_a_new_error_is_blamed_on_the_fix_whose_type_it_quotes(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`params[name] = param`: the error quotes `params`' value type, not `name: str`'s, declared after it."""

    def head(_args: Sequence[str], _cwd: Path) -> str:
        return _FILLED  # the file as `HEAD` has it

    monkeypatch.setattr(suite_checks, _OUTPUT, head)
    _ = (tmp_path / "m.py").write_text(_FILLED_FIXED, encoding=UTF8)
    message: str = (
        'Incompatible types in assignment (expression has type "int | str", target has type "int | float")'
    )
    fixes: list[blame.Fix] = [
        blame.Fix("m.py", 2, "params", "dict[str, int | float]", _COPY_FILLED, unsafe=True),
        blame.Fix("m.py", 3, _NAME, "str", _ASSIGNED_LOOP, unsafe=False, likely=True),
    ]
    compared: suite_checks.Compared = suite_checks.blamed(
        tmp_path,
        [blame.Complaint("m.py", 9, message)],
        [],
        ({"m.py": fixes}, ""),
    )
    assert [each.fix for each in compared.new] == [fixes[0]]
