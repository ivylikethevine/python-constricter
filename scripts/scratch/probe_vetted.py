"""Probe: what `offers.vetted` is given and keeps for one line of a file, in a real check.

  local/.venv/bin/python -u scripts/scratch/probe_vetted.py FILE_NAME LINE [CLI ARGUMENTS...]

Runs the CLI in this process (pass `--jobs=1` and `--infer-with`) with `offers.vetted` wrapped:
for the file named FILE_NAME, prints each checker's hint on LINE (counted from 1) as it comes in,
with its edit, and as `vetted` returns it. The CLI's own output goes to
`local/scratch/probe-vetted.out`.
"""

import contextlib
import sys
from pathlib import Path
from typing import Any

from constricter.cli import command
from constricter.fix.index import offers

_OUT: Path = Path("local/scratch/probe-vetted.out")


def main(name: str, line: int, arguments: list[str]) -> None:
    """Run the CLI with `vetted` logged for the file named `name`."""
    vetted: Any = offers.vetted
    log: list[str] = []

    def logged(catalog: Any, path: Path, hints: Any) -> Any:
        kept: Any = vetted(catalog, path, hints)
        if path.name == name:
            for before, after in zip(hints, kept, strict=True):
                for where, shown in before.types.items():
                    if where[0] == line:
                        log.append(
                            f"{before.checker} {where}: shown {shown!r}, edit {before.offered.get(where)!r}"
                            f" -> {after.types.get(where)!r}, {after.offered.get(where)!r}",
                        )
        return kept

    offers.vetted = logged
    with _OUT.open("w", encoding="utf-8") as out, contextlib.redirect_stdout(out):
        status: int = command.main(arguments)
    print("\n".join(log))
    print("exit", status)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]), sys.argv[3:])
