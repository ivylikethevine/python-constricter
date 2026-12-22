"""A check resumed where only what other files' functions return is new."""

import ast
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.fix.core.known import Outside, Returns
from constricter.fix.values.tables import Tables
from constricter.offences import Checks, Fix, Offence
from constricter.rules import checker
from constricter.source import parsed
from tests.cli.sources import written

# A module's check from the start (`checker._started`): its tree, checks, lines, tables and outside.
_Start: TypeAlias = Callable[[ast.Module, Checks, Sequence[str], Tables, Outside | None], object]
_STARTED: Final = "_started"
_INT: Final = "int"
# Two files calling each other's functions: `b` knows `a.g` once `a` is checked, then `a` knows `f`.
CYCLE_A: Final = "from b import f\n\ndef g():\n    return 1\n\ndef run():\n    x = f()\n    return x\n"
CYCLE_B: Final = "import a\n\ndef f():\n    return a.g()\n"
CYCLE_FIXED: Final = "+    x: int = f()\n"
IMPORTING: Final = """
from m import f, g

def run():
    x = f()
    return x

@g
def decorated(y: int = 1) -> int:
    return y

class Plain:
    pass
"""
# Its body names `f`: what returns anew reaches what its body runs too.
NAMING: Final = IMPORTING + "\nHELD = (f,)\n"


def _counted(monkeypatch: pytest.MonkeyPatch) -> list[int]:
    """Count the checks that start over (`checker._started`), rather than resume.

    With nothing kept and this process's whole budget to keep in, whatever ran before.

    Returns:
      The count, a list of one, as it grows.

    """
    parsed.budget(1)
    started: _Start = cast("_Start", getattr(checker, _STARTED))
    count: list[int] = [0]

    def counting(
        tree: ast.Module,
        checks: Checks,
        lines: Sequence[str],
        own: Tables,
        outside: Outside | None,
    ) -> object:
        count[0] += 1
        return started(tree, checks, lines, own, outside)

    monkeypatch.setattr(checker, _STARTED, counting)
    return count


@pytest.mark.interpreted
def test_a_cycles_files_resume_their_checks(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Each file of a cycle starts once; its later rounds resume it, their findings the same."""
    _ = written(tmp_path / "a.py", CYCLE_A)
    _ = written(tmp_path / "b.py", CYCLE_B)
    count: list[int] = _counted(monkeypatch)
    assert cli.main(["--diff", "--jobs=1", str(tmp_path)]) == cli.EXIT_FOUND
    assert CYCLE_FIXED in capsys.readouterr().out
    assert count == [2]


def _fixes(found: list[Offence]) -> list[str | None]:
    """Name each offence's fix's annotation.

    Returns:
      Them, `None` for one with none.

    """
    return [each.edit.annotation if isinstance(each.edit, Fix) else None for each in found]


@pytest.mark.interpreted
@pytest.mark.parametrize(
    ("source", "later", "starts"),
    [
        (IMPORTING, Returns({"f": _INT}), 1),  # only what `f` returns is new: resumed
        (IMPORTING, Returns({"f": _INT}, names={_INT: ("builtins", _INT)}), 2),  # what its types name too
        (
            IMPORTING,
            Returns({"f": _INT}, methods={"m.C": {"__enter__": _INT}}),
            2,
        ),  # `with` reads it unwritten
        (NAMING, Returns({"f": _INT}), 2),
    ],
)
def test_a_check_resumes_where_only_its_imports_returns_are_new(
    monkeypatch: pytest.MonkeyPatch,
    source: str,
    later: Returns,
    starts: int,
) -> None:
    """Kept for a recheck, a check resumes knowing what `f` returns, as one started knowing it finds."""
    fresh: list[str | None] = _fixes(checker.check_source(source, outside=Outside(returned=later)))
    count: list[int] = _counted(monkeypatch)
    _ = checker.checked_source(source, outside=Outside(rechecked=True))
    again: list[str | None] = _fixes(
        checker.check_source(source, outside=Outside(rechecked=True, returned=later)),
    )
    assert count == [starts]
    assert again == fresh
    assert _INT in fresh


def test_a_check_kept_for_no_resume_drops_the_last_ones() -> None:
    """Checked again where it's no longer to be kept, a tree lets the earlier check go, and isn't kept."""
    parsed.budget(1)
    _ = checker.checked_source(IMPORTING, outside=Outside(rechecked=True))
    _ = checker.checked_source(IMPORTING, outside=Outside())
    assert parsed.take(IMPORTING) is None
