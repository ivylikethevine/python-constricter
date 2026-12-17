"""Parse a module, and keep its tree for a second check to resume from, in the same process.

The CLI reads every file to index what it offers other files (`fix.index.project`), then checks each;
both parse it the same way (`parse`). The index keeps no tree: kept, every file's would be held at
once as it ends. A check keeps a tree with the check on it (`keep`) where a second may resume it
(`checker.checked_source`), and takes it again (`take`). One no resume will start from is freed as
the first round shows it (`cli.schedule.forget_kept`), and one `--fix` changed (`take`, by the text it
had). What's kept is capped (`budget`): a tree takes about 26 bytes of memory for each byte of source,
so past the cap a file is parsed again. The cap is a quarter of the machine's memory (`sized`), and
never under 1 GB of trees.
"""

import ast
import io
import os
import tokenize
import warnings
from dataclasses import dataclass, field
from pathlib import Path
from typing import TYPE_CHECKING, Final, TypeAlias

if TYPE_CHECKING:
    from collections.abc import Callable

    from constricter.fix.values.tables import Tables
from constricter.source.words import ASCII

_IGNORE: Final = "ignore"
_SYSCONF: Final = "sysconf"
_PAGES: Final = "SC_PHYS_PAGES"
_PAGE_SIZE: Final = "SC_PAGE_SIZE"
_FLOOR: Final = 40 << 20  # bytes of source whose trees any run may keep (about 1 GB of them)
_TREE: Final = 26  # bytes of memory a tree takes for each byte of its source
_SHARE: Final = 4  # the kept trees' part of the machine's memory: a quarter
# A control group's memory limit (a container's), where there is one: `max` for none.
_GROUP_LIMIT: Final = Path("/sys/fs/cgroup/memory.max")


def memory() -> int | None:
    """Read how much memory this process has to use: the machine's, or its control group's limit if lower.

    Returns:
      It, in bytes; `None` where the system doesn't say (Windows has no `sysconf`).

    """
    # Looked up, not named: mypyc's mypy pass on Windows rejects `os.sysconf`.
    sysconf: Callable[[str], int] | None
    if (sysconf := getattr(os, _SYSCONF, None)) is None:
        return None
    try:
        total: int = sysconf(_PAGES) * sysconf(_PAGE_SIZE)
    except (ValueError, OSError):
        return None
    try:
        return min(total, int(_GROUP_LIMIT.read_text(encoding=ASCII)))
    except (OSError, ValueError):  # no control group, or no limit in it
        return total


def sized(available: int | None) -> int:
    """Size the kept trees' budget for a machine with `available` bytes of memory (see `memory`).

    Returns:
      The bytes of source whose trees a run keeps: a quarter of the memory's worth, `_FLOOR` at
      least, and where the memory isn't known.

    """
    return _FLOOR if available is None else max(_FLOOR, available // _SHARE // _TREE)


BUDGET: Final = sized(memory())  # bytes of source whose trees a run keeps, over all its processes
# A kept tree, and the module's own tables the index read from it (the check reads the same).
Kept: TypeAlias = tuple[ast.Module, "Tables"]


@dataclass
class _Kept:
    """The trees kept in this process, by their source's text, and what's left of its share."""

    trees: dict[str, Kept] = field(default_factory=dict)
    left: int = BUDGET


_KEPT: Final = _Kept()


def budget(processes: int) -> None:
    """Share the budget among `processes`: each keeps its part (a worker's initializer, or the CLI's own)."""
    _KEPT.trees.clear()
    _KEPT.left = BUDGET // max(processes, 1)


def parse(source: str | bytes, filename: str = "<unknown>") -> ast.Module:
    """Parse `source` with its `# type:` comments; without them if one is misplaced.

    Python's warnings about the source (an invalid escape sequence in a string) are left unsaid: they're
    about the code checked, not findings, and it's the checked project's to see them when it runs.

    Returns:
      The module. Raises `SyntaxError`.

    """
    with warnings.catch_warnings():
        warnings.simplefilter(_IGNORE, SyntaxWarning)
        warnings.simplefilter(_IGNORE, DeprecationWarning)  # what Python 3.11 warns about them with
        try:
            return ast.parse(source, filename, type_comments=True)
        except SyntaxError:  # a misplaced `# type:` comment, or a real error raised again here
            return ast.parse(source, filename)


def text(data: bytes) -> str:
    """Decode a module's bytes as Python finds their encoding (a PEP 263 declaration, a BOM, else UTF-8).

    Returns:
      Its text. Raises `SyntaxError` for an unknown or contradictory encoding, and
      `UnicodeDecodeError` for bytes it doesn't hold.

    """
    return data.decode(tokenize.detect_encoding(io.BytesIO(data).readline)[0])


def keep(source: str, kept: Kept) -> None:
    """Keep `source`'s tree and tables for the check to take, if this process's share of the budget allows."""
    if len(source) <= _KEPT.left and source not in _KEPT.trees:
        _KEPT.trees[source] = kept
        _KEPT.left -= len(source)


def take(source: str) -> "Kept | None":
    """Take the tree and tables kept for `source`, freeing them (two files alike in every byte share them).

    Only for exactly the text they were read from: a file `--fix` has changed since is parsed again.

    Returns:
      Them, or `None` if none were kept.

    """
    kept: Kept | None
    if (kept := _KEPT.trees.pop(source, None)) is not None:
        _KEPT.left += len(source)
    return kept
