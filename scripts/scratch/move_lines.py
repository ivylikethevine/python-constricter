"""Move line ranges out of one file and onto the end of another, byte for byte.

    local/.venv/bin/python -m scripts.scratch.move_lines SRC DEST START-END [START-END ...] [--dedent N]

Each range is 1-based and inclusive, numbered as SRC stands before the move; ranges may come in any
order but must not overlap. The lines leave SRC and are appended to DEST (created if missing) in
SRC's order, two blank lines before each block. Blank lines left doubled in SRC, and the imports
either file needs, are for `ruff format` and a hand edit after. Prints each file's line count.
"""

import argparse
from pathlib import Path


def _ranges(specs: list[str]) -> list[tuple[int, int]]:
    spans: list[tuple[int, int]] = []
    for spec in specs:
        start, _, end = spec.partition("-")
        spans.append((int(start), int(end or start)))
    spans.sort()
    for (_, end), (start, _) in zip(spans, spans[1:]):
        if start <= end:
            raise SystemExit(f"ranges overlap at line {start}")
    return spans


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("src", type=Path)
    parser.add_argument("dest", type=Path)
    parser.add_argument("ranges", nargs="+")
    parser.add_argument("--dedent", type=int, default=0, help="spaces taken off each moved line's start")
    args = parser.parse_args()
    cut = " " * args.dedent
    lines = args.src.read_text().splitlines(keepends=True)
    spans = _ranges(args.ranges)
    if spans[-1][1] > len(lines):
        raise SystemExit(f"{args.src} has {len(lines)} lines")
    moved: list[str] = []
    for start, end in spans:
        block = "".join(line.removeprefix(cut) for line in lines[start - 1 : end]).strip("\n")
        moved.append(block + "\n")
    for start, end in reversed(spans):
        del lines[start - 1 : end]
    args.src.write_text("".join(lines))
    existing = args.dest.read_text().rstrip("\n") if args.dest.exists() else ""
    parts = [existing, *moved] if existing else moved
    args.dest.write_text("\n\n\n".join(part.rstrip("\n") for part in parts) + "\n")
    for path in (args.src, args.dest):
        print(f"{len(path.read_text().splitlines()):>5}  {path}")


if __name__ == "__main__":
    main()
