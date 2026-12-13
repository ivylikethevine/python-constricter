"""The corpus runner's records, and the outputs made from them: reports, tables and docs/RUNS.md."""

import csv
import json
from collections.abc import Sequence
from pathlib import Path
from typing import IO, Final, TypeAlias, cast

import pytest

from constricter.source.words import UTF8
from tests.corpus import corpus_guesses, pipeline, render, report_tables
from tests.corpus.archive import RECORDS
from tests.corpus.pipeline import (
    CENSUS,
    COVERAGE,
    FIX_UNSAFE,
    INFER_UNION,
    ROWS,
    TESTS,
    TIMING,
    TRACED,
    TYPES,
    Measured,
    Record,
    Store,
)
from tests.corpus.recorded import SHARE, USED
from tests.corpus.run_config import CERTAIN, JSON, LIKELY, MARKDOWN, UNSAFE, Run, parse
from tests.corpus.trees import Tree

_ATTR: Final = "attr"
_CHECKED_KEY: Final = "checked"
_ERRORS: Final = "errors"
_FIX: Final = "fix"
_FIX_LIKELY: Final = "fix-likely"
_LABEL: Final = "label"
_LEVELS: Final = "levels"
_OFFENCES: Final = "offences"
_ONE_TYPE: Final = "one-type"
_PATH: Final = "path"
_RESAMPLED: Final = "resampled"
_SEEN: Final = "seen"
_STEPS: Final = "steps"
_TABLES: Final = "tables"
_TIMING_CSV: Final = "timing.csv"
_TYPE_ERRORS: Final = "type-errors"
_UNCOUNTED: Final = "uncounted"
_VERDICT: Final = "verdict"

_CALL: Final = "call"
_FIXES_2: Final = "fixes"
_FIXES_JSONL_SUFFIX: Final = ".fixes.jsonl"
_FIX_CERTAIN: Final = "fix-certain"
_INFER_TY: Final = "infer-ty"
_RC_DEV: Final = "rc+dev"
_STDLIB: Final = "standard library"
_UNSHARED: Final = "unshared"
_VERDICTS_JSONL_SUFFIX: Final = ".verdicts.jsonl"

_Nested: TypeAlias = dict[str, dict[str, dict[str, Record]]]  # corpus, version, step
_Rows: TypeAlias = list[list[str]]  # a CSV table, read back
_Named: TypeAlias = list[tuple[str, str]]  # a fix step's fixes, by name and annotation
_Outcomes: TypeAlias = list[tuple[str, str]]  # a run's tests, by id and outcome
_WARNING: Final = "a warning\n"
_CRLF: Final = b"\r\n"  # a line's end that git keeps as LF
_PUBLISHED: Final = "- [constricter rc](runs/rc.md)\n"  # in RUNS.md: `dev` under the run's label
_SECTION: Final = "## constricter rc+dev"
# The Markdown's cells for what was fixed, likely and guessed on top, broken, and left by each second pass.
_FIXES: Final = "| 2 (33.3%) | 1 (16.7%) | 2 (33.3%) |      0 |    0 |            1 |"
_COUNTED: Final[Record] = {"untyped": 6, "guessed": 2, "unfixed": 2, "unparsed": 0, "shapes": {"call": 2}}
_INFERRED: Final = "| standard library | infer-ty |     5 |       2 |      1 |     2 |      0 |    0 |"
_TESTED_ROW: Final = (
    "| fix-unsafe                  | False            | 1 failed, 8 passed        |"
    "            1 |    0 |     0 |"
)
_SUPER: Final = "# Super corpora\n"
_SUPER_INDEX: Final = (
    "# Corpus runs\n\n## Other\n\nkept\n\n## Runs\n\n- [Super corpora](runs/super-corpora.md)\n"
)
_SET_ROW: Final = "| unsafe      | constructor    |     2 |         |      2 |       |"
_PROSE: Final = 100  # the width Prettier fills prose to
_OLD: Final = "\nold\n"  # a section a run's replaces
_MACHINE: Final = "constricter 0.3.6 (`abc`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=0`"
_TOOK: Final = "The run took 25 minutes."
_STEP_ROW: Final = "| standard library | check |    10.0 |        25.0 |  2.5 |     9.5 |"
_DIFFERS: Final = "- standard library, rc+dev, tests: the tests differ after fix-unsafe: 1 new"
_TYPED_ROW: Final = "| standard library | fix-unsafe |      8 |   1 |    0 |      1 file changed |"
_COUNTED_ROW: Final = "| standard library |       6 |       2 |       2 |        0 |"
_FAILED: Final = "tests/test_a.py::test_a"
_TESTED: Final[Record] = {
    "seconds": 8.0,
    "from": "earlier-run",
    "released": {"counts": {"passed": 9, "skipped": 1}, "failed": []},
    "fixed": {
        "fix-unsafe": {
            "counts": {"passed": 8, "failed": 1},
            "failed": [_FAILED],
            "same": False,
            "new": [_FAILED],
        },
        "infer-ty": {"error": "error: patch failed"},
        "fix-certain": {
            "counts": {"passed": 9, "skipped": 1},
            "same": True,
            "new": [],
            "implied": "fix-unsafe",
        },
    },
}
_NEW: Final[Record] = {
    "path": "a.py",
    "line": 3,
    "message": "no",
    "kind": "copy (guess)",
    "fix": {"name": "x", "annotation": "int", "line": 2},
}
_TYPED: Final[Record] = {
    "released": 7,
    "fixed": {
        "fix-unsafe": {
            "change": "1 file changed",
            "errors": 8,
            "gone": 0,
            "new": [_NEW],
            "kinds": {"copy (guess)": 1},
        },
        "infer-ty": {"error": "error: patch failed"},
    },
}
_TRACED: Final[Record] = {
    "seconds": 40.0,
    "summary": "9 passed",
    "resting": 3,
    "told": {"certain": 2, "guess": 1},
    "held": {"certain": 2},
    "differed": {"guess": 1},
}
_TIMED: Final[Record] = {
    "jobs": 0,
    "one": [2.0, 4.0],
    "every": [1.0, 1.0],
    "median one": 3.0,
    "median every": 1.0,
}
_COUNTED_TIMING: Final[Record] = {
    "by": "hyperfine",
    "one instructions": [1_400_000_000, 1_600_000_000],
    "median one instructions": 1_500_000_000,
    "every instructions": [2_000_000_000, 2_000_000_000],
    "median every instructions": 2_000_000_000,
}
_SHAPE: Final = "empty list"  # an unfixed binding's value, as the census names it
_BINDING: Final = json.dumps(
    {
        "corpus": "standard library",
        "path": "a.py",
        "line": 1,
        "name": "x",
        "code": "LVA001",
        "fixed": False,
        "unsafe": False,
        "scope": "function",
        "annotated": True,
        "binding": "assign",
        "shape": _SHAPE,
        "dotted": "",
        "origin": "",
        "source": "[]",
    },
)
# A call with no fix, and the check's reason; a row kept before there were reasons (`_BINDING`) has none.
_REFUSED: Final = json.dumps(
    {
        **json.loads(_BINDING),
        "line": 2,
        "shape": "call: self.method()",
        "source": "self.load()",
        "unfixed": "receiver",
    },
)
_CHECKED: Final[Record] = {
    "files": 2,
    "codes": {"LVA001": 5, "LVA004": 1},
    "levels": {"relaxed": [0, 6], "strict": [5, 1], "constrict": [6, 0], "suffocate": [6, 0]},
    "offered": {"certain": 2, "likely": 1, "guess": 1},
    "seconds": 0.1,
}


def _read_tables(paths: Sequence[Path]) -> dict[str, _Rows]:
    """Read each CSV table at `paths`.

    Returns:
      Their rows, by name.

    """
    found: dict[str, _Rows] = {}
    path: Path
    for path in paths:
        file: IO[str]
        with path.open(encoding=UTF8, newline="") as file:
            found[path.stem] = list(csv.reader(file))
    return found


def _fixed(count: int, tiers: dict[str, int], left: int = 0) -> Record:
    return {
        "fixed": count,
        "tiers": tiers,
        "sets": {"call": {"certain": min(count, 2)}, "constructor": {"likely": count - min(count, 2)}},
        "broken": 0,
        "left": left,
        "typed": [4 + count, 10],
        "seconds": 0.1,
    }


def test_hyperfines_runs_are_read_with_their_instructions_where_every_run_counted_them() -> None:
    """Read hyperfine 2's measurements as the seconds and the instructions, and 1's times as the seconds."""
    first: Measured = {"time_wall_clock": {"value": 1.001}, "instructions": {"value": 7.0}}
    second: Measured = {"time_wall_clock": {"value": 2.004}, "instructions": {"value": 9.0}}
    uncounted: Measured = {"time_wall_clock": {"value": 2.004}, "instructions": {"value": None}}
    measured: pipeline.Timed = pipeline.hyperfined({"results": [{"measurements": [first, second]}]})
    assert measured == pipeline.Timed([1.0, 2.0], [7, 9])
    assert pipeline.hyperfined({"results": [{"measurements": [first, uncounted]}]}).instructions == []
    assert pipeline.hyperfined({"results": [{"times": [1.004, 2.0]}]}) == pipeline.Timed([1.0, 2.0], [])


def test_the_timing_table_has_the_instructions_where_hyperfine_counted_them(tmp_path: Path) -> None:
    """Give a record of hyperfine's instructions' medians, in billions, and what timed it."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    store.write(tree.name, _RC_DEV, pipeline.TIMING, _TIMED | _COUNTED_TIMING)
    run: Run = parse({"run": {"label": "rc"}})
    written: dict[str, Path] = {
        path.name: path for path in render.write(render.gathered(run, store, [tree]), tmp_path, {})
    }
    counted: Path = written[_TIMING_CSV]
    file: IO[str]
    with counted.open(encoding=UTF8, newline="") as file:
        assert list(csv.reader(file))[1][6:] == ["1.5", "2.0", "hyperfine", "no"]


def _recorded(root: Path) -> tuple[Store, Tree]:
    """Write a record of every step of one corpus with one version, `rc+dev`, under `root`.

    Returns:
      The store, and the corpus's tree.

    """
    tree: Tree = Tree(_STDLIB, "3.14", root)
    store: Store = Store(root)
    assert store.read(tree.name, _RC_DEV, pipeline.CHECK) is None
    store.write(tree.name, _RC_DEV, pipeline.CHECK, _CHECKED | {"used": USED})
    store.write(tree.name, _RC_DEV, _FIX_CERTAIN, _fixed(2, {"certain": 2}))
    store.write(tree.name, _RC_DEV, _FIX_LIKELY, _fixed(3, {"certain": 2, "likely": 1}, left=1))
    store.write(tree.name, _RC_DEV, FIX_UNSAFE, _fixed(4, {"certain": 2, "likely": 1, "guess": 1}))
    store.write(tree.name, _RC_DEV, pipeline.COVERAGE, {"typed": [4, 10]})
    store.write(tree.name, _RC_DEV, _INFER_TY, _fixed(5, {"certain": 2, "likely": 1, "guess": 2}))
    store.write(tree.name, _RC_DEV, pipeline.CENSUS, _COUNTED)
    _ = store.path(tree.name, _RC_DEV, pipeline.CENSUS, ROWS).write_text(
        f"{_BINDING}\n{_REFUSED}\n",
        encoding=UTF8,
    )
    store.write(tree.name, _RC_DEV, pipeline.TESTS, _TESTED)
    store.write(tree.name, _RC_DEV, pipeline.TYPES, _TYPED)
    store.write(tree.name, _RC_DEV, pipeline.TRACED, _TRACED)
    store.write(tree.name, _RC_DEV, pipeline.TIMING, _TIMED)
    return store, tree


def test_every_output_is_made_from_the_records(tmp_path: Path) -> None:
    """The JSON, the Markdown and each CSV table give the same counts: the records'."""
    run: Run = parse({"run": {"label": "rc"}, "steps": {"infer-with": ["ty"]}})
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    store.log(tree.name, _RC_DEV, pipeline.CHECK, _WARNING)
    store.log(tree.name, _RC_DEV, pipeline.CHECK, "  ")
    assert (tmp_path / "logs" / "standard-library" / "rc+dev" / "check.log").read_text(
        encoding=UTF8,
    ) == _WARNING
    records: report_tables.Records = render.gathered(run, store, [tree])
    written: list[Path] = render.write(records, tmp_path, {"label": "rc"})
    assert [path.name for path in written] == [
        "report.json",
        "report.md",
        "census.md",
        "offences.csv",
        "levels.csv",
        "fixes.csv",
        "mechanisms.csv",
        "census.csv",
        "traced.csv",
        "tests.csv",
        "types.csv",
        "type-errors.csv",
        "coverage.csv",
        "timing.csv",
        "steps.csv",
    ]
    assert _CRLF not in (tmp_path / "tables" / "offences.csv").read_bytes()
    report: dict[str, _Nested] = cast(  # noqa: LVA016
        "dict[str, _Nested]",
        json.loads((tmp_path / "report.json").read_text(encoding="utf-8")),
    )
    assert report[RECORDS] == {
        "standard library": {"rc+dev": {key[2]: record for key, record in records.found.items()}},
    }
    text: str = (tmp_path / "report.md").read_text(encoding=UTF8)
    assert _SECTION in text
    assert _FIXES in text
    assert all(
        row in written[2].read_text(encoding=UTF8)
        for row in (f"| assign: {_SHAPE}", "| `receiver` | 1 (100.0%) |", "| `call: self.method()` 1 |")
    )
    tables: dict[str, _Rows] = _read_tables(written[3:])
    assert cast("Record", report)[_TABLES] == tables  # every table the CSV files have, cell for cell
    assert tables[_OFFENCES] == [
        ["corpus", "corpus version", "constricter", "files", "LVA001", "LVA004", "total"],
        ["standard library", "3.14", "rc+dev", "2", "5", "1", "6"],
    ]
    assert tables[_LEVELS][1:] == [
        ["standard library", "rc+dev", "relaxed", "0", "6"],
        ["standard library", "rc+dev", "strict", "5", "1"],
        ["standard library", "rc+dev", "constrict", "6", "0"],
        ["standard library", "rc+dev", "suffocate", "6", "0"],
    ]
    assert tables[_FIXES_2][3] == [
        "standard library",
        "rc+dev",
        "unsafe",
        "4",
        "2",
        "1",
        "1",
        "0",
        "0",
        "8",
        "10",
        "0.1",
    ]
    assert tables[_FIXES_2][4][2:5] == ["infer-ty", "5", "2"]
    assert tables[CENSUS][1:] == [
        ["standard library", "rc+dev", "6", "2", "2", "0", "", ""],
        ["standard library", "rc+dev", "", "", "", "", "call", "2"],
    ]
    assert _INFERRED in text
    assert _COUNTED_ROW in text
    assert tables[TESTS][1:] == [
        ["standard library", "rc+dev", "released (from earlier-run)", "", "9 passed, 1 skipped", *[""] * 5],
        [
            "standard library",
            "rc+dev",
            "fix-certain",
            "True",
            "as fix-unsafe's (implied)",
            "0",
            "0",
            "0",
            "",
            "",
        ],
        ["standard library", "rc+dev", "fix-unsafe", "False", "1 failed, 8 passed", "1", "0", "0", "", ""],
        ["standard library", "rc+dev", "infer-ty", "True", "error: patch failed", "0", "0", "0", "", ""],
    ]
    assert _TESTED_ROW in text
    assert tables[TYPES][1:] == [
        ["standard library", "rc+dev", "released", "7", "", "", ""],
        ["standard library", "rc+dev", "fix-unsafe", "8", "1", "0", "1 file changed"],
        ["standard library", "rc+dev", "infer-ty", "", "", "", "error: patch failed"],
    ]
    assert tables[_TYPE_ERRORS][1] == [
        *("standard library", "rc+dev", "fix-unsafe", "copy (guess)", "a.py", "3", "no"),
        *("x", "int", "2"),
    ]
    assert _TYPED_ROW in text
    assert tables[TRACED][1:] == [
        ["standard library", "rc+dev", "", "", "", "", "3", "9 passed", "40.0", "8.0"],
        ["standard library", "rc+dev", "certain", "2", "2", "0", "", "", "", ""],
        ["standard library", "rc+dev", "likely", "0", "0", "0", "", "", "", ""],
        ["standard library", "rc+dev", "guess", "1", "0", "1", "", "", "", ""],
    ]
    assert tables[_STEPS][1:] == [
        ["standard library", "rc+dev", "check", "10.0", "25.0", "2.5", "9.5", "2", "5.0", "False"],
    ]
    assert render.notes(records) == ["standard library, rc+dev, check: held 9.5 GB beside other steps"]
    stopped: Record = {"released": {}, "fixed": {}, "stopped": True}
    store.write(tree.name, _RC_DEV, pipeline.TESTS, stopped | {"used": USED | {"alone": True}})
    assert render.problems(render.gathered(run, store, [tree]))[0].endswith(
        "stopped as released: they ran too long",
    )
    assert len(render.notes(render.gathered(run, store, [tree]))) == 1
    store.write(tree.name, _RC_DEV, pipeline.TESTS, _TESTED)
    assert tables[COVERAGE][1] == ["standard library", "rc+dev", "4", "10"]
    assert render.write(
        render.gathered(parse({"run": {"label": "rc", "formats": [JSON]}}), store, [tree]),
        tmp_path,
        {},
    ) == [
        tmp_path / "report.json",
    ]
    assert MARKDOWN not in parse({"run": {"formats": [JSON]}}).formats
    assert tables[TIMING][1] == ["standard library", "rc+dev", "0", "3.0", "1.0", "2", "", "", "loop", "no"]
    assert render.problems(records) == [
        "standard library, rc+dev, tests: the tests differ after fix-unsafe: 1 new",
        "standard library, rc+dev, tests: infer-ty's patch didn't apply: error: patch failed",
        "standard library, rc+dev, types: infer-ty's patch didn't apply: error: patch failed",
    ]
    store.write(tree.name, _RC_DEV, FIX_UNSAFE, _fixed(4, {}, left=2) | {"broken": 1})
    assert render.problems(render.gathered(run, store, [tree]))[:2] == [
        "standard library, rc+dev, fix-unsafe: 1 file(s) no longer compile",
        "standard library, rc+dev, fix-unsafe: a second pass would still fix 2",
    ]


def test_fixes_are_counted_by_their_whole_set_of_mechanisms(tmp_path: Path) -> None:
    """Each fix's sets, the corpora together, by tier: every one in the CSV, the most in the Markdown.

    Every source's fix at once (`infer-union`) last, where the run makes it.
    """
    run: Run = parse({"run": {"label": "rc"}, "steps": {"infer-with": ["ty"], "tests": True}})
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    agreed: Record = {"agreed+checker": {"guess": 3}, "checker": {"guess": 1}}
    judged: Record = {
        "told": {"guess": 3},
        "held": {"guess": 2},
        "differed": {"guess": 1},
        "unasked": {"guess": 1},
    }
    store.write(tree.name, _RC_DEV, INFER_UNION, _fixed(4, {"guess": 4}) | {"sets": agreed} | judged)
    records: report_tables.Records = render.gathered(run, store, [tree])
    written: list[Path] = render.write(records, tmp_path, {"label": "rc"})
    file: IO[str]
    with (tmp_path / "tables" / "mechanisms.csv").open(encoding=UTF8) as file:
        rows: _Rows = list(csv.reader(file))
    assert rows[0] == ["fix", "constricter", "mechanisms", "fixed", CERTAIN, LIKELY, "guess"]
    # The union's verdicts follow the guesses' fixes' in the traced table, by tier.
    assert report_tables.TABLES[TRACED](records)[5:] == [
        ["standard library", "rc+dev", "infer-union certain", 0, 0, 0, "", "", "", ""],
        ["standard library", "rc+dev", "infer-union likely", 0, 0, 0, "", "", "", ""],
        ["standard library", "rc+dev", "infer-union guess", 3, 2, 1, "", "", "", ""],
    ]
    assert rows[5:] == [
        ["unsafe", "rc+dev", "call", "2", "2", "", ""],
        ["unsafe", "rc+dev", "constructor", "2", "", "2", ""],
        ["infer-ty", "rc+dev", "constructor", "3", "", "3", ""],
        ["infer-ty", "rc+dev", "call", "2", "2", "", ""],
        ["infer-union", "rc+dev", "agreed+checker", "3", "", "", "3"],
        ["infer-union", "rc+dev", "checker", "1", "", "", "1"],
    ]
    assert _SET_ROW in written[1].read_text(encoding=UTF8)


def test_each_judged_fix_is_listed_with_what_blames_it_and_bears_it_out(tmp_path: Path) -> None:
    """A suite's corpus: its `fix-unsafe` and `infer-union` fixes, each with its errors and its verdict.

    A verdict is the fix's by its annotation: the union's `str` for `x` has its own.
    """
    tree: Tree = Tree("pkg", "1.0", tmp_path / "src" / "pkg", tmp_path)
    store: Store = Store(tmp_path)
    listed: _Rows = [["a.py", "certain"], ["b.py", "guess"]]
    fixes: list[Record] = [
        {
            "path": path,
            "line": 2,
            "name": "x",
            "annotation": "int",
            "tier": tier,
            "kinds": ["copy"],
            "imports": [],
        }
        for path, tier in listed
    ]
    blamed: Record = _NEW | {"path": "src/pkg/b.py"}
    store.write(
        tree.name,
        _RC_DEV,
        pipeline.TYPES,
        {"released": 0, "fixed": {"fix-unsafe": {"new": [blamed]}}},
    )
    _ = store.path(tree.name, _RC_DEV, FIX_UNSAFE, _FIXES_JSONL_SUFFIX).write_text(
        "".join(f"{json.dumps(fix)}\n" for fix in fixes),
        encoding=UTF8,
    )
    told: Record = {"path": "src/pkg/a.py", "line": 2, "name": "x", "annotation": "int"}
    _ = store.path(tree.name, _RC_DEV, pipeline.TRACED, _VERDICTS_JSONL_SUFFIX).write_text(
        f"{json.dumps(told | {'verdict': [3, 0, 0], 'seen': ['int']})}\n",
        encoding=UTF8,
    )
    _ = store.path(tree.name, _RC_DEV, INFER_UNION, _FIXES_JSONL_SUFFIX).write_text(
        f"{json.dumps(fixes[0] | {'annotation': 'str', 'kinds': ['checker']})}\n",
        encoding=UTF8,
    )
    _ = store.path(tree.name, _RC_DEV, INFER_UNION, _VERDICTS_JSONL_SUFFIX).write_text(
        f"{json.dumps(told | {'annotation': 'str', 'verdict': [0, 3, 0], 'seen': ['int']})}\n",
        encoding=UTF8,
    )
    run: Run = parse({"run": {"label": "rc", "formats": [JSON]}})
    found: list[Record] = render.guesses(render.gathered(run, store, [tree]), store)
    assert [
        (each[_FIX], each[_PATH], each[UNSAFE], each[_ERRORS], each[_VERDICT], each[_SEEN]) for each in found
    ] == [
        ("fix-unsafe", "src/pkg/a.py", False, 0, [3, 0, 0], ["int"]),
        ("fix-unsafe", "src/pkg/b.py", True, 1, [0, 0, 0], None),
        ("infer-union", "src/pkg/a.py", False, 0, [0, 3, 0], ["int"]),
    ]
    assert [each[_CHECKED_KEY] for each in found] == [True, True, False]
    assert render.write(render.gathered(run, store, [tree]), tmp_path, {})[1] == tmp_path / "guesses.jsonl"


def test_what_the_records_hold_beside_the_tables_is_tabled_where_it_differs(tmp_path: Path) -> None:
    """Likely fixes unsafe leaves out, a fix that typed nothing, and the traced tests beside the released."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    listed: dict[str, _Named] = {
        "fix-likely": [("x", "int"), ("y", "str"), ("z", "int")],
        "fix-unsafe": [("x", "int"), ("y", "bytes")],
    }
    step: str
    named: _Named
    for step, named in listed.items():
        fixes: list[Record] = [
            {"path": "a.py", "line": 1, "name": name, "annotation": annotation} for name, annotation in named
        ]
        _ = store.path(tree.name, _RC_DEV, step, _FIXES_JSONL_SUFFIX).write_text(
            "".join(f"{json.dumps(fix)}\n" for fix in fixes),
            encoding=UTF8,
        )
    store.write(tree.name, _RC_DEV, _FIX_CERTAIN, _fixed(2, {"certain": 2}) | {"typed": [5, 10]})
    traced: Record = {"counts": {"passed": 8, "failed": 1}, "failed": [_FAILED]}
    store.write(tree.name, _RC_DEV, pipeline.TESTS, _TESTED | {"samples": {pipeline.TRACED: traced}})
    records: report_tables.Records = render.gathered(parse({"run": {"label": "rc"}}), store, [tree])
    assert report_tables.TABLES[_UNSHARED](records)[1:] == [["standard library", "rc+dev", 3, 1, 1]]
    assert report_tables.TABLES[_UNCOUNTED](records)[1:] == [
        ["standard library", "rc+dev", "certain", 4, 2, 5, 1],
    ]
    assert report_tables.TABLES[_RESAMPLED](records)[1:] == [
        ["standard library", "rc+dev", "9 passed, 1 skipped", "1 failed, 8 passed", False],
    ]
    assert report_tables.TABLES[_UNSHARED](
        report_tables.Records(records.run, records.trees, records.versions, records.found),
    ) == [
        ["corpus", "constricter", "likely", "absent from unsafe", "annotated otherwise"],
    ]


def _bound(where: str, shape: str, source: str, *, guessed: bool = False) -> Record:
    """Make a census row: a binding with no fix (but a guess, if `guessed`), its shape and its value's source.

    `where`: its file, line and name, as `a.py:1:x`.

    Returns:
      It.

    """
    path: str
    line: str
    name: str
    path, line, name = where.split(":")
    row: Record = {"path": path, "line": int(line), "name": name, "fixed": False, "unsafe": guessed}
    return row | {"shape": shape, "source": source}


def test_the_bindings_with_no_fix_are_held_to_what_the_traced_tests_saw(tmp_path: Path) -> None:
    """By shape: those reached, those of one type, and their commonest source; no fix or guess counted."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    census: list[Record] = [
        _bound("a.py:1:x", _CALL, "f"),
        _bound("a.py:2:y", _CALL, "f"),
        _bound("a.py:3:z", _CALL, "g"),
        _bound("a.py:4:w", _CALL, "h", guessed=True),
        _bound("b.py:1:v", _ATTR, "k"),
    ]
    seen: list[Record] = [
        {"path": "a.py", "line": 1, "name": "x", "seen": ["int"]},
        {"path": "a.py", "line": 2, "name": "y", "seen": ["int", "str"]},
        {"path": "a.py", "line": 4, "name": "w", "seen": ["int"]},
    ]
    files: dict[tuple[str, str], list[Record]] = {
        (pipeline.CENSUS, pipeline.ROWS): census,
        (pipeline.TRACED, corpus_guesses.SEEN): seen,
    }
    step: str
    suffix: str
    lines: list[Record]
    for (step, suffix), lines in files.items():
        _ = store.path(tree.name, _RC_DEV, step, suffix).write_text(
            "".join(f"{json.dumps(line)}\n" for line in lines),
            encoding=UTF8,
        )
    records: report_tables.Records = render.gathered(parse({"run": {"label": "rc"}}), store, [tree])
    assert report_tables.TABLES[_ONE_TYPE](records)[1:] == [
        ["standard library", "rc+dev", "call", 3, 2, 1, "f"],
        ["standard library", "rc+dev", "attr", 1, 0, 0, ""],
    ]
    # Its counts, not its sources: Python, which Markdown misreads.
    laid: str = render.markdown(records).split("`tables/one-type.csv`):\n\n", 1)[1].split("\n\n", 1)[0]
    assert laid.splitlines() == [
        "| corpus           | shape  | no fix | traced | one type |",
        "| ---------------- | ------ | -----: | -----: | -------: |",
        "| standard library | `call` |      3 |      2 |        1 |",
        "| standard library | `attr` |      1 |      0 |        0 |",
    ]


def test_a_hinted_step_whose_rounds_came_from_the_store_is_noted(tmp_path: Path) -> None:
    """Its seconds measure less of the checker, and the run's notes say so."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    kept: Record = _fixed(5, {"certain": 2, "likely": 1, "guess": 2}) | {"stored": {"ty": [1, 2]}}
    store.write(tree.name, _RC_DEV, _INFER_TY, kept)
    run: Run = parse({"run": {"label": "rc"}, "steps": {"infer-with": ["ty"]}})
    assert render.notes(render.gathered(run, store, [tree]))[1:] == [
        (
            "standard library, rc+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store,"
            " so its seconds measure less of the checker"
        ),
    ]


def test_a_run_publishes_a_section_a_version(tmp_path: Path) -> None:
    """In the file its run file names, and over a section that's there only where it says to replace."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    render.publish(render.gathered(parse({"run": {"label": "rc"}}), store, [tree]), tmp_path, {})
    assert not (tmp_path / "RUNS.md").exists()
    published: Run = parse({"run": {"label": "rc"}, "publish": {"runs-md": "RUNS.md"}})
    render.publish(render.gathered(published, store, [tree]), tmp_path, {})
    assert _PUBLISHED in (tmp_path / "RUNS.md").read_text(encoding=UTF8)
    assert (tmp_path / "runs" / "rc.md").read_text(encoding=UTF8).startswith("# constricter rc\n\n")
    with pytest.raises(ValueError, match="already has rc"):
        render.publish(render.gathered(published, store, [tree]), tmp_path, {})
    again: Run = parse({"run": {"label": "rc"}, "publish": {"runs-md": "RUNS.md", "replace": True}})
    render.publish(render.gathered(again, store, [tree]), tmp_path, {})


def test_a_run_publishes_one_section_of_itself(tmp_path: Path) -> None:
    """Before the versions' sections, in place of the one of its heading, with its machine and every table."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    runs: Path = tmp_path / "RUNS.md"
    _ = runs.write_text("# Corpus runs\n\n## Other\n\nkept\n", encoding=UTF8)
    written: Path = tmp_path / "runs" / "super-corpora.md"
    written.parent.mkdir()
    _ = written.write_text(f"{_SUPER}{_OLD}", encoding=UTF8)
    whole: Run = parse(
        {"run": {"label": "rc"}, "publish": {"runs-md": "RUNS.md", "section": "Super corpora"}},
    )
    facts: Record = {"constricter": "0.3.6", "commit": "abc", "cpus": 16, "gigabytes": 60, "minutes": 25}
    facts |= {"python": "3.14.7", "system": "Linux"}
    render.publish(render.gathered(whole, store, [tree]), tmp_path, facts)
    render.publish(render.gathered(whole, store, [tree]), tmp_path, facts)
    index: str = runs.read_text(encoding=UTF8)
    assert index == _SUPER_INDEX
    text: str = written.read_text(encoding=UTF8)
    assert text.startswith(_SUPER)
    assert _OLD not in text
    prose: str = " ".join(text.split())
    assert _MACHINE in prose
    assert _TOOK in prose
    assert _FIXES in text
    assert _STEP_ROW in text
    assert _DIFFERS in text
    assert all(len(line) <= _PROSE or line.startswith("|") for line in text.splitlines())
    render.publish(render.gathered(whole, store, [tree]), tmp_path, facts | {"share": SHARE})
    shared: str = " ".join(written.read_text(encoding=UTF8).split())
    assert _MACHINE.replace("(Linux)", "(Linux), 75% of it") in shared


def test_the_tests_table_names_the_skips_that_moved(tmp_path: Path) -> None:
    """From both runs' tests: a test only the fixed run ran moved nothing; a run with none written, blanks."""
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path)
    ran: dict[str, _Outcomes] = {
        "tests-released": [("t::a", "passed"), ("t::b", "skipped"), ("t::c", "passed")],
        "tests-fix-unsafe": [
            ("t::a", "skipped"),
            ("t::b", "passed"),
            ("t::c", "passed"),
            ("t::d", "skipped"),
        ],
    }
    step: str
    tests: _Outcomes
    for step, tests in ran.items():
        _ = store.path(tree.name, _RC_DEV, step, pipeline.TESTED).write_text(
            "".join(f"{json.dumps({'id': test, 'outcome': outcome})}\n" for test, outcome in tests),
            encoding=UTF8,
        )
    records: report_tables.Records = render.gathered(parse({"run": {"label": "rc"}}), store, [tree])
    rows: report_tables.Rows = report_tables.TABLES[TESTS](records)[2:]
    assert [[row[2], *row[-2:]] for row in rows] == [
        ["fix-certain", 1, 1],  # implied by `fix-unsafe`: its run's
        ["fix-unsafe", 1, 1],
        ["infer-ty", "", ""],
    ]


@pytest.mark.parametrize(_LABEL, ["rc+dev", "super+dev"])
def test_the_tests_table_lists_the_unions_run_and_reads_an_implied_parts_skips_from_it(
    tmp_path: Path,
    label: str,
) -> None:
    """A part the union's run stands for has the union's skips; the union's own run is a row of its own.

    The released tests are read from the earlier run's folder they were taken from, beside this one's,
    under whichever label that run had.
    """
    store: Store
    tree: Tree
    store, tree = _recorded(tmp_path / "run")
    counts: Record = {"counts": {"passed": 2, "skipped": 1}, "failed": [], "new": [], "same": True}
    record: Record = {
        "seconds": 8.0,
        "from": "earlier-run",
        "released": {"counts": {"passed": 2, "skipped": 1}, "failed": []},
        "fixed": {"fix-unsafe": counts | {"implied": "infer-union", "patch": "union"}},
        "union": counts,
    }
    store.write(tree.name, _RC_DEV, pipeline.TESTS, record)
    earlier: Store = Store(tmp_path / "earlier-run")
    ran: dict[tuple[Store, str], _Outcomes] = {
        (earlier, "tests-released"): [("t::a", "passed"), ("t::b", "skipped"), ("t::c", "passed")],
        (store, "tests-infer-union"): [("t::a", "skipped"), ("t::b", "passed"), ("t::c", "passed")],
    }
    where: Store
    step: str
    tests: _Outcomes
    for (where, step), tests in ran.items():
        path: Path = where.path(tree.name, label if where is earlier else "rc+dev", step, pipeline.TESTED)
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_text(
            "".join(f"{json.dumps({'id': test, 'outcome': outcome})}\n" for test, outcome in tests),
            encoding=UTF8,
        )
    records: report_tables.Records = render.gathered(parse({"run": {"label": "rc"}}), store, [tree])
    rows: report_tables.Rows = report_tables.TABLES[TESTS](records)[1:]
    assert [[row[2], row[4], *row[-2:]] for row in rows] == [
        ["released (from earlier-run)", "2 passed, 1 skipped", "", ""],
        ["fix-unsafe", "as infer-union's (implied)", 1, 1],
        ["infer-union", "2 passed, 1 skipped", 1, 1],
    ]
