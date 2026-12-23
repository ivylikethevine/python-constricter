"""Measure what basedpyright's hover says of the bindings `--fix` leaves after its hints (item 58h).

  local/.venv/bin/python -u scripts/scratch/hover_probe.py ROOT SOURCE [--venv DIR]

Plain Pyright's server has no inlay hints; its hover is the same engine's as basedpyright's, which
stands in for it here (Pyright itself isn't installed). Checks SOURCE (a folder under ROOT, the
server's workspace) at `suffocate` with `--unsafe-fixes --infer-with=basedpyright` in one process,
then asks the server to hover each plain binding left with no fix, and for the file's inlay hints.
Prints how many hovers give a type with no `Unknown` or `Any`, how many of those had an inlay hint
at the name too (one `--fix` refused), how many had none (hover alone knows them), and the
commonest hover-only types. Minutes, one process.
"""

import argparse
import json
import os
import re
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import cast

from constricter.cli.lsp import hints
from constricter.cli.lsp.connection import Connection

HOVERED = re.compile(r"\((?:variable|constant|type)\)\s+\w+\s*:\s*(?P<type>[^\n`]+)")


def unfixed(root: Path, source: str, environment: dict[str, str]) -> dict[str, list[tuple[int, int, str]]]:
    """Check SOURCE: each binding with no fix, by file, as its line, column (from 1) and name."""
    ran = subprocess.run(
        [
            sys.executable,
            "-m",
            "constricter",
            "--format=json",
            "--unsafe-fixes",
            "--infer-with=basedpyright",
            "--all-scopes",
            "--level=suffocate",
            "--jobs=1",
            source,
        ],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
        env=environment,
    )
    found: dict[str, list[tuple[int, int, str]]] = {}
    for offence in json.loads(ran.stdout):
        if offence["code"] == "LVA001" and offence["fix"] is None:
            name = offence["message"].split("'")[1]
            found.setdefault(offence["path"], []).append((offence["line"], offence["column"], name))
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("root", type=Path)
    parser.add_argument("source")
    parser.add_argument("--venv", type=Path)
    options = parser.parse_args()
    environment = dict(os.environ)
    if options.venv is not None:
        environment["VIRTUAL_ENV"] = str(options.venv.resolve())
    root: Path = options.root.resolve()
    bindings = unfixed(root, options.source, environment)
    total = sum(len(each) for each in bindings.values())
    print(f"{total} bindings with no fix after basedpyright's hints, in {len(bindings)} files", flush=True)
    connection = Connection(hints.command("basedpyright"), root, environment)
    typed = hinted = alone = 0
    only: Counter[str] = Counter()
    try:
        for relative, places in bindings.items():
            path = root / relative
            text = path.read_text(encoding="utf-8")
            connection._opened(path.as_uri(), text)  # noqa: SLF001
            document = {"uri": path.as_uri()}
            shown = connection.request(
                "textDocument/inlayHint",
                {
                    "textDocument": document,
                    "range": {
                        "start": {"line": 0, "character": 0},
                        "end": {"line": len(text.splitlines()), "character": 0},
                    },
                },
            )
            lines = {
                cast("dict[str, int]", hint["position"])["line"]
                for hint in cast("list[dict[str, object]]", shown or [])
            }
            for line, column, name in places:
                position = {"line": line - 1, "character": column - 1}
                answer = connection.request(
                    "textDocument/hover", {"textDocument": document, "position": position}
                )
                contents = cast("dict[str, object]", answer or {}).get("contents")
                value = (
                    str(cast("dict[str, object]", contents).get("value", ""))
                    if isinstance(contents, dict)
                    else ""
                )
                match = HOVERED.search(value)
                if match is None or re.search(r"\b(Unknown|Any)\b", match["type"]):
                    continue
                typed += 1
                if line - 1 in lines:
                    hinted += 1
                else:
                    alone += 1
                    only[match["type"].strip()] += 1
                del name
    finally:
        connection.close()
    print(
        f"hover types {typed} with no `Unknown` or `Any`: {hinted} on a line with an inlay hint, {alone} with none"
    )
    for kind, count in only.most_common(20):
        print(f"  {count:5}  {kind}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
