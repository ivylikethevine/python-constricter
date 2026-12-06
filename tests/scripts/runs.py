"""Run folders made for the tools' tests: records as a corpus run keeps them."""

import json
from pathlib import Path

from constricter.source.words import UTF8
from tests.corpus.archive import Record


def record(run: Path, corpus: str, version: str, name: str, data: Record) -> Path:
    """Write a step's record into a run folder's `records/`.

    Returns:
      Its path.

    """
    path: Path = run / "records" / corpus / version / f"{name}.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(json.dumps(data), encoding=UTF8)
    return path


def lines(run: Path, corpus: str, version: str, name: str, rows: list[Record]) -> Path:
    """Write a step's JSON-lines listing into a run folder's `records/`.

    Returns:
      Its path.

    """
    path: Path = run / "records" / corpus / version / name
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text("".join(f"{json.dumps(row)}\n" for row in rows), encoding=UTF8)
    return path
