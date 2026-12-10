"""A run's folder as later runs read it: its report and its listings, a file each.

As a run goes, each step keeps its record under `records/` (`pipeline.Store`), and some a listing
beside it, a corpus's. Once it ends, its report gathers the records, the run's facts and its tables
into `report.json`, and every listing into `listings.jsonl.gz`, a line a guess, a binding or a test
with the listing it's from, its corpus and version (`gather`): the two files the folder commits.
A folder with no report, a run stopped or under way, is read from `records/`.
"""

import contextlib
import csv
import gzip
import json
import tomllib
from collections.abc import Iterable, Sequence
from pathlib import Path
from typing import IO, Final, TypeAlias, cast

from constricter.source.words import UTF8
from tests.corpus.run_config import FACTS, REPORT, directory, scrubbed

_JSON_GLOB: Final = "*/*/*.json"

Record: TypeAlias = dict[str, object]
Kept: TypeAlias = dict[tuple[str, str, str], Record]  # by a corpus's directory, a version and a step
_Steps: TypeAlias = dict[str, Record]  # a version's records, by step
_Nested: TypeAlias = dict[str, dict[str, _Steps]]  # a report's, by corpus and version
RECORDS: Final = "records"
LISTED: Final = "listings.jsonl.gz"  # compressed: a large suite's tests by name alone run past 100 MB
LISTING: Final = "listing"  # in a line of it: the listing it's from
GUESSES: Final = "guesses"  # every fix-unsafe and infer-union fix: what blames it, what bears it out
# The listings each corpus keeps, each named, with the step's it is and its suffix: what the witness
# judged of the guesses' fixes and the union's, what the trace saw of each binding, and the released
# tests by name.
LISTINGS: Final = (
    ("verdicts", "traced", ".verdicts.jsonl"),
    ("union-verdicts", "infer-union", ".verdicts.jsonl"),
    ("seen", "traced", ".seen.jsonl"),
    ("released-tests", "tests-released", ".tests.jsonl"),
)


def runs(output: Path) -> list[Path]:
    """List the run folders under `output`: those with a report or records.

    Returns:
      Them, in no order.

    """
    found: Iterable[Path] = output.iterdir() if output.is_dir() else ()
    return [each for each in found if (each / REPORT).is_file() or (each / RECORDS).is_dir()]


def kept(folder: Path) -> Kept:
    """Read every step's record the run in `folder` keeps: its report's, or else its records'.

    Returns:
      Each, by its corpus's directory (its name, a space a hyphen), its version and its step.

    """
    report: Path = folder / REPORT
    if report.is_file():
        nested: _Nested = cast("_Nested", json.loads(report.read_text(encoding="utf-8"))[RECORDS])
        return {
            (directory(corpus), version, step): record
            for corpus, versions in nested.items()
            for version, steps in versions.items()
            for step, record in steps.items()
        }
    found: Kept = {}
    path: Path
    for path in sorted((folder / RECORDS).glob(_JSON_GLOB)):
        key: tuple[str, str, str] = (path.parts[-3], path.parts[-2], path.stem)
        with contextlib.suppress(OSError, ValueError):  # a record a stopped step left half written
            found[key] = cast("Record", json.loads(path.read_text("utf-8")))
    return found


def facts(folder: Path) -> Record:
    """Read the facts of the run in `folder`: its `facts.toml`, or else its report's.

    Returns:
      Them; none for a folder with neither.

    """
    with contextlib.suppress(OSError, ValueError):
        return tomllib.loads((folder / FACTS).read_text(encoding=UTF8))
    with contextlib.suppress(OSError, ValueError, KeyError):
        report: Record = cast("Record", json.loads((folder / REPORT).read_text(encoding="utf-8")))
        return cast("Record", report["run"])
    return {}


def table(folder: Path, name: str) -> list[list[str]]:
    """Read the table `name` of the run in `folder`: its CSV file, or else its report's.

    Returns:
      Its rows, the header first, every cell as text; none for a run with no such table.

    """
    path: Path = folder / "tables" / f"{name}.csv"
    if path.is_file():
        file: IO[str]
        with path.open(encoding=UTF8, newline="") as file:
            return list(csv.reader(file))
    with contextlib.suppress(OSError, ValueError, KeyError):
        report: Record = cast("Record", json.loads((folder / REPORT).read_text(encoding="utf-8")))
        return cast("list[list[str]]", cast("Record", report["tables"]).get(name, []))
    return []


def listed(folder: Path, name: str) -> list[Record]:
    """Read one listing of the run in `folder`, from its `listings.jsonl.gz`.

    Returns:
      Its lines, the `listing` field left out; none for a run with no such file.

    """
    path: Path = folder / LISTED
    text: str = gzip.decompress(path.read_bytes()).decode(UTF8) if path.is_file() else ""
    lines: list[str] = text.splitlines()
    rows: list[Record] = [cast("Record", json.loads(line)) for line in lines]
    return [
        {key: each for key, each in row.items() if key != LISTING} for row in rows if row[LISTING] == name
    ]


def gather(folder: Path, corpora: Iterable[tuple[str, str]], guessed: Sequence[Record] = ()) -> list[Path]:
    """Write every listing of the run in `folder` into its `listings.jsonl.gz`: `guessed`, then each corpus's.

    `corpora`: each corpus's name and version, in the run's order. A line keeps the listing it's from,
    then its corpus and version.

    Returns:
      The file written: none for a run with no listing.

    """
    lines: list[str] = [json.dumps({LISTING: GUESSES} | dict(row)) for row in guessed]
    pairs: list[tuple[str, str]] = list(corpora)
    name: str
    step: str
    suffix: str
    for name, step, suffix in LISTINGS:
        corpus: str
        version: str
        for corpus, version in pairs:
            path: Path = folder / RECORDS / directory(corpus) / version / f"{step}{suffix}"
            text: str = path.read_text(encoding=UTF8) if path.is_file() else ""
            head: Record = {LISTING: name, "corpus": corpus, "constricter": version}
            lines += [json.dumps(head | cast("Record", json.loads(line))) for line in text.splitlines()]
    if not lines:
        return []
    packed: bytes = scrubbed("".join(f"{line}\n" for line in lines)).encode(UTF8)
    _ = (folder / LISTED).write_bytes(gzip.compress(packed, compresslevel=9, mtime=0))  # the same bytes
    return [folder / LISTED]
