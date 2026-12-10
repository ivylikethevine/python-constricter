"""A fake language server for `--infer-with`'s tests: it hints what a file's comments say.

  python tests/cli/fake_server.py [BEHAVIOUR ...]

A line `name = value  # hint: T` gets a variable-type hint `: T` after `name` (the last on the line,
after a `; `), as long as `name` is unannotated (so fixing it ends its hint, as a real checker's
does); `# parts: T` gives the label as parts; `# kinds: T` adds a parameter-name hint and a
return-type one, which `--infer-with` ignores; `# round N: T` hints only from the file's Nth version
(as a checker's view changes, as a file is annotated); `# once N: T` only once another open file
annotates a name `N` (as a checker's can, once a fix there is written); `# edits: T => U @ E @ L:C
F` gives the hint `T` the edits an editor would apply: the annotation as `U` (`T` itself, without
`=> U`), `E` added at the top of the file, and `F` inserted at line `L` (from 0), character `C`;
`# located: T @ N=P` gives the label as parts, the name `N` in it with the file `P` it's defined in.
A file with a line
`# hang` is never answered; with `# hang once`, only by a server started after one has hung on it
(the first creates the file `FAKE_SERVER_HUNG` names). A file with a line `# heap N` takes N MB:
asked about it, the server exits, as Node does past its heap's cap, where `NODE_OPTIONS` caps it
lower (`--max-old-space-size`). Positions count UTF-16 code units, or UTF-8 bytes with the `utf-8`
behaviour.

Behaviours: `utf-8` (it negotiates UTF-8 positions), `ask` (before answering `initialize`, it asks
for its settings, registers a capability and asks something the client can't answer, and logs a
message), `past-end` (it also hints a line past the file's end), `crash` (it exits when asked to
initialize), `deaf` (asked to initialize, it stops reading, asks for its settings and exits),
`fail` (it answers the hint request with an error), `exit` (it exits when asked for hints),
`silent` (it never answers the hint request), `stubborn` (it ignores `shutdown` and `exit`),
`clingy` (it stays, whatever it's told, even once its input ends), `truncate` (asked for hints, it
writes half an answer and exits), `swap` (it answers each pair of hint requests second first),
`slow` (it reports its progress for a second before each answer), `modified` (it drops each file's
first hint request as ty does, "content modified"), `cancelled` (as pyrefly does, "request
cancelled"), `always-modified` (it drops every one). With
`FAKE_SERVER_PID` set, it writes its process id to that file first.
"""

import json
import os
import re
import sys
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from functools import partial
from pathlib import Path
from typing import IO, Final, TypeAlias, cast

_AS: Final = " => "
_AT: Final = " @ "
_ERROR: Final = "error"
_FAKE_SERVER_HUNG: Final = "FAKE_SERVER_HUNG"
_FAKE_SERVER_PID: Final = "FAKE_SERVER_PID"
_ID: Final = "id"
_LOCATION: Final = "location"
_METHOD: Final = "method"
_NODE_OPTIONS: Final = "NODE_OPTIONS"
_POSITIONENCODING: Final = "positionEncoding"
_RESULT: Final = "result"
_TEXT: Final = "text"
_URI: Final = "uri"
_UTF_16_LE: Final = "utf-16-le"
_WORD: Final = "(\\w+)"

_Json: TypeAlias = dict[str, "_Json"] | list["_Json"] | str | int | float | bool | None
_Object: TypeAlias = dict[str, _Json]

# The name bound last on the line: at its start, or after a `; `.
_HINTED: Final = re.compile(
    r"^((?:.*; )?\s*)(\w+) = .*#\s*(hint|parts|kinds|edits|located|round \d+|once \w+): (.+)$",
)
_ONCE: Final = "once "
_PLACED: Final = re.compile(r"^(\d+):(\d+) (.*)$")  # an edit's line and character, and its text
_BEHAVIOURS: Final = frozenset(sys.argv[1:])
_UTF8: Final = "utf-8"
_PARTS: Final = "parts"
_KINDS: Final = "kinds"
_EDITS: Final = "edits"
_LOCATED: Final = "located"
_ROUND: Final = "round "
_HEADERS_END: Final = b"\r\n"
_PAST_END: Final = "past-end"
_CRASH: Final = "crash"
_DEAF: Final = "deaf"
_CLINGY: Final = "clingy"
_TRUNCATE: Final = "truncate"
_SWAP: Final = "swap"
_SLOW: Final = "slow"
_LINGER: Final = 60.0  # seconds a clingy server stays: far longer than any test waits
_ASK: Final = "ask"
_EXIT: Final = "exit"
_FAIL: Final = "fail"
_SILENT: Final = "silent"
_STUBBORN: Final = "stubborn"
_MODIFIED: Final = "modified"
_ALWAYS_MODIFIED: Final = "always-modified"
_CANCELLED: Final = "cancelled"
_HANG: Final = "# hang"
_HEAP: Final = re.compile(r"# heap (\d+)")  # the MB a file takes
_CAP: Final = re.compile(r"--max-old-space-size=(\d+)")  # the heap's cap, in MB
_HANG_ONCE: Final = "# hang once"
_CONTENT_MODIFIED: Final = -32801
_REQUEST_CANCELLED: Final = -32800


@dataclass
class _Documents:
    """What the client has opened: each file's text and version, by its URI."""

    texts: dict[str, str] = field(default_factory=dict[str, str])
    versions: dict[str, int] = field(default_factory=dict[str, int])
    held: _Object | None = None  # `swap`'s answer, held for the next
    dropped: set[str] = field(default_factory=set[str])  # the files a `modified` server dropped a request for


def _receive(stream: IO[bytes]) -> _Object | None:
    """Read one message.

    Returns:
      It, or `None` at the end of the stream.

    """
    length: int = 0
    line: bytes
    for line in iter(stream.readline, b""):
        if line == _HEADERS_END:
            break
        if line.lower().startswith(b"content-length:"):
            length = int(line.split(b":")[1])
    return cast("_Object", json.loads(stream.read(length))) if length else None


def _send(message: _Object) -> None:
    """Write one message."""
    body: bytes = json.dumps(message).encode()
    _ = sys.stdout.buffer.write(f"Content-Length: {len(body)}\r\n\r\n".encode() + body)
    _ = sys.stdout.buffer.flush()


def _column(text: str) -> int:
    """Count `text` as the negotiated positions do.

    Returns:
      Its length in UTF-8 bytes, or UTF-16 code units.

    """
    return len(text.encode()) if _UTF8 in _BEHAVIOURS else len(text.encode(_UTF_16_LE)) // 2


def _due(how: str, version: int, others: Sequence[str]) -> bool:
    """Check whether a hint is given yet, as of the file's `version` and the other open files' texts.

    A `round N` hint is given from the file's Nth version, a `once N` one once another file
    annotates `N`, any other always.

    Returns:
      Whether it is.

    """
    if how.startswith(_ROUND):
        return version >= int(how.removeprefix(_ROUND))
    if how.startswith(_ONCE):
        annotated: re.Pattern[str] = re.compile(rf"\b{how.removeprefix(_ONCE)}: \w")
        return any(annotated.search(other) for other in others)
    return True


def _hints(text: str, version: int, others: Sequence[str] = ()) -> list[_Json]:
    """Hint what `text`'s comments say, as of its `version`, the other open files' `others`.

    Returns:
      The hints.

    """
    found: list[_Json] = []
    number: int
    line: str
    for number, line in enumerate(text.splitlines()):
        match: re.Match[str] | None = _HINTED.match(line)
        if match is None or not _due(match[3], version, others):
            continue
        indent: str
        name: str
        how: str
        annotation: str
        indent, name, how, annotation = match.groups()
        position: _Object = {"line": number, "character": _column(indent + name)}
        if how == _EDITS:
            found.append(_edited(position, annotation))
            continue
        if how == _LOCATED:
            found.append(_located(position, annotation))
            continue
        label: _Json = [{"value": ": "}, {"value": annotation}] if how == _PARTS else f": {annotation}"
        found.append({"position": position, "label": label, "kind": 1})
        if how == _KINDS:
            found.extend(
                [
                    {"position": position, "label": "file=", "kind": 2},
                    {"position": position, "label": "-> None", "kind": 1},
                ],
            )
    if _PAST_END in _BEHAVIOURS:
        found.append({"position": {"line": len(text.splitlines()) + 5, "character": 0}, "label": ": int"})
    return found


def _edited(position: _Object, said: str) -> _Object:
    """Make a hint with edits, as `# edits:` says (`T => U @ E @ L:C F`).

    Returns:
      The hint.

    """
    shown: str
    written: str
    head: str
    added: list[str]
    head, *added = said.split(_AT)
    shown, _, written = head.partition(_AS)
    edits: list[_Json] = [{"range": {"start": position, "end": position}, "newText": f": {written or shown}"}]
    text: str
    for text in added:
        placed: re.Match[str] | None = _PLACED.match(text)
        start: _Object = (
            {"line": 0, "character": 0}
            if placed is None
            else {"line": int(placed[1]), "character": int(placed[2])}
        )
        new: str = f"{text}\n" if placed is None else placed[3]
        edits.append({"range": {"start": start, "end": start}, "newText": new})
    return {"position": position, "label": f": {shown}", "kind": 1, "textEdits": edits}


def _located(position: _Object, said: str) -> _Object:
    """Make a hint whose label's parts say where names are defined, as `# located:` says (`T @ N=P`).

    Returns:
      The hint, without edits.

    """
    shown: str
    defined: list[str]
    shown, *defined = said.split(_AT)
    files: dict[str, str] = dict(pair.split("=", 1) for pair in defined)
    start: _Object = {"line": 0, "character": 0}
    parts: list[_Json] = [{"value": ": "}]
    word: str
    for word in [found for found in re.split(_WORD, shown) if found]:
        part: _Object = {"value": word}
        if word in files:
            # Absolute on Windows too, where a path without a drive has no file URI.
            uri: str = Path(files[word]).absolute().as_uri()
            part[_LOCATION] = {"uri": uri, "range": {"start": start, "end": start}}
        parts.append(part)
    return {"position": position, "label": parts}


def _initialize(message: _Object, _documents: _Documents) -> bool:
    """Answer `initialize`, first asking the client the questions `ask` asks.

    Returns:
      Whether to go on serving: not after a `crash`.

    """
    if _CRASH in _BEHAVIOURS:
        return False
    if _DEAF in _BEHAVIOURS:
        os.close(0)  # the client's answer can't be written: it finds the pipe closed
        _send({"jsonrpc": "2.0", "id": "c", "method": "workspace/configuration", "params": {"items": []}})
        time.sleep(0.5)
        return False
    if _ASK in _BEHAVIOURS:
        items: list[_Json] = [{"section": "basedpyright.analysis"}, {"section": "python"}]
        _send({"jsonrpc": "2.0", "id": "c", "method": "workspace/configuration", "params": {"items": items}})
        _send({"jsonrpc": "2.0", "id": "r", "method": "client/registerCapability", "params": {}})
        _send({"jsonrpc": "2.0", "id": "u", "method": "custom/unknown", "params": {}})
        _send({"jsonrpc": "2.0", "method": "window/logMessage", "params": {"type": 3, "message": "hello"}})
        answers: list[_Object | None] = [_receive(sys.stdin.buffer) for _ in range(3)]
        _ = sys.stderr.write(json.dumps(answers))
    capabilities: _Object = {"inlayHintProvider": True}
    if _UTF8 in _BEHAVIOURS:
        capabilities[_POSITIONENCODING] = _UTF8
    _send({"jsonrpc": "2.0", "id": message[_ID], "result": {"capabilities": capabilities}})
    return True


def _opened(message: _Object, documents: _Documents) -> bool:
    """Take a file's first text, or its new one.

    Returns:
      Whether to go on serving: always.

    """
    params: _Object = cast("_Object", message["params"])
    document: _Object = cast("_Object", params["textDocument"])
    uri: str = str(document[_URI])
    changes: list[_Json] = cast("list[_Json]", params.get("contentChanges") or [document])
    documents.texts[uri] = str(cast("_Object", changes[-1])[_TEXT])
    documents.versions[uri] = int(cast("int", document["version"]))
    return True


def _hinted(message: _Object, documents: _Documents) -> bool:
    """Answer a hint request, as the behaviours say.

    Returns:
      Whether to go on serving: not after an `exit`.

    """
    uri: str = str(cast("_Object", cast("_Object", message["params"])["textDocument"])[_URI])
    if _EXIT in _BEHAVIOURS or _past_cap(documents.texts[uri]):
        return False
    if _TRUNCATE in _BEHAVIOURS:  # half a message, then gone
        _ = sys.stdout.buffer.write(b'Content-Length: 100\r\n\r\n{"jsonrpc": "2.0", "id": ')
        _ = sys.stdout.buffer.flush()
        return False
    if _SLOW in _BEHAVIOURS:
        _work()
    if _hangs(documents.texts[uri]):
        return True
    reply: _Object = {"jsonrpc": "2.0", "id": message[_ID]}
    modified: bool = _ALWAYS_MODIFIED in _BEHAVIOURS or (
        bool({_MODIFIED, _CANCELLED} & _BEHAVIOURS) and uri not in documents.dropped
    )
    documents.dropped.add(uri)
    if _FAIL in _BEHAVIOURS:
        reply[_ERROR] = {"code": -32603, "message": "it broke"}
    elif modified:
        code: int = _REQUEST_CANCELLED if _CANCELLED in _BEHAVIOURS else _CONTENT_MODIFIED
        reply[_ERROR] = {"code": code, "message": "content modified"}
    else:
        others: list[str] = [text for each, text in documents.texts.items() if each != uri]
        reply[_RESULT] = _hints(documents.texts[uri], documents.versions[uri], others)
    if _SWAP in _BEHAVIOURS and documents.held is None:
        documents.held = reply
    elif _SILENT not in _BEHAVIOURS:
        _send(reply)
        if documents.held is not None:
            _send(documents.held)
            documents.held = None
    return True


def _work() -> None:
    """Work for a second, reporting its progress."""
    for _ in range(10):
        _send({"jsonrpc": "2.0", "method": "$/progress", "params": {"token": 1, "value": {"kind": "report"}}})
        time.sleep(0.1)


def _past_cap(text: str) -> bool:
    """Decide whether a file takes more than the heap's cap, as its `# heap N` line says.

    Returns:
      Whether it does: never where nothing caps it.

    """
    needed: re.Match[str] | None = _HEAP.search(text)
    caps: list[str] = _CAP.findall(os.environ.get(_NODE_OPTIONS, ""))
    return needed is not None and bool(caps) and int(needed[1]) > int(caps[-1])


def _hangs(text: str) -> bool:
    """Decide whether to leave a file's hint request unanswered, as its `# hang` line says.

    Returns:
      Whether to.

    """
    if _HANG not in text:
        return False
    if _HANG_ONCE not in text:
        return True
    hung: Path = Path(os.environ[_FAKE_SERVER_HUNG])
    if hung.exists():
        return False
    hung.touch()
    return True


def _shutdown(message: _Object, _documents: _Documents) -> bool:
    """Answer `shutdown` (a `stubborn` server doesn't).

    Returns:
      Whether to go on serving: always.

    """
    if _STUBBORN not in _BEHAVIOURS:
        _send({"jsonrpc": "2.0", "id": message[_ID], "result": None})
    return True


def _exit(_message: _Object, _documents: _Documents) -> bool:
    """Exit (a `stubborn` server doesn't).

    Returns:
      Whether to go on serving.

    """
    return _STUBBORN in _BEHAVIOURS


_Handler: TypeAlias = Callable[[_Object, _Documents], bool]
_HANDLERS: Final[dict[str, _Handler]] = {
    "initialize": _initialize,
    "textDocument/didOpen": _opened,
    "textDocument/didChange": _opened,
    "textDocument/inlayHint": _hinted,
    "shutdown": _shutdown,
    "exit": _exit,
}


def main() -> None:
    """Serve until the client says `exit`, or the behaviours stop it (a `clingy` server stays on)."""
    pid_file: str | None
    if pid_file := os.environ.get(_FAKE_SERVER_PID):
        _ = Path(pid_file).write_text(str(os.getpid()), encoding=_UTF8)
    _serve()
    if _CLINGY in _BEHAVIOURS:
        time.sleep(_LINGER)


def _serve() -> None:
    """Serve until the client says `exit`, its input ends, or the behaviours stop it."""
    documents: _Documents = _Documents()
    message: _Object
    for message in iter(partial(_receive, sys.stdin.buffer), None):
        handler: _Handler | None = _HANDLERS.get(str(message.get(_METHOD)))
        if handler is not None and not handler(message, documents):
            return


if __name__ == "__main__":
    main()
