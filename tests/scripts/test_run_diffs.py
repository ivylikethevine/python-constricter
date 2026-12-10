"""The tools that compare corpus runs: `run_fixes_diff`, `version_diff` and `corpus_quadrants`."""

from pathlib import Path
from typing import Final

import pytest

from constricter.source.words import UTF8
from scripts import corpus_quadrants, run_fixes_diff, version_diff
from tests.corpus.archive import Record
from tests.corpus.pipeline import CHECK, TIMING
from tests.corpus.run_config import DEV
from tests.scripts.runs import lines, record

_COMPILED: Final = "compiled"
_FAILURES: Final = "tests-fix-certain.tests.jsonl"
_FIXES: Final = "fix-certain.fixes.jsonl"
_FIX_CERTAIN: Final = "fix-certain"
_LARGE: Final = "large"
_PIP: Final = "pip"
_PURE: Final = "pure"
_SMALL: Final = "small"

_FIX: Record = {"path": "a.py", "line": 3, "name": "x", "annotation": "int", "tier": "certain"}


def test_a_fix_withdrawn_and_one_added_are_counted_by_corpus(tmp_path: Path) -> None:
    """A fix is keyed without its line: one that moved is the same fix."""
    old: Path = tmp_path / "old"
    new: Path = tmp_path / "new"
    _ = lines(old, _PIP, DEV, _FIXES, [_FIX, {**_FIX, "name": "gone"}])
    _ = lines(new, _PIP, DEV, _FIXES, [{**_FIX, "line": 9}, {**_FIX, "name": "new"}])
    said: list[str] = run_fixes_diff.compared(old, new, ["fix-certain"], rows=5)
    assert said == [
        "-- fix-certain: corpus, withdrawn, added",
        f"{'pip':<22}{1:>6}{1:>6}",
        "  - a.py: gone: int (certain)",
        "  + a.py: new: int (certain)",
    ]


def test_new_failures_are_told_from_old_ones(tmp_path: Path) -> None:
    """A test failing only in the new run is `+`, only in the old one `-`; errors count as failures."""
    old: Path = tmp_path / "old"
    new: Path = tmp_path / "new"
    _ = lines(old, _PIP, DEV, _FAILURES, [{"id": "t1", "outcome": "failed"}])
    _ = lines(new, _PIP, DEV, _FAILURES, [{"id": "t2", "outcome": "error"}])
    assert run_fixes_diff.failures(old, new, ["fix-certain"]) == [
        "fix-certain pip + t2",
        "fix-certain pip - t1",
    ]


def test_the_runs_diff_prints_every_step_by_default(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """With no `--step`, each fix step gets its header."""
    old: Path = tmp_path / "old"
    new: Path = tmp_path / "new"
    _ = lines(old, _PIP, DEV, _FIXES, [_FIX])
    _ = lines(new, _PIP, DEV, _FIXES, [_FIX])
    assert run_fixes_diff.main([str(old), str(new), "--failures"]) == 0
    printed: str = capsys.readouterr().out
    assert printed.count("-- ") == len(run_fixes_diff.STEPS)


def test_two_versions_differ_by_their_first_differing_record(tmp_path: Path) -> None:
    """The check's files first, then each fix step's fixes, then its broken files."""
    one: Path = tmp_path / "records" / "pip" / "pure"
    other: Path = tmp_path / "records" / "pip" / "compiled"
    found: list[str | None] = []
    _ = record(tmp_path, _PIP, _PURE, CHECK, {"files": 3})
    _ = record(tmp_path, _PIP, _COMPILED, CHECK, {"files": 3})
    found.append(version_diff.differs(one, other))
    _ = lines(tmp_path, _PIP, _PURE, _FIXES, [_FIX])
    _ = lines(tmp_path, _PIP, _COMPILED, _FIXES, [_FIX])
    _ = record(tmp_path, _PIP, _COMPILED, _FIX_CERTAIN, {"broken": ["a.py"]})
    found.append(version_diff.differs(one, other))
    _ = lines(tmp_path, _PIP, _COMPILED, _FIXES, [{**_FIX, "tier": "likely"}])
    found.append(version_diff.differs(one, other))
    _ = record(tmp_path, _PIP, _COMPILED, CHECK, {"files": 4})
    found.append(version_diff.differs(one, other))
    assert found == [
        None,
        "fix-certain: broken differs",
        "fix-certain: 2 fixes differ, first ('a.py', 3, 'x', 'int', 'certain')",
        "check: files differ (3 against 4)",
    ]


def test_the_versions_are_the_run_files_and_dev_is_its_label(tmp_path: Path) -> None:
    """`dev` is recorded as `<label>+dev`; a version given as `NAME=SPEC` is its name."""
    _ = (tmp_path / "run.toml").write_text('[run]\nversions = ["dev", "0.4.10=pypi"]\n', encoding=UTF8)
    _ = record(tmp_path, _PIP, "0.4.10", CHECK, {})
    _ = record(tmp_path, _PIP, "abc+dev", CHECK, {})
    assert version_diff.named(tmp_path) == ["abc+dev", "0.4.10"]


def test_the_versions_diff_exits_one_where_a_corpus_differs(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Their timings' ratio is told beside, by the median over the corpora."""
    _ = record(tmp_path, _PIP, "a", CHECK, {"files": 1})
    _ = record(tmp_path, _PIP, "b", CHECK, {"files": 2})
    _ = record(tmp_path, _PIP, "a", TIMING, {"median one": 4.0})
    _ = record(tmp_path, _PIP, "b", TIMING, {"median one": 2.0})
    assert version_diff.main([str(tmp_path), "a", "b"]) == 1
    assert capsys.readouterr().out.splitlines() == [
        f"{tmp_path.name}: a against b",
        "  pip: check: files differ (1 against 2)",
        "0 of 1 corpora the same",
        "b: 2.00 times as fast by 'median one', the median of 1 corpora",
    ]
    assert version_diff.main([str(tmp_path), "a"]) == 1


def test_the_corpora_split_at_the_medians_of_files_and_seconds(tmp_path: Path) -> None:
    """A step's seconds are what it used, else its own; the files are the check's."""
    _ = record(tmp_path, _SMALL, DEV, CHECK, {"files": 1, "used": {"seconds": 1.0, "cpu": 2.0}})
    _ = record(tmp_path, _LARGE, DEV, CHECK, {"files": 9, "seconds": 50.0})
    _ = record(tmp_path, _LARGE, DEV, _FIX_CERTAIN, {"used": {"seconds": 50.0}})
    found: list[corpus_quadrants.Row] = corpus_quadrants.rows([tmp_path])
    assert sorted(found) == [
        corpus_quadrants.Row(_LARGE, 9, 100.0, 0.0),
        corpus_quadrants.Row(_SMALL, 1, 1.0, 2.0),
    ]
    said: list[str] = corpus_quadrants.grouped(found)
    assert said[:1] == ["median files 5, median wall seconds 50"]
    assert [line.rpartition(" ")[2] for line in said[2:]] == ["fast-small", "slow-large"]
    assert corpus_quadrants.main([str(tmp_path)]) == 0
