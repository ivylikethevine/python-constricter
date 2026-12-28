"""List a run's certain fixes that a traced test contradicted, by mechanism, with what the trace saw.

  local/.venv/bin/python -m scripts.scratch.contradicted RUN [--package NAME] [--kinds KINDS] [--top N]

RUN: a run folder (`corpus-runs/mega-12-25-2026-2245`). Reads its `listings.jsonl.gz`'s guesses of
the `fix-unsafe` step that `--fix` writes without `--unsafe-fixes` (`unsafe` false) and whose
verdict counts a contradiction. Prints the count by kinds, then by package, then each fix (`--top`
of each kinds' set): package, place, name, annotation, the types seen, and its verdict (held,
contradicted, can't tell). `--package` and `--kinds` keep one package's, or one set's.
"""

import argparse
import gzip
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Final

_STEP: Final = "fix-unsafe"


def main() -> int:
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("run", type=Path)
    parser.add_argument("--package", default=None)
    parser.add_argument("--kinds", default=None)
    parser.add_argument("--top", type=int, default=10)
    args: argparse.Namespace = parser.parse_args()
    found: list[dict[str, object]] = []
    with gzip.open(args.run / "listings.jsonl.gz", "rt", encoding="utf-8") as listing:
        line: str
        for line in listing:
            record: dict[str, object] = json.loads(line)
            verdict: list[int] = record.get("verdict") or [0, 0, 0]  # type: ignore[assignment]
            if (
                record.get("fix") == _STEP
                and record.get("unsafe") is False
                and verdict[1]
                and args.package in {None, record["package"]}
                and args.kinds in {None, record["kinds"]}
            ):
                found.append(record)
    by_kinds: Counter[str] = Counter(str(each["kinds"]) for each in found)
    print(f"{len(found)} contradicted; by kinds:", ", ".join(f"{k} {n}" for k, n in by_kinds.most_common()))
    by_package: Counter[str] = Counter(str(each["package"]) for each in found)
    print("by package:", ", ".join(f"{k} {n}" for k, n in by_package.most_common()))
    grouped: defaultdict[str, list[dict[str, object]]] = defaultdict(list)
    for record in found:
        grouped[str(record["kinds"])].append(record)
    kinds: str
    for kinds, _ in by_kinds.most_common():
        print(f"\n== {kinds}")
        for record in grouped[kinds][: args.top]:
            print(
                f"{record['package']:<12} {record['path']}:{record['line']} {record['name']}: "
                f"{record['annotation']}  seen {record['seen']}  {record['verdict']}",
            )
    return 0


if __name__ == "__main__":
    sys.exit(main())
