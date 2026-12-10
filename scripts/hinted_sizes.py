"""Set each hinted step's measured peak beside the runner's estimate for an unmeasured one.

  local/.venv/bin/python -m scripts.hinted_sizes FOLDER > local/runs/hinted-sizes.md

For every `infer-CHECKER` step a run folder's records measured: the corpus's Python bytes, the bytes
of what it imports from its environment (`hinted_memory.imported`), the CPUs it was given, the most memory
its process tree held, the corpus's `check` step's (constricter's own check, no servers), what
`hinted_memory.HINTED_SIZES` estimates the step holds with as many servers as the CPUs given (up to the
checker's most), and how many of its rounds read their hints from the store (a round read there
starts no server, so only `[0, N]` rows measure the servers). Corpora not on disk are left out.

Reads the checkouts under `local/corpus-suites/` and `local/corpus-sources/`; writes nothing. Its
rows of `mega-11-11-2026-1113` and `alt-fresh-11-20-2026-1800` are what `HINTED_SIZES` was fitted
to; a few seconds a run on 16CPU/60GB.
"""

import json
import sys
from pathlib import Path
from typing import Final, cast

from constricter.cli.lsp.protocol import SERVERS, Json, Server
from scripts.check_sizes import on_disk, python_bytes
from tests.corpus import catalog, trees
from tests.corpus.archive import Record
from tests.corpus.hinted_memory import HINTED_SIZES, imported
from tests.corpus.sizing import GIB, USED

_CPUS: Final = "cpus"
_GIVEN: Final = "given"
_MEMORY: Final = "memory"

_INFER: Final = "infer-"
_MB: Final = 1e6
_COLUMNS: Final = (
    "Corpus",
    "Step",
    "Source (MB)",
    "Imported (MB)",
    "CPUs given",
    "Held (GB)",
    "Check (GB)",
    "Estimate (GB)",
    "Rounds from the store",
)
HEADER: Final = (
    f"| {' | '.join(_COLUMNS)} |",
    "| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |",
)


def _read(path: Path) -> Record:
    return cast("Record", json.loads(path.read_text(encoding="utf-8"))) if path.is_file() else {}


def _field(record: Record, key: str) -> Record:
    found: Json = cast("Json", record.get(key, {}))
    return cast("Record", found) if isinstance(found, dict) else {}


def row(corpus: str, kept: Path, size: int, outside: int) -> str | None:
    """Lay out a hinted step's row: what it held beside what the runner estimates.

    Returns:
      It; `None` for a step of no checker with a server.

    """
    checker: str
    if (checker := kept.stem.removeprefix(_INFER)) not in SERVERS:
        return None
    record: Record = _read(kept)
    used: Record = _field(record, USED)
    cpus: int = int(str(_field(used, _GIVEN).get(_CPUS, 0)))
    held: float = float(str(used.get(_MEMORY, 0.0)))
    check: float = float(str(_field(_read(kept.parent / "check.json"), USED).get(_MEMORY, 0.0)))
    server: Server = SERVERS[checker]
    count: int = max(1, min(cpus, server.most))
    estimate: int = HINTED_SIZES[checker].held(count, size, outside, whole=server.whole)
    read: Json = cast("Json", _field(record, "stored").get(checker, [0, 0]))
    return (
        f"| {corpus} | {checker} | {size / _MB:.1f} | {outside / _MB:.1f} | {cpus} | {held:.2f} | "
        f"{check:.2f} | {estimate / GIB:.2f} | {read} |"
    )


def table(records: Path) -> list[str]:
    """Lay out a row for each hinted step of each corpus on disk.

    Returns:
      The table's lines.

    """
    known: catalog.Catalog = catalog.load()
    said: list[str] = list(HEADER)
    corpus: str
    source: Path
    for corpus, source in on_disk(records, known):
        size: int = python_bytes(source)
        outside: int = imported(source, trees.found(known.entry(corpus), settle=False).environment)
        rows: list[str | None] = [
            row(corpus, kept, size, outside) for kept in sorted(records.glob(f"{corpus}/*/{_INFER}*.json"))
        ]
        said.extend(line for line in rows if line is not None)
    return said


def main(argv: list[str]) -> int:
    """Print the table of the run folder in `argv`.

    Returns:
      0.

    """
    line: str
    for line in table(Path(argv[0]) / "records"):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
