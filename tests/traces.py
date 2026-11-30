"""What `constricter.trace`'s test modules share: a trace's types, and reading its files' bindings."""

import hashlib
from typing import TYPE_CHECKING, Final, TypeAlias, cast

from constricter import recording

if TYPE_CHECKING:
    from collections.abc import Mapping

OUTPUT: Final = "out.json"
ONE: Final = ["int"]
Found: TypeAlias = "Mapping[str, object]"  # what a recorder writes
_Entry: TypeAlias = dict[str, object]  # one file's entry: its path and bindings
Files: TypeAlias = dict[str, _Entry]  # its files' entries
Bindings: TypeAlias = dict[str, dict[str, list[str]]]  # each binding's spellings, by its line and name
Tracing: TypeAlias = tuple[object, object]  # what traces this thread, and those `threading` starts


def sha256_of(source: str) -> str:
    """Give the SHA-256 a trace names a file holding `source` by.

    Returns:
      It, in hexadecimal.

    """
    return hashlib.sha256(source.encode()).hexdigest()


def line_of(source: str, text: str) -> str:
    """Find the line of `source` that's `text`.

    Returns:
      Its number, as a trace writes it.

    """
    return str(source.splitlines().index(text) + 1)


def bound_files(found: Found) -> Files:
    """Read a trace's files, their locals' bindings alone: the harness's `leave` hook returns `None`.

    Returns:
      Each file with a local's binding, by its SHA-256.

    """
    files: Files = {}
    digest: str
    entry: _Entry
    for digest, entry in whole_files(found).items():
        kept: Bindings
        if kept := bound_locals(cast("Bindings", entry["bindings"])):
            files[digest] = {**entry, "bindings": kept}
    return files


def whole_files(found: Found) -> Files:
    """Read a trace's files, whole.

    Returns:
      Each file's entry, by its SHA-256.

    """
    return cast("Files", found["files"])


def bound_locals(bindings: Bindings) -> Bindings:
    """Keep the locals' bindings of a file's, and none of what its functions returned.

    Returns:
      Them, by line.

    """
    return {
        line: {name: types for name, types in names.items() if name != recording.RETURN}
        for line, names in bindings.items()
        if any(name != recording.RETURN for name in names)
    }
