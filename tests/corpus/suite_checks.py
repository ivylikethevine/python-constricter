"""A corpus suite's type checks: each checker's errors, and the fix each new one is traced to."""

import difflib
import re
from collections import Counter
from concurrent.futures import Future, ThreadPoolExecutor
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias

from constricter.offences import Tier
from constricter.source.words import UTF8
from tests.corpus.blame import Complaint, Fix, Fixed, scopes
from tests.corpus.blame import blamed as blamed_on
from tests.corpus.catalog import Suite
from tests.corpus.corpus_suite import command_output, in_venv, own_command

_ANY_LINE: Final = "line N"
_LINE: Final = "line"
_MESSAGE: Final = "message"
_PATH: Final = "path"
# mypy's `path:line: error: message` and pyright's `  /path:line:column - error: message`
_ERROR: Final = re.compile(
    r"^[ \t]*(?P<path>[^:\s][^:\n]*\.pyi?):(?P<line>\d+)(?::\d+)?:? (?:- )?error: (?P<message>.+)$",
    re.MULTILINE,
)
_OTHER_LINE: Final = re.compile(r"\bline \d+")  # a message's reference to another line, which a fix moves
_INSERTED: Final = "insert"  # difflib's opcode for lines only the fixed file has
_EQUAL: Final = "equal"  # and for lines both have
_Fixes: TypeAlias = dict[str, list[Fix]]  # those `--fix` makes, per file


def complaints(root: Path, suite: Suite) -> list[Complaint]:
    """Run the checkout's type checks, together.

    Returns:
      Their errors, each file relative to the checkout.

    """
    found: list[Complaint] = []
    pool: ThreadPoolExecutor
    with ThreadPoolExecutor(max(1, len(suite.checks))) as pool:
        checking: list[Future[str]] = [
            pool.submit(command_output, in_venv(root, own_command(check)), root) for check in suite.checks
        ]
    checked: Future[str]
    for checked in checking:
        match: re.Match[str]
        for match in _ERROR.finditer(checked.result()):
            path: Path = Path(match[_PATH])
            relative: str = str(path.relative_to(root) if path.is_relative_to(root) else path)
            found.append(Complaint(relative, int(match[_LINE]), match[_MESSAGE].strip()))
    return found


def _key(complaint: Complaint) -> tuple[str, str]:
    """Identify an error across a fix, which moves lines.

    Returns:
      Its file and message, any line it refers to left out.

    """
    return complaint.path, _OTHER_LINE.sub(_ANY_LINE, complaint.message)


def _origins(original: list[str], changed: list[str]) -> tuple[list[int], frozenset[int]]:
    """Map each line of a fixed file to the original line it came from (1-based).

    A changed line maps to the line it replaced; an inserted one (a declaration) to the statement
    after it, which it declares a name for.

    Returns:
      The original line of each fixed one, the first at index 1; and the fixed lines a fix changed
      or inserted.

    """
    origins: list[int] = [0] * (len(changed) + 1)
    edited: set[int] = set()
    tag: str
    i1: int
    i2: int
    j1: int
    j2: int
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, original, changed, autojunk=False).get_opcodes():
        j: int
        for j in range(j1, j2):
            origins[j + 1] = i1 + 1 if tag == _INSERTED else i1 + 1 + min(j - j1, max(i2 - i1 - 1, 0))
            if tag != _EQUAL:
                edited.add(j + 1)
    return origins, frozenset(edited)


def _fixed_file(root: Path, path: str) -> Fixed:
    """Read a fixed file, and map it to its original (`HEAD`'s).

    Returns:
      It.

    """
    original: str = command_output(["git", "show", f"HEAD:{path}"], root)
    lines: list[str] = (root / path).read_text(UTF8).splitlines()
    return Fixed(lines, *_origins(original.splitlines(), lines), scopes(original))


def _file(root: Path, files: dict[str, Fixed], path: str) -> Fixed:
    """Read a fixed file (see `_fixed_file`), once: `files` keeps each read.

    Returns:
      It.

    """
    if path not in files:
        files[path] = _fixed_file(root, path)
    return files[path]


def _new(
    root: Path,
    after: list[Complaint],
    added: Counter[tuple[str, str]],
    files: dict[str, Fixed],
) -> list[Complaint]:
    """Pick the errors of `after` that are new: `added`'s count of each file's alike ones (see `_key`).

    Which of a file's alike errors are new can't be told for sure: those on a line a fix changed or
    inserted first, then the first in the file.

    Returns:
      Them.

    """
    alike: dict[tuple[str, str], list[Complaint]] = {}
    complaint: Complaint
    for complaint in after:
        alike.setdefault(_key(complaint), []).append(complaint)
    new: list[Complaint] = []
    key: tuple[str, str]
    count: int
    for key, count in added.items():
        found: list[Complaint] = alike[key]
        if count < len(found):
            edited: frozenset[int] = _file(root, files, key[0]).edited
            found = [each for each in found if each.line in edited] + [
                each for each in found if each.line not in edited
            ]
        new.extend(found[:count])
    return new


class Blamed(NamedTuple):
    """A new error, the fix it's traced to (`None`: untraced), and that fix's mechanisms."""

    complaint: Complaint
    fix: Fix | None
    kind: str  # `fix.kinds`, with ` (likely)` or ` (guess)` for a guess's; `(untraced)`


class Compared(NamedTuple):
    """What type-checking a fixed checkout gave beside the released one's errors."""

    change: str  # the fix's size, as `git diff --shortstat` puts it
    errors: int
    gone: int
    new: list[Blamed]


def blamed(
    root: Path,
    after: list[Complaint],
    released: list[Complaint],
    made: tuple[_Fixes, str],
) -> Compared:
    """Trace what's new in `after`, the fixed checkout's errors, since `released`, to the fixes `made`.

    `made`: the fixes in the checkout, per file, and the size of their change.

    Returns:
      The comparison.

    """
    before: Counter[tuple[str, str]] = Counter(_key(complaint) for complaint in released)
    now: Counter[tuple[str, str]] = Counter(_key(complaint) for complaint in after)
    files: dict[str, Fixed] = {}
    new: list[Blamed] = []
    complaint: Complaint
    for complaint in _new(root, after, now - before, files):
        file: Fixed = _file(root, files, complaint.path)
        fix: Fix | None = blamed_on(complaint, file, made[0].get(complaint.path, []))
        tier: Tier = Tier.of(unsafe=bool(fix and fix.unsafe), likely=bool(fix and fix.likely))
        guess: str = "" if tier is Tier.CERTAIN else f" ({tier.value})"
        new.append(Blamed(complaint, fix, "(untraced)" if fix is None else fix.kinds + guess))
    return Compared(made[1], len(after), (before - now).total(), new)
