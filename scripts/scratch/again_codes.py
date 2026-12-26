"""Print mypy's error codes where each fix a step lost between two runs has its name assigned again.

  local/.venv/bin/python -u scripts/scratch/again_codes.py OLD_RUN NEW_RUN [--step NAME] [--corpus NAME ...]

`--infer-with=mypy` leaves a name no hint where mypy has an error on a line assigning it again
(`constricter.cli.lsp.reveal`). For each fix OLD_RUN's step (`infer-mypy` by default) made and
NEW_RUN's didn't, finds the corpus's checkout under `local/corpus-suites/` or
`local/corpus-sources/` and the file by its path's tail, runs mypy over that file alone as
`reveal` does (the checkout as the workspace, its `.venv` as `VIRTUAL_ENV`), and prints the codes of
the errors on the lines assigning the name again: `-` where there's none (the fix was lost
another way), `?` where the file or the name isn't found. One mypy run a file, which follows the
file's imports: seconds to a minute or two each, an hour or so for a hundred fixes. Reads only.
"""

import argparse
import json
import os
import re
import sys
import tempfile
from pathlib import Path

from constricter.cli.lsp import hints, reveal
from constricter.cli.lsp.protocol import UnfinishedError

ROOT = Path(__file__).resolve().parents[2]
CHECKOUTS = (ROOT / "local/corpus-suites", ROOT / "local/corpus-sources")
ERROR = re.compile(r"^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: error: .*?(?:\[(?P<code>[a-z-]+)\])?$")
SYNTAX = re.compile(r"^\s*(.+?):\d+(?::\d+)*: error: .*\[syntax\]$", re.MULTILINE)
Key = tuple[str, int, str]


def fixes(run: Path, corpus: str, step: str) -> dict[Key, str]:
    """A corpus's fixes of one step in a run: each one's annotation, by its path, line and name."""
    found: dict[Key, str] = {}
    for record in sorted((run / "records" / corpus).glob(f"*/{step}.fixes.jsonl")):
        for text in record.read_text(encoding="utf-8").splitlines():
            row = json.loads(text)
            found[row["path"], row["line"], row["name"]] = row["annotation"]
    return found


def checkouts(corpus: str) -> list[Path]:
    """A corpus's checkouts on disk, not a suite's copies of one."""
    return [
        folder
        for base in CHECKOUTS
        for folder in sorted(base.glob(f"{corpus}-*"))
        if folder.is_dir() and not re.search(r"-(run\d+|traced|types)$", folder.name)
    ]


def located(corpus: str, tail: str) -> tuple[Path, Path] | None:
    """The checkout holding a file whose path ends with `tail`, and that file."""
    for folder in checkouts(corpus):
        for path in sorted(folder.rglob(Path(tail).name)):
            if path.as_posix().endswith(f"/{tail}") and ".venv" not in path.parts:
                return folder, path
    return None


def said(root: Path, file: Path) -> tuple[reveal.Shadow, list[str], str] | None:
    """Run mypy over one file as `reveal` does: its shadow, mypy's lines, and its name there."""
    hidden: set[str] = set()
    asked = reveal._asked(root, {file: (root / file).read_text(encoding="utf-8", errors="replace")}, hidden)
    if not asked:
        return None
    name = next(iter(asked))
    command = hints.command("mypy")
    while True:
        with tempfile.TemporaryDirectory() as folder:
            try:
                output = reveal._run(command, root, Path(folder), asked, hidden)
            except UnfinishedError as failure:
                broken = set(SYNTAX.findall(str(failure))) - hidden
                if not broken:
                    return None
                hidden |= broken
                continue
            return asked[name].shadow, output.read_text(encoding="utf-8", errors="replace").splitlines(), name


def codes(shadow: reveal.Shadow, lines: list[str], name: str, row: Key) -> str:
    """The codes of mypy's errors on the lines assigning a lost fix's name again."""
    ends = {where for where in shadow.places.values() if where[0] == row[1]}
    again = {line for line, places in shadow.again.items() if places & ends}
    if not ends:
        return "?"
    found: list[str] = []
    for text in lines:
        match = ERROR.match(text)
        if match is not None and match["path"] == name and int(match["line"]) in again:
            found.append(match["code"] or "no-code")
    return ",".join(sorted(set(found))) or "-"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("old", type=Path)
    parser.add_argument("new", type=Path)
    parser.add_argument("--step", default="infer-mypy")
    parser.add_argument("--corpus", action="append")
    args = parser.parse_args()
    for corpus in args.corpus or sorted(
        each.name for each in (args.old / "records").iterdir() if each.is_dir()
    ):
        before, after = fixes(args.old, corpus, args.step), fixes(args.new, corpus, args.step)
        lost = sorted(set(before) - set(after))
        by_file: dict[str, list[Key]] = {}
        for row in lost:
            by_file.setdefault(row[0], []).append(row)
        for tail, rows in by_file.items():
            place = located(corpus, tail)
            result = None
            if place is not None:
                venv = place[0] / ".venv"
                os.environ["VIRTUAL_ENV"] = str(venv if venv.is_dir() else Path(sys.prefix))
                try:
                    result = said(place[0], place[1].relative_to(place[0]))
                except (OSError, RecursionError, UnfinishedError) as failure:
                    print(f"{corpus} {tail}: {type(failure).__name__}", flush=True)
            for row in rows:
                found = "?" if result is None else codes(result[0], result[1], result[2], row)
                print(f"{corpus} {row[0]}:{row[1]} {row[2]}: {before[row]}  [{found}]", flush=True)


if __name__ == "__main__":
    main()
