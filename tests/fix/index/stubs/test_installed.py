"""`--fix` for calls into installed packages that declare their types: stubs, `py.typed`, a lone stub."""

import json
import os
import sys
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.fix.core.known import Returns
from constricter.fix.index import decorated, project
from constricter.fix.index.stubs import installed
from constricter.source.words import UTF8

_CAP: Final = "_CAP"
_LIMIT: Final = "LIMIT"
_LOCALAPPDATA: Final = "LOCALAPPDATA"
_PATH: Final = "path"
_Json: TypeAlias = dict[str, object]  # one `--format=json` result
_VIRTUAL_ENV: Final = "VIRTUAL_ENV"

_XDG_CACHE_HOME: Final = "XDG_CACHE_HOME"

# Each installed file, under the site directory: a typed package (its source and a stub), a stub
# package for an untyped one, a lone stub module, an untyped package, and a broken stub.
SITE: Final = {
    "typed/py.typed": "",
    "typed/__init__.py": "from typed._impl import make, thing\nfrom typed._types import Thing as Thing\n",
    "typed/_impl.pyi": "from typed._types import Thing\ndef make() -> int: ...\ndef thing() -> Thing: ...\n",
    "typed/_types.pyi": "class Thing: ...\n",
    "typed/sub.py": "def sub() -> float:\n    return 1.0\n",
    "twin/py.typed": "",
    "twin/__init__.py": "from _twin.impl import Kept as Kept, keep as keep\n",
    "_twin/py.typed": "",
    "_twin/__init__.py": "",
    "_twin/impl.py": "class Kept:\n    pass\n\n\ndef keep() -> Kept:\n    return Kept()\n",
    "stubbed/__init__.py": "def g():\n    return 'x'\n",
    "stubbed-stubs/__init__.pyi": "def g() -> str: ...\n",
    "lone.pyi": "def k() -> bytes: ...\n",
    "plain/__init__.py": "def h() -> int:\n    return 1\n",
    "broken/py.typed": "",
    "broken/__init__.pyi": "def (:\n",
}
MAIN: Final = """
import lone
import typed.sub
from typed import make, thing
from stubbed import g
from plain import h
from broken import b
from . import sibling
import os
from twin import keep


def run():
    k = keep()
    a = make()
    b2 = g()
    c = lone.k()
    d = h()
    e = typed.sub.sub()
    f = thing()
    return a, b2, c, d, e, f
"""
FIXED: Final = (
    "    k: Kept = keep()\n",  # a package's private twin's, read through it
    "    from twin import Kept\n",  # named by the public package
    "    a: int = make()\n",
    "    b2: str = g()\n",
    "    c: bytes = lone.k()\n",
    "    d = h()\n",  # untyped: no `py.typed`
    "    e: float = typed.sub.sub()\n",
    "    f: typed.Thing = thing()\n",  # through the public module it imports, not `typed._types`
)


def _site(root: Path, files: dict[str, str]) -> Path:
    site: Path = root / "site"
    name: str
    text: str
    for name, text in files.items():
        path: Path = site / name
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_text(textwrap.dedent(text), encoding=UTF8, newline="\n")
    return site


def test_calls_into_typed_installed_packages_are_typed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """As a checked file's are, by their declared returns; an untyped package's aren't."""
    site: Path = _site(tmp_path, SITE)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(MAIN), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "-q", str(main)]) == cli.EXIT_FOUND
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in FIXED), fixed


def test_the_virtual_environment_is_searched(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """`VIRTUAL_ENV`'s site-packages (CPython's, PyPy's or Windows'), before the interpreter's own."""
    posix: Path = tmp_path / "venv" / "lib" / "python3.99" / "site-packages"
    pypy: Path = tmp_path / "venv" / "lib" / "pypy3.99" / "site-packages"
    windows: Path = tmp_path / "venv" / "Lib" / "site-packages"
    posix.mkdir(parents=True)
    pypy.mkdir(parents=True)
    windows.mkdir(parents=True)
    monkeypatch.setenv(_VIRTUAL_ENV, str(tmp_path / "venv"))
    found: tuple[Path, ...] = installed.search_path()
    assert found[:3] == (posix.resolve(), pypy.resolve(), windows.resolve())
    monkeypatch.delenv(_VIRTUAL_ENV)
    assert posix.resolve() not in installed.search_path()


def test_an_untyped_package_shadows_a_later_one(tmp_path: Path) -> None:
    """The import system takes the first directory that has it: a typed copy after it isn't read."""
    first: Path = _site(tmp_path / "a", {"pkg/__init__.py": "", "mod.py": ""})
    second: Path = _site(tmp_path / "b", {"pkg/py.typed": "", "pkg/__init__.py": "", "mod.pyi": ""})
    assert installed.locate("pkg", (first, second)) is None
    assert installed.locate("mod", (first, second)) is None
    assert installed.locate("pkg.missing", (second,)) is None
    assert installed.locate("nowhere", (first,)) is None


def test_a_stub_package_comes_first_wherever_it_is(tmp_path: Path) -> None:
    """Before a package in an earlier directory (PEP 561); a partial one leaves a module it lacks."""
    first: Path = _site(tmp_path / "a", {"pkg/__init__.py": "", "pkg/inner.py": "", "part/__init__.py": ""})
    second: Path = _site(
        tmp_path / "b",
        {
            "pkg-stubs/__init__.pyi": "",
            "part-stubs/py.typed": "partial\n",
            "part-stubs/__init__.pyi": "",
            "part/py.typed": "",
            "part/__init__.py": "",
            "part/other.pyi": "",
        },
    )
    search: tuple[Path, ...] = (first, second)
    assert installed.locate("pkg", search) == second / "pkg-stubs" / "__init__.pyi"
    assert installed.locate("pkg.inner", search) is None  # a whole stub package that lacks it
    assert installed.locate("part", search) == second / "part-stubs" / "__init__.pyi"
    assert installed.locate("part.other", (second,)) == second / "part" / "other.pyi"
    assert installed.locate("part.other", search) is None  # the package, shadowed by the untyped one


def test_a_namespace_packages_typed_subpackage_is_read(tmp_path: Path) -> None:
    """Its `py.typed` in the subpackage; a portion with no `__init__` shadows no later directory."""
    first: Path = _site(
        tmp_path / "a",
        {"space/auth/py.typed": "", "space/auth/__init__.py": "", "space/auth/x.pyi": ""},
    )
    second: Path = _site(tmp_path / "b", {"space/cloud/py.typed": "", "space/cloud/__init__.py": ""})
    search: tuple[Path, ...] = (first, second)
    assert installed.locate("space.auth.x", search) == first / "space" / "auth" / "x.pyi"
    assert installed.locate("space.cloud", search) == second / "space" / "cloud" / "__init__.py"
    assert installed.locate("space.other", search) is None


@pytest.mark.interpreted
def test_at_most_the_limit_is_read(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Past `LIMIT` modules, the rest are left out; with none found, the index is as it was."""
    site: Path = _site(tmp_path, SITE)
    catalog: project.Index = project.indexed(
        [project.Module(name="main", returns={}, names={"typed": ("typed", None), "lone": ("lone", None)})],
    )
    monkeypatch.setattr(installed, _LIMIT, 1)
    assert sorted(installed.with_installed(catalog, (site,)).modules) == ["main", "typed"]
    assert installed.with_installed(catalog, ()) is catalog


@pytest.mark.interpreted
def test_a_read_is_cached_until_its_file_changes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """The second read comes from the cache; a changed file, or an unreadable entry, is read again."""
    site: Path = _site(tmp_path, {"lone.pyi": "def k() -> bytes: ...\n"})
    stub: Path = site / "lone.pyi"
    reads: list[Path] = []

    def counted(path: Path, name: str | None = None) -> project.Module | None:
        reads.append(path)
        return project.read(path, name)

    monkeypatch.setattr("constricter.fix.index.stubs.installed.read", counted)
    first: project.Module | None = installed.cached(stub, "lone")
    assert installed.cached(stub, "lone") == first
    assert len(reads) == 1
    _ = stub.write_text("def k() -> str: ...\n", encoding=UTF8, newline="\n")
    assert installed.cached(stub, "lone") != first
    entry: Path = next(installed.cache_directory().glob("*/*.pickle"))
    _ = entry.write_bytes(b"not a pickle")
    assert installed.cached(site / "missing.pyi", "missing") is None
    monkeypatch.setenv(_XDG_CACHE_HOME, str(stub))  # a file: nothing can be made under it
    assert installed.cached(stub, "lone") is not None


@pytest.mark.interpreted
def test_a_read_is_cached_until_constricter_changes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A changed `constricter.fix`, at the same version, reads the module again."""
    site: Path = _site(tmp_path, {"lone.pyi": "def k() -> bytes: ...\n"})
    reads: list[Path] = []

    def counted(path: Path, name: str | None = None) -> project.Module | None:
        reads.append(path)
        return project.read(path, name)

    monkeypatch.setattr("constricter.fix.index.stubs.installed.read", counted)
    _ = installed.cached(site / "lone.pyi", "lone")
    monkeypatch.setattr("constricter.fix.index.stubs.installed._code", lambda: "changed")
    _ = installed.cached(site / "lone.pyi", "lone")
    assert reads == [site / "lone.pyi"] * 2


@pytest.mark.interpreted
def test_the_cache_is_swept_as_its_written_to(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """A day apart: no build's entries and builds long unswept go, its own long unread or over the cap."""
    site: Path = _site(tmp_path, {"lone.pyi": "def k() -> bytes: ...\n", "more.pyi": "def m() -> int: ...\n"})
    root: Path = installed.cache_directory()
    long_ago: tuple[float, float] = (0.0, 0.0)
    gone: Path = root / ("0" * 16)
    kept: tuple[Path, ...] = (root / ("1" * 16), root / ("2" * 16), root / "hung", root / ("3" * 16))
    part: Path
    for part in (gone, *kept):
        part.mkdir(parents=True)
        _ = (part / "old.pickle").write_bytes(b"")
    for part in (gone, kept[0], kept[1]):
        (part / ".swept").touch()
    _ = (gone / "left.tmp").write_bytes(b"")
    os.utime(gone / ".swept", long_ago)
    os.utime(kept[1] / ".swept", long_ago)
    _ = (kept[1] / "another").write_bytes(b"")  # not the cache's: its directory can't be removed
    _ = (root / "flat.pickle").write_bytes(b"")
    assert installed.cached(site / "lone.pyi", "lone") is not None
    assert not gone.exists()
    own: Path = next(each for each in root.iterdir() if each.is_dir() and each not in kept)
    assert not (root / "flat.pickle").exists()
    assert [each.exists() for each in kept] == [True] * len(kept)
    assert not (kept[1] / "old.pickle").exists()
    # Within a day of its last sweep, nothing is looked at; after it, what's unread for a month goes.
    entry: Path = next(own.glob("*.pickle"))
    os.utime(entry, long_ago)
    installed.swept.cache_clear()
    assert installed.cached(site / "more.pyi", "more") is not None
    assert entry.exists()
    assert installed.cached(site / "lone.pyi", "lone") is not None  # read: marked read now
    assert entry.stat().st_mtime > 0
    os.utime(entry, long_ago)
    os.utime(own / ".swept", long_ago)
    installed.swept.cache_clear()
    # Another size: a rewrite within the clock's tick keeps the mtime, and with it the entry's key.
    _ = (site / "more.pyi").write_text("def m() -> bytes: ...\n", encoding=UTF8, newline="\n")
    assert installed.cached(site / "more.pyi", "more") is not None
    assert not entry.exists()
    # And of the rest, the longest unread until what's left fits the cap.
    assert len(list(own.glob("*.pickle"))) > 1
    monkeypatch.setattr(installed, _CAP, 0)
    os.utime(own / ".swept", long_ago)
    installed.swept.cache_clear()
    _ = (site / "more.pyi").write_text("def m() -> None: ...\n", encoding=UTF8, newline="\n")
    assert installed.cached(site / "more.pyi", "more") is not None
    assert not list(own.glob("*.pickle"))


def test_the_cache_is_the_platforms(monkeypatch: pytest.MonkeyPatch, tmp_path: Path) -> None:
    """`$XDG_CACHE_HOME`, else Windows' `%LOCALAPPDATA%`, else `~/.cache`."""
    monkeypatch.delenv(_XDG_CACHE_HOME)
    monkeypatch.setenv(_LOCALAPPDATA, str(tmp_path))
    assert installed.cache_directory() == tmp_path / "constricter" / "installed"
    monkeypatch.delenv(_LOCALAPPDATA)
    assert installed.cache_directory() == Path.home() / ".cache" / "constricter" / "installed"


# A package that imports its names only when asked for one, and for type checking: pydantic's layout.
_LAZY: Final = {
    "lazy/py.typed": "",
    "lazy/__init__.py": """
        from typing import TYPE_CHECKING

        if TYPE_CHECKING:
            from lazy.boxes import Box, Plain


        def __getattr__(name: str) -> object:
            raise AttributeError(name)
    """,
    "lazy/boxes.py": """
        from typing import Generic, TypeVar

        T = TypeVar("T")


        class Box(Generic[T]):
            def __init__(self, held: T) -> None:
                self.held = held


        class Plain:
            pass
    """,
}
_BOXED: Final = """
import lazy
from lazy import Box, Plain


def run() -> None:
    a = Box(1)
    b = lazy.Box(1)
    c = Plain()
"""
_BOXED_FIXED: Final = """
import lazy
from lazy import Box, Plain


def run() -> None:
    a = Box(1)
    b = lazy.Box(1)
    c: Plain = Plain()
"""


def test_a_generic_class_reexported_for_type_checking_isnt_written_bare(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A call taken to construct one has no fix, by either name: its class's arguments aren't known."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _LAZY)), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_BOXED), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(main)]) == cli.EXIT_FOUND
    assert main.read_text(encoding=UTF8) == textwrap.dedent(_BOXED_FIXED)


# A package a test skips without (pandas's `pyarrow`), typed by its stub package, a module of it too.
_ARROW: Final = {
    "arrow/__init__.py": "def array(obj):\n    return obj\n",
    "arrow-stubs/__init__.pyi": "class Array: ...\ndef array(obj: object) -> Array: ...\n",
    "arrow-stubs/compute.pyi": "class Expression: ...\ndef field(name: str) -> Expression: ...\n",
}
_SKIPPING: Final = """
import pytest

pa = pytest.importorskip("arrow")


def test_arrays() -> None:
    pc = pytest.importorskip("arrow.compute")
    arr = pa.array([1])
    e = pc.field("a")
"""
_SKIPPING_FIXED: Final = """
import pytest
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from arrow import Array
    from arrow.compute import Expression

pa = pytest.importorskip("arrow")


def test_arrays() -> None:
    pc = pytest.importorskip("arrow.compute")
    arr: Array = pa.array([1])
    e: Expression = pc.field("a")
"""


def test_what_is_read_of_an_installed_module_importorskip_takes_is_typed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`pa = pytest.importorskip("arrow")` is `import arrow as pa`: `pa.array(...)` is typed by its stub."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _ARROW)), *sys.path])
    main: Path = tmp_path / "project" / "test_main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_SKIPPING), encoding=UTF8, newline="\n")
    _ = cli.main(["--fix", "-q", "--select=LVA001", str(main)])
    assert main.read_text(encoding=UTF8) == textwrap.dedent(_SKIPPING_FIXED)


# The same package, its class generic and its method overloaded on its argument (numpy's `ndarray.reshape`).
_CHAINED_ARROW: Final = {
    **_ARROW,
    "arrow-stubs/__init__.pyi": (
        "from typing import Generic, TypeVar, overload\n"
        "S = TypeVar('S')\n"
        "class Array(Generic[S]):\n"
        "    @overload\n    def reshape(self, n: int) -> Array[tuple[int]]: ...\n"
        "    @overload\n    def reshape(self, n: tuple[int, int]) -> Array[tuple[int, int]]: ...\n"
        "def array(obj: object) -> Array[tuple[int]]: ...\n"
    ),
}
_CHAINED: Final = """
import pytest

pa = pytest.importorskip("arrow")


def test_arrays() -> None:
    grid = pa.array([1]).reshape((2, 3))
"""
_CHAINED_FIXED: Final = """
import pytest
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from arrow import Array

pa = pytest.importorskip("arrow")


def test_arrays() -> None:
    grid: Array[tuple[int, int]] = pa.array([1]).reshape((2, 3))
"""


def test_a_method_of_what_importorskips_module_returns_is_typed_in_one_pass(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`pa.array([1]).reshape(...)`: the receiver's class is named by the import `--fix` is adding for it."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _CHAINED_ARROW)), *sys.path])
    main: Path = tmp_path / "project" / "test_main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_CHAINED), encoding=UTF8, newline="\n")
    _ = cli.main(["--fix", "-q", "--select=LVA001", str(main)])
    assert main.read_text(encoding=UTF8) == textwrap.dedent(_CHAINED_FIXED)


# A package that declares no types, read for its own annotations: what pyright reads, as guesses.
_UNTYPED: Final = {
    "plain/__init__.py": "from plain.core import load, Store\n",
    "plain/core.py": (
        "class Store:\n"
        "    def rows(self) -> list[str]:\n"
        "        return []\n\n\n"
        "def load(path) -> Store:\n"
        "    return Store()\n\n\n"
        "def guess(path):\n"
        "    return path\n"
    ),
}
_USING: Final = """
import plain
from plain import Store, load


def run(s: Store):
    a = plain.load("x")
    b = load("y")
    c = s.rows()
    d = plain.guess("z")
    return a, b, c, d
"""
_USING_FIXED: Final = (
    '    a: Store = plain.load("x")\n',
    '    b: Store = load("y")\n',
    "    c: list[str] = s.rows()\n",
    '    d = plain.guess("z")\n',  # unannotated there too
)
_METHOD_UNFIXED: Final = "    c = s.rows()\n"  # `returned` alone: not likely


def test_an_untyped_packages_own_annotations_are_guesses(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Its declared returns type calls through its re-exports as `declared` guesses, with `--unsafe-fixes`."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _UNTYPED)), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_USING), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "-q", str(main)]) == cli.EXIT_FOUND
    assert main.read_text(encoding=UTF8) == textwrap.dedent(_USING)  # guesses: nothing certain
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(main)]) == cli.EXIT_FOUND
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in _USING_FIXED), fixed
    catalog: project.Index = installed.with_installed(project.index([main]), installed.search_path())
    core: project.Module = catalog.modules["plain.core"]
    assert core.untyped
    assert (core.returns, core.returned.calls) == ({}, {"load": "Store"})
    assert core.returned.guesses == {"load": {"declared"}, "Store.rows": {"declared"}}


def test_an_untyped_packages_declared_returns_are_likely(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`declared+returned` passes LIKELY.md's bars: `--likely` takes a function's, not a method's."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _UNTYPED)), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_USING), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "--likely", "-q", str(main)]) == cli.EXIT_FOUND
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in _USING_FIXED[:2]), fixed
    assert _METHOD_UNFIXED in fixed


# An untyped package's function under a decorator that gives it back, from another of its modules:
# only the index vouches for it.
_DECORATED: Final = {
    "wrapped/__init__.py": "from wrapped._kept import kept\n\n\n@kept\ndef made() -> int:\n    return 1\n",
    "wrapped/_kept.py": (
        'from typing import TypeVar\n\nF = TypeVar("F")\n\n\ndef kept(func: F) -> F:\n    return func\n'
    ),
}
_MADE: Final = "from wrapped import made\n\n\ndef run() -> None:\n    n = made()\n"
_MADE_FIXED: Final = "    n: int = made()\n"
_MADE_NAME: Final = "made"


def test_an_untyped_packages_decorated_returns_are_guesses(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Under a decorator the index vouches for, a declared return types its calls as a `declared` guess."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _DECORATED)), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(_MADE, encoding=UTF8, newline="\n")
    catalog: project.Index = installed.with_installed(project.index([main]), installed.search_path())
    assert _MADE_NAME not in catalog.modules["wrapped"].returned.calls
    wrapped: project.Module = decorated.passed(catalog).modules["wrapped"]
    found: tuple[str, frozenset[str]] = (
        wrapped.returned.calls[_MADE_NAME],
        wrapped.returned.guesses[_MADE_NAME],
    )
    assert found == ("int", frozenset({"declared"}))
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(main)]) == cli.EXIT_CLEAN  # all fixed
    assert _MADE_FIXED in main.read_text(encoding=UTF8)


# `typing_extensions` installed as source with no `py.typed`: typeshed types it, so it's never read.
# Reached as sqlalchemy's `util.typing` reaches it: through a checked module's re-export.
_FORMS: Final = {
    "typing_extensions.py": (
        "class TypeVar:\n"
        "    def __init__(self, name: str) -> None:\n"
        "        self.name = name\n\n\n"
        "class TypeVarTuple:\n"
        "    def __init__(self, name: str) -> None:\n"
        "        self.name = name\n"
    ),
}
_FORMING: Final = """
if True:  # as sqlalchemy's `util.typing` keeps its import sorter off them
    from typing_extensions import TypeVar as TypeVar
    from typing_extensions import TypeVarTuple as TypeVarTuple
"""
_FORMS_MODULE: Final = "typing_extensions"
_FORMED: Final = """
from forms import TypeVar, TypeVarTuple

_T = TypeVar("_T")
_Ts = TypeVarTuple("_Ts")
"""


def test_a_typing_form_provider_without_py_typed_is_never_read_as_untyped(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`_T: TypeVar = TypeVar("_T")` would break every type named by `_T`: no guess, nothing indexed.

    A module-scope binding (`--all-scopes`, as the corpus runs check) of a factory the project
    re-exports from `typing_extensions`: a type, not reported (`across.factories`), and left.
    """
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _FORMS)), *sys.path])
    project_: Path = tmp_path / "project"
    project_.mkdir()
    _ = (project_ / "forms.py").write_text(textwrap.dedent(_FORMING), encoding=UTF8, newline="\n")
    main: Path = project_ / "main.py"
    _ = main.write_text(textwrap.dedent(_FORMED), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "--unsafe-fixes", "--all-scopes", "-q", str(project_)]) == cli.EXIT_CLEAN
    assert main.read_text(encoding=UTF8) == textwrap.dedent(_FORMED)
    catalog: project.Index = installed.with_installed(
        project.index([project_ / "forms.py", main]),
        installed.search_path(),
    )
    assert _FORMS_MODULE not in catalog.modules


# `mypy_extensions` installed as source with no `py.typed`, as mypy's environment has it.
_NATIVE: Final = {
    "mypy_extensions.py": (
        "class _NativeIntMeta(type):\n"
        "    def __instancecheck__(cls, inst):\n"
        "        return isinstance(inst, int)\n\n\n"
        "class u8(metaclass=_NativeIntMeta):\n"
        "    def __new__(cls, x=0):\n"
        "        return int(x)\n\n\n"
        "def width() -> int:\n"
        "    return 8\n"
    ),
}
_NATIVE_USING: Final = """
from mypy_extensions import u8, width


def read_tag(data: bytes) -> u8:
    return u8(data[0])


def run(data: bytes):
    tag = read_tag(data)
    bits = width()
    return tag, bits
"""
_NATIVE_FIXED: Final = ("    tag: u8 = read_tag(data)\n", "    bits = width()\n")
_NATIVE_INT: Final = "u8"


def test_mypy_extensions_is_read_for_its_classes_alone(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`u8` is a class, so `tag: u8` is certain; its functions' declared returns type nothing."""
    monkeypatch.setattr(sys, _PATH, [str(_site(tmp_path, _NATIVE)), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(_NATIVE_USING), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(main)]) == cli.EXIT_FOUND
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in _NATIVE_FIXED), fixed
    catalog: project.Index = installed.with_installed(project.index([main]), installed.search_path())
    native: project.Module = catalog.modules["mypy_extensions"]
    assert _NATIVE_INT in native.classes
    assert native.returned == Returns()


# A site with an untyped package and module, typeshed's stub sets for them as basedpyright bundles
# them, and the distributions' metadata: `pkg` the stubs' version, `lone` another, `part` partial.
BUNDLED: Final = {
    "pkg/__init__.py": "def make():\n    return 1\n",
    "pkg/sub.py": "def sub():\n    return 1.0\n",
    "lone.py": "def k():\n    return b''\n",
    "part/__init__.py": "def p():\n    return 1\n",
    "part/own.py": "def own() -> str:\n    return ''\n",
    "pkg_dist-1.2.3.dist-info/METADATA": "Metadata-Version: 2.1\nName: Pkg-Dist\nVersion: 1.2.3\n",
    "lone-2.0.dist-info/METADATA": "Metadata-Version: 2.1\nName: lone\nVersion: 2.0\n",
    "nameless-0.1.dist-info/METADATA": "Metadata-Version: 2.1\nVersion: 0.1\n",  # no name: no version
    "basedpyright/dist/typeshed-fallback/stubs/pkg-dist/METADATA.toml": 'version = "1.2.*"\n',
    "basedpyright/dist/typeshed-fallback/stubs/pkg-dist/pkg/__init__.pyi": "def make() -> int: ...\n",
    "basedpyright/dist/typeshed-fallback/stubs/pkg-dist/pkg/sub.pyi": "def sub() -> float: ...\n",
    "basedpyright/dist/typeshed-fallback/stubs/lone/METADATA.toml": 'version = "1.*"\n',
    "basedpyright/dist/typeshed-fallback/stubs/lone/lone.pyi": "def k() -> bytes: ...\n",
    "basedpyright/dist/typeshed-fallback/stubs/part/METADATA.toml": 'version = "0.1.*"\npartial-stub = true',
    "basedpyright/dist/typeshed-fallback/stubs/part/part/__init__.pyi": "def p() -> int: ...\n",
    "basedpyright/dist/typeshed-fallback/stubs/gone/METADATA.toml": 'version = "1.*"\n',
    "basedpyright/dist/typeshed-fallback/stubs/gone/gone/__init__.pyi": "def g() -> int: ...\n",
    "basedpyright/dist/typeshed-fallback/stubs/bad/METADATA.toml": "version = [\n",
    "basedpyright/dist/typeshed-fallback/stubs/bad/bad/__init__.pyi": "",
}
USING: Final = """
import lone
import pkg.sub
from part import p
from part.own import own
from pkg import make
import gone


def run():
    a = make()
    b = pkg.sub.sub()
    c = lone.k()
    d = p()
    e = own()
    f = gone.g()
    return a, b, c, d, e, f
"""
CERTAIN: Final = (
    "    a: int = make()\n",
    "    b: float = pkg.sub.sub()\n",
    "    c = lone.k()\n",  # another version's stubs: a guess
    "    d = p()\n",  # no distribution found: a guess
    "    e = own()\n",  # the package's own annotation: a guess
    "    f = gone.g()\n",  # stubbed, not installed
)
GUESSED: Final = (
    "    c: bytes = lone.k()\n",
    "    d: int = p()\n",
    "    e: str = own()\n",
    "    f = gone.g()\n",
)


def test_typeshed_stubs_bundled_with_basedpyright_are_found_for_an_untyped_package(tmp_path: Path) -> None:
    """By the stub set's top-level package or module, with whether the installed version is the set's."""
    site: Path = _site(tmp_path, BUNDLED)
    stubs: Path = site / "basedpyright" / "dist" / "typeshed-fallback" / "stubs"
    assert installed.bundled("pkg", (site,)) == (stubs / "pkg-dist" / "pkg" / "__init__.pyi", True)
    assert installed.bundled("pkg.sub", (site,)) == (stubs / "pkg-dist" / "pkg" / "sub.pyi", True)
    assert installed.bundled("lone", (site,)) == (stubs / "lone" / "lone.pyi", False)  # 2.0 isn't 1.*
    assert installed.bundled("part", (site,)) == (stubs / "part" / "part" / "__init__.pyi", False)  # no dist
    assert installed.bundled("part.own", (site,)) is None  # a partial set leaves it to the package
    assert installed.bundled("gone", (site,)) == (stubs / "gone" / "gone" / "__init__.pyi", False)
    assert installed.bundled("pkg.missing", (site,)) is None
    assert installed.bundled("bad", (site,)) is None  # its metadata doesn't parse
    assert installed.bundled("pkg", (tmp_path,)) is None  # no bundle on the path


@pytest.mark.parametrize(
    ("version", "wanted", "fits"),
    [
        ("6.0.3", "6.0.*", True),
        ("6.1", "6.0.*", False),
        ("1.2.3", "1.*", True),
        ("7.34.2", "~=7.34.1", True),
        ("7.34.0", "~=7.34.1", False),
        ("7.35.0", "~=7.34.1", False),
        ("2.9.0.post0", "2.9.*", True),
        ("2026.5.9", "2026.5.9", True),
        ("2026.5.10", "2026.5.9", False),
        ("1.0", "", False),
        (None, "1.*", False),
    ],
)
def test_an_installed_version_fits_typesheds_as_pep_440_reads_it(
    version: str | None,
    wanted: str,
    *,
    fits: bool,
) -> None:
    """`6.0.*` any 6.0 release, `~=7.34.1` a compatible one, a bare version that one; unknown, none."""
    assert installed.fits(version, wanted) is fits


def test_calls_into_a_package_typesheds_bundled_stubs_type_are_typed(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Certain where the installed version is the stubs', a guess where not; a partial set leaves a module."""
    site: Path = _site(tmp_path, BUNDLED)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(USING), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "-q", str(main)]) == cli.EXIT_FOUND
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in CERTAIN), fixed
    assert cli.main(["--fix", "--unsafe-fixes", "-q", str(main)]) == cli.EXIT_FOUND
    fixed = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in GUESSED), fixed


ZONES: Final = {
    "zones/py.typed": "",
    "zones/__init__.pyi": "from zones.tz import gettz as gettz\n",
    "zones/tz.pyi": """
        from datetime import tzinfo
        from typing import type_check_only

        @type_check_only
        class _GetTZ:
            def __call__(self, name: str | None = None) -> tzinfo | None: ...

        gettz: _GetTZ
    """,
}
ZONED: Final = """
import zones
from zones import tz


def run(name: str):
    a = tz.gettz(name)
    b = zones.gettz(name)
    return a, b
"""
ZONED_FIXED: Final = (
    "from datetime import tzinfo\n",
    "    a: tzinfo | None = tz.gettz(name)\n",
    "    b: tzinfo | None = zones.gettz(name)\n",
)


def test_an_installed_instances_call_is_typed_by_its_class(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """`tz.gettz(name)`, by typeshed's `gettz: _GetTZ`, is what `_GetTZ.__call__` declares."""
    site: Path = _site(tmp_path, ZONES)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    monkeypatch.setenv(_XDG_CACHE_HOME, str(tmp_path / "cache"))
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(ZONED), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "-q", str(main)]) == cli.EXIT_CLEAN  # both fixed
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in ZONED_FIXED), fixed


RANDOM: Final = {
    "rand/py.typed": "",
    "rand/__init__.pyi": "from rand._generator import Generator as Generator, default_rng as default_rng\n",
    "rand/_generator.pyi": """
        class Generator:
            def random(self) -> float: ...

        def default_rng(seed: int | None = None) -> Generator: ...
    """,
}
RANDOMED: Final = """
import rand
from rand import default_rng


def run():
    a = default_rng(0)
    b = rand.default_rng()
    return a, b
"""
RANDOMED_FIXED: Final = (
    "    a: rand.Generator = default_rng(0)\n",
    "    b: rand.Generator = rand.default_rng()\n",
)


def test_a_return_naming_the_modules_own_class_isnt_typings_generic(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A `default_rng() -> Generator` naming its module's own class isn't typing's missing its arguments."""
    site: Path = _site(tmp_path, RANDOM)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    monkeypatch.setenv(_XDG_CACHE_HOME, str(tmp_path / "cache"))
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(RANDOMED), encoding=UTF8, newline="\n")
    assert cli.main(["--fix", "-q", str(main)]) == cli.EXIT_CLEAN  # both fixed
    fixed: str = main.read_text(encoding=UTF8)
    assert all(line in fixed for line in RANDOMED_FIXED), fixed


ARRAYS: Final = {
    "arrays/__init__.pyi": """\
        from typing import Generic, TypeVar

        T = TypeVar("T")
        D = TypeVar("D", default=int)

        class Array(Generic[T]): ...
        class Defaulted(Generic[D]): ...
        class Plain: ...
    """,
}
ANNOTATED: Final = """
import arrays
from arrays import Array, Defaulted, Plain


def run(made: Array[int], defaulted: Defaulted, plain: Plain) -> None:
    a: Array = made
    b: arrays.Array = made
    c: Array[int] = made
    d: Defaulted = defaulted
    e: Plain = plain
    f: "list[Array] | None" = None
    print(a, b, c, d, e, f)
"""


def test_an_installed_generic_written_bare_is_vague(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """LVA005, however it's named, where a parameter has no default; not given its arguments, or defaulted."""
    site: Path = _site(tmp_path, ARRAYS)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    monkeypatch.setenv(_XDG_CACHE_HOME, str(tmp_path / "cache"))
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(ANNOTATED), encoding=UTF8, newline="\n")
    _ = cli.main(["--select=LVA005", "--format=json", "--jobs=1", str(main)])
    found: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    assert sorted(str(each["message"]).split("'")[1] for each in found) == ["a", "b", "f"]


OVERLOADED: Final = {
    "made/py.typed": "",
    "made/__init__.pyi": """\
        from typing import Any, Generic, TypeVar, overload

        D = TypeVar("D", default=int)
        T = TypeVar("T")

        class Array(Generic[D]): ...
        class Box(Generic[T]): ...

        type Vector[X] = Array[X]

        @overload
        def make[A: Array](obj: A) -> A: ...
        @overload
        def make(obj: bytes) -> Vector[int]: ...
        @overload
        def make(obj: object) -> Array[Any]: ...

        @overload
        def boxed(obj: bytes) -> Box[int]: ...
        @overload
        def boxed(obj: object) -> Box[Any]: ...

        @overload
        def mixed(obj: bytes) -> Array[int]: ...
        @overload
        def mixed(obj: object) -> str: ...

        type Loop = Around
        type Around = Loop

        @overload
        def looped(obj: bytes) -> Loop: ...
        @overload
        def looped(obj: object) -> Around: ...

        @overload
        def bound[A: Array](obj: A) -> A: ...
        @overload
        def bound[B: Array](obj: type[B]) -> B: ...
    """,
}
MAKING: Final = """
import made


def run(rows):
    a = made.make(rows)
    b = made.boxed(rows)
    c = made.mixed(rows)
    d = made.looped(rows)
    e = made.bound(rows)
    return a, b, c, d, e
"""


@pytest.mark.skipif(sys.version_info < (3, 12), reason="PEP 695 syntax")
def test_overloads_returning_one_class_type_a_call_by_it_as_a_guess(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Through an alias, a type variable's bound beside the class itself.

    Not a class whose parameter has no default, two, none, or every signature's a bound's.
    """
    site: Path = _site(tmp_path, OVERLOADED)
    monkeypatch.setattr(sys, _PATH, [str(site), *sys.path])
    monkeypatch.setenv(_XDG_CACHE_HOME, str(tmp_path / "cache"))
    main: Path = tmp_path / "project" / "main.py"
    main.parent.mkdir()
    _ = main.write_text(textwrap.dedent(MAKING), encoding=UTF8, newline="\n")
    _ = cli.main(["--format=json", "--jobs=1", "--unsafe-fixes", str(main)])
    fixes: dict[str, _Json | None] = {
        str(each["message"]).split("'")[1]: cast("_Json | None", each["fix"])
        for each in cast("list[_Json]", json.loads(capsys.readouterr().out))
    }
    assert [fixes[name] for name in ("b", "c", "d", "e")] == [None, None, None, None]
    made: _Json = cast("_Json", fixes["a"])
    assert (made["annotation"], made["unsafe"], made["kinds"]) == ("made.Array", True, ["call", "classed"])
