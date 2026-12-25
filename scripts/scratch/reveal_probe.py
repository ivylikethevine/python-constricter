"""Probe: what mypy says on some lines of a file where `--infer-with=mypy` asks it.

  local/.venv/bin/python -u scripts/scratch/reveal_probe.py ROOT FILE LINE [LINE ...] [--venv DIR] [--no-settings]

Runs mypy over FILE alone as `constricter.cli.lsp.reveal` does (its command, its flags, the file read
through its shadow), with ROOT as the workspace, where a corpus run's copy has the checkout's
settings, and `--venv` as `VIRTUAL_ENV` (this Python's, without it). `--no-settings` gives mypy no
settings file, as an sdist's copy has an empty one. Prints each line of mypy's output on the LINEs
(`START-END` for a range), numbered as FILE has them, a name's revealed type under the assignment's
last line; then each assignment on them whose name is left no hint. A file the imports lead to that
doesn't parse is hidden and mypy run again, as a run of every file hides it. For reading which
error took a hint. One mypy run, which follows the file's imports: seconds to a minute or two.
"""

import argparse
import bisect
import os
import re
import sys
import tempfile
from pathlib import Path

from constricter.cli.lsp import hints, reveal
from constricter.cli.lsp.protocol import UnfinishedError

_SAID = re.compile(r"^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: (?P<rest>.*)$")
_SYNTAX = re.compile(r"^\s*(.+?):\d+(?::\d+)*: error: .*\[syntax\]$", re.MULTILINE)


def _wanted(specs: list[str]) -> set[int]:
    lines: set[int] = set()
    spec: str
    for spec in specs:
        start: str
        end: str
        start, _, end = spec.partition("-")
        lines.update(range(int(start), int(end or start) + 1))
    return lines


def main() -> int:
    """Print what the docstring says.

    Returns:
      0, or 1 where mypy is asked nothing of the file.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("file", type=Path)
    parser.add_argument("lines", nargs="+")
    parser.add_argument("--venv", type=Path)
    parser.add_argument("--no-settings", action="store_true")
    options: argparse.Namespace = parser.parse_args()
    root: Path = options.root.resolve()
    os.environ["VIRTUAL_ENV"] = str(options.venv.resolve() if options.venv else Path(sys.prefix))
    command: list[str] = hints.command("mypy")
    if options.no_settings:
        command.append("--config-file=")
    text: str = (root / options.file).read_text(encoding="utf-8")
    hidden: set[str] = set()
    asked = reveal._asked(root, {options.file: text}, hidden)
    if not asked:
        print(f"nothing to ask of {options.file}")
        return 1
    name: str = next(iter(asked))
    shadow: reveal.Shadow = asked[name].shadow
    reveals: list[int] = sorted(shadow.places)
    wanted: set[int] = _wanted(options.lines)
    found: dict[Path, dict[tuple[int, int], object]] = {options.file: {}}
    said: list[str] = []
    while not said:
        folder: str
        with tempfile.TemporaryDirectory() as folder:
            try:
                output: Path = reveal._run(command, root, Path(folder), asked, hidden)
            except UnfinishedError as failure:
                # A file the imports lead to that doesn't parse: hidden, as a run of every file has it.
                broken: set[str] = set(_SYNTAX.findall(str(failure))) - hidden
                if not broken:
                    raise
                hidden |= broken
                continue
            said = output.read_text(encoding="utf-8", errors="replace").splitlines()
    line: str
    for line in said:
        match: re.Match[str] | None = _SAID.match(line)
        if match is None or match["path"] != name:
            continue
        at: int = int(match["line"])
        original: int = at - bisect.bisect_right(reveals, at)
        if original in wanted:
            print(f"{original}: {match['rest']}")
    try:
        reveal._read(said, asked, found)
    except RecursionError:
        print("reading the hints: RecursionError")
        return 1
    kept: set[tuple[int, int]] = set(found[options.file])
    where: tuple[int, int]
    for where in sorted(set(shadow.places.values()) - kept):
        if where[0] in wanted:
            print(f"{where[0]}: no hint for the name ending at column {where[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
