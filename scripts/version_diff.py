"""Compare two versions' findings and fixes in one corpus run, corpus by corpus.

  local/.venv/bin/python -m scripts.version_diff corpus-runs/FOLDER [A B]

A and B are two of the run's recorded versions (`records/<corpus>/<version>/`); by default the first
two its run file names, in its order: `pure` and `compiled` for `tests/corpus/runs/compiled.toml`. For each
corpus both measured, it compares the check's offences per code and per level and its files, and
each fix step's fixes (`<step>.fixes.jsonl`: each binding's annotation and tier) and broken files;
then their timed checks' seconds in one process and with every worker, and instructions, where both
have them. Prints a line for each corpus that differs, with its first difference, and a summary;
exits 1 if any differs.
"""

import json
import statistics
import sys
import tomllib
from pathlib import Path
from typing import TYPE_CHECKING, Final, TypeAlias, cast

from constricter.source.words import UTF8
from tests.corpus.archive import Record
from tests.corpus.pipeline import CHECK, TIMING

_ANNOTATION: Final = "annotation"
_NAME: Final = "name"
_PATH: Final = "path"
_TIER: Final = "tier"

if TYPE_CHECKING:
    from constricter.cli.lsp.protocol import Json

Fix: TypeAlias = tuple[str, int, str, str, str]
_FIXES: Final = ".fixes.jsonl"
_TIMED: Final = ("median one", "median every", "median one instructions")  # in `timing.json`: what's compared
_DEV: Final = "dev"
_SHOWN: Final = 80  # characters of a differing value shown


def _record(folder: Path, name: str) -> Record:
    path: Path = folder / f"{name}.json"
    return cast("Record", json.loads(path.read_text(encoding="utf-8"))) if path.exists() else {}


def _fixes(folder: Path, step: str) -> set[Fix]:
    path: Path = folder / f"{step}{_FIXES}"
    found: set[Fix] = set()
    text: str = path.read_text(encoding=UTF8) if path.exists() else ""
    line: str
    for line in text.splitlines():
        each: Record = cast("Record", json.loads(line))
        found.add(
            (
                str(each[_PATH]),
                int(cast("int", each["line"])),
                str(each[_NAME]),
                str(each[_ANNOTATION]),
                str(each[_TIER]),
            ),
        )
    return found


def differs(one: Path, other: Path) -> str | None:
    """Find the first way two versions' records of one corpus differ.

    Returns:
      It, said; `None` where they agree.

    """
    a: Record = _record(one, CHECK)
    b: Record = _record(other, CHECK)
    key: str
    for key in ("files", "codes", "levels"):
        if a.get(key) != b.get(key):
            left: str = repr(a.get(key))[:_SHOWN]
            right: str = repr(b.get(key))[:_SHOWN]
            return f"check: {key} differ ({left} against {right})"
    steps: list[str] = sorted({path.name.removesuffix(_FIXES) for path in one.glob(f"*{_FIXES}")})
    step: str
    for step in steps:
        mine: set[Fix] = _fixes(one, step)
        theirs: set[Fix] = _fixes(other, step)
        if mine != theirs:
            only: list[Fix] = sorted(mine - theirs)[:1] or sorted(theirs - mine)[:1]
            return f"{step}: {len(mine ^ theirs)} fixes differ, first {only[0]}"
        for key in ("fixed", "broken", "left"):
            if _record(one, step).get(key) != _record(other, step).get(key):
                return f"{step}: {key} differs"
    return None


def timed(folder: Path) -> dict[str, float]:
    """Read a version's timed check of a corpus.

    Returns:
      Each of `_TIMED` it has, by name.

    """
    record: Record = _record(folder, TIMING)
    found: dict[str, float] = {}
    key: str
    for key in _TIMED:
        value: Json = cast("Json", record.get(key))
        if isinstance(value, (int, float)):
            found[key] = float(value)
    return found


def named(run: Path) -> list[str]:
    """Name the versions a run's file lists, in its order, as its records do: `dev` as `<label>+dev`.

    Returns:
      Them.

    """
    said: Record = cast("Record", tomllib.loads((run / "run.toml").read_text(encoding="utf-8"))["run"])
    recorded: set[str] = {
        version.name for corpus in (run / "records").iterdir() for version in corpus.iterdir()
    }
    names: list[str] = [
        str(each).partition("=")[0] for each in cast("list[object]", said.get("versions", []))
    ]
    dev: str | None = next((each for each in sorted(recorded) if each.endswith(f"+{_DEV}")), None)
    return [dev or name if name == _DEV else name for name in names]


def compare(run: Path, versions: list[str]) -> tuple[list[str], bool]:
    """Compare two of a run's versions on every corpus both measured.

    Returns:
      The lines to print, and whether a corpus differs.

    """
    corpora: list[Path] = sorted(path for path in (run / "records").iterdir() if path.is_dir())
    said: list[str] = [f"{run.name}: {versions[0]} against {versions[1]}"]
    differing: int = 0
    compared: int = 0
    ratios: dict[str, list[float]] = {key: [] for key in _TIMED}
    corpus: Path
    for corpus in corpora:
        one: Path = corpus / versions[0]
        other: Path = corpus / versions[1]
        if not (one.is_dir() and other.is_dir()):
            continue
        compared += 1
        found: str | None
        if (found := differs(one, other)) is not None:
            differing += 1
            said.append(f"  {corpus.name}: {found}")
        a: dict[str, float] = timed(one)
        b: dict[str, float] = timed(other)
        key: str
        for key in sorted(a.keys() & b.keys()):
            if b[key]:
                ratios[key].append(a[key] / b[key])
    said.append(f"{compared - differing} of {compared} corpora the same")
    return said + speeds(versions[1], ratios), bool(differing)


def speeds(name: str, ratios: dict[str, list[float]]) -> list[str]:
    """Say how much faster `name` was by each timing: the median of its corpora's ratios.

    Returns:
      A line each timing measured.

    """
    said: list[str] = []
    key: str
    each: list[float]
    for key, each in ratios.items():
        if each:
            median: float = statistics.median(each)
            said.append(f"{name}: {median:.2f} times as fast by {key!r}, the median of {len(each)} corpora")
    return said


def main(argv: list[str]) -> int:
    """Compare, print, and say whether anything differs.

    Returns:
      1 if a corpus differs or the run has fewer than two versions, else 0.

    """
    run: Path = Path(argv[0])
    versions: list[str] = argv[1:3] or named(run)[:2]
    if len(versions) < len(("A", "B")):
        print(f"{run.name} has fewer than two versions: {versions}")
        return 1
    said: list[str]
    found: bool
    said, found = compare(run, versions)
    line: str
    for line in said:
        print(line)
    return int(found)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
