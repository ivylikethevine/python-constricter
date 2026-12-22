"""Print a checker's raw inlay hints on some lines of a file, as its language server sends them (item 49a).

  local/.venv/bin/python -u scripts/scratch/raw_hints.py CHECKER ROOT FILE LINE [LINE ...] [--venv DIR]

Starts CHECKER's server (basedpyright, ty, pyrefly) as `--infer-with` does (`cli.lsp.connection`),
with ROOT as its workspace and, with `--venv`, that environment as `VIRTUAL_ENV`; opens FILE, asks
for its hints, and prints each one on the LINEs (counted from 1) as JSON: its label, with any
parts' `location`, and its `textEdits`. For reading whether a hint says where its classes are
defined, and what it writes for a name the file binds already.
"""

import argparse
import json
import os
from pathlib import Path
from typing import cast

from constricter.cli.lsp import hints
from constricter.cli.lsp.connection import Connection


def main() -> int:
    """Print what the docstring says.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument("checker")
    _ = parser.add_argument("root", type=Path)
    _ = parser.add_argument("file", type=Path)
    _ = parser.add_argument("lines", type=int, nargs="+")
    _ = parser.add_argument("--venv", type=Path)
    options: argparse.Namespace = parser.parse_args()
    environment: dict[str, str] = dict(os.environ)
    if options.venv is not None:  # the project's packages, as a corpus run gives them
        environment["VIRTUAL_ENV"] = str(cast("Path", options.venv).resolve())
    connection: Connection = Connection(hints.command(options.checker), options.root, environment)
    try:
        path: Path = cast("Path", options.file).resolve()
        text: str = path.read_text(encoding="utf-8")
        connection._opened(path.as_uri(), text)  # noqa: SLF001  # a probe of the connection's own steps
        found: object = connection.request(
            "textDocument/inlayHint",
            {
                "textDocument": {"uri": path.as_uri()},
                "range": {
                    "start": {"line": 0, "character": 0},
                    "end": {"line": len(text.splitlines()), "character": 0},
                },
            },
        )
        wanted: set[int] = {line - 1 for line in options.lines}
        hint: dict[str, object]
        for hint in cast("list[dict[str, object]]", found or []):
            position: dict[str, int] = cast("dict[str, int]", hint["position"])
            if position["line"] in wanted:
                print(json.dumps(hint, indent=1), flush=True)
    finally:
        connection.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
