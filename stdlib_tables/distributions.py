"""The stub distributions that type an untyped package's calls, by the modules each covers.

typeshed's third-party stub sets (`stubs/<set>/`, each a `types-<set>` distribution on PyPI), as
`RECORD` holds them from one typeshed commit, and the `-stubs` packages `KNOWN` names. A set its
package types itself from some release on (`obsolete-since` in its `METADATA.toml`) is left out.
The record is tracked, so a build reads no third-party stubs. To read it again from a typeshed
checkout, or any copy of its `stubs/` (a type checker's bundled one, with its `commit.txt`):

  local/.venv/bin/python -m stdlib_tables.distributions TYPESHED [--commit SHA]
"""

import argparse
import json
import sys
import tomllib
from collections.abc import Sequence
from pathlib import Path
from typing import Final, cast

_STUBS: Final = "stubs"
_METADATA: Final = "METADATA.toml"
_OBSOLETE: Final = "obsolete-since"
_PREFIX: Final = "types-"
_STUB: Final = ".pyi"
_INIT: Final = "__init__.pyi"
_TESTS: Final = "@tests"
_UTF8: Final = "utf-8"
_COMMIT_FILE: Final = "commit.txt"  # a bundled copy's typeshed commit
_TYPESHED: Final = "typeshed"  # the record's key for the commit
_MODULES: Final = "modules"  # and for the map
_PROG: Final = "python -m stdlib_tables.distributions"
# typeshed's third-party stub sets, by module: tracked, read by `main`.
RECORD: Final = Path(__file__).with_name("stub_sets.json")
# Packages typeshed doesn't stub, by their own stub distribution on PyPI.
KNOWN: Final[dict[str, str]] = {
    "django": "django-stubs",
    "lxml": "lxml-stubs",
    "pandas": "pandas-stubs",
    "rest_framework": "djangorestframework-stubs",
    "scipy": "scipy-stubs",
}


def stub_sets(record: Path = RECORD) -> dict[str, str]:
    """Map each module `record`'s stub sets cover, and `KNOWN`'s, to its distribution.

    Returns:
      Each module's dotted name, and its distribution (`types-PyYAML`).

    """
    entries: dict[str, dict[str, str]] = cast("dict[str, dict[str, str]]", json.loads(record.read_bytes()))
    return {**entries[_MODULES], **KNOWN}


def read(typeshed: Path) -> dict[str, str]:
    """Map each module the third-party stubs under `typeshed` cover to its distribution.

    A set's top-level package, or module (`six`); in a namespace package (`google`, which has no
    `__init__.pyi`), each of its packages (`google.protobuf`), since several sets share it; a module
    two sets cover, the first set's by name.

    Returns:
      Each module's dotted name, and its distribution.

    """
    found: dict[str, str] = {}
    each: Path
    for each in sorted((typeshed / _STUBS).iterdir()):
        metadata: Path = each / _METADATA
        if not metadata.is_file() or _OBSOLETE in tomllib.loads(metadata.read_text(encoding=_UTF8)):
            continue
        module: str
        for module in _modules(each):
            _ = found.setdefault(module, _PREFIX + each.name)
    return found


def _modules(stub_set: Path) -> list[str]:
    """Name the modules a stub set's folder covers (see `read`).

    Returns:
      Them, dotted.

    """
    found: list[str] = []
    entry: Path
    for entry in sorted(stub_set.iterdir()):
        if entry.is_file() and entry.suffix == _STUB:
            found.append(entry.stem)
        elif entry.is_dir() and entry.name != _TESTS and (entry / _INIT).is_file():
            found.append(entry.name)
        elif entry.is_dir() and entry.name != _TESTS:
            found.extend(
                f"{entry.name}.{inner.stem}"
                for inner in sorted(entry.iterdir())
                if (inner.is_file() and inner.suffix == _STUB) or (inner / _INIT).is_file()
            )
    return found


def recorded(typeshed: Path, commit: str) -> str:
    """Write the record of the stub sets under `typeshed`, read at `commit`: one entry a line, sorted.

    Returns:
      Its text.

    """
    return json.dumps({_TYPESHED: commit, _MODULES: read(typeshed)}, indent=0, sort_keys=True) + "\n"


def main(argv: Sequence[str], record: Path = RECORD) -> int:
    """Read the stub sets of the typeshed `argv` names into `record`.

    Its commit is `--commit`'s, else its `commit.txt`'s.

    Returns:
      The exit status.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(prog=_PROG)
    _ = parser.add_argument(_TYPESHED, type=Path, help="a typeshed checkout, or a copy holding its stubs/")
    _ = parser.add_argument("--commit", help=f"its typeshed commit, where it has no {_COMMIT_FILE}")
    options: argparse.Namespace = parser.parse_args(argv)
    typeshed: Path = cast("Path", options.typeshed)
    commit: str | None = cast("str | None", options.commit)
    if commit is None and (typeshed / _COMMIT_FILE).is_file():
        commit = (typeshed / _COMMIT_FILE).read_text(encoding=_UTF8).strip()
    if commit is None:
        parser.error(f"{typeshed} has no {_COMMIT_FILE}: pass --commit")
    _ = record.write_text(recorded(typeshed, commit), encoding=_UTF8, newline="\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
