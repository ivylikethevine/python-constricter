"""The stub distributions that type an untyped package's calls, by the modules each covers.

typeshed's third-party stub sets, as basedpyright bundles them (`stubs/<set>/`, each a
`types-<set>` distribution on PyPI), and the `-stubs` packages `KNOWN` names. A set its package
types itself from some release on (`obsolete-since` in its `METADATA.toml`) is left out.
"""

import tomllib
from pathlib import Path
from typing import Final

_STUBS: Final = "stubs"
_METADATA: Final = "METADATA.toml"
_OBSOLETE: Final = "obsolete-since"
_PREFIX: Final = "types-"
_STUB: Final = ".pyi"
_INIT: Final = "__init__.pyi"
_TESTS: Final = "@tests"
_UTF8: Final = "utf-8"
# Packages typeshed doesn't stub, by their own stub distribution on PyPI.
KNOWN: Final[dict[str, str]] = {
    "django": "django-stubs",
    "lxml": "lxml-stubs",
    "pandas": "pandas-stubs",
    "rest_framework": "djangorestframework-stubs",
    "scipy": "scipy-stubs",
}


def stub_sets(typeshed: Path) -> dict[str, str]:
    """Map each module the third-party stubs under `typeshed` cover, and `KNOWN`'s, to its distribution.

    A set's top-level package, or module (`six`); in a namespace package (`google`, which has no
    `__init__.pyi`), each of its packages (`google.protobuf`), since several sets share it.

    Returns:
      Each module's dotted name, and its distribution (`types-PyYAML`).

    """
    found: dict[str, str] = dict(KNOWN)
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
    """Name the modules a stub set's folder covers (see `stub_sets`).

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
