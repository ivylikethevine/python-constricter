"""The language server protocol's wire format, as `--infer-with`'s connections speak it (see `hints`).

Each message is framed by headers and a blank line, then `Content-Length` bytes of JSON. A hint's
type is its label after its `:`; basedpyright is asked for variable types only.
"""

import json
import os
import shutil
import subprocess  # asks a checker whether it runs
import sys
from pathlib import Path
from typing import IO, Final, NamedTuple, TypeAlias, cast

from constricter.source.words import ASCII

LABEL: Final = "label"
_KIND: Final = "kind"
VALUE: Final = "value"
Json: TypeAlias = dict[str, "Json"] | list["Json"] | str | int | float | bool | None
Object: TypeAlias = dict[str, Json]
_HEADER_END: Final = b"\r\n"
_LENGTH: Final = "content-length"
_JSONRPC: Final = "2.0"  # the version every message names, first
_TYPE_HINT: Final = 1  # `InlayHintKind.Type`
# Only variable types: argument names and return types are hints too, but nothing here.
_BASEDPYRIGHT_SECTION: Final = "basedpyright.analysis"
_BASEDPYRIGHT: Final[Object] = {
    "inlayHints": {
        "variableTypes": True,
        "callArgumentNames": False,
        "functionReturnTypes": False,
        "genericTypes": False,
    },
}


class Server(NamedTuple):
    """A checker's language server: how it's started, and how many are worth running at once.

    Its executable, the arguments that start it over stdio, and the most of it to run (up to
    `MAX_SERVERS`). And the memory its servers take, as measured: `memory` bytes each before the
    files, and `per_byte` more for each byte of them: each server's again where each holds the
    `whole` program, once among them all where each holds what it's asked about. A `stale` one goes
    on answering from what it read of a file before its new text was sent: its servers are started
    anew for each round of files after their first.
    """

    executable: str
    args: tuple[str, ...]
    most: int
    memory: int
    per_byte: int
    whole: bool = False
    node: bool = False  # it runs on Node, whose heap its share of the memory caps (`--max-old-space-size`)
    stale: bool = False
    # It has no server: it's run once a round, the project's own before any other (see `reveal`).
    reveals: bool = False

    def fitting(self, budget: int, size: int) -> int:
        """Count the servers that fit in `budget` bytes, for files of `size` bytes together.

        Returns:
          It: none where one doesn't fit.

        """
        if self.whole:
            return budget // (self.memory + self.per_byte * size)
        return max(0, budget - self.per_byte * size) // self.memory


MAX_SERVERS: Final = 4  # a checker's, at most: each holds its own copy of the program it checks
SERVERS: Final = {
    # One thread each: more servers check more at once (sqlalchemy's hints: 10.8s with one, 7.2s with four).
    # Each holds the whole program: 1.2 GB for sqlalchemy's 8 MB, 3.4 for pandas's 21.
    "basedpyright": Server(
        "basedpyright-langserver",
        ("--stdio",),
        MAX_SERVERS,
        600 << 20,
        130,
        whole=True,
        node=True,
    ),
    # Parallel itself, and still quicker shared out: a hinted check of pandas takes 36s with one, 25s
    # with two, 22s with three and 21s with four (1.2 GB with one, 1.7 with two, 2.5 with four).
    "ty": Server("ty", ("server",), MAX_SERVERS, 420 << 20, 38),
    # Parallel too: pandas's takes 132s with one, 58s with two and 32s with four (2.8 GB, 3.2, 4.2);
    # the standard library's 39 MB, 4.3 GB with one and 5.6 with four. Stale (1.3.2): a server kept
    # from the round before gave pip 32 fewer fixes, which a second pass then made.
    "pyrefly": Server("pyrefly", ("lsp",), MAX_SERVERS, 480 << 20, 120, stale=True),
    # No server, and so none of a server's memory: one run a round, with the project's own plugins.
    "mypy": Server("mypy", (), 1, 0, 0, reveals=True),
}
_VIRTUAL_ENV: Final = "VIRTUAL_ENV"
_LOCAL_ENVIRONMENT: Final = ".venv"
_SCRIPTS: Final = ("bin", "Scripts")  # where an environment keeps its executables: Windows's last
_PROBE: Final = "--version"  # quick for each; basedpyright-langserver's exits 1 all the same
_PROBE_TIMEOUT: Final = 10.0  # seconds it may take
_CANT_RUN: Final = frozenset({126, 127})  # the shell's "can't execute" and "not found": a broken shim's


def scripts() -> list[Path]:
    """List where the project's environments keep their executables, the first to look in first.

    Returns:
      `VIRTUAL_ENV`'s folders, then those of the working directory's `.venv`: each one's `bin`, then
      its `Scripts`.

    """
    active: str | None = os.environ.get(_VIRTUAL_ENV)
    environments: list[Path] = [*([Path(active)] if active else []), Path.cwd() / _LOCAL_ENVIRONMENT]
    return [each / folder for each in environments for folder in _SCRIPTS]


def executable(checker: str) -> str | None:
    """Find `checker`'s language server: on `PATH`, or beside this Python (an unactivated venv).

    The first that runs (a version manager's shim can be found, and not run), else the first found.

    Returns:
      Its path, or `None` if it isn't installed.

    """
    found: list[str] = _found(checker)
    return next((path for path in found if _runs(path)), found[0] if found else None)


def runs(checker: str) -> bool:
    """Check that `checker` is installed, and runs.

    Returns:
      Whether it does: any of its servers found runs.

    """
    return any(_runs(path) for path in _found(checker))


def _found(checker: str) -> list[str]:
    """Find `checker`'s language servers: on `PATH`, then beside this Python.

    One with no server (`Server.reveals`) is looked for in the project's environment first, whose
    packages its plugins are among: `VIRTUAL_ENV`'s, then the working directory's `.venv`.

    Returns:
      Their paths, each once.

    """
    name: str = SERVERS[checker].executable
    places: list[str | None] = [None, str(Path(sys.executable).parent)]
    if SERVERS[checker].reveals:
        places = [os.pathsep.join(str(each) for each in scripts()), *places]
    return list(
        dict.fromkeys(
            path for path in (shutil.which(name, path=place) for place in places) if path is not None
        ),
    )


def _runs(path: str) -> bool:
    """Check that an executable runs: its `--version` starts, whatever it answers.

    Returns:
      Whether it does.

    """
    try:
        done: subprocess.CompletedProcess[bytes] = subprocess.run(
            [path, _PROBE],
            capture_output=True,
            timeout=_PROBE_TIMEOUT,
            check=False,
        )
    except (OSError, subprocess.TimeoutExpired):
        return False
    return done.returncode not in _CANT_RUN


class HintError(Exception):
    """The type checker couldn't be started, or failed to answer."""


class HungError(HintError):
    """The type checker's server said nothing for too long."""


class ExitedError(HintError):
    """The type checker's server exited while it was being asked: past its heap's cap, say."""


class UnfinishedError(HintError):
    """A checker's run (`Server.reveals`) didn't finish: it stopped on an error, or took too long."""


def write(stream: IO[bytes], sent: Object) -> None:
    """Frame `sent` (see `message`), write it to `stream`, and flush it: the server reads it now."""
    body: bytes = json.dumps({"jsonrpc": _JSONRPC, **sent}).encode()
    _ = stream.write(f"Content-Length: {len(body)}\r\n\r\n".encode() + body)
    stream.flush()


def settings(section: Json) -> Json:
    """Answer a `workspace/configuration` item: only basedpyright's inlay hints are set.

    Returns:
      The section's settings, or `None` for the server's defaults.

    """
    return _BASEDPYRIGHT if section == _BASEDPYRIGHT_SECTION else None


def label(hint: Object) -> str | None:
    """Read a variable-type hint's type: its label (a string, or parts joined) after its `:`.

    Returns:
      The type's text, or `None` for any other hint (a parameter's name, a return type).

    """
    raw: Json = hint.get(LABEL)
    text: str = (
        raw
        if isinstance(raw, str)
        else "".join(str(cast("Object", part).get(VALUE, "")) for part in cast("list[Json]", raw or []))
    )
    if hint.get(_KIND, _TYPE_HINT) != _TYPE_HINT or not text.startswith(":"):
        return None
    return text[1:].strip() or None


def message(stream: IO[bytes]) -> Object | None:
    """Read one framed message: headers, a blank line, then `Content-Length` bytes of JSON.

    Returns:
      It, or `None` at the end of the stream (or a frame without a length).

    """
    headers: dict[str, str] = {}
    line: bytes
    for line in iter(stream.readline, b""):
        if line == _HEADER_END:
            break
        name: str
        _separator: str
        value: str
        name, _separator, value = line.decode(ASCII).partition(":")
        headers[name.strip().lower()] = value.strip()
    if _LENGTH not in headers:
        return None
    body: bytes = stream.read(int(headers[_LENGTH]))
    try:
        return cast("Object", json.loads(body))
    except ValueError:  # cut off: the server died in the middle of it
        return None
