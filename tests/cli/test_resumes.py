"""A check kept for a resume, forgotten once the first round shows no resume will start from it."""

from pathlib import Path
from typing import TYPE_CHECKING, Final

import pytest

from constricter.cli import command as cli
from constricter.cli import schedule
from constricter.cli.runs import FileRun
from constricter.cli.workers import Again
from constricter.fix.core.known import Outside
from constricter.rules import checker
from constricter.source import parsed
from tests.cli.sources import written

if TYPE_CHECKING:
    import ast

_JOBS: Final = "jobs"
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group(_JOBS)
# A module every call passes one type, and one calls pass two: only the first resumes.
TYPED: Final = "def typed(x):\n    y = x\n    return y\n"
MIXED: Final = "def mixed(x):\n    y = x\n    return y\n"
IMPORTS: Final = "from typed import typed\nfrom mixed import mixed\n"
APP: Final = f"{IMPORTS}\n\ndef main():\n    typed(1)\n    mixed(1)\n    mixed('a')\n"
CALLER: Final = "from mixed import mixed\n\n\ndef main():\n    mixed('a')\n"
_OPEN: Final = "def f(x):\n    return x\n"


def _forgotten(*texts: str) -> list[bool]:
    """Take what's kept for each text (see `parsed.take`), freeing it.

    Returns:
      Whether nothing was, for each.

    """
    return [parsed.take(text) is None for text in texts]


@JOBS
@pytest.mark.parametrize(("jobs", "here"), [("1", [False, True]), ("2", [True, True])])
def test_a_module_no_call_types_is_forgotten_after_its_callers(
    tmp_path: Path,
    jobs: str,
    here: list[bool],
) -> None:
    """Both are kept after their check; once `app` is, `mixed` is forgotten and `typed` resumed, kept.

    With workers, what's kept is theirs: nothing is, here.
    """
    _ = written(tmp_path / "typed.py", TYPED)
    _ = written(tmp_path / "mixed.py", MIXED)
    _ = written(tmp_path / "app.py", APP)
    _ = cli.main([f"--jobs={jobs}", "-q", "--exit-zero", str(tmp_path)])
    assert _forgotten(TYPED, MIXED) == here


def test_a_module_a_file_outside_the_round_calls_is_kept(tmp_path: Path) -> None:
    """Two `app`s: which a call is from can't be told, so `mixed` waits on callers the round can't name."""
    _ = written(tmp_path / "mixed.py", MIXED)
    _ = written(tmp_path / "a" / "app.py", CALLER)
    _ = written(tmp_path / "b" / "app.py", CALLER.replace("'a'", "1"))
    _ = cli.main(["--jobs=1", "-q", "--exit-zero", str(tmp_path)])
    assert _forgotten(MIXED) == [False]


def test_a_baseline_run_calls_nothing_so_forgets(tmp_path: Path) -> None:
    """`--write-baseline` records no calls: no module resumes, and none is kept."""
    _ = written(tmp_path / "typed.py", TYPED)
    _ = written(
        tmp_path / "app.py",
        APP.replace("from mixed import mixed\n", "").replace("    mixed(1)\n    mixed('a')\n", ""),
    )
    baseline: Path = tmp_path / "baseline.json"
    _ = cli.main(["--jobs=1", "-q", "--baseline", str(baseline), "--write-baseline", str(tmp_path)])
    assert _forgotten(TYPED) == [True]


def test_a_worker_forgets_the_checks_it_is_told_to(tmp_path: Path) -> None:
    """Asked with a file to forget, a worker frees what it kept for that file's text."""
    path: Path = written(tmp_path / "lib.py", _OPEN)
    _ = checker.checked_source(_OPEN, outside=Outside())  # kept, as the command's check keeps it

    def check(_path: Path, _known: Outside) -> FileRun:
        raise AssertionError

    assert not schedule.check_asked(check, ([], {}, Again.NO, [path]))
    assert _forgotten(_OPEN) == [True]


def test_only_a_module_file_still_there_is_forgotten(tmp_path: Path) -> None:
    """A notebook keeps nothing to forget, and a file gone since is passed over."""
    schedule.forget_kept(tmp_path / "notes.ipynb")
    schedule.forget_kept(tmp_path / "gone.py")
    assert not (tmp_path / "gone.py").exists()


def test_forgetting_a_check_lets_its_tree_go() -> None:
    """The check kept on a tree holds the tree: forgotten, it's dropped from it."""
    tree: ast.Module = parsed.parse(_OPEN)
    _ = checker.check_tree(tree)
    held: set[str] = set(vars(tree))
    checker.forget(tree)
    assert len(set(vars(tree))) == len(held) - 1
