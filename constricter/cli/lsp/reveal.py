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

Unannotated functions are checked too (`--check-untyped-defs`), or every name in one is `Any`. Of
the errors mypy finds, those on a line assigning a name again are read: mypy types a name by its
first assignment in a scope and reports each other that doesn't fit, where another checker joins
them (requests's `info = {"version": None}`, then a `str`'s), so such a name has no hint there.
Nothing is written in the workspace: no cache, and the shadows are
in a temporary folder. Nor in the environment: a project's `install_types` is turned off
(`--no-install-types`), which mypy refuses with no cache, and installs stub packages with one.
Files are named to mypy themselves, so its `files` and `exclude` settings say nothing here: one
that doesn't parse is left out, as is a second file of a module name it has (two `conftest.py`),
since either stops its run. So does an import that leads mypy to a file that doesn't parse: each
such file of the command's is read as an empty one (a shadow too), in every round after the one
that had it.

A run mypy can't finish (a plugin it can't import, a setting it can't read, an error of its own),
or one past `_TIMEOUT`, is an `UnfinishedError`, with what mypy said of it: the session then has
no hints from mypy, and says so (see `hints.Checker`). A mypy that can't be started stops the
command, as a server's failure does.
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
from constricter.cli.lsp.protocol import HintError, UnfinishedError
from constricter.fix.index.modules import SUFFIX, module_name
from constricter.source import parsed
from constricter.source.words import UTF8

if TYPE_CHECKING:
    from constricter.cli.lsp.connection import Found
    from constricter.fix.core.known import Offered

_FLAGS: Final = (
    "--no-incremental",
    f"--cache-dir={os.devnull}",
    # Over a project's `install_types` and its `non_interactive`, which mypy takes only with it.
    "--no-install-types",
    "--interactive",
    "--show-traceback",  # of an error of mypy's own, which is else a line naming no cause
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
_SAID: Final = 100  # the lines mypy printed that an error keeps: its last, where a traceback ends
_REVEALED: Final = re.compile(
    r'^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: note: Revealed type is "(?P<type>.*)"$',
)
_ERROR: Final = re.compile(r"^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: error: ")
_LINE_BREAK: Final = re.compile(r"\r\n|\r|\n")  # the lines `ast` counts
_COMMENT: Final = b"#"
_REPLACE: Final = "replace"
_SCOPES: Final = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
# Where a name ends: its line (from 1) and UTF-8 byte column, a hint's key.
_Where: TypeAlias = tuple[int, int]


class Shadow(NamedTuple):
    """A file's shadow: its bytes, and by each `reveal_type`'s line there, where the name it's of ends.

    `again`: by each of its lines assigning a name its scope assigned before, where that name ends
    in each of the scope's assignments to it: an error of mypy's there leaves them no hint.
    """

    text: bytes
    places: dict[int, _Where]
    again: dict[int, frozenset[_Where]]


class _Bound(NamedTuple):
    """A plain assignment to a name: its scope (a number of its own), the statement, and the name."""

    scope: int
    node: ast.Assign
    name: ast.Name


class _Asked(NamedTuple):
    """A file mypy is asked about: its path as the round has it, its module's name, and its shadow."""

    path: Path
    module: str
    shadow: Shadow


def found(command: Sequence[str], root: Path, files: Mapping[Path, str], hidden: set[str]) -> "Found":
    """Ask the mypy `command` starts for the hints of `files` (each path's current text), in workspace `root`.

    `hidden`: the files that don't parse, each by its path as mypy has it (see `unparsed`), which
    mypy reads as empty. This round's are added to an earlier round's: a later round asks about
    fewer files, which import them all the same.

    A mypy that can't be started is a `HintError`, and a run that doesn't finish an
    `UnfinishedError` (see `_run`).

    Returns:
      Each file's hints: none for a file with no plain assignment, or one mypy isn't asked about.

    """
    hints: Found = {path: {} for path in files}
    asked: dict[str, _Asked]
    if not (asked := _asked(root, files, hidden)):
        return hints
    folder: str
    with tempfile.TemporaryDirectory() as folder:
        output: Path = _run(command, root, Path(folder), asked, hidden)
        lines: io.TextIOWrapper
        with output.open(encoding=UTF8, errors=_REPLACE) as lines:
            _read(lines, asked, hints)
    return hints


def unparsed(root: Path, files: Mapping[Path, str]) -> set[str]:
    """Find the files of `files` (each path's text) that don't parse, in workspace `root`.

    Returns:
      Each one's path as mypy prints it: absolute, and resolved.

    """
    return {
        str((root / path).resolve())
        for path, text in files.items()
        if path.suffix == SUFFIX and _tree(text) is None
    }


def _asked(root: Path, files: Mapping[Path, str], hidden: set[str]) -> dict[str, _Asked]:
    """Choose the files mypy is asked about, each by its path as mypy prints it: absolute, and resolved.

    Returns:
      Those with a shadow, the first of each module name; one that doesn't parse is added to `hidden`.

    """
    asked: dict[str, _Asked] = {}
    modules: set[str] = set()
    path: Path
    for path in sorted(each for each in files if each.suffix == SUFFIX):
        name: str = str((root / path).resolve())
        tree: ast.Module | None = _tree(files[path])
        shadow: Shadow | None = None if tree is None else _shadow(files[path], tree)
        module: str = module_name(root / path)
        if tree is None:
            hidden.add(name)
        elif shadow is not None and module not in modules:
            modules.add(module)
            asked[name] = _Asked(path, module, shadow)
    return asked


def shadowed(text: str) -> Shadow | None:
    """Write a file's shadow: its `text`, with `reveal_type(name)` after each plain assignment to a name.

    Only an assignment with its lines to itself: one sharing a line with another statement
    (`a = 1; b = 2`, `if c: a = 1`) has nowhere a line can follow it.

    Returns:
      It; `None` for a file that doesn't parse, has no such assignment, or can't be written in the
      encoding it declares.

    """
    tree: ast.Module | None = _tree(text)
    return None if tree is None else _shadow(text, tree)


def _tree(text: str) -> ast.Module | None:
    """Parse a file's `text`.

    Returns:
      Its tree; `None` for a file that doesn't parse.

    """
    try:
        return parsed.parse(text)
    except (SyntaxError, ValueError):  # a null byte is a `ValueError` before Python 3.12
        return None


def _shadow(text: str, tree: ast.Module) -> Shadow | None:
    """Write the shadow of a file's `text`, parsed as `tree` (see `shadowed`).

    Returns:
      It; `None` for a file with no such assignment, or one that can't be written in the encoding
      it declares.

    """
    lines: list[str] = _LINE_BREAK.split(text)
    bound: list[_Bound] = _bound(tree)
    reveals: dict[int, tuple[str, _Where]] = _reveals(lines, bound)
    written: list[str] = []
    places: dict[int, _Where] = {}
    now: dict[int, int] = {}  # each of the file's lines, in the shadow
    number: int
    line: str
    for number, line in enumerate(lines, 1):
        written.append(line)
        now[number] = len(written)
        if number in reveals:
            written.append(reveals[number][0])
            places[len(written)] = reveals[number][1]
    encoded: bytes | None = _encoded(text, "\n".join(written))
    return Shadow(encoded, places, _again(bound, now)) if places and encoded is not None else None


def _reveals(lines: Sequence[str], bound: Sequence[_Bound]) -> dict[int, tuple[str, _Where]]:
    """Write the `reveal_type` of each plain assignment that has its lines to itself (see `shadowed`).

    Returns:
      By the line each follows: it, indented as its assignment, and where the name it's of ends.

    """
    reveals: dict[int, tuple[str, _Where]] = {}
    each: _Bound
    for each in bound:
        last: int = each.node.end_lineno or each.node.lineno
        before: bytes = lines[each.node.lineno - 1].encode(UTF8)[: each.node.col_offset]
        after: bytes = lines[last - 1].encode(UTF8)[each.node.end_col_offset or 0 :].strip()
        if not before.strip() and (not after or after.startswith(_COMMENT)):
            reveals[last] = (f"{before.decode(UTF8)}reveal_type({each.name.id})", _where(each.name))
    return reveals


def _where(name: ast.Name) -> _Where:
    """Find where a name ends, a hint's key.

    Returns:
      Its line and column.

    """
    return name.lineno, name.end_col_offset or 0


def _bound(tree: ast.Module) -> list[_Bound]:
    """Find a file's plain assignments to a name, each with its scope.

    Returns:
      Them, in the file's order.

    """
    assigned: list[_Bound] = []
    waiting: list[tuple[int, ast.AST] | None] = [None, (0, tree)]  # `None` at its bottom ends it
    scope: int
    node: ast.AST
    for scope, node in iter(waiting.pop, None):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            assigned.append(_Bound(scope, node, node.targets[0]))
        inner: int = id(node) if isinstance(node, _SCOPES) else scope
        waiting += [(inner, child) for child in ast.iter_child_nodes(node)]
    return sorted(assigned, key=lambda each: (each.node.lineno, each.node.col_offset))


def _again(bound: Sequence[_Bound], now: Mapping[int, int]) -> dict[int, frozenset[_Where]]:
    """Find the lines assigning a name its scope assigned before (see `Shadow`).

    `bound`: the file's plain assignments, in its order; `now`: each of its lines, in the shadow.

    Returns:
      By each such line of the shadow, where the name ends in each of its scope's assignments.

    """
    named: dict[tuple[int, str], list[_Bound]] = {}
    each: _Bound
    for each in bound:
        named.setdefault((each.scope, each.name.id), []).append(each)
    again: dict[int, frozenset[_Where]] = {}
    several: list[_Bound]
    for several in named.values():
        ends: frozenset[_Where] = frozenset(_where(each.name) for each in several)
        for each in several[1:]:
            line: int
            for line in range(each.node.lineno, (each.node.end_lineno or each.node.lineno) + 1):
                again[now[line]] = again.get(now[line], frozenset()) | ends
    return again


def _encoded(text: str, shadow: str) -> bytes | None:
    """Write a file's `shadow` in the encoding its `text` declares, as mypy reads it.

    Returns:
      Its bytes; `None` where the declaration names no encoding, or one without a character of it.

    """
    try:
        return shadow.encode(tokenize.detect_encoding(io.BytesIO(text.encode(UTF8)).readline)[0])
    except (SyntaxError, ValueError):
        return None


def _run(
    command: Sequence[str],
    root: Path,
    folder: Path,
    asked: Mapping[str, _Asked],
    hidden: set[str],
) -> Path:
    """Run mypy over `asked`'s files in `root`, each read through its shadow, written in `folder`.

    Each of `hidden`'s files is read through an empty one, where an import leads mypy to it.

    Returns:
      The file its output is in.

    Raises:
      HintError: It can't be started.
      UnfinishedError: It didn't finish, or took too long.

    """
    listed: Path = _listed(folder, asked, hidden)
    output: Path = folder / "output"
    errors: Path = folder / "errors"
    try:
        status: int = _status([*command, *_FLAGS, *_packages(command), f"@{listed}"], root, output, errors)
    except OSError as error:
        message: str = f"mypy couldn't be started: {error}"
        raise HintError(message) from error
    except subprocess.TimeoutExpired as error:
        message = f"mypy didn't finish within {_TIMEOUT:.0f} seconds"
        raise UnfinishedError(message) from error
    if status not in _FINISHED:
        message = f"mypy couldn't check the files (exit status {status}):{_said(errors, output)}"
        raise UnfinishedError(message)
    return output


def _listed(folder: Path, asked: Mapping[str, _Asked], hidden: set[str]) -> Path:
    """Write in `folder` what a run is told: each file's shadow, and the arguments naming them.

    Returns:
      The file of arguments: `--shadow-file`, a file and its shadow, for each of `asked`'s files
      and each of `hidden`'s (an empty one, shared), then `asked`'s files.

    """
    arguments: list[str] = []
    index: int
    name: str
    for index, name in enumerate(asked):
        shadow: Path = folder / f"{index}{SUFFIX}"
        _ = shadow.write_bytes(asked[name].shadow.text)
        arguments += [_SHADOW, name, str(shadow)]
    empty: Path = folder / f"empty{SUFFIX}"
    _ = empty.write_bytes(b"")
    for name in sorted(hidden - asked.keys()):
        arguments += [_SHADOW, name, str(empty)]
    listed: Path = folder / "arguments"
    _ = listed.write_text(
        "\n".join([*arguments, *asked]),
        encoding=sys.getfilesystemencoding(),
        errors=sys.getfilesystemencodeerrors(),
    )
    return listed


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


def _said(errors: Path, output: Path) -> str:
    """Gather what mypy said of a run it couldn't finish, to end an error's first line with.

    All it wrote to `errors` (a setting it can't read, the error of its own it stopped on), then
    the last `_SAID` lines of `output` that reveal no type: the errors it found (a file it couldn't
    parse) and its traceback.

    Returns:
      Each line on one of its own, indented.

    """
    printed: list[str] = [line for line in _lines(output) if _REVEALED.match(line) is None]
    return "".join(f"\n  {line}" for line in (*_lines(errors), *printed[-_SAID:]))


def _lines(written: Path) -> list[str]:
    """Read the lines mypy wrote to a file that say anything.

    Returns:
      Them, with no space after.

    """
    lines: list[str] = written.read_text(encoding=UTF8, errors=_REPLACE).split("\n")
    return [line.rstrip() for line in lines if line.strip()]


def _read(lines: Iterable[str], asked: Mapping[str, _Asked], hints: "Found") -> None:
    """Read mypy's output for the types it revealed, into `hints` by each one's file and name.

    None for a name revealed as two types, or one with an error where it's assigned again.
    """
    seen: dict[tuple[Path, _Where], str] = {}
    none: set[tuple[Path, _Where]] = set()
    line: str
    for line in lines:
        text: str = line.rstrip("\r\n")
        refused: list[tuple[Path, _Where]] = _refused(text, asked)
        none.update(refused)
        path: Path
        where: _Where | None
        for path, where in refused:
            _ = hints[path].pop(where, None)
        said: re.Match[str] | None = _REVEALED.match(text)
        file: _Asked | None = None if said is None else asked.get(said["path"])
        where = None
        if said is not None and file is not None:
            where = file.shadow.places.get(int(said["line"]))
        if said is None or file is None or where is None:  # not a reveal, or one the file has itself
            continue
        key: tuple[Path, _Where] = (file.path, where)
        if seen.setdefault(key, said["type"]) != said["type"]:
            none.add(key)
        read: tuple[str, Offered | None] | None = (
            None if key in none else revealed.hint(said["type"], file.module)
        )
        if read is None:
            _ = hints[file.path].pop(where, None)
        else:
            hints[file.path][where] = read


def _refused(text: str, asked: Mapping[str, _Asked]) -> list[tuple[Path, _Where]]:
    """Find the names a line of mypy's output leaves no hint: an error where one is assigned again.

    Returns:
      Each one's file, and where it ends in each of its scope's assignments (see `Shadow.again`).

    """
    failed: re.Match[str] | None = _ERROR.match(text)
    file: _Asked | None = None if failed is None else asked.get(failed["path"])
    if failed is None or file is None:
        return []
    return [(file.path, where) for where in file.shadow.again.get(int(failed["line"]), ())]
