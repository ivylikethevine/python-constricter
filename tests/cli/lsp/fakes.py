"""The `--infer-with` tests' stand-ins for a type checker: a command to start, and the fake server."""

import sys
from collections.abc import Callable
from typing import Final

import pytest

from constricter.cli.lsp import connection, guard, hints
from tests.cli.sources import FAKE_MYPY, FAKE_SERVER

MYPY: Final = "mypy"
_COMMAND: Final = "command"
_TIMEOUT_ATTRIBUTE: Final = "_TIMEOUT"
_GRACE_ATTRIBUTE: Final = "GRACE"
_POLL_ATTRIBUTE: Final = "_POLL"


def command_running(*argv: str) -> Callable[[str], list[str]]:
    """Make a stand-in for `hints.command` that runs `argv` for every checker.

    Returns:
      It.

    """

    def command(_checker: str) -> list[str]:
        return list(argv)

    return command


def fake_mypy(monkeypatch: pytest.MonkeyPatch, *behaviours: str) -> None:
    """Make mypy the fake one, behaving as `behaviours` say, and every other checker the fake server."""
    fake(monkeypatch)

    def command(checker: str) -> list[str]:
        script: str = str(FAKE_MYPY if checker == MYPY else FAKE_SERVER)
        return [sys.executable, script, *(behaviours if checker == MYPY else ())]

    monkeypatch.setattr(hints, _COMMAND, command)


def fake(monkeypatch: pytest.MonkeyPatch, *behaviours: str) -> None:
    """Make every checker the fake server, behaving as `behaviours` say."""
    monkeypatch.setattr(hints, _COMMAND, command_running(sys.executable, str(FAKE_SERVER), *behaviours))
    monkeypatch.setattr(connection, _TIMEOUT_ATTRIBUTE, 5.0)
    monkeypatch.setattr(guard, _GRACE_ATTRIBUTE, 0.5)
    monkeypatch.setattr(connection, _POLL_ATTRIBUTE, 0.05)
