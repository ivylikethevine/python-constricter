"""Each corpus's size and time from a finished run's records, to sort the corpora into four groups.

  local/.venv/bin/python -m scripts.corpus_quadrants corpus-runs/super-... corpus-runs/mega-...

Reads `records/<corpus>/<label>/*.json` under each run folder given: files from `check.json`, and
the wall and CPU seconds of every step (`used.seconds`, `used.cpu`, else `seconds`). Prints one row
per corpus, sorted by wall seconds, with the medians the groups split at: `tests/corpus/corpora.toml`'s
`fast-small`, `fast-large`, `slow-small` and `slow-large` sets.
"""

import json
import statistics
import sys
from pathlib import Path
from typing import TYPE_CHECKING, Final, NamedTuple, cast

_RECORDS: Final = "*.json"

if TYPE_CHECKING:
    from tests.corpus.archive import Record

_CHECK: Final = "check.json"  # the step's record that counts the files checked


class Row(NamedTuple):
    """A corpus's version in a run: its files checked, and its steps' wall and CPU seconds."""

    corpus: str
    files: int
    wall: float
    cpu: float


def measured(label: Path) -> Row:
    """Sum a corpus's version's records, `label` the folder they're in.

    Returns:
      Its row.

    """
    files: int = 0
    wall: float = 0.0
    cpu: float = 0.0
    record: Path
    for record in label.glob(_RECORDS):
        data: Record = cast("Record", json.loads(record.read_text(encoding="utf-8")))
        if record.name == _CHECK:
            files = int(cast("int", data.get("files", 0)))
        used: Record = cast("Record", data.get("used") or {})
        wall += float(cast("float", used.get("seconds", data.get("seconds", 0.0)) or 0.0))
        cpu += float(cast("float", used.get("cpu", 0.0) or 0.0))
    return Row(label.parent.name, files, wall, cpu)


def rows(runs: list[Path]) -> list[Row]:
    """Read every corpus's version of each run.

    Returns:
      Their rows, by run, corpus and version.

    """
    return [
        measured(label)
        for run in runs
        for corpus in sorted((run / "records").iterdir())
        for label in sorted(corpus.iterdir())
    ]


def grouped(found: list[Row]) -> list[str]:
    """Group the rows at the medians of their files and wall seconds.

    Returns:
      The lines to print: the medians, a header, and a row each, the quickest first.

    """
    size: float = statistics.median(row.files for row in found)
    time: float = statistics.median(row.wall for row in found)
    said: list[str] = [
        f"median files {size:g}, median wall seconds {time:.0f}",
        f"{'corpus':<20} {'files':>6} {'wall s':>8} {'cpu s':>8}  group",
    ]
    row: Row
    for row in sorted(found, key=lambda each: each.wall):
        group: str = f"{'slow' if row.wall > time else 'fast'}-{'large' if row.files > size else 'small'}"
        said.append(f"{row.corpus:<20} {row.files:>6} {row.wall:>8.0f} {row.cpu:>8.0f}  {group}")
    return said


def main(argv: list[str]) -> int:
    """Print the groups of the runs in `argv`.

    Returns:
      0.

    """
    line: str
    for line in grouped(rows([Path(each) for each in argv])):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
