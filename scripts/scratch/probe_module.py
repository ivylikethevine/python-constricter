"""Print what the index reads of one file: the named fields of its `Module`, or those holding a name.

  local/.venv/bin/python -u scripts/scratch/probe_module.py FILE NAME [FIELD ...]

With FIELDs (`assigned`, `aliases`, `bases`, ...), prints each one's value. With none, prints every
field of FILE's module that holds NAME (as a member of a set or a tuple, or a mapping's key), with
that entry: for finding how the index knows a top-level name.
"""

import dataclasses
import sys
from pathlib import Path

from constricter.fix.index import project


def main(file: str, name: str, fields: list[str]) -> None:
    """Print the fields asked for, or those holding `name`."""
    module: project.Module | None = project.read(Path(file))
    if module is None:
        print("not read")
        return
    for field in dataclasses.fields(module):
        value: object = getattr(module, field.name)
        if fields:
            if field.name in fields:
                print(f"{field.name}: {value!r}")
        elif isinstance(value, dict | frozenset | set | tuple) and name in value:
            print(f"{field.name}: {value[name]!r}" if isinstance(value, dict) else f"{field.name}: has it")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])
