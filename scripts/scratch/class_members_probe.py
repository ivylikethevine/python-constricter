"""Print what a fix knows of the classes a file names: their members, ancestors, and whole line.

  local/.venv/bin/python -u -m scripts.scratch.class_members_probe VENV FILE CLASS[.MEMBER ...] ...

Checks FILE with `--diff --unsafe-fixes --all-scopes` (nothing is written) in VENV's
environment, as a corpus run does, and, at the first scope `late.rebinds` reads, prints for each
CLASS the file names: how many members `Read` knows, its ancestors, whether its members are known
through every base (`Read.whole`), and for each MEMBER after a dot whether each knows it:

  ... local/corpus-sources/readthedocs-2026.12.15/.venv FILE Build.__getitem__ RemoteRepository.pk
"""

import os
import sys
from pathlib import Path

from constricter.cli import command as cli
from constricter.fix.values.reads import Read
from constricter.rules import late
from constricter.rules.scope import Scope

_ASKED: dict[str, list[str]] = {}
_DONE: list[bool] = []
_REBINDS = late.rebinds


def _report(scope: Scope) -> None:
    """Print each asked class once, then do what `late.rebinds` does."""
    seeded = scope.settings.parameters
    if (
        not _DONE
        and seeded is not None
        and isinstance(seeded.reads, Read)
        and all(name in seeded.reads for name in _ASKED)
    ):
        _DONE.append(True)
        classes: Read = seeded.reads
        for name, members in _ASKED.items():
            if name not in classes:
                print(f"{name}: not among the classes the file names", file=sys.stderr, flush=True)
                continue
            known = classes[name]
            whole = classes.whole(name)
            print(
                f"{name}: {len(known.names)} members, ancestors {sorted(known.ancestors)}, "
                f"whole {'unknown' if whole is None else len(whole)}",
                file=sys.stderr,
                flush=True,
            )
            for member in members:
                through = "unknown" if whole is None else member in whole
                print(
                    f"  {member}: known {member in known.names}, through every base {through}",
                    file=sys.stderr,
                    flush=True,
                )
    _REBINDS(scope)


def main() -> None:
    venv, path, *asked = sys.argv[1:]
    for each in asked:
        name, _, member = each.partition(".")
        _ASKED.setdefault(name, [])
        if member:
            _ASKED[name].append(member)
    os.environ["VIRTUAL_ENV"] = str(Path(venv).resolve())
    late.rebinds = _report
    sys.stdout = open(os.devnull, "w", encoding="utf-8")  # the diff
    try:
        cli.main(["--diff", "--unsafe-fixes", "--all-scopes", "--jobs=1", path])
    finally:
        sys.stdout = sys.__stdout__
    if not _DONE:
        print("no scope with the classes' tables was read")


if __name__ == "__main__":
    main()
