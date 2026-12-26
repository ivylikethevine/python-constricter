"""Cross-module `--fix` for unannotated functions: their `return`s type their calls in other files."""

import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter.cli import command as cli
from constricter.cli import schedule
from constricter.cli.runs import CheckRun, FileRun
from constricter.cli.workers import Again
from constricter.fix.core.known import Outside, Returns
from constricter.fix.index import linked, order, project
from constricter.source.words import UTF8

_PY_GLOB: Final = "*.py"

# Each starts `--jobs` workers of its own: one at a time, where the tests run at once (`pytest -n`).
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")

DEEP: Final = "def base():\n    return 41\n"
UTIL: Final = """
from pkg.deep import base
from pkg.types import Row

def helper():
    return "x"

def chained():
    return base() + 1

def row(flag):
    return Row()

def hidden():
    return Local()

class Local:
    pass
"""
MAIN: Final = """
from pkg import util
from pkg.deep import base
from pkg.util import chained, helper, row, hidden
from pkg.types import Row
import pkg.util as u

def run():
    a = helper()
    b = util.helper()
    c = chained()
    d = u.chained()
    e = row(1)
    f = hidden()
    g = base()
    return a, b, c, d, e, f, g
"""
FIXED: Final = """
from pkg import util
from pkg.deep import base
from pkg.util import chained, helper, row, hidden
from pkg.types import Row
import pkg.util as u

def run():
    a: str = helper()
    b: str = util.helper()
    c: int = chained()
    d: int = u.chained()
    e = row(1)
    f = hidden()
    g: int = base()
    return a, b, c, d, e, f, g
"""
GUESSED: Final = "    e: Row = row(1)\n    f: util.Local = hidden()\n"
SHOWN: Final = (
    "fix 'e': `Row`, from `row`'s `return`s [constructor, returned] (a guess: --likely)\n",
    "fix 'b': `str`, from `util.helper`'s `return`s [returned]\n",
)
CYCLE_A: Final = """
from b import f

def g():
    return 1

def run():
    x = f()
    return x
"""
CYCLE_B: Final = """
import a

def f():
    return a.g()
"""
CYCLE_FIXED: Final = "    x: int = f()\n"
CYCLE_LEFT: Final = "    return a.g()\n"
PACKAGE_FUNCTION: Final = "    a: int = util()\n"


def _write(path: Path, source: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    return path


def _package(root: Path) -> Path:
    """Write `pkg` (a chain of unannotated functions over three modules) and `main.py` under `root`.

    Returns:
      `main.py`.

    """
    _ = _write(root / "pkg" / "__init__.py", "")
    _ = _write(root / "pkg" / "types.py", "class Row:\n    pass\n")
    _ = _write(root / "pkg" / "deep.py", DEEP)
    _ = _write(root / "pkg" / "util.py", UTIL)
    return _write(root / "main.py", MAIN)


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_calls_to_other_files_unannotated_functions_are_typed(tmp_path: Path, jobs: str) -> None:
    """A chain over three files types in one run; a guess stays one, its type imported if it must be.

    `main` calls both `pkg.util` and `pkg.deep`: it waits for both.
    """
    main: Path = _package(tmp_path)
    assert cli.main(["--fix", "-q", f"--jobs={jobs}", str(tmp_path)]) == cli.EXIT_FOUND
    assert main.read_text(encoding=UTF8) == FIXED
    main = _package(tmp_path)
    assert cli.main(["--fix", "--unsafe-fixes", "-q", f"--jobs={jobs}", str(tmp_path)]) == cli.EXIT_CLEAN
    assert GUESSED in main.read_text(encoding=UTF8)


def test_a_guess_is_shown_as_one(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """A call typed by another file's guessed `return`s is a guess too."""
    _ = _package(tmp_path)
    arguments: list[str] = [
        "--show-fixes",
        "--unsafe-fixes",
        "-q",
        str(tmp_path / "main.py"),
        str(tmp_path / "pkg"),
    ]
    assert cli.main(arguments) == cli.EXIT_FOUND
    shown: str = capsys.readouterr().out
    assert all(line in shown for line in SHOWN)


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_files_calling_each_other_are_checked_again(tmp_path: Path, jobs: str) -> None:
    """In a cycle, each file is checked again while the other's `return`s type more of its calls."""
    first: Path = _write(tmp_path / "a.py", CYCLE_A)
    second: Path = _write(tmp_path / "b.py", CYCLE_B)
    assert cli.main(["--fix", f"--jobs={jobs}", str(tmp_path)]) == cli.EXIT_CLEAN
    assert CYCLE_FIXED in first.read_text(encoding=UTF8)
    assert CYCLE_LEFT in second.read_text(encoding=UTF8)


def test_a_diff_is_the_last_rounds(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """Checked again, a file's diff is the later round's, whole."""
    _ = _write(tmp_path / "a.py", CYCLE_A)
    _ = _write(tmp_path / "b.py", CYCLE_B)
    assert cli.main(["--diff", "--jobs=1", str(tmp_path)]) == cli.EXIT_FOUND
    assert f"+{CYCLE_FIXED}" in capsys.readouterr().out


def test_the_plan_orders_callees_first(tmp_path: Path) -> None:
    """Each file comes after those whose unannotated functions it calls; the rest stand alone."""
    _ = _package(tmp_path)
    twin: Path = _write(tmp_path / "other" / "main.py", "def f():\n    return 1\n")
    paths: list[Path] = [
        tmp_path / "main.py",
        tmp_path / "pkg" / "util.py",
        tmp_path / "pkg" / "deep.py",
        tmp_path / "pkg" / "types.py",
        twin,
        tmp_path / "sheet.ipynb",
    ]
    plan: order.Plan = order.plan(project.index(paths), paths)
    checked: list[int] = [at for component in plan.components for at in component]
    assert checked.index(2) < checked.index(1)
    assert plan.components[-3:] == [[0], [4], [5]]  # `main` twice, and a notebook: each alone
    assert not any(plan.after[-3:])
    assert plan.names == {1: "pkg.util", 2: "pkg.deep", 3: "pkg.types"}
    assert plan.after[plan.components.index([1])] == {plan.components.index([2])}


def test_a_package_function_is_not_taken_for_a_submodule(tmp_path: Path) -> None:
    """`from pkg import util` is the package's own `util` if it defines one, not `pkg.util`."""
    _ = _write(tmp_path / "pkg" / "__init__.py", "def util():\n    return 1\n")
    _ = _write(tmp_path / "pkg" / "util.py", "def helper():\n    return 'x'\n")
    main: Path = _write(
        tmp_path / "main.py",
        "from pkg import util\n\ndef run():\n    a = util()\n    return a\n",
    )
    assert cli.main(["--fix", "-q", str(tmp_path)]) == cli.EXIT_CLEAN
    assert PACKAGE_FUNCTION in main.read_text(encoding=UTF8)


def test_returns_are_recorded_only_for_indexed_modules() -> None:
    """A module the index doesn't have gets nothing."""
    catalog: project.Index = project.Index({"m": project.Module(name="m", returns={}, names={})}, ["m"])
    found: project.Index = linked.with_returned(
        catalog,
        {"m": Returns({"f": "int"}), "gone": Returns({"g": "str"})},
    )
    assert list(found.modules) == ["m"]
    assert found.modules["m"].returned.calls == {"f": "int"}


LATE: Final = """
def make(n):
    out = []
    for _ in range(n):
        out.append(1)
    return out
"""
TYPED_LATE: Final = "    items: list[int] = make(2)\n"
LATE_USE: Final = "from pkg.late import make\n\ndef use():\n    items = make(2)\n    return items\n"


def test_a_return_typed_late_reaches_other_files(tmp_path: Path) -> None:
    """A function whose `return`s are typed only once its body's seen (a container it fills) is exported.

    Nothing in its own module calls it: its type is still what other files import.
    """
    _ = _write(tmp_path / "pkg" / "__init__.py", "")
    _ = _write(tmp_path / "pkg" / "late.py", LATE)
    use: Path = _write(tmp_path / "use.py", LATE_USE)
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(tmp_path)]) == cli.EXIT_CLEAN
    assert TYPED_LATE in use.read_text(encoding=UTF8)


LIBRARY: Final = "import importlib\n\ndef load(name):\n    return importlib.import_module(name)\n"
TAKEN: Final = LIBRARY + "\nModuleType = None\n"
LAZY: Final = "def load(name):\n    import io\n    return io.BytesIO()\n"
LIBRARY_USE: Final = "from pkg.lib import load\n\ndef use():\n    mod = load('x')\n    return mod\n"


@pytest.mark.parametrize(
    ("source", "typed"),
    [
        (LIBRARY, "    mod: ModuleType = load('x')\n"),
        (TAKEN, "    mod: types.ModuleType = load('x')\n"),
        (LAZY, "    mod: BytesIO = load('x')\n"),  # imported for type checking alone, in both files
    ],
)
def test_a_library_return_its_module_imports_types_calls_in_one_pass(
    tmp_path: Path,
    source: str,
    typed: str,
) -> None:
    """A library type the callee's module would have to import (`types.ModuleType`) is named for its callers.

    By the import its fixes would add, `from types import ModuleType` or `import types`, or
    `from io import BytesIO` under `if TYPE_CHECKING:` for a module only a function imports, so a
    second pass has nothing left.
    """
    _ = _write(tmp_path / "pkg" / "__init__.py", "")
    _ = _write(tmp_path / "pkg" / "lib.py", source)
    use: Path = _write(tmp_path / "use.py", LIBRARY_USE)
    assert cli.main(["--fix", "-q", str(tmp_path)]) == cli.EXIT_CLEAN
    assert typed in use.read_text(encoding=UTF8)
    assert cli.main(["--diff", "-q", str(tmp_path)]) == cli.EXIT_CLEAN


def test_a_worker_checks_again_only_what_imports_something_new(tmp_path: Path) -> None:
    """Asked again with nothing new returned, a worker leaves the file as it was checked."""
    first: Path = _write(tmp_path / "a.py", CYCLE_A)
    _ = _write(tmp_path / "b.py", CYCLE_B)
    schedule.know(schedule.sent(project.index(sorted(tmp_path.glob(_PY_GLOB)))))
    seen: list[Path] = []

    def check(path: Path, _known: Outside) -> FileRun:
        seen.append(path)
        return CheckRun()

    assert schedule.check_asked(check, ([(first, ())], {}, Again.NO, ())) == [CheckRun()]
    assert schedule.check_asked(check, ([(first, ())], {}, Again.RETURNED, ())) == [None]
    assert seen == [first]


def test_a_worker_is_told_what_the_order_says_after_the_index(tmp_path: Path) -> None:
    """The index goes to a worker before the order is planned; the modules to check again follow it."""
    schedule.forget()
    first: Path = _write(tmp_path / "a.py", CYCLE_A)
    _ = _write(tmp_path / "b.py", CYCLE_B)
    schedule.know(schedule.sent(project.index(sorted(tmp_path.glob(_PY_GLOB)))))
    known: list[Outside] = []

    def check(_path: Path, outside: Outside) -> FileRun:
        known.append(outside)
        return CheckRun()

    _ = schedule.check_asked(check, ([(first, ())], {}, Again.NO, ()))
    schedule.recheck(schedule.rechecking(frozenset({"a"})))
    _ = schedule.check_asked(check, ([(first, ())], {}, Again.NO, ()))
    assert [each.rechecked for each in known] == [False, True]


def test_a_worker_checks_again_a_kept_file_only_where_it_knows_more(tmp_path: Path) -> None:
    """A file whose text is as it was is checked again only if anything it knows from outside changed."""
    schedule.forget()
    first: Path = _write(tmp_path / "a.py", CYCLE_A)
    second: Path = _write(tmp_path / "b.py", CYCLE_B)
    paths: list[Path] = [first, second]
    schedule.know(schedule.sent(project.index(paths)))
    seen: list[Path] = []

    def check(path: Path, _known: Outside) -> FileRun:
        seen.append(path)
        return CheckRun()

    never: list[FileRun | None] = schedule.check_asked(check, ([(first, ())], {}, Again.OUTSIDE, ()))
    assert never == [CheckRun()]  # never checked
    assert schedule.check_asked(check, ([(first, ())], {}, Again.OUTSIDE, ())) == [None]
    _ = _write(second, "def f() -> str:\n    return ''\n")
    schedule.know(schedule.sent(project.spliced(project.index(paths), [project.read(second)])))
    assert schedule.check_asked(check, ([(first, ())], {}, Again.OUTSIDE, ())) == [CheckRun()]
    assert seen == [first, first]


# What `--likely` writes in one run: a guess in `lib.py`, then what `use.py` reads of it, certain.
GUESSED_RETURN: Final = "    got: Thing = make()\n"


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_fix_likely_checks_again_what_reads_a_guess_another_file_wrote(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    jobs: str,
) -> None:
    """A likely guess one file declares makes what another reads of it certain: in the same run.

    The file that writes it is indexed again, and the files whose view of it changed checked again.
    """
    lib: str = "class Thing: ...\n\ndef make():\n    thing = Thing()\n    return thing\n"
    _ = _write(tmp_path / "lib.py", lib)
    use: Path = _write(tmp_path / "use.py", "from lib import make\n\ndef f() -> None:\n    got = make()\n")
    _ = _write(tmp_path / "other.py", "def g() -> None:\n    n = 1\n")
    assert cli.main([f"--jobs={jobs}", "--fix", "--likely", "-q", str(tmp_path)]) == cli.EXIT_CLEAN
    assert GUESSED_RETURN in use.read_text(encoding=UTF8)
    _ = capsys.readouterr()
    assert cli.main([f"--jobs={jobs}", "--diff", "--likely", "-q", str(tmp_path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out


# What `--unsafe-fixes` writes in one run: LVA013's `self.flag: bool` in `lib.py`, then `use.py`'s read.
DECLARED_READ: Final = "    flag: bool = options.flag\n"


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_fix_unsafe_checks_again_what_reads_an_attribute_another_file_declared(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    jobs: str,
) -> None:
    """An attribute LVA013's guess declares in one file is read as declared by another: in the same run."""
    _ = _write(
        tmp_path / "lib.py",
        "class Options:\n    def __init__(self) -> None:\n        self.flag = False\n",
    )
    use: Path = _write(
        tmp_path / "use.py",
        "from lib import Options\n\ndef f(options: Options) -> None:\n    flag = options.flag\n",
    )
    unsafe: list[str] = [f"--jobs={jobs}", "--unsafe-fixes", "--extend-select", "LVA013", "-q"]
    assert cli.main([*unsafe, "--fix", str(tmp_path)]) == cli.EXIT_CLEAN
    assert DECLARED_READ in use.read_text(encoding=UTF8)
    _ = capsys.readouterr()
    assert cli.main([*unsafe, "--diff", str(tmp_path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out


# A method reading an attribute LVA013 declares in a class below its own, in one file, and its fix.
READ_ABOVE: Final = (
    'class Handler:\n    _opts: "_Opts"\n\n    def run(self) -> None:\n        flag = self._opts.flag\n\n\n'
    "class _Opts:\n    def __init__(self, flag: bool) -> None:\n        self.flag = flag\n"
)
READ_ABOVE_FIXED: Final = "        flag: bool = self._opts.flag\n"


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_fix_unsafe_checks_again_what_reads_an_attribute_its_own_file_declared(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    jobs: str,
) -> None:
    """A read above the class whose attribute LVA013's guess declares is typed in the same run."""
    path: Path = _write(tmp_path / "handler.py", READ_ABOVE)
    unsafe: list[str] = [f"--jobs={jobs}", "--unsafe-fixes", "--extend-select", "LVA013", "-q"]
    assert cli.main([*unsafe, "--fix", str(tmp_path)]) == cli.EXIT_CLEAN
    assert READ_ABOVE_FIXED in path.read_text(encoding=UTF8)
    _ = capsys.readouterr()
    assert cli.main([*unsafe, "--diff", str(tmp_path)]) == cli.EXIT_CLEAN
    assert not capsys.readouterr().out
