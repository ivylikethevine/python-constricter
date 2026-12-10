"""`--fix` for a test's parameters: typed by the pytest fixtures it names and `parametrize`'s literals."""

import sys
import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter import Offence, check_source
from constricter.cli import command as cli
from constricter.fix.index import fixtures, project
from constricter.source.words import UTF8

_PATH: Final = "path"

_PY_GLOB: Final = "*.py"

FRAME: Final = """
class Frame:
    def copy(self) -> "Frame":
        return self

    def size(self) -> int:
        return 0
"""
ROOT_CONFTEST: Final = """
from collections.abc import Iterator

import pytest

from pkg.frame import Frame


@pytest.fixture
def float_frame() -> Frame:
    return Frame()


@pytest.fixture()
def made():
    return Frame()


@pytest.fixture
def opened() -> Iterator[Frame]:
    yield Frame()


@pytest.fixture
def lazy() -> Iterator[Frame]:
    return iter([Frame()])


@pytest.fixture
def odd() -> Frame:
    yield Frame()


@pytest.fixture
def unknown(request):
    return request.param


@pytest.fixture
def shadowed() -> int:
    return 1


@pytest.fixture
def hidden() -> int:
    return 1


@pytest.fixture(params=[1, 2])
def varied(request):
    return request.param


@pytest.fixture(params=["a", "b"])
def each(request: pytest.FixtureRequest):
    yield request.param
"""
NEAR_CONFTEST: Final = """
import pytest


@pytest.fixture
def shadowed() -> str:
    return "a"


@pytest.fixture
def hidden(request):
    return request.param
"""
TESTS: Final = """
import pytest

from pkg.frame import Frame


@pytest.fixture
def own() -> bytes:
    return b""


def test_copy(float_frame, made, opened, lazy, odd, unknown, request):
    result = float_frame.copy()
    other = made
    n = opened.size()
    kept = lazy
    o = odd
    u = unknown
    r = request


def test_nearest(shadowed, hidden, own, varied, each):
    s = shadowed
    h = hidden
    b = own
    v = varied
    w = each


@pytest.fixture
def derived(shadowed):
    d = shadowed
    return d


def helper(shadowed):
    x = shadowed
"""
FIXED: Final = (
    "    result: Frame = float_frame.copy()\n",
    "    other: Frame = made\n",  # by its `return`s
    "    n: int = opened.size()\n",  # a generator's: what it yields
    "    kept: Iterator[Frame] = lazy\n",  # not a generator: what it says
    "    s: str = shadowed\n",  # the nearer `conftest.py`'s
    "    b: bytes = own\n",  # the module's own
    "    d: str = shadowed\n",  # a fixture takes fixtures too
    "    v: int = varied\n",  # its `request.param`: its `params`
    "    w: str = each\n",
)
UNFIXED: Final = (
    "    o = odd\n",  # a generator declaring something else
    "    u = unknown\n",
    "    r = request\n",  # pytest's own
    "    h = hidden\n",  # the nearer one, of no known type, is the one taken
    "    x = shadowed\n",  # not a test, nor a fixture
)

PLAIN_FIXED: Final = (
    "    from pkg.frame import Frame\n",
    "    result: Frame = float_frame\n",
    "    copy: Frame = float_frame.copy()\n",
)
CLASHING: Final = "    result = float_frame\n"


def _write(root: Path, name: str, source: str) -> Path:
    path: Path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    return path


def _project(root: Path) -> Path:
    """Write a package with a `conftest.py`, and a package of tests with its own.

    Returns:
      The tests' file.

    """
    _ = _write(root, "pkg/__init__.py", "")
    _ = _write(root, "pkg/frame.py", FRAME)
    _ = _write(root, "pkg/conftest.py", ROOT_CONFTEST)
    _ = _write(root, "pkg/tests/__init__.py", "")
    _ = _write(root, "pkg/tests/conftest.py", NEAR_CONFTEST)
    return _write(root, "pkg/tests/test_frame.py", TESTS)


def test_a_tests_parameters_are_its_fixtures_values(tmp_path: Path) -> None:
    """As guesses: its module's fixtures, then each `conftest.py`'s above it, the nearest first."""
    tests: Path = _project(tmp_path)
    _ = cli.main(["--fix", "-q", str(tmp_path)])
    assert FIXED[0] not in tests.read_text(encoding=UTF8)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    fixed: str = tests.read_text(encoding=UTF8)
    assert all(line in fixed for line in (*FIXED, *UNFIXED)), fixed


def test_a_fixtures_class_the_file_doesnt_import_is_imported_for_type_checking(tmp_path: Path) -> None:
    """And its members are known there, as an imported class's are."""
    _ = _project(tmp_path)
    source: str = "def test_copy(float_frame):\n    result = float_frame\n    copy = float_frame.copy()\n"
    plain: Path = _write(tmp_path, "pkg/tests/test_plain.py", source)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    fixed: str = plain.read_text(encoding=UTF8)
    assert all(line in fixed for line in PLAIN_FIXED), fixed


def test_a_type_whose_name_the_file_binds_otherwise_is_no_fix(tmp_path: Path) -> None:
    """`Frame` is the test's own class there: the fixture's can't be imported under that name."""
    _ = _project(tmp_path)
    clash: Path = _write(
        tmp_path,
        "pkg/tests/test_clash.py",
        "def test_copy(float_frame):\n    Frame = 1\n    result = float_frame\n",
    )
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    assert CLASHING in clash.read_text(encoding=UTF8)


def test_a_file_the_index_doesnt_have_takes_no_fixtures(tmp_path: Path) -> None:
    """A notebook, or a file that isn't among those checked."""
    tests: Path = _project(tmp_path)
    catalog: project.Index = project.index([tests])
    assert fixtures.visible(catalog, tmp_path / "notes.ipynb", {}) == {}
    assert fixtures.visible(catalog, tmp_path / "other.py", {}) == {}
    assert fixtures.visible(catalog, tests, {}) == {"own": ("bytes", frozenset({"fixture"}))}


FLAT_CONFTEST: Final = """
import pytest


@pytest.fixture
def count() -> int:
    return 1


@pytest.fixture
def ratio():
    return 1.5
"""
FLAT_TEST: Final = "def test_it(count, ratio):\n    n = count\n    r = ratio\n"
_COUNT: Final = {"count": ("int", frozenset({"fixture"}))}
FLAT_FIXED: Final = "    n: int = count\n    r: float = ratio\n"  # `ratio`'s, by its `return`


def test_a_lone_conftest_outside_any_package_is_looked_in(tmp_path: Path) -> None:
    """By the tests beside it and a package's under it: not those of a directory it isn't above."""
    _ = _write(tmp_path, "tests/conftest.py", FLAT_CONFTEST)
    beside: Path = _write(tmp_path, "tests/test_beside.py", FLAT_TEST)
    _ = _write(tmp_path, "tests/unit/__init__.py", "")
    under: Path = _write(tmp_path, "tests/unit/test_under.py", FLAT_TEST)
    apart: Path = _write(tmp_path, "other/test_apart.py", FLAT_TEST)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert fixtures.visible(catalog, beside, {}) == _COUNT
    assert fixtures.visible(catalog, under, {}) == _COUNT
    assert fixtures.visible(catalog, apart, {}) == {}
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    fixed: str = beside.read_text(encoding=UTF8)
    assert FLAT_FIXED in fixed, fixed


MORE_CONFTEST: Final = """
import pytest


@pytest.fixture
def count() -> str:
    return "a"
"""
ROOT_FLAT_CONFTEST: Final = """
import pytest


@pytest.fixture
def count() -> bytes:
    return b""


@pytest.fixture
def depth() -> int:
    return 0
"""
DEEP_TEST: Final = "def test_it(count, depth, ratio):\n    n = count\n    d = depth\n    r = ratio\n"
# The nearest `count`; `ratio`'s `return` isn't known of one of several.
DEEP_FIXED: Final = "    n: int = count\n    d: int = depth\n    r = ratio\n"
MORE_FIXED: Final = "    n: str = count\n    r = ratio\n"


def test_each_of_several_conftests_outside_a_package_is_looked_in(tmp_path: Path) -> None:
    """By the tests beside it or under it, the nearest first: each by its directory."""
    _ = _write(tmp_path, "conftest.py", ROOT_FLAT_CONFTEST)
    _ = _write(tmp_path, "tests/conftest.py", FLAT_CONFTEST)
    _ = _write(tmp_path, "more/conftest.py", MORE_CONFTEST)
    beside: Path = _write(tmp_path, "tests/test_beside.py", DEEP_TEST)
    other: Path = _write(tmp_path, "more/test_other.py", FLAT_TEST)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    fixed: str = beside.read_text(encoding=UTF8)
    assert DEEP_FIXED in fixed, fixed
    fixed = other.read_text(encoding=UTF8)
    assert MORE_FIXED in fixed, fixed


def test_a_test_whose_modules_name_another_file_has_takes_none(tmp_path: Path) -> None:
    """Neither file can be told from the other by its module's name."""
    _ = _write(tmp_path, "tests/conftest.py", FLAT_CONFTEST)
    beside: Path = _write(tmp_path, "tests/test_beside.py", FLAT_TEST)
    _ = _write(tmp_path, "more/test_beside.py", "")
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert fixtures.visible(catalog, beside, {}) == {}


# pytest, as installed: its public package re-exports what its private one defines, fixtures included.
PYTEST_SITE: Final = {
    "pytest/py.typed": "",
    "pytest/__init__.py": """
        from _pytest.capture import CaptureFixture as CaptureFixture
        from _pytest.fixtures import fixture as fixture
        from _pytest.logging import LogCaptureFixture as LogCaptureFixture
        from _pytest.tmpdir import TempPathFactory as TempPathFactory
    """,
    "_pytest/py.typed": "",
    "_pytest/__init__.py": "",
    "_pytest/fixtures.py": "def fixture(function=None):\n    return function\n",
    "_pytest/capture.py": """
        from collections.abc import Generator
        from typing import AnyStr, Generic

        from .fixtures import fixture


        class CaptureFixture(Generic[AnyStr]):
            def close(self) -> None: ...


        @fixture
        def capsys() -> Generator[CaptureFixture[str]]:
            yield CaptureFixture()
    """,
    "_pytest/logging.py": """
        from collections.abc import Generator

        from .fixtures import fixture


        class LogCaptureFixture:
            @property
            def text(self) -> str:
                return ""


        @fixture
        def caplog() -> Generator[LogCaptureFixture]:
            yield LogCaptureFixture()
    """,
    "_pytest/tmpdir.py": """
        from collections.abc import Generator
        from pathlib import Path

        from .fixtures import fixture


        class TempPathFactory:
            pass


        @fixture
        def tmp_path() -> Generator[Path]:
            yield Path()
    """,
}
OWN_TEST: Final = """
import pytest


def test_it(capsys, caplog, tmp_path, count):
    c = capsys
    text = caplog.text
    p = tmp_path
    n = count
"""
OWN_FIXED: Final = (
    "    c: pytest.CaptureFixture[str] = capsys\n",  # through the module the file imports
    "    text: str = caplog.text\n",
    "    p: Path = tmp_path\n",  # a standard-library class's: without the index
    "    n: int = count\n",
)
SHADOWING: Final = "import pytest\n\n\n@pytest.fixture\ndef capsys() -> int:\n    return 1\n"
SHADOWED_FIXED: Final = "    c: int = capsys\n"
BARE_FIXED: Final = (
    "    from pytest import CaptureFixture\n",
    "    c: CaptureFixture[str] = capsys\n",
    "    text: str = caplog.text\n",
)


def test_pytests_own_fixtures_are_read_from_its_installed_modules(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Where a checked file imports `pytest`; a fixture of the project's own of the name is the one taken."""
    site: Path = tmp_path / "site"
    name: str
    text: str
    for name, text in PYTEST_SITE.items():
        _ = _write(site, name, text)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    root: Path = tmp_path / "project"
    _ = _write(root, "tests/conftest.py", FLAT_CONFTEST)
    tests: Path = _write(root, "tests/test_own.py", OWN_TEST)
    bare: Path = _write(root, "tests/test_bare.py", OWN_TEST.replace("import pytest\n", ""))
    shadowed: Path = _write(root, "tests/test_shadowed.py", SHADOWING + OWN_TEST.lstrip().partition("\n")[2])
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(root)])
    fixed: str = tests.read_text(encoding=UTF8)
    assert all(line in fixed for line in OWN_FIXED), fixed
    fixed = bare.read_text(encoding=UTF8)
    assert all(line in fixed for line in BARE_FIXED), fixed
    fixed = shadowed.read_text(encoding=UTF8)
    assert SHADOWED_FIXED in fixed, fixed


def test_an_index_by_hand_finds_pytests_own_fixtures_each_time() -> None:
    """One with nothing kept (no memo) looks through its modules for pytest's again at each ask."""
    own: project.Module = project.Module(
        name="_pytest.capture",
        returns={},
        names={},
        installed=True,
        fixtures={"capsys": False},
    )
    bare: project.Module = project.Module(name="_pytest.tmpdir", returns={}, names={}, installed=True)
    catalog: project.Index = project.Index({own.name: own, bare.name: bare}, [own.name, bare.name])
    assert fixtures.providers(catalog, "test_it") == [own]
    assert fixtures.providers(catalog, "test_it") == [own]


PATH_CONFTEST: Final = """
from pathlib import Path

import pytest


@pytest.fixture
def data() -> Path:
    return Path("data")
"""
PATH_TEST: Final = "def test_it(data, tmp_path):\n    made = data / 'x'\n    kept = tmp_path / 'y'\n"
PATH_FIXED: Final = "    made: Path = data / 'x'\n    kept: Path = tmp_path / 'y'\n"


def test_a_fixtures_library_class_is_one_from_the_first_pass(tmp_path: Path) -> None:
    """Named through the import for type checking the fix adds, as the next pass would by an import."""
    _ = _write(tmp_path, "tests/conftest.py", PATH_CONFTEST)
    tests: Path = _write(tmp_path, "tests/test_paths.py", PATH_TEST)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    fixed: str = tests.read_text(encoding=UTF8)
    assert PATH_FIXED in fixed, fixed
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", str(tmp_path)])
    assert tests.read_text(encoding=UTF8) == fixed


def _fixes(source: str) -> list[tuple[str, str | None]]:
    """Check `source`, alone.

    Returns:
      Each offence's name and fix.

    """
    offences: list[Offence] = check_source(textwrap.dedent(source))
    return [(o.name, o.fix) for o in offences]


def test_parametrize_types_a_name_it_gives_literals_of_one_type() -> None:
    """One name or several, however they're written; not a name the test annotates or binds again."""
    source: str = """
    import pytest


    @pytest.mark.parametrize("n", [1, 2])
    @pytest.mark.parametrize("s, flag", [("a", True), ("b", False)])
    @pytest.mark.parametrize(("x", "y"), [(1.5, None), (2.5, None)])
    @pytest.mark.parametrize(["again", "typed"], [(1, 2), (3, 4)])
    def test_cases(n, s, flag, x, y, again, typed: int):
        a = n
        b = s
        c = flag
        d = x
        e = y
        again = 0
        f = again
        g = typed
    """
    assert _fixes(source) == [
        ("a", "int"),
        ("b", "str"),
        ("c", "bool"),
        ("d", "float"),
        ("e", None),  # `None` alone says nothing
        ("f", "int"),  # by its own `again = 0`
        ("g", "int"),
    ]


def test_parametrize_on_a_class_types_its_methods_names() -> None:
    """Each method directly in it; a method's own `parametrize` of the name is the one it takes."""
    source: str = """
    import pytest


    @pytest.mark.parametrize("n", [1, 2])
    class TestCases:
        @pytest.mark.parametrize("n, s", [(1.5, "a")])
        def test_both(self, n, s):
            a = n
            b = s

        async def test_one(self, n):
            c = n

        def helper(self, n):
            d = n

        limit = 3

        class Inner:
            def test_inner(self, n):
                e = n


    @pytest.mark.slow
    class TestPlain:
        def test_none(self, n):
            f = n
    """
    assert _fixes(source) == [
        ("a", "float"),
        ("b", "str"),
        ("c", "int"),
        ("d", None),  # not a test
        ("e", None),  # another class's
        ("f", None),
    ]


def test_a_fixtures_params_type_its_request_param() -> None:
    """Literals of one type, written out; not for a `request` the fixture binds again, nor in a test."""
    source: str = """
    import pytest


    @pytest.fixture(params=[1, 2])
    def number(request):
        n = request.param
        twice = request.param * 2
        o = request.node


    @pytest.fixture(scope="module", params=["a", 1])
    def mixed(request, tmp_path):
        m = request.param


    @pytest.fixture(params=CASES)
    def named(request):
        k = request.param


    @pytest.fixture(params=[1])
    def rebound(request):
        request = other()
        r = request.param


    @pytest.fixture
    def bare(request):
        b = request.param


    @pytest.fixture(params=[None])
    def nothing(request):
        z = request.param


    @pytest.fixture(params=[1])
    def indirect(asked):
        i = asked.param


    @pytest.mark.parametrize("request", [1])
    def test_it(request):
        p = request.param
    """
    assert _fixes(source) == [
        ("n", "int"),
        ("twice", "int"),
        ("o", None),
        ("m", None),
        ("k", None),
        ("r", None),
        ("b", None),
        ("z", None),
        ("i", None),
        ("p", None),
    ]


def test_pytests_own_tmp_path_is_a_path() -> None:
    """In a test or a fixture: not where `parametrize` gives the name, nor in a helper."""
    source: str = """
    import pytest


    def test_reads(tmp_path):
        a = tmp_path / "x"
        b = a.read_text()


    @pytest.fixture
    def written(tmp_path):
        c = tmp_path.parent
        return c


    @pytest.mark.parametrize("tmp_path", [1, 2])
    def test_given(tmp_path):
        d = tmp_path


    def helper(tmp_path):
        e = tmp_path.parent
    """
    assert _fixes(source) == [("a", "Path"), ("b", "str"), ("c", "Path"), ("d", "int"), ("e", None)]


def test_tmp_path_is_no_fix_where_the_module_cant_name_a_path() -> None:
    """`Path` and `pathlib` both bound to something else: nothing to write its type with."""
    source: str = """
    Path = pathlib = None


    def test_reads(tmp_path):
        a = tmp_path.parent
    """
    assert _fixes(source) == [("a", None)]


def test_parametrize_types_nothing_it_doesnt_write_out() -> None:
    """Values of two types or none known, a row of another length, or names and cases held elsewhere."""
    source: str = """
    import pytest

    CASES = [1, 2]
    NAMES = "n"


    @pytest.mark.parametrize("mixed", [1, "a"])
    @pytest.mark.parametrize("made", [object(), object()])
    @pytest.mark.parametrize("p, q", [(1, 2), 3, (4, 5, 6)])
    @pytest.mark.parametrize("held", CASES)
    @pytest.mark.parametrize(NAMES, [1, 2])
    @pytest.mark.parametrize(("k", NAMES), [(1, 2)])
    @pytest.mark.skip
    @pytest.mark.usefixtures("other")
    def test_cases(mixed, made, p, q, held, n, k):
        a = mixed
        b = made
        c = p
        d = held
        e = n
        f = k


    @pytest.mark.parametrize("n", [1, 2])
    def helper(n):
        g = n
    """
    assert _fixes(source) == [(name, None) for name in "abcdefg"]


CYCLE_CONFTEST: Final = """
import uuid

import pytest

from pkg.tests.test_io import label


@pytest.fixture
def temp_file(tmp_path):
    file_path = tmp_path / str(uuid.uuid4())
    return file_path


def stem():
    return label()
"""
CYCLE_PATHS: Final = "from pathlib import Path\n\n\ndef root() -> Path:\n    return Path()\n"
CYCLE_TEST: Final = """
from pkg import conftest
from pkg.paths import root


def label():
    return "x"


def test_stem():
    base = root()
    assert conftest.stem()


def test_copy(temp_file):
    path = temp_file
"""
LATER_TEST: Final = "def test_copy(temp_file):\n    path = temp_file\n"
COPIED: Final = "    path: Path = temp_file\n"


def test_a_file_fixed_and_checked_again_keeps_the_imports_it_wrote(tmp_path: Path) -> None:
    """A `conftest.py` and a test calling each other's functions are checked twice, their text fixed between.

    The fixture's `Path`, by the import the first check added to the `conftest.py`, is still named
    for the tests checked after it; and the import for type checking the first check wrote in the
    test is one it has, at its second: nothing is left for another pass.
    """
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/paths.py", CYCLE_PATHS)
    _ = _write(tmp_path, "pkg/conftest.py", CYCLE_CONFTEST)
    _ = _write(tmp_path, "pkg/tests/__init__.py", "")
    cycle: Path = _write(tmp_path, "pkg/tests/test_io.py", CYCLE_TEST)
    later: Path = _write(tmp_path, "pkg/tests/test_later.py", LATER_TEST)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", str(tmp_path)])
    assert COPIED in cycle.read_text(encoding=UTF8)
    assert COPIED in later.read_text(encoding=UTF8)
    assert cli.main(["--diff", "-q", "--unsafe-fixes", "--jobs=1", str(tmp_path)]) == cli.EXIT_CLEAN


RUN_IMPORT: Final = "from pathlib import Path\n"
RUN_TEST: Final = """
from pkg import conftest


def label():
    return "x"


def test_stem(tmp_path):
    kept = tmp_path / "y"
    assert conftest.stem()


def test_copy(temp_file):
    path = temp_file
"""


def test_an_import_a_fix_wrote_to_run_is_one_the_file_has(tmp_path: Path) -> None:
    """`tmp_path`'s `Path`, imported to run by the first check's fix, names the fixture's at the second."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/conftest.py", CYCLE_CONFTEST)
    _ = _write(tmp_path, "pkg/tests/__init__.py", "")
    tests: Path = _write(tmp_path, "pkg/tests/test_io.py", RUN_TEST)
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", str(tmp_path)])
    fixed: str = tests.read_text(encoding=UTF8)
    assert RUN_IMPORT in fixed
    assert COPIED in fixed
    assert cli.main(["--diff", "-q", "--unsafe-fixes", "--jobs=1", str(tmp_path)]) == cli.EXIT_CLEAN


GENERATING: Final = """
import contextlib
import sqlite3

import pytest

import pkg


@pytest.fixture
def connected():
    with contextlib.closing(sqlite3.connect(":memory:")) as conn:
        yield conn


def helper():
    return pkg.rng.default_rng(2).normal()
"""
OTHER_GENERATOR: Final = """
class Generator:
    def normal(self) -> float:
        return 1.0


def default_rng(seed: int) -> Generator:
    return Generator()
"""
GENERATED_FIXED: Final = "    conn: sqlite3.Connection = connected\n"


def test_a_generator_fixtures_type_is_written_where_another_generator_takes_the_name(
    tmp_path: Path,
) -> None:
    """Typing the chain takes `Generator` for `pkg.rng`'s: the fixture's is `collections.abc.Generator`."""
    _ = _write(tmp_path, "pkg/__init__.py", "from pkg import rng\n")
    _ = _write(tmp_path, "pkg/rng.py", OTHER_GENERATOR)
    _ = _write(tmp_path, "pkg/conftest.py", GENERATING)
    tests: Path = _write(tmp_path, "pkg/test_it.py", "def test_it(connected):\n    conn = connected\n")
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", str(tmp_path)])
    assert GENERATED_FIXED in tests.read_text(encoding=UTF8)
