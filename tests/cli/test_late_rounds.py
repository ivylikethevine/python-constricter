"""A check resumed where only what other files' functions return is new, and the late rounds' order."""

import ast
from collections.abc import Callable, Sequence
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.cli import schedule
from constricter.fix.core.known import Outside, Returns
from constricter.fix.index import order, project
from constricter.fix.values.tables import Tables
from constricter.offences import Checks, Fix, Offence
from constricter.rules import checker
from constricter.source import parsed
from constricter.source.words import UTF8
from tests.cli.sources import written

JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")
# A module's check from the start (`checker._started`): its tree, checks, lines, tables and outside.
_Start: TypeAlias = Callable[[ast.Module, Checks, Sequence[str], Tables, Outside | None], object]
_BY_NAME: Final = "BY_NAME"
_STARTED: Final = "_started"
_INT: Final = "int"
# Two files calling each other's functions: `b` knows `a.g` once `a` is checked, then `a` knows `f`.
CYCLE_A: Final = "from b import f\n\ndef g():\n    return 1\n\ndef run():\n    x = f()\n    return x\n"
CYCLE_B: Final = "import a\n\ndef f():\n    return a.g()\n"
CYCLE_FIXED: Final = "+    x: int = f()\n"
# `zshapes` sorts last: without the edges by a method's name, `use` and `other` are checked first.
SHAPES: Final = """
class Box:
    def size(self):
        return 1

    def area(self):
        return self.unknown()
"""
USE: Final = "from zshapes import Box\n\ndef run(b: Box):\n    n = b.size()\n    return n\n"
TOP: Final = "from use import run\n\ndef main(b):\n    x = run(b)\n    return x\n"
OTHER: Final = "from zshapes import Box\n\ndef other(b: Box):\n    return b.area()\n"
USE_FIXED: Final = "    n: int = b.size()\n"
TOP_FIXED: Final = "    x: int = run(b)\n"
# What calls `top`, and what calls that: a chain the late rounds' last ends in.
CHAIN: Final = (
    ("upper", "from top import main\n\ndef up(b):\n    y = main(b)\n    return y\n"),
    ("uppest", "from upper import up\n\ndef most(b):\n    z = up(b)\n    return z\n"),
)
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


def _files(root: Path) -> list[Path]:
    """Write the shapes, the files using them, and `top`, under `root`.

    Returns:
      Their paths, sorted.

    """
    _ = written(root / "zshapes.py", SHAPES)
    _ = written(root / "use.py", USE)
    _ = written(root / "top.py", TOP)
    _ = written(root / "other.py", OTHER)
    return sorted(root.glob("*.py"))


def test_without_the_edges_by_a_methods_name_its_callers_are_late(tmp_path: Path) -> None:
    """They're checked before the method's module, and again after; their readers after them."""
    paths: list[Path] = _files(tmp_path)
    index: project.Index = project.index(paths)
    names: list[str] = [path.stem for path in paths]
    kept: order.Plan = order.plan(index, paths)
    late: order.Plan = order.plan(index, paths, by_name=False)
    first: list[str] = [names[files[0]] for files in kept.components]
    assert first.index("zshapes") < first.index("use")
    assert not kept.late
    assert not kept.readers
    assert not kept.rechecked()
    first = [names[files[0]] for files in late.components]
    assert first.index("use") < first.index("zshapes")
    assert {names[at] for at in late.late} == {"use", "other"}
    assert {names[at] for at in late.readers["zshapes"]} == {"use", "other"}
    assert {names[at] for at in late.readers["use"]} == {"top"}
    assert late.rechecked() == {"use", "other"}


@JOBS
@pytest.mark.parametrize(("jobs", "chained"), [("1", False), ("2", False), ("1", True), ("2", True)])
def test_the_late_rounds_type_what_the_order_no_longer_waits_for(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    jobs: str,
    *,
    chained: bool,
) -> None:
    """A method's caller checked before it is checked again, then what calls that caller.

    Chained past the late rounds' last, the rest waits for `--fix`'s next round.
    """
    _ = _files(tmp_path)
    name: str
    source: str
    for name, source in CHAIN if chained else ():
        _ = written(tmp_path / f"{name}.py", source)
    monkeypatch.setattr(schedule, _BY_NAME, False)
    _ = cli.main(["--fix", "--unsafe-fixes", "-q", "--exit-zero", f"--jobs={jobs}", str(tmp_path)])
    assert USE_FIXED in (tmp_path / "use.py").read_text(encoding=UTF8)
    assert TOP_FIXED in (tmp_path / "top.py").read_text(encoding=UTF8)
