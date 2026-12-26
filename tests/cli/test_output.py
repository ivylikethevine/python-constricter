"""The output formats.

`full` (each offence with its source line and a caret under the name), JSON, GitHub annotations,
SARIF, GitLab Code Quality, JUnit and rdjson.
"""

import hashlib
import io
import json
import os
import time
import urllib.error
import urllib.request
from email.message import Message
from pathlib import Path
from typing import Final, TypeAlias, cast

import fastjsonschema
import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8
from tests.cli.sources import BROKEN, DEMO, DEMO_CODES, PLAIN, written

_CHECK_NAME: Final = "check_name"
_CODE: Final = "code"
_DELETED_REGION: Final = "deletedRegion"
_DESCRIPTION: Final = "description"
_FINGERPRINT: Final = "fingerprint"
_HELP_URI: Final = "helpUri"
_INSERTED_CONTENT: Final = "insertedContent"
_LEVEL: Final = "level"
_LOCATION: Final = "location"
_LOCATIONS: Final = "locations"
_RULE_ID: Final = "ruleId"

_CI: Final = "CI"

_DIAGNOSTICS: Final = "diagnostics"
_RESULTS: Final = "results"
_RUNS: Final = "runs"
_SEVERITY: Final = "severity"
_SUGGESTIONS: Final = "suggestions"

_Json: TypeAlias = "str | int | float | bool | list[_Json] | dict[str, _Json] | None"
_JsonObject: TypeAlias = dict[str, _Json]
_Sarif: TypeAlias = dict[str, list[dict[str, list[dict[str, _Json]]]]]
# SARIF 2.1.0's JSON schema, from SchemaStore at a pinned commit, fetched once into `local/` (not
# distributed here) and checked against its SHA-256.
SARIF_SCHEMA: Final = Path(__file__).resolve().parents[2] / "local" / "sarif-2.1.0.json"
SARIF_SCHEMA_URL: Final = (
    "https://raw.githubusercontent.com/SchemaStore/schemastore/"
    "2aded6096789c43a722556cf5019464ee747e495/src/schemas/json/sarif-2.1.0.json"
)
SARIF_SCHEMA_SHA256: Final = "c96eb2d311c37b0a38cbd18c52d79a68f778bbd2d831abed7412d9850740f785"
# The seconds waited after each refused fetch but the last: the host answers 503 when it's busy.
_PAUSES: Final = (2.0, 4.0)
_BUSY: Final = "Backend.max_conn reached"
_FETCHED: Final = b"{}"
FIXES: Final = "fixes"
RULES_URL: Final = "https://github.com/ivylikethevine/python-constricter#rules"
RDJSON_ERROR: Final = "ERROR"


def test_full_shows_the_line_and_a_caret_under_the_name(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The caret sits under the name, counted in characters (`col` counts UTF-8 bytes)."""
    path: Path = tmp_path / "demo.py"
    _ = path.write_text("def f() -> None:\n    café = 1\n", encoding=UTF8)
    assert cli.main(["-q", "--format=full", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines() == [
        f"{path}:2:5: error: LVA001 local variable 'café' is not annotated where it's first bound",
        "  |",
        "2 |     café = 1",
        "  |     ^^^^",
        "",
    ]


def test_full_marks_an_annotations_start_with_one_caret(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """An offence about an annotation (LVA011) sits at the annotation, not the name: one caret."""
    path: Path = tmp_path / "demo.py"
    _ = path.write_text("def f() -> None:\n    r: tuple[int, int, int, int, int] = t()\n", encoding=UTF8)
    assert cli.main(["-q", "--format=full", "--select=LVA011", str(path)]) == cli.EXIT_CLEAN
    assert capsys.readouterr().out.splitlines()[1:4] == [
        "  |",
        "2 |     r: tuple[int, int, int, int, int] = t()",
        "  |        ^",
    ]


def test_full_places_a_notebooks_offence_in_its_cell(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A notebook's offence shows its cell's line, numbered within the cell."""
    cell: dict[str, str | list[str] | dict[str, str]] = {
        "cell_type": "code",
        "metadata": {},
        "source": ["def f() -> None:\n", "    x = 1\n"],
    }
    path: Path = tmp_path / "demo.ipynb"
    notebook: str = json.dumps({"cells": [cell], "metadata": {}, "nbformat": 4, "nbformat_minor": 5})
    _ = path.write_text(notebook, encoding=UTF8)
    assert cli.main(["-q", "--format=full", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines()[:4] == [
        f"{path}:cell 1:2:5: error: LVA001 local variable 'x' is not annotated where it's first bound",
        "  |",
        "2 |     x = 1",
        "  |     ^",
    ]


def test_full_counts_as_text_for_the_summary(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """The summary line (and `--statistics`, `--show-fixes`) treat `full` as text."""
    path: Path = tmp_path / "demo.py"
    _ = path.write_text("def f() -> None:\n    x = 1\n", encoding=UTF8)
    assert cli.main(["--format=full", str(path)]) == cli.EXIT_FOUND
    assert capsys.readouterr().out.splitlines()[-1].startswith("Found 1 error(s)")


def test_json_format(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=json` prints one object per offence."""
    broken: Path = written(tmp_path / "broken.py", BROKEN)
    assert cli.main(["--format=json", str(broken)]) == cli.EXIT_FOUND
    results: list[dict[str, _Json]] = cast("list[dict[str, _Json]]", json.loads(capsys.readouterr().out))
    assert results[0] == {
        "path": str(broken),
        "line": 3,
        "column": 5,
        "code": "LVA001",
        "severity": "error",
        "message": PLAIN,
        "cell": None,
        "fixed": False,
        "fix": {
            "annotation": "int",
            "reason": "a literal",
            "unsafe": False,
            "likely": False,
            "kinds": ["literal"],
            "imports": [],
        },
        "unfixed": None,
        "waited": None,
    }
    assert [(r[_CODE], r[_SEVERITY]) for r in results] == [
        ("LVA001", "error"),
        ("LVA001", "error"),
        ("LVA002", "warning"),
    ]


def test_github_format_escapes(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=github` prints escaped workflow commands, one per offence."""
    odd: Path = written(
        tmp_path / "a,b%c.py",
        "def f(items: list[int]) -> None:\n    x = 1\n    for y in items:\n        pass\n",
    )
    assert cli.main(["--format=github", str(odd)]) == cli.EXIT_FOUND
    escaped: str = str(odd).replace("%", "%25").replace(":", "%3A").replace(",", "%2C")
    assert capsys.readouterr().out == (
        f"::error file={escaped},line=2,col=5,title=LVA001::"
        "local variable 'x' is not annotated where it's first bound\n"
        f"::warning file={escaped},line=3,col=9,title=LVA002::"
        "for/match variable 'y' is untyped; declare it before the statement\n"
    )


def test_sarif_format(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=sarif` prints a SARIF log with each result's level."""
    broken: Path = written(tmp_path / "broken.py", BROKEN)
    assert cli.main(["--format=sarif", str(broken)]) == cli.EXIT_FOUND
    sarif: _Sarif = cast("_Sarif", json.loads(capsys.readouterr().out))  # noqa: LVA016
    results: list[dict[str, _Json]] = sarif[_RUNS][0][_RESULTS]
    assert [(r[_RULE_ID], r[_LEVEL]) for r in results] == [
        ("LVA001", "error"),
        ("LVA001", "error"),
        ("LVA002", "warning"),
    ]
    assert results[0][_LOCATIONS] == [
        {
            "physicalLocation": {
                "artifactLocation": {"uri": broken.as_posix()},
                "region": {"startLine": 3, "startColumn": 5},
            },
        },
    ]


def _close(error: OSError) -> None:
    """Close a refusal's response, which warns where it's collected still open."""
    if isinstance(error, urllib.error.HTTPError):
        error.close()


def _fetched(schema: Path) -> None:
    """Fetch the SARIF schema into a file, again after a pause where its host refuses.

    The last try's `OSError` (a `URLError` is one) is the caller's.
    """
    pause: float
    for pause in _PAUSES:
        try:
            _ = urllib.request.urlretrieve(SARIF_SCHEMA_URL, schema)  # a pinned https URL
        except OSError as error:
            _close(error)
            time.sleep(pause)
        else:
            return
    _ = urllib.request.urlretrieve(SARIF_SCHEMA_URL, schema)  # the last try's error is raised


def _sarif_schema() -> bytes:
    """Read the SARIF schema, fetching it the first time; offline, skip (never in CI).

    Returns:
      Its bytes, their SHA-256 checked.

    """
    return _kept(SARIF_SCHEMA, SARIF_SCHEMA_SHA256)


def _kept(kept: Path, sha256: str) -> bytes:
    """Read the schema's file, fetching it where there's none yet.

    Fetched beside the file and moved there once its SHA-256 holds: the file is kept between runs
    (CI's cache too), and is never a download cut short.

    Returns:
      Its bytes, their SHA-256 checked.

    Raises:
      OSError: it can't be fetched, in CI.

    """
    if not kept.exists():
        kept.parent.mkdir(parents=True, exist_ok=True)
        part: Path = kept.with_name(f"{kept.name}.part")
        try:
            _fetched(part)
        except OSError as error:
            if os.environ.get(_CI):
                raise
            _close(error)
            pytest.skip(f"can't fetch the SARIF schema: {error}")
        assert hashlib.sha256(part.read_bytes()).hexdigest() == sha256
        _ = part.replace(kept)
    schema: bytes = kept.read_bytes()
    assert hashlib.sha256(schema).hexdigest() == sha256
    return schema


def _refusing(monkeypatch: pytest.MonkeyPatch, refusals: int) -> list[float | str]:
    """Stand in for the schema's host, refusing its first fetches as a busy one does.

    Returns:
      What follows, as it happens: each fetch's URL, and each pause's seconds.

    """
    seen: list[float | str] = []

    def host(url: str, filename: Path) -> None:
        """Refuse with a 503 while refusals are left, then write the file.

        Raises:
          urllib.error.HTTPError: a refusal.

        """
        seen.append(url)
        if seen.count(url) <= refusals:
            raise urllib.error.HTTPError(url, 503, _BUSY, Message(), io.BytesIO())
        _ = filename.write_bytes(_FETCHED)

    monkeypatch.setattr(urllib.request, "urlretrieve", host)
    monkeypatch.setattr(time, "sleep", seen.append)
    return seen


def test_the_schema_is_fetched_again_after_its_host_refuses(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A fetch its host refuses is tried again after a pause, each pause twice the last."""
    seen: list[float | str] = _refusing(monkeypatch, refusals=2)
    _fetched(tmp_path / "schema.json")
    assert (tmp_path / "schema.json").read_bytes() == _FETCHED
    assert seen == [SARIF_SCHEMA_URL, 2.0, SARIF_SCHEMA_URL, 4.0, SARIF_SCHEMA_URL]


def test_a_schema_refused_every_time_raises_the_last_refusal(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """After its last try the fetch raises, with no pause after it."""
    seen: list[float | str] = _refusing(monkeypatch, refusals=3)
    refused: pytest.ExceptionInfo[urllib.error.HTTPError]
    with pytest.raises(urllib.error.HTTPError, match=_BUSY) as refused:
        _fetched(tmp_path / "schema.json")
    refused.value.close()
    assert seen == [SARIF_SCHEMA_URL, 2.0, SARIF_SCHEMA_URL, 4.0, SARIF_SCHEMA_URL]
    assert not (tmp_path / "schema.json").exists()


def test_a_fetched_schema_is_kept_only_once_its_hash_holds(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A fetch is moved to the schema's file once it's what's pinned: a kept file is never another's."""
    seen: list[float | str] = _refusing(monkeypatch, refusals=0)
    kept: Path = tmp_path / "kept" / "schema.json"
    with pytest.raises(AssertionError):
        _ = _kept(kept, SARIF_SCHEMA_SHA256)  # the stand-in's bytes aren't the pinned schema's
    assert not kept.exists()
    assert _kept(kept, hashlib.sha256(_FETCHED).hexdigest()) == _FETCHED
    assert [each.name for each in kept.parent.iterdir()] == [kept.name]
    assert _kept(kept, hashlib.sha256(_FETCHED).hexdigest()) == _FETCHED  # read, not fetched again
    assert seen == [SARIF_SCHEMA_URL, SARIF_SCHEMA_URL]


def _replacement(result: dict[str, _Json]) -> tuple[_Json, _Json]:
    fixes: list[_JsonObject] = cast("list[_JsonObject]", result[FIXES])
    changes: list[_JsonObject] = cast("list[_JsonObject]", fixes[0]["artifactChanges"])
    replacement: _JsonObject = cast("list[_JsonObject]", changes[0]["replacements"])[0]
    return replacement[_DELETED_REGION], replacement[_INSERTED_CONTENT]


def test_sarif_links_rules_and_offers_certain_fixes(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Each SARIF rule links to its docs; each certain fix is a SARIF fix, and the log is valid."""
    source: Path = written(
        tmp_path / "fixable.py",
        """
        def fixable(items: list[int]) -> None:
            plain = 1
            for loop in items:
                pass
            é = "x"; ü = 2
            guess = Thing()
        """,
    )
    assert cli.main(["--format=sarif", str(source)]) == cli.EXIT_FOUND
    out: str = capsys.readouterr().out
    schema: _JsonObject = cast("_JsonObject", json.loads(_sarif_schema()))
    log: _JsonObject = cast("_JsonObject", json.loads(out))  # a copy: validating fills in defaults
    valid: _JsonObject = cast("_JsonObject", fastjsonschema.validate(schema, log))
    assert valid == log
    sarif: _Sarif = cast("_Sarif", json.loads(out))  # noqa: LVA016
    run: _JsonObject = cast("_JsonObject", sarif["runs"][0])
    driver: _JsonObject = cast("_JsonObject", cast("_JsonObject", run["tool"])["driver"])
    rules: list[_JsonObject] = cast("list[_JsonObject]", driver["rules"])
    assert all(rule[_HELP_URI] == RULES_URL for rule in rules)
    results: list[_JsonObject] = cast("list[_JsonObject]", run["results"])
    assert [_replacement(r) for r in results[:4]] == [
        ({"startLine": 3, "startColumn": 10, "endLine": 3, "endColumn": 10}, {"text": ": int"}),
        ({"startLine": 4, "startColumn": 1, "endLine": 4, "endColumn": 1}, {"text": "    loop: int\n"}),
        # Columns count characters (`columnKind`), where the offence's count UTF-8 bytes.
        ({"startLine": 6, "startColumn": 6, "endLine": 6, "endColumn": 6}, {"text": ": str"}),
        ({"startLine": 6, "startColumn": 15, "endLine": 6, "endColumn": 15}, {"text": ": int"}),
    ]
    assert FIXES not in results[4]  # a guess (`--unsafe-fixes`) isn't offered


def test_sarif_says_what_each_fix_does(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A SARIF fix's description names the annotation it adds, or says it drops a repeated one."""
    source: Path = written(
        tmp_path / "described.py",
        """
        def described() -> None:
            plain = 1
            again: int = 2
            again: int = 3
        """,
    )
    assert cli.main(["--format=sarif", "--level=suffocate", str(source)]) == cli.EXIT_FOUND
    sarif: _Sarif = cast("_Sarif", json.loads(capsys.readouterr().out))  # noqa: LVA016
    fixes: list[list[_JsonObject]] = [
        cast("list[_JsonObject]", result[FIXES]) for result in sarif[_RUNS][0][_RESULTS]
    ]
    assert [fix[0][_DESCRIPTION] for fix in fixes] == [
        {"text": "Annotate 'plain' as `int`"},
        {"text": "Drop 'again''s annotation"},
    ]


def test_gitlab_format(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=gitlab` is Code Climate JSON with fingerprints unique per offence."""
    demo: Path = written(tmp_path / "demo.py", DEMO + "  a = 2\n")
    assert cli.main(["--format=gitlab", str(demo)]) == cli.EXIT_FOUND
    issues: list[dict[str, _Json]] = cast("list[dict[str, _Json]]", json.loads(capsys.readouterr().out))
    assert [(i[_CHECK_NAME], i[_SEVERITY], i[_LOCATION]) for i in issues] == [
        ("LVA001", "major", {"path": demo.as_posix(), "lines": {"begin": 2}}),
        ("LVA001", "major", {"path": demo.as_posix(), "lines": {"begin": 3}}),
        ("LVA002", "minor", {"path": demo.as_posix(), "lines": {"begin": 4}}),
    ]
    assert len({str(i[_FINGERPRINT]) for i in issues}) == len(issues)


def test_junit_format(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=junit` is a test suite per file, with a failed test case per offence."""
    demo: Path = written(tmp_path / "demo.py", DEMO)
    assert cli.main(["--format=junit", str(demo)]) == cli.EXIT_FOUND
    out: str = capsys.readouterr().out
    assert out.startswith(
        "<?xml version='1.0' encoding='utf-8'?>\n<testsuites name=\"constricter\" tests=\"3\"",
    )
    assert f'<testcase name="LVA002 c" classname="{demo}">' in out
    assert out.count("<failure ") == out.count("</testcase>") == len(DEMO_CODES)


def test_rdjson_format(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """`--format=rdjson` is reviewdog's JSON; a certain fix is a suggestion at the name's end."""
    demo: Path = written(tmp_path / "demo.py", DEMO)
    assert cli.main(["--format=rdjson", str(demo)]) == cli.EXIT_FOUND
    report: dict[str, list[_JsonObject]] = cast(  # noqa: LVA016
        "dict[str, list[_JsonObject]]",
        json.loads(capsys.readouterr().out),
    )
    first: dict[str, _Json] = report[_DIAGNOSTICS][0]
    assert first[_SEVERITY] == RDJSON_ERROR
    end: dict[str, int] = {"line": 2, "column": 4}
    assert first[_SUGGESTIONS] == [{"range": {"start": end, "end": end}, "text": ": int"}]
    assert set(report[_DIAGNOSTICS][1]) == set(first) - {"suggestions"}  # `b = []` has no fix


def test_rdjson_declares_a_loop_target_on_a_line_of_its_own(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """A loop target's suggestion is a declaration before the loop, not `for x: T in ...`."""
    loop: Path = written(
        tmp_path / "loop.py",
        "def f(items: list[str]) -> None:\n    for x in items:\n        pass\n",
    )
    assert cli.main(["--format=rdjson", str(loop)]) == cli.EXIT_CLEAN
    report: dict[str, list[_JsonObject]] = cast(  # noqa: LVA016
        "dict[str, list[_JsonObject]]",
        json.loads(capsys.readouterr().out),
    )
    start: dict[str, int] = {"line": 2, "column": 1}
    assert report[_DIAGNOSTICS][0][_SUGGESTIONS] == [
        {"range": {"start": start, "end": start}, "text": "    x: str\n"},
    ]
