"""Fit a checker's unmeasured hinted step (`hinted_memory.HINTED_SIZES`) to the peaks a run measured.

  local/.venv/bin/python -u -m scripts.scratch.fit_hinted FOLDER CHECKER [--skip CORPUS ...]

FOLDER: a run's folder under `corpus-runs/`; CHECKER: `mypy`, `ty`, ... For each corpus on disk
whose `infer-CHECKER` step finished with no round read from the hint store, but those named by
`--skip` (a corpus of notebooks, which mypy isn't asked about): the corpus's Python bytes, the
bytes of what it imports from its environment, and the most memory the step's process tree held.
Least squares over them for a base, bytes for each byte of the corpus's and for each byte of its
imports, in bytes (the runner allots bytes: a large corpus's miss counts for its size), a term
that comes out negative dropped and the rest fitted again. Prints the fit as
`Hinted(...)` takes it, each step's held memory over its fit, and their median and most. One server
is assumed (a checker that holds the whole program once: mypy). Reads the checkouts under
`local/corpus-suites/` and `local/corpus-sources/`; writes nothing. A few seconds, one process.
"""

import argparse
import json
import statistics
from pathlib import Path

from scripts.check_sizes import on_disk, python_bytes
from tests.corpus import catalog, trees
from tests.corpus.hinted_memory import imported

GIB = 1 << 30
Row = tuple[str, float, float, float]  # a corpus, its Python's bytes, its imports', the step's held


def rows(records: Path, checker: str, skipped: set[str]) -> list[Row]:
    """Read each corpus's step that finished, asked afresh: its sizes and what it held, in bytes."""
    known = catalog.load()
    found: list[Row] = []
    for corpus, source in on_disk(records, known):
        for kept in sorted(records.glob(f"{corpus}/*/infer-{checker}.json")):
            record = json.loads(kept.read_text(encoding="utf-8"))
            read = record.get("stored", {}).get(checker, [0, 0])[0]
            if corpus in skipped or record.get("fixed") is None or read:
                continue
            outside = imported(source, trees.found(known.entry(corpus), settle=False).environment)
            held = float(record["used"]["memory"]) * GIB
            found.append((corpus, float(python_bytes(source)), float(outside), held))
    return found


def solved(matrix: list[list[float]], values: list[float]) -> list[float]:
    """Solve a small linear system by elimination, the largest pivot first."""
    size = len(values)
    table = [[*matrix[at], values[at]] for at in range(size)]
    for column in range(size):
        pivot = max(range(column, size), key=lambda at: abs(table[at][column]))
        table[column], table[pivot] = table[pivot], table[column]
        for at in range(size):
            if at != column:
                factor = table[at][column] / table[column][column]
                table[at] = [
                    mine - factor * theirs for mine, theirs in zip(table[at], table[column], strict=True)
                ]
    return [table[at][size] / table[at][at] for at in range(size)]


def fitted(found: list[Row], terms: list[int]) -> list[float]:
    """Fit held = the terms' sum by least squares: term 0 the base, 1 the corpus's bytes, 2 its imports'."""
    inputs = [[(1.0, size, outside)[term] for term in terms] for _, size, outside, _ in found]
    held = [row[3] for row in found]
    matrix = [[sum(a[i] * a[j] for a in inputs) for j in range(len(terms))] for i in range(len(terms))]
    values = [sum(a[i] * h for a, h in zip(inputs, held, strict=True)) for i in range(len(terms))]
    return solved(matrix, values)


def fit(found: list[Row]) -> tuple[float, float, float]:
    """Fit all three terms, dropping one that comes out negative and fitting the rest again."""
    terms = [0, 1, 2]
    while True:
        weights = fitted(found, terms)
        negative = [term for term, weight in zip(terms, weights, strict=True) if weight < 0]
        if not negative:
            break
        terms.remove(negative[0])
    by_term = dict(zip(terms, weights, strict=True))
    return by_term.get(0, 0.0), by_term.get(1, 0.0), by_term.get(2, 0.0)


def main() -> None:
    """Print the fit of the run folder and checker named, and how each step sits against it."""
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("folder", type=Path)
    parser.add_argument("checker")
    parser.add_argument("--skip", nargs="*", default=[])
    args = parser.parse_args()
    found = rows(args.folder / "records", args.checker, set(args.skip))
    base, own, outside = fit(found)
    print(
        f"{len(found)} steps: Hinted(_GIB * {round(base / GIB * 100)} // 100, {round(own)}, {round(outside)})"
    )
    ratios = sorted(
        (held / (base + own * size + outside * beyond), corpus, held) for corpus, size, beyond, held in found
    )
    for ratio, corpus, held in ratios:
        print(f"{corpus:24} {held / GIB:6.2f} GB held  {ratio:5.2f} of its fit")
    print(f"median {statistics.median(ratio for ratio, _, _ in ratios):.2f}, most {ratios[-1][0]:.2f}")


if __name__ == "__main__":
    main()
