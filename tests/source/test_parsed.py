"""The kept trees: their budget, sized by the machine's memory, and which a check keeps again."""

import os
from pathlib import Path
from typing import Final

import pytest

from constricter.fix.core.known import Outside
from constricter.fix.values.tables import module_tables
from constricter.rules import checker
from constricter.source import parsed

_ASCII: Final = "ascii"
_OPEN: Final = "def f(x):\n    return x\n"  # an open function: its callers may type `x`
_GROUP_LIMIT: Final = "_GROUP_LIMIT"
_SYSCONF: Final = "sysconf"

_GB: Final = 1 << 30
_PAGE: Final = 4096


def _sysconf(pages: int) -> object:
    def sysconf(name: str) -> int:
        return {"SC_PHYS_PAGES": pages, "SC_PAGE_SIZE": _PAGE}[name]

    return sysconf


@pytest.mark.parametrize(
    ("available", "expected"),
    [
        (None, 40 << 20),  # not known: what every run kept before
        (2 * _GB, 40 << 20),  # a small machine keeps as much
        (4 * _GB, 40 << 20),
        (8 * _GB, 8 * _GB // 4 // 26),
        (64 * _GB, 64 * _GB // 4 // 26),
    ],
)
def test_the_budget_is_a_quarter_of_the_memory_and_a_gigabyte_at_least(
    available: int | None,
    expected: int,
) -> None:
    """A tree takes 26 bytes for each byte of source: a quarter of the memory holds that many bytes of it."""
    assert parsed.sized(available) == expected


@pytest.mark.interpreted
def test_memory_is_the_machines_or_its_control_groups_limit(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """The lower of the two; the machine's where the group has no limit, or there's no group."""
    limit: Path = tmp_path / "memory.max"
    monkeypatch.setattr(os, _SYSCONF, _sysconf(16 * _GB // _PAGE), raising=False)
    monkeypatch.setattr(parsed, _GROUP_LIMIT, limit)
    assert parsed.memory() == 16 * _GB  # no control group
    _ = limit.write_text("max\n", encoding=_ASCII)
    assert parsed.memory() == 16 * _GB
    _ = limit.write_text(f"{2 * _GB}\n", encoding=_ASCII)
    assert parsed.memory() == 2 * _GB
    _ = limit.write_text(f"{64 * _GB}\n", encoding=_ASCII)
    assert parsed.memory() == 16 * _GB


def test_memory_isnt_known_where_the_system_doesnt_say(monkeypatch: pytest.MonkeyPatch) -> None:
    """Windows has no `sysconf`: the budget is then its least."""
    monkeypatch.delattr(os, _SYSCONF, raising=False)
    assert parsed.memory() is None
    assert parsed.sized(parsed.memory()) == 40 << 20


@pytest.mark.parametrize("error", [ValueError, OSError])
def test_memory_isnt_known_where_sysconf_fails(
    monkeypatch: pytest.MonkeyPatch,
    error: type[Exception],
) -> None:
    """A `sysconf` without the name (`ValueError`), or one the system refuses (`OSError`)."""

    def sysconf(name: str) -> int:
        raise error(name)

    monkeypatch.setattr(os, _SYSCONF, sysconf, raising=False)
    assert parsed.memory() is None


@pytest.mark.parametrize(
    ("source", "again"),
    [
        ("def f(x):\n    return x\n", True),  # an open function: its callers may type `x`
        ("def f(x: int) -> int:\n    return x\n", False),
        ("x = 1\n", False),
    ],
)
def test_a_tree_is_kept_only_where_a_second_check_may_resume_its_first(
    source: str,
    again: bool,  # ruff: ignore[boolean-type-hint-positional-argument]  # a parameter pytest fills in
) -> None:
    """Only callers typing an open function's parameters resume a check; any other is parsed again."""
    parsed.budget(1)
    _ = checker.checked_source(source, outside=Outside())
    kept: parsed.Kept | None = parsed.take(source)
    assert (kept is not None) is again


def test_a_second_check_takes_the_tree_and_keeps_it_again() -> None:
    """Resumed or not, a check of the same text starts from the kept tree, and keeps it once more."""
    parsed.budget(1)
    _ = checker.checked_source(_OPEN, outside=Outside())
    first: parsed.Kept | None = parsed.take(_OPEN)
    assert first is not None
    parsed.keep(_OPEN, first)
    _ = checker.checked_source(_OPEN, outside=Outside())
    second: parsed.Kept | None = parsed.take(_OPEN)
    assert second is not None
    assert second[0] is first[0]


def test_a_text_kept_already_or_past_the_budget_isnt_kept() -> None:
    """Two files alike in every byte share the first's tree; a share with no room left keeps nothing."""
    parsed.budget(1)
    first: parsed.Kept = (parsed.parse(_OPEN), module_tables(parsed.parse(_OPEN)))
    parsed.keep(_OPEN, first)
    parsed.keep(_OPEN, (parsed.parse(_OPEN), first[1]))
    taken: parsed.Kept | None = parsed.take(_OPEN)
    assert taken is not None
    # Compiled, a tuple is rebuilt on its way out; what it holds is the first's.
    assert taken[0] is first[0]
    assert taken[1] is first[1]
    parsed.budget(parsed.BUDGET + 1)  # each process's share: nothing
    parsed.keep(_OPEN, first)
    assert parsed.take(_OPEN) is None
    parsed.budget(1)


def test_a_check_told_nothing_from_outside_keeps_nothing() -> None:
    """A check outside the command (a linter's plugin) has no second check to resume it."""
    parsed.budget(1)
    _ = checker.checked_source(_OPEN)
    assert parsed.take(_OPEN) is None
