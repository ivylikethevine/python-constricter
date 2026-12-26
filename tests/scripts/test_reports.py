"""The tools that report on a run's records: `guess_report`, `check_sizes`, `hinted_sizes`, `retire_runs`."""

import json
import subprocess
from pathlib import Path
from typing import TYPE_CHECKING, Final

import pytest

from constricter.offences import MEMBER
from constricter.source.words import UTF8
from scripts import check_sizes, guess_report, hinted_sizes, retire_runs
from scripts.guess_report import Guess
from tests.corpus.pipeline import CENSUS, CHECK, INFER_TRACE
from tests.corpus.run_config import DEV
from tests.scripts.runs import record

_CALL_COPY: Final = "call+copy"
_INFER_BASEDPYRIGHT: Final = "infer-basedpyright"
_LOOP: Final = "loop"

_CALL: Final = "call"
_COPY: Final = "copy"
_PIP: Final = "pip"
_UNPACK: Final = "unpack"

if TYPE_CHECKING:
    from tests.corpus.archive import Record

_GIT: Final = ("git", "-c", "commit.gpgsign=false", "-c", "user.name=t", "-c", "user.email=t@example.com")


def _guess(kinds: str, *, held: int = 1, differed: int = 0, errors: int = 0) -> Guess:
    return Guess(
        package=_PIP,
        path="a.py",
        line=1,
        name="x",
        annotation="int",
        kinds=kinds,
        unsafe=True,
        likely=False,
        checked=True,
        errors=errors,
        verdict=[held, differed],
        seen=None,
    )


def test_a_set_passes_the_bars_with_enough_told_held_and_none_blamed() -> None:
    """Told of 20 or more, over 95% held, under 0.1 blamed in each 100 checked.

    A guess with an error and every traced value held isn't blamed: the error is the code's own.
    """
    good: list[Guess] = [_guess(_CALL) for _ in range(guess_report.TOLD)]
    few: list[Guess] = [_guess(_COPY) for _ in range(guess_report.TOLD - 1)]
    blamed: list[Guess] = [
        *(_guess(MEMBER) for _ in range(guess_report.TOLD)),
        _guess(MEMBER, errors=1, held=0),  # no test told of it
    ]
    exposed: list[Guess] = [_guess(_UNPACK, errors=int(index == 0)) for index in range(guess_report.TOLD)]
    differed: list[Guess] = [_guess(_LOOP, differed=1) for _ in range(guess_report.TOLD)]
    groups: dict[str, list[Guess]] = {
        "call": good,
        "copy": few,
        "member": blamed,
        "unpack": exposed,
        "loop": differed,
    }
    assert set(guess_report.likely(groups)) == {"call", "unpack"}


def test_a_kinds_guesses_are_listed_where_a_value_differed_or_a_checker_has_an_error() -> None:
    """A guess counts under its whole set and each mechanism in it; an error on a held one is exposed."""
    rows: list[Guess] = [
        _guess(_CALL_COPY, differed=1),
        _guess(_CALL, errors=2, held=0),
        _guess(_CALL, errors=1),
    ]
    assert len(guess_report.listed(rows, _COPY, guess_report.DIFFER)) == 1
    assert guess_report.listed(rows, _CALL, guess_report.BLAME) == [
        "pip a.py:1 x: int [call] errors=2 verdict=[0, 0] seen=None",
    ]
    assert guess_report.listed(rows, _CALL, guess_report.EXPOSE) == [
        "pip a.py:1 x: int [call] errors=1 verdict=[1, 0] seen=None",
    ]


def test_the_guesses_report_reads_a_run_folders_listing(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The `fix-unsafe` rows by default, a row with no `fix` among them; a row with no verdict left out."""
    rows: list[Record] = [
        {**_guess(_CALL), "fix": "infer-union"},
        dict(_guess(_CALL)),
        {"kinds": "old", "unsafe": True},
    ]
    _ = (tmp_path / "guesses.jsonl").write_text(
        "".join(f"{json.dumps(row)}\n" for row in rows),
        encoding=UTF8,
    )
    assert len(guess_report.read(tmp_path)) == len(rows) - 1
    assert guess_report.main(["--from", str(tmp_path)]) == 0
    printed: list[str] = capsys.readouterr().out.splitlines()
    assert printed[:1] == ["1 fixes in 1 packages: 1 guesses"]
    assert {"| `call` | 1 | 1 | 1 | 0 | 0 | 0.00 | 0 | 1 | 1 | 100.0% | 0 |"} <= set(printed)
    assert guess_report.main(["--from", str(tmp_path), "--step", "infer-union", guess_report.LIKELY]) == 0
    assert {"0 sets, 0 of 1 guesses (0.0%)"} <= set(capsys.readouterr().out.splitlines())


def test_a_steps_memory_is_told_against_its_corpuss_python_bytes(tmp_path: Path) -> None:
    """The ratio's median, 90th percentile and most, and the corpora that held the most."""
    source: Path = tmp_path / "src"
    source.mkdir()
    _ = (source / "a.py").write_text("x = 1\n" * 100, encoding=UTF8, newline="\n")
    size: int = check_sizes.python_bytes(source)
    assert size == len("x = 1\n") * 100
    _ = record(tmp_path / "run", _PIP, DEV, CHECK, {"used": {"memory": 1.0}})
    found: dict[str, list[check_sizes.Ratio]] = check_sizes.ratios(
        tmp_path / "run" / "records",
        [("pip", source)],
    )
    assert [each.corpus for each in found[CHECK]] == ["pip"]
    assert not found[CENSUS]
    said: list[str] = check_sizes.summary(found)
    assert said[0].startswith(f"{'check':12} {1:3} corpora  median")
    assert said[1].startswith("             held most: pip 0.0 MB 1.00 GB")


def test_a_hinted_steps_row_sets_what_it_held_beside_the_estimate(tmp_path: Path) -> None:
    """Only a checker with a server has a row; its rounds read from the store are told as recorded."""
    used: Record = {"memory": 2.5, "given": {"cpus": 4}}
    kept: Path = record(
        tmp_path,
        _PIP,
        DEV,
        _INFER_BASEDPYRIGHT,
        {"used": used, "stored": {"basedpyright": [1, 2]}},
    )
    _ = record(tmp_path, _PIP, DEV, CHECK, {"used": {"memory": 0.5}})
    line: str | None = hinted_sizes.row(_PIP, kept, 1_000_000, 2_000_000)
    assert line is not None
    assert line.startswith("| pip | basedpyright | 1.0 | 2.0 | 4 | 2.50 | 0.50 | ")
    assert line.endswith(" | [1, 2] |")
    assert hinted_sizes.row(_PIP, record(tmp_path, _PIP, DEV, INFER_TRACE, {}), 1, 1) is None


def test_the_latest_mega_and_super_runs_are_kept(tmp_path: Path) -> None:
    """By the time in their names, not their order; other kinds of run are retired."""
    assert retire_runs.latest({"mega-12-01-2026-0900", "mega-01-02-2027-0800", "super-11-28-2026-1231"}) == {
        "mega-01-02-2027-0800",
        "super-11-28-2026-1231",
    }
    _ = subprocess.run([*_GIT, "init", "-q", str(tmp_path)], check=True)
    runs: Path = tmp_path / retire_runs.RUNS
    folder: str
    for folder in (
        "0.4.10-12-04-2026-1700",
        "mega-12-01-2026-0900",
        "mega-12-02-2026-0900",
        "alt-12-01-2026-0900",
    ):
        (runs / folder).mkdir(parents=True)
        _ = (runs / folder / "report.json").write_text("{}", encoding=UTF8)
    _ = (runs / ".gitignore").write_text("", encoding=UTF8)
    _ = subprocess.run([*_GIT, "add", "."], cwd=tmp_path, check=True)
    assert retire_runs.main(["--apply"], root=tmp_path) == 0
    ignored: list[str] = (runs / ".gitignore").read_text(encoding=UTF8).splitlines()
    assert ignored == ["/alt-12-01-2026-0900/", "/mega-12-01-2026-0900/"]
    still: list[str] = subprocess.run(
        [*_GIT, "ls-files", retire_runs.RUNS],
        cwd=tmp_path,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    assert still == [
        f"{retire_runs.RUNS}/.gitignore",
        f"{retire_runs.RUNS}/0.4.10-12-04-2026-1700/report.json",
        f"{retire_runs.RUNS}/mega-12-02-2026-0900/report.json",
    ]
    assert (runs / "mega-12-01-2026-0900" / "report.json").is_file()  # still on disk
