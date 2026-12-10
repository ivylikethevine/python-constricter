"""Set the memory each constricter step held beside its corpus's source bytes: their ratio, by step.

  local/.venv/bin/python -m scripts.check_sizes FOLDER

For each corpus a run folder's records measured and that's on disk, the corpus's Python bytes and
each `check`, `census`, `coverage` and `fix-*` step's most memory held, then by step the ratio's
median, 90th percentile and most, and the corpus that held the most for its bytes. What sizes a
first run's unmeasured step by its files (`sizing.Plan._unmeasured`). Reads the checkouts under
`local/corpus-suites/` and the sdists under `local/corpus-sources/`.
"""

import json
import statistics
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Final, NamedTuple, cast

from constricter.cli import paths
from tests.corpus import catalog, corpus_sources, corpus_suite
from tests.corpus.sizing import GIB

if TYPE_CHECKING:
    from tests.corpus.archive import Record

STEPS: Final = ("check", "census", "coverage", "fix-certain", "fix-likely", "fix-unsafe")
_DECILES: Final = 10
_SHOWN: Final = 6  # the corpora that held the most, each step
_MB: Final = 1e6


class Ratio(NamedTuple):
    """A step's most memory held on a corpus, over the corpus's Python bytes."""

    ratio: float
    corpus: str
    megabytes: float  # the corpus's Python
    held: float  # gigabytes


def python_bytes(source: Path) -> int:
    """Count a tree's Python bytes, as the runner sizes a step by them (`sizing._size`).

    Returns:
      Them.

    """
    return sum(path.stat().st_size for path in paths.python_files([source]))


def root(entry: catalog.Entry) -> Path | None:
    """Find a corpus's source on disk: its suite's checkout, or its unpacked sdist.

    Returns:
      Its folder; `None` for a corpus with neither.

    """
    if entry.suite is not None:
        return corpus_suite.WORK / f"{entry.name}-{entry.suite.tag}" / entry.suite.source
    if entry.source is not None:
        return corpus_sources.unpacked(entry.name, entry.source) / entry.source.package
    return None


def on_disk(records: Path, known: catalog.Catalog) -> list[tuple[str, Path]]:
    """Find each corpus a run's records measured whose source is on disk.

    Returns:
      Each corpus's directory under `records` and its source's folder, by name.

    """
    found: list[tuple[str, Path]] = []
    corpus: str
    for corpus in sorted(each.name for each in records.iterdir()):
        try:
            source: Path | None = root(known.entry(corpus))
        except KeyError:
            continue
        if source is not None and source.is_dir():
            found.append((corpus, source))
    return found


def ratios(records: Path, sources: list[tuple[str, Path]]) -> dict[str, list[Ratio]]:
    """Find each step's ratios of memory held to source bytes, on each corpus that measured it.

    Returns:
      Them, by step.

    """
    found: dict[str, list[Ratio]] = {step: [] for step in STEPS}
    corpus: str
    source: Path
    for corpus, source in sources:
        size: int = python_bytes(source)
        step: str
        for step in STEPS:
            kept: Path
            for kept in records.glob(f"{corpus}/*/{step}.json"):
                read: Record = cast("Record", json.loads(kept.read_text(encoding="utf-8")))
                used: Record = cast("Record", read.get("used", {}))
                held: float = float(cast("float", used.get("memory", 0.0))) * GIB
                if held and size:
                    found[step].append(Ratio(held / size, corpus, size / _MB, held / GIB))
    return found


def summary(found: dict[str, list[Ratio]]) -> list[str]:
    """Say each step's median, 90th percentile and most, and the corpora that held the most.

    Returns:
      Two lines a step.

    """
    said: list[str] = []
    step: str
    each: list[Ratio]
    for step, each in found.items():
        if not each:
            continue
        values: list[float] = sorted(one.ratio for one in each)
        most: Ratio = max(each)
        ninth: float = statistics.quantiles(values, n=_DECILES)[-1] if len(values) > 1 else values[0]
        largest: str = ", ".join(
            f"{one.corpus} {one.megabytes:.1f} MB {one.held:.2f} GB"
            for one in sorted(each, key=lambda one: -one.held)[:_SHOWN]
        )
        median: float = statistics.median(values)
        heaviest: str = f"{most.corpus}: {most.megabytes:.1f} MB, {most.held:.2f} GB"
        spread: str = f"median {median:6.0f}  p90 {ninth:6.0f}  most {most.ratio:6.0f}"
        said += [
            f"{step:12} {len(values):3} corpora  {spread} ({heaviest})",
            f"             held most: {largest}",
        ]
    return said


def main(argv: list[str]) -> int:
    """Print each step's ratios of bytes held to source bytes.

    Returns:
      0.

    """
    records: Path = Path(argv[0]) / "records"
    line: str
    for line in summary(ratios(records, on_disk(records, catalog.load()))):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
