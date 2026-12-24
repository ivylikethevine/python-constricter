"""`--infer-with=mypy`: mypy's types, asked for with `reveal_type`, since it has no language server.

One run a round, in the workspace, by the project's own mypy (see `protocol.executable`) with its
own settings, and so its plugins: django-stubs's types a model's fields and managers, which no
other checker reads. A mypy that isn't the project's environment's is told that environment's
Python, whose packages it then reads (`--python-executable`). Each file asked about is read
through a shadow of it (`--shadow-file`): its text, with `reveal_type(name)` written after each
plain assignment to a name that has its lines to itself. What mypy then says of each
(`path:line: note: Revealed type is "..."`) is the hint for that name (see `revealed`), keyed as a
language server's are; a name revealed as two types (in a function checked once for each of a type
variable's values) has none.

Unannotated functions are checked too (`--check-untyped-defs`), or every name in one is `Any`; the
errors mypy finds are not read. Nothing is written in the workspace: no cache, and the shadows are
in a temporary folder. Files are named to mypy themselves, so its `files` and `exclude` settings
say nothing here: one that doesn't parse is left out, as is a second file of a module name it has
(two `conftest.py`), since either stops its run.

A run mypy can't finish (a plugin it can't import, a setting it can't read), or one past
`_TIMEOUT`, stops the command, as a server's failure does.
"""

import ast
import io
import os
import re
import subprocess  # runs mypy
import sys
import tempfile
import tokenize
from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import TYPE_CHECKING, Final, NamedTuple, TypeAlias

from constricter.cli.lsp import protocol, revealed
from constricter.cli.lsp.protocol import HintError
from constricter.fix.index.modules import SUFFIX, module_name
from constricter.source import parsed
from constricter.source.words import UTF8

if TYPE_CHECKING:
    from constricter.cli.lsp.connection import Found
    from constricter.fix.core.known import Offered

_FLAGS: Final = (
    "--no-incremental",
    f"--cache-dir={os.devnull}",
    "--check-untyped-defs",
    "--no-pretty",
    "--hide-error-context",
    "--no-error-summary",
    "--no-color-output",
    "--show-absolute-path",
)
_SHADOW: Final = "--shadow-file"
_PYTHONS: Final = ("python", "python.exe")  # an environment's Python, by its name: Windows's last
_TIMEOUT: Final = 1800.0  # seconds a run may take
_FINISHED: Final = frozenset({0, 1})  # mypy's exit statuses for a run it finished: no errors, or some
_REVEALED: Final = re.compile(
    r'^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: note: Revealed type is "(?P<type>.*)"$',
)
_LINE_BREAK: Final = re.compile(r"\r\n|\r|\n")  # the lines `ast` counts
_COMMENT: Final = b"#"
_REPLACE: Final = "replace"
# Where a name ends: its line (from 1) and UTF-8 byte column, a hint's key.
_Where: TypeAlias = tuple[int, int]


class Shadow(NamedTuple):
    """A file's shadow: its bytes, and by each `reveal_type`'s line there, where the name it's of ends."""

    text: bytes
    places: dict[int, _Where]


class _Asked(NamedTuple):
    """A file mypy is asked about: its path as the round has it, its module's name, and its shadow."""

    path: Path
    module: str
    shadow: Shadow


def found(command: Sequence[str], root: Path, files: Mapping[Path, str]) -> "Found":
    """Ask the mypy `command` starts for the hints of `files` (each path's current text), in workspace `root`.

    A mypy that can't be started, doesn't finish or takes too long is a `HintError` (see `_run`).

    Returns:
      Each file's hints: none for a file with no plain assignment, or one mypy isn't asked about.

    """
    hints: Found = {path: {} for path in files}
    asked: dict[str, _Asked]
    if not (asked := _asked(root, files)):
        return hints
    folder: str
    with tempfile.TemporaryDirectory() as folder:
        output: Path = _run(command, root, Path(folder), asked)
        lines: io.TextIOWrapper
        with output.open(encoding=UTF8, errors=_REPLACE) as lines:
            _read(lines, asked, hints)
    return hints


def _asked(root: Path, files: Mapping[Path, str]) -> dict[str, _Asked]:
    """Choose the files mypy is asked about, each by its path as mypy prints it: absolute, and resolved.

    Returns:
      Those with a shadow, the first of each module name.

    """
    asked: dict[str, _Asked] = {}
    modules: set[str] = set()
    path: Path
    for path in sorted(files):
        shadow: Shadow | None = shadowed(files[path]) if path.suffix == SUFFIX else None
        module: str = module_name(root / path)
        if shadow is not None and module not in modules:
            modules.add(module)
            asked[str((root / path).resolve())] = _Asked(path, module, shadow)
    return asked


def shadowed(text: str) -> Shadow | None:
    """Write a file's shadow: its `text`, with `reveal_type(name)` after each plain assignment to a name.

    Only an assignment with its lines to itself: one sharing a line with another statement
    (`a = 1; b = 2`, `if c: a = 1`) has nowhere a line can follow it.

    Returns:
      It; `None` for a file that doesn't parse, has no such assignment, or can't be written in the
      encoding it declares.

    """
    try:
        tree: ast.Module = parsed.parse(text)
    except (SyntaxError, ValueError):  # a null byte is a `ValueError` before Python 3.12
        return None
    lines: list[str] = _LINE_BREAK.split(text)
    reveals: dict[int, tuple[str, _Where]] = {}  # by the line each follows
    node: ast.AST
    for node in ast.walk(tree):
        target: ast.expr | None = node.targets[0] if isinstance(node, ast.Assign) else None
        if not isinstance(node, ast.Assign) or len(node.targets) != 1 or not isinstance(target, ast.Name):
            continue
        last: int = node.end_lineno or node.lineno
        before: bytes = lines[node.lineno - 1].encode(UTF8)[: node.col_offset]
        after: bytes = lines[last - 1].encode(UTF8)[node.end_col_offset or 0 :].strip()
        if not before.strip() and (not after or after.startswith(_COMMENT)):
            revealing: str = f"{before.decode(UTF8)}reveal_type({target.id})"
            reveals[last] = (revealing, (target.lineno, target.end_col_offset or 0))
    written: list[str] = []
    places: dict[int, _Where] = {}
    number: int
    line: str
    for number, line in enumerate(lines, 1):
        written.append(line)
        if number in reveals:
            written.append(reveals[number][0])
            places[len(written)] = reveals[number][1]
    encoded: bytes | None = _encoded(text, "\n".join(written))
    return Shadow(encoded, places) if places and encoded is not None else None


def _encoded(text: str, shadow: str) -> bytes | None:
    """Write a file's `shadow` in the encoding its `text` declares, as mypy reads it.

    Returns:
      Its bytes; `None` where the declaration names no encoding, or one without a character of it.

    """
    try:
        return shadow.encode(tokenize.detect_encoding(io.BytesIO(text.encode(UTF8)).readline)[0])
    except (SyntaxError, ValueError):
        return None


def _run(command: Sequence[str], root: Path, folder: Path, asked: Mapping[str, _Asked]) -> Path:
    """Run mypy over `asked`'s files in `root`, each read through its shadow, written in `folder`.

    Returns:
      The file its output is in.

    Raises:
      HintError: It can't be started, didn't finish, or took too long.

    """
    arguments: list[str] = []
    index: int
    name: str
    for index, name in enumerate(asked):
        shadow: Path = folder / f"{index}{SUFFIX}"
        _ = shadow.write_bytes(asked[name].shadow.text)
        arguments += [_SHADOW, name, str(shadow)]
    listed: Path = folder / "arguments"
    _ = listed.write_text(
        "\n".join([*arguments, *asked]),
        encoding=sys.getfilesystemencoding(),
        errors=sys.getfilesystemencodeerrors(),
    )
    output: Path = folder / "output"
    errors: Path = folder / "errors"
    try:
        status: int = _status([*command, *_FLAGS, *_packages(command), f"@{listed}"], root, output, errors)
    except OSError as error:
        message: str = f"mypy couldn't be started: {error}"
        raise HintError(message) from error
    except subprocess.TimeoutExpired as error:
        message = f"mypy didn't finish within {_TIMEOUT:.0f} seconds"
        raise HintError(message) from error
    if status not in _FINISHED:
        why: str = _last(errors) or _last(output)
        message = f"mypy couldn't check the files (exit status {status}): {why}"
        raise HintError(message)
    return output


def _packages(command: Sequence[str]) -> list[str]:
    """Say whose installed packages mypy reads, where the one run isn't the project's environment's own.

    A mypy found on `PATH` reads its own Python's packages: given the Python of the project's
    environment (the first `protocol.scripts` has one in), it reads that one's instead.

    Returns:
      The option naming that Python; none where the mypy run is beside it, or no environment has one.

    """
    folder: Path
    for folder in protocol.scripts():
        python: Path | None = next((folder / name for name in _PYTHONS if (folder / name).is_file()), None)
        if python is not None:
            return [] if Path(command[0]).parent == folder else [f"--python-executable={python}"]
    return []


def _status(argv: Sequence[str], root: Path, output: Path, errors: Path) -> int:
    """Run `argv` in `root`, what it prints written to `output` and what it says of itself to `errors`.

    Returns:
      Its exit status.

    """
    said: io.BufferedWriter
    failed: io.BufferedWriter
    with output.open("wb") as said, errors.open("wb") as failed:
        return subprocess.run(
            argv,
            cwd=root,
            stdin=subprocess.DEVNULL,
            stdout=said,
            stderr=failed,
            timeout=_TIMEOUT,
            check=False,
        ).returncode


def _last(written: Path) -> str:
    """Read the last line mypy wrote to a file that says anything.

    Returns:
      It, or nothing.

    """
    lines: list[str] = written.read_text(encoding=UTF8, errors=_REPLACE).split("\n")
    return next((line.strip() for line in reversed(lines) if line.strip()), "")


def _read(lines: Iterable[str], asked: Mapping[str, _Asked], hints: "Found") -> None:
    """Read mypy's output for the types it revealed, into `hints` by each one's file and name."""
    seen: dict[tuple[Path, _Where], str] = {}
    twice: set[tuple[Path, _Where]] = set()
    line: str
    for line in lines:
        said: re.Match[str] | None = _REVEALED.match(line.rstrip("\r\n"))
        file: _Asked | None = None if said is None else asked.get(said["path"])
        where: _Where | None = None
        if said is not None and file is not None:
            where = file.shadow.places.get(int(said["line"]))
        if said is None or file is None or where is None:  # not a reveal, or one the file has itself
            continue
        key: tuple[Path, _Where] = (file.path, where)
        if seen.setdefault(key, said["type"]) != said["type"]:
            twice.add(key)
        read: tuple[str, Offered | None] | None = (
            None if key in twice else revealed.hint(said["type"], file.module)
        )
        if read is None:
            _ = hints[file.path].pop(where, None)
        else:
            hints[file.path][where] = read
