"""Cross-module `--fix` for types the calling file doesn't import: imported under `if TYPE_CHECKING:`."""

import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter import Offence, check_source
from constricter.cli import command as cli
from constricter.fix.core import fixes
from constricter.fix.core.known import Guarded, Outside
from constricter.fix.index import crossed, project, spelling
from constricter.source.words import UTF8

_PY_GLOB: Final = "*.py"

# Each starts `--jobs` workers of its own: one at a time, where the tests run at once (`pytest -n`).
JOBS: pytest.MarkDecorator = pytest.mark.xdist_group("jobs")

HANDLES: Final = """
from __future__ import annotations

from typing import TYPE_CHECKING, Generic, Literal, TypeVar
import collections as col
import thirdparty as tp

if TYPE_CHECKING:
    from pkg.other import Thing

from pkg.again import Again

T = TypeVar("T")


class Handles(Generic[T]):
    pass


class Plain:
    pass


def handle() -> Handles[str]:
    return Handles()


def bare() -> Handles:
    return Handles()


def thing() -> Thing:
    raise ValueError


def plain() -> Plain:
    return Plain()


def quote() -> Literal["it's"]:
    return "it's"


def counter() -> col.Counter[str]:
    return col.Counter()


def again() -> Again:
    return Again()


def made():
    return plain()


def outer() -> tp.Thing:
    raise ValueError


def boxes():
    return Handles()
"""
OTHER: Final = "class Thing:\n    pass\n"
AGAIN: Final = "from pkg.other import Thing as Again\n"
_SELECT: Final = ("--all-scopes", "--select=LVA001,LVA004")
_TYPED: Final = "    {}: Plain = g()\n"
_UNTYPED: Final = "    y = boxes()\n"
USER: Final = """
\"\"\"Doc.\"\"\"

import typing

from pkg.handles import bare, counter, handle, plain, quote, thing


def f():
    a = handle()
    b = bare()
    c = thing()
    d = counter()
    return a, b, c, d


top = plain()
said = quote()
"""
USER_FIXED: Final = """
\"\"\"Doc.\"\"\"

import typing

from pkg.handles import bare, counter, handle, plain, quote, thing
if typing.TYPE_CHECKING:
    from pkg.handles import Handles
    from pkg.handles import Plain
    from pkg.other import Thing
    import collections as col


def f():
    a: Handles[str] = handle()
    b = bare()
    c: Thing = thing()
    d: col.Counter[str] = counter()
    return a, b, c, d


top: "Plain" = plain()
said: typing.Literal["it's"] = quote()
"""
BLOCK: Final = """
from __future__ import annotations

from typing import TYPE_CHECKING

from pkg.handles import handle, thing

if TYPE_CHECKING:
    from pkg.other import Thing as Named

top = handle()
other = thing()
"""
BLOCK_FIXED: Final = """
from __future__ import annotations

from typing import TYPE_CHECKING

from pkg.handles import handle, thing

if TYPE_CHECKING:
    from pkg.other import Thing as Named
    from pkg.handles import Handles

top: Handles[str] = handle()
other: Named = thing()
"""
LATE_BLOCK: Final = """
from typing import TYPE_CHECKING
from pkg.handles import handle, plain

first = handle()

if TYPE_CHECKING:
    import os


def f():
    y = plain()
    return y
"""
LATE_FIXED: Final = """
from typing import TYPE_CHECKING
from pkg.handles import handle, plain

first: "Handles[str]" = handle()

if TYPE_CHECKING:
    import os
    from pkg.handles import Handles
    from pkg.handles import Plain


def f():
    y: Plain = plain()
    return y
"""
CLASHING: Final = """
from pkg.handles import again, handle, plain


def f(Handles):
    a = handle()
    b = again()
    return a, b, Handles


class Plain:
    pass


x = plain()
"""
UNGUARDABLE: Final = """
from pkg.handles import plain


def f(typing, TYPE_CHECKING):
    x = plain()
    return x, typing, TYPE_CHECKING
"""
THIRD_PARTY: Final = """
from pkg.handles import outer


def f():
    x = outer()
    return x
"""
ALIASED: Final = """
from pkg.handles import Plain as P, plain


def f():
    x = plain()
    return x
"""
CHAINED: Final = """
from pkg.handles import boxes, made


def box():
    y = boxes()
    return y


def g():
    return made()


def h():
    x = g()
    return x
"""

SERIES: Final = """
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from pkg.frame import Frame


class Series:
    def to_frame(self) -> "Frame":
        raise ValueError
"""
FRAME: Final = """
from pkg.proto import Xchg


class Frame:
    def exchange(self) -> Xchg:
        raise ValueError

    def shift(self) -> "Frame":
        return self
"""
PROTO: Final = "class Xchg:\n    def rows(self) -> int:\n        return 0\n"
RECEIVERS: Final = """
from pkg.series import Series


def f():
    df = Series().to_frame()
    x = df.exchange()
    y = Series().to_frame().shift()
    z = x.rows()
    return x, y, z
"""
RECEIVERS_FIXED: Final = """
from pkg.series import Series
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pkg.frame import Frame
    from pkg.proto import Xchg


def f():
    df: Frame = Series().to_frame()
    x: Xchg = df.exchange()
    y: Frame = Series().to_frame().shift()
    z: int = x.rows()
    return x, y, z
"""


def _write(path: Path, source: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    return path


def _package(root: Path) -> None:
    _ = _write(root / "pkg" / "__init__.py", "")
    _ = _write(root / "pkg" / "handles.py", HANDLES)
    _ = _write(root / "pkg" / "other.py", OTHER)
    _ = _write(root / "pkg" / "again.py", AGAIN)


@JOBS
@pytest.mark.parametrize("jobs", ["1", "2"])
def test_a_type_the_file_doesnt_import_is_imported_for_type_checking(tmp_path: Path, jobs: str) -> None:
    """A new `if TYPE_CHECKING:` block, spelled as the file imports `typing`; a module body's type quoted.

    Never a generic class without its arguments; a second run has nothing left to fix.
    """
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", USER)
    for _ in range(2):  # the second run changes nothing
        assert cli.main(["--fix", "-q", f"--jobs={jobs}", *_SELECT, str(tmp_path)]) == cli.EXIT_FOUND
        assert user.read_text(encoding=UTF8) == textwrap.dedent(USER_FIXED)


LATE_TYPING: Final = """
from __future__ import annotations

try:
    import socks
except ImportError:
    raise

import typing

from pkg.handles import thing


def f():
    c = thing()
    return c
"""
LATE_TYPING_FIXED: Final = """
from __future__ import annotations
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pkg.other import Thing

try:
    import socks
except ImportError:
    raise

import typing

from pkg.handles import thing


def f():
    c: Thing = thing()
    return c
"""


def test_a_new_block_reads_typing_only_where_its_imported_by_then(tmp_path: Path) -> None:
    """Its `import typing` below a `try:` runs after the block, which imports `TYPE_CHECKING` itself."""
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", LATE_TYPING)
    for _ in range(2):  # the second run changes nothing
        assert cli.main(["--fix", "-q", *_SELECT, str(tmp_path)]) == cli.EXIT_CLEAN
        assert user.read_text(encoding=UTF8) == textwrap.dedent(LATE_TYPING_FIXED)


@pytest.mark.parametrize(("source", "fixed"), [(BLOCK, BLOCK_FIXED), (LATE_BLOCK, LATE_FIXED)])
def test_an_import_joins_the_files_type_checking_block(tmp_path: Path, source: str, fixed: str) -> None:
    """Indented as it is, anywhere; what it has is used, as it's named; nothing's quoted when postponed."""
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", source)
    for _ in range(2):
        assert cli.main(["--fix", "-q", *_SELECT, str(tmp_path)]) == cli.EXIT_CLEAN
        assert user.read_text(encoding=UTF8) == textwrap.dedent(fixed)


def test_a_name_the_file_binds_otherwise_isnt_imported(tmp_path: Path) -> None:
    """Not over a parameter, a class, or the name an import binds; the rest are."""
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", CLASHING)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    imported: project.Imported = crossed.imported(catalog, user)
    assert imported.calls == {"again": "Again", "handle": "Handles[str]"}
    assert imported.guarded == {
        "Again": Guarded(("pkg.again", "Again"), "from pkg.again import Again"),
        "Handles": Guarded(("pkg.handles", "Handles"), "from pkg.handles import Handles"),
    }
    offences: list[Offence] = check_source(
        user.read_text(encoding=UTF8),
        outside=Outside(calls=imported.calls, classes=imported.classes, guarded=imported.guarded),
    )
    assert {o.name: o.fix for o in offences} == {"a": None, "b": "Again"}
    assert not spelling.calls(catalog, user)


@pytest.mark.parametrize(
    ("source", "annotation"),
    [(UNGUARDABLE, None), (THIRD_PARTY, None), (ALIASED, "P")],
)
def test_a_type_is_written_as_the_file_can(tmp_path: Path, source: str, annotation: str | None) -> None:
    """Under the name the file imports it by; not where nothing can be `TYPE_CHECKING`.

    Nor from a module that may not be installed: neither checked nor the standard library's.
    """
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", source)
    imported: project.Imported = crossed.imported(project.index(sorted(tmp_path.rglob(_PY_GLOB))), user)
    offences: list[Offence] = check_source(
        user.read_text(encoding=UTF8),
        outside=Outside(calls=imported.calls, guarded=imported.guarded),
    )
    assert [o.fix for o in offences] == [annotation]


def test_a_name_quoted_inside_a_type_is_read_as_the_name(tmp_path: Path) -> None:
    """Imported for type checking where the file doesn't have it, as an unquoted one is; a value stays one."""
    quoting: str = """
    from typing import Annotated, Literal

    from pkg.other import Thing


    def things() -> list['Thing']:
        return []


    def mode() -> Literal['r']:
        return 'r'


    def odd() -> list['no way']:
        return []


    def odder() -> 'no way':
        return []


    def tagged() -> Annotated[int, 'meta']:
        return 1
    """
    using: str = """
    from typing import Annotated, Literal

    from pkg.quoting import mode, odd, odder, tagged, things
    {}

    def f() -> None:
        a = things()
        b = mode()
        c = odd()
        d = odder()
        e = tagged()
    """
    _package(tmp_path)
    _ = _write(tmp_path / "pkg" / "quoting.py", quoting)
    fixes_by_import: dict[str, list[str | None]] = {}
    extra: str
    for extra in ("", "from pkg.other import Thing"):
        user: Path = _write(tmp_path / "user.py", using.format(extra))
        imported: project.Imported = crossed.imported(project.index(sorted(tmp_path.rglob(_PY_GLOB))), user)
        offences: list[Offence] = check_source(
            user.read_text(encoding=UTF8),
            outside=Outside(calls=imported.calls, guarded=imported.guarded),
        )
        fixes_by_import[extra] = [o.fix for o in offences]
        assert set(imported.guarded) == (set() if extra else {"Thing"})
    # A string that isn't a type stays one; what a name in it means here isn't known, so it isn't written.
    fixed: list[str | None] = ["list[Thing]", "Literal['r']", "list['no way']", "'no way'", None]
    assert fixes_by_import == {"": fixed, "from pkg.other import Thing": fixed}


REBOUND: Final = """
import sys
from typing import List, TypeAlias

MYPY = False
if MYPY:
    Either = List[int]
else:
    Either = List[str]
if sys.version_info >= (3, 10):
    Versioned = list[int]
else:
    Versioned = List[int]
if False:
    Constant = List[int]
elif True:
    Constant = List[str]
else:
    Constant = List[bytes]
try:
    Tried = List[int]
except NameError:
    Tried: TypeAlias = List[str]
Once: TypeAlias = List[int]
"""
ALIASES_USED: Final = """
from typing import List

from pkg.rebound import Constant, Either, Once, Tried, Versioned

Own = List[int]
Own = List[str]


def either() -> Either: ...
def versioned() -> Versioned: ...
def constant() -> Constant: ...
def tried() -> Tried: ...
def once() -> Once: ...
def own() -> Own: ...
"""


def test_an_alias_assigned_twice_isnt_written_in_another_file(tmp_path: Path) -> None:
    """A name two arms of an `if` assign is a variable to a type checker, unless it decides the `if`."""
    _package(tmp_path)
    _ = _write(tmp_path / "pkg" / "rebound.py", REBOUND)
    _ = _write(tmp_path / "pkg" / "aliased.py", ALIASES_USED)
    calling: str = (
        "from pkg.aliased import constant, either, once, own, tried, versioned\n\n"
        "RESULTS = [constant(), either(), once(), own(), tried(), versioned()]\n"
    )
    user: Path = _write(tmp_path / "user.py", calling)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert catalog.modules["pkg.rebound"].rebound == {"Either", "Tried"}
    assert set(catalog.modules["pkg.rebound"].aliases) == {"Versioned", "Constant", "Once"}
    assert catalog.modules["pkg.aliased"].rebound == {"Own"}
    guarded: dict[str, Guarded] = {}
    assert spelling.calls(catalog, user, guarded) == {
        "constant": "Constant",
        "once": "Once",
        "versioned": "Versioned",
    }


def test_a_guarded_type_passes_through_an_unannotated_function(tmp_path: Path) -> None:
    """A file's own function returning another's guarded type types its calls in a third, in one run.

    Never another file's generic class, bare.
    """
    _package(tmp_path)
    _ = _write(tmp_path / "pkg" / "chain.py", CHAINED)
    _ = _write(tmp_path / "use.py", "from pkg.chain import g\n\ndef k():\n    y = g()\n    return y\n")
    assert cli.main(["--fix", "-q", "--unsafe-fixes", "--select=LVA001", str(tmp_path)]) == cli.EXIT_FOUND
    assert _TYPED.format("y") in (tmp_path / "use.py").read_text(encoding=UTF8)
    assert _TYPED.format("x") in (tmp_path / "pkg" / "chain.py").read_text(encoding=UTF8)
    assert _UNTYPED in (tmp_path / "pkg" / "chain.py").read_text(encoding=UTF8)  # generic: bare


def test_a_guarded_types_methods_are_known_in_the_same_run(tmp_path: Path) -> None:
    """A receiver typed through an import the fix adds has its methods; a second run changes nothing."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("series", SERIES), ("frame", FRAME), ("proto", PROTO)):
        _ = _write(tmp_path / "pkg" / f"{name}.py", source)
    user: Path = _write(tmp_path / "user.py", RECEIVERS)
    assert cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", *_SELECT, str(tmp_path)]) == cli.EXIT_CLEAN
    assert user.read_text(encoding=UTF8) == textwrap.dedent(RECEIVERS_FIXED)
    assert cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", *_SELECT, str(tmp_path)]) == cli.EXIT_CLEAN
    assert user.read_text(encoding=UTF8) == textwrap.dedent(RECEIVERS_FIXED)


def test_another_files_generic_class_is_known_as_the_file_spells_it(tmp_path: Path) -> None:
    """For `--fix` never to write it bare, however it's imported."""
    _package(tmp_path)
    _ = _write(tmp_path / "pkg" / "__init__.py", "from .handles import Handles\n")
    user: Path = _write(
        tmp_path / "user.py",
        "from pkg.handles import Handles as H, Plain\nimport pkg.handles\n",
    )
    imported: project.Imported = crossed.imported(project.index(sorted(tmp_path.rglob(_PY_GLOB))), user)
    assert imported.generics == {"H", "pkg.handles.Handles", "pkg.Handles"}  # the package's re-export too


def test_a_guarded_import_is_a_replacement_too(tmp_path: Path) -> None:
    """SARIF's and rdjson's edits carry the block, as `apply` writes it."""
    _package(tmp_path)
    user: Path = _write(tmp_path / "user.py", "from pkg.handles import plain\n\ndef f():\n    x = plain()\n")
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    imported: project.Imported = crossed.imported(catalog, user)
    text: list[str] = user.read_text(encoding=UTF8).splitlines(keepends=True)
    offences: list[Offence] = check_source(
        "".join(text),
        outside=Outside(calls=imported.calls, guarded=imported.guarded),
    )
    assert [edit.text for edit in fixes.replacements(text, offences[0])] == [
        ": Plain",
        "from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    from pkg.handles import Plain\n",
    ]


RANGES: Final = {
    "pkg/__init__.py": "",
    "pkg/structures/__init__.py": "from .range import Range as Range\n",
    "pkg/structures/range.py": """
        class Range:
            def span(self, length: int) -> tuple[int, int]:
                return (0, length)
    """,
    "pkg/http.py": """
        from . import structures as ds


        def parse(value: str) -> ds.Range:
            return ds.Range()
    """,
}
SPANNED: Final = """
from .http import parse


def spanned(value: str) -> int:
    found = parse(value)
    span = found.span(3)
    return span[0]
"""
STUDIES: Final = {
    "pkg/__init__.py": "from pkg.study import Study as Study\n",
    "pkg/trial.py": "class Trial:\n    number: int = 0\n",
    "pkg/study.py": """
        from pkg.trial import Trial


        class Study:
            def ask(self) -> Trial:
                return Trial()
    """,
}
ASKED: Final = """
import pkg


def asked(study: "pkg.Study") -> int:
    trial = study.ask()
    return trial.number
"""


@pytest.mark.parametrize(
    ("files", "source", "fixed"),
    [
        # A class the package the fix imports re-exports, which nothing in the file names yet.
        (RANGES, SPANNED, "    span: tuple[int, int] = found.span(3)\n"),
        # One only a quoted annotation names.
        (STUDIES, ASKED, "    trial: Trial = study.ask()\n"),
    ],
)
def test_a_reexported_class_has_its_methods_in_the_same_run(
    tmp_path: Path,
    files: dict[str, str],
    source: str,
    fixed: str,
) -> None:
    """A second run has nothing left to fix."""
    name: str
    text: str
    for name, text in files.items():
        _ = _write(tmp_path / name, text)
    path: Path = _write(tmp_path / "pkg" / "user.py", source)
    assert cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", *_SELECT, str(tmp_path)]) == cli.EXIT_CLEAN
    assert fixed in path.read_text(encoding=UTF8)


_VALUE_CALLED: Final = '    a = F("x")\n    b: Real = Real()\n'


def test_a_name_another_file_binds_by_assignment_constructs_nothing(tmp_path: Path) -> None:
    """`F = other.Expression` there is a value, however it's capitalised: a call of it isn't taken for one."""
    _ = _write(tmp_path / "pkg" / "__init__.py", "")
    _ = _write(
        tmp_path / "pkg" / "utils.py",
        "import other\n\nF = other.Expression\n\n\nclass Real:\n    pass\n",
    )
    user: Path = _write(
        tmp_path / "pkg" / "user.py",
        'from pkg.utils import F, Real\n\n\ndef f() -> None:\n    a = F("x")\n    b = Real()\n',
    )
    _ = cli.main(["--fix", "-q", "--unsafe-fixes", "--jobs=1", *_SELECT, str(tmp_path)])
    assert user.read_text(encoding=UTF8).endswith(_VALUE_CALLED)


_OWN: Final = """
from typing import TYPE_CHECKING

from pkg.other import Thing

if TYPE_CHECKING or Thing:
    from pkg import other as kinds
else:
    from pkg import older as kinds


class _Plan:
    pass


def plans() -> dict[str, _Plan]:
    return {}


def kind() -> kinds.Kind:
    raise ValueError


def thing() -> Thing:
    return Thing()
"""
_OWN_USER: Final = """
from pkg.own import kind, plans, thing


def f() -> None:
    a = plans()
    b = kind()
    c = thing()
"""
_OWN_FIXED: Final = """
from pkg.own import kind, plans, thing
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pkg.other import Thing


def f() -> None:
    a = plans()
    b = kind()
    c: Thing = thing()
"""


def test_a_name_another_file_keeps_to_itself_or_imports_two_ways_isnt_imported(tmp_path: Path) -> None:
    """Neither its private class, nor what one import or another binds under an `if`: no fix names them."""
    _ = _write(tmp_path / "pkg" / "__init__.py", "")
    _ = _write(tmp_path / "pkg" / "other.py", OTHER)
    _ = _write(tmp_path / "pkg" / "older.py", OTHER)
    _ = _write(tmp_path / "pkg" / "own.py", _OWN)
    user: Path = _write(tmp_path / "pkg" / "user.py", _OWN_USER)
    for _ in range(2):
        _ = cli.main(["--fix", "-q", "--jobs=1", "--select=LVA001", str(tmp_path)])
        assert user.read_text(encoding=UTF8) == textwrap.dedent(_OWN_FIXED)


OVERLOADED_FRAME: Final = """
from __future__ import annotations

from typing import Literal, overload


class Frame:
    def __init__(self, data: list[int] | None = None) -> None:
        self.data = data

    @overload
    def set_index(self, key: str, *, inplace: Literal[False] = ...) -> Frame: ...
    @overload
    def set_index(self, key: str, *, inplace: Literal[True]) -> None: ...
    def set_index(self, key: str, *, inplace: bool = False) -> Frame | None:
        return None if inplace else self

    def explode(self, column: str) -> Frame:
        return self
"""
FRAMED: Final = """
import frames as pd


def use():
    df = pd.Frame([1]).set_index("C")
    result = df.explode("B")
    print(result)
    df = pd.Frame([2])
    return df
"""
FRAMED_FIXED: Final = """
import frames as pd
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from frames.core.frame import Frame


def use():
    df: Frame = pd.Frame([1]).set_index("C")
    result: Frame = df.explode("B")
    print(result)
    df = pd.Frame([2])
    return df
"""


def test_a_class_an_import_names_is_the_one_its_package_re_exports(tmp_path: Path) -> None:
    """`Frame`, imported for an overload's return, is `pd.Frame`; its methods type what's read of it at once.

    A second run has nothing left to fix.
    """
    _ = _write(tmp_path / "frames" / "__init__.py", "from frames.core.frame import Frame\n")
    _ = _write(tmp_path / "frames" / "core" / "__init__.py", "")
    _ = _write(tmp_path / "frames" / "core" / "frame.py", OVERLOADED_FRAME)
    user: Path = _write(tmp_path / "user.py", FRAMED)
    for _ in range(2):
        _ = cli.main(["--fix", "--unsafe-fixes", "-q", *_SELECT, str(tmp_path)])
        assert user.read_text(encoding=UTF8) == textwrap.dedent(FRAMED_FIXED)


def test_a_class_a_package_takes_by_a_star_import_is_the_one_it_names(tmp_path: Path) -> None:
    """`pkg.Model`, which `pkg` imports for type checking by `from .models import *`, is `pkg.models.Model`.

    So a function declaring it returns one, spelled through `pkg`, types a call in a file importing it
    from `pkg.models`. Not a name with a leading underscore, which no star import takes.
    """
    _ = _write(
        tmp_path / "pkg" / "__init__.py",
        """
        from typing import TYPE_CHECKING

        if TYPE_CHECKING:
            from .other import *
            from .models import *
        """,
    )
    _ = _write(tmp_path / "pkg" / "other.py", "class Other:\n    pass\n")
    _ = _write(tmp_path / "pkg" / "models.py", "class Model:\n    pass\n\n\nclass _Hidden:\n    pass\n")
    _ = _write(
        tmp_path / "pkg" / "utils.py",
        """
        from typing import TYPE_CHECKING

        if TYPE_CHECKING:
            from pkg import Model, _Hidden


        def make() -> type['Model']:
            from pkg.models import Model

            return Model


        def hidden() -> type['_Hidden']:
            from pkg.models import _Hidden

            return _Hidden
        """,
    )
    use: Path = _write(
        tmp_path / "pkg" / "use.py",
        """
        from typing import TYPE_CHECKING

        from .utils import hidden, make

        if TYPE_CHECKING:
            from .models import Model, _Hidden


        def f() -> None:
            m = make()
            h = hidden()
        """,
    )
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert spelling.calls(catalog, use, {}) == {"make": "type[Model]"}


SOCKETS: Final = {
    "pkg/__init__.py": (
        "from pkg._sock import Listener as Listener\nfrom pkg._open import open_listeners as open_listeners\n"
    ),
    "pkg/_sock.py": """
        class Stream:
            pass


        class Listener:
            async def accept(self) -> Stream:
                return Stream()
    """,
    "pkg/_open.py": """
        import pkg
        from pkg._sock import Listener


        async def open_listeners() -> list[Listener]:
            return [Listener()]


        async def reexported() -> list[pkg.Listener]:
            return [Listener()]
    """,
}
SERVING: Final = """
import pkg
from pkg import open_listeners
from pkg._open import reexported


async def serve():
    listeners = await open_listeners()
    listener = listeners[0]
    s1 = await listener.accept()
    others = await reexported()
    other = others[0]
    s2 = await other.accept()
    return s1, s2
"""


SERVED: Final = ("    s1: Stream = await listener.accept()\n", "    s2: Stream = await other.accept()\n")


def test_a_receiver_typed_by_an_awaited_call_has_its_methods_in_the_same_pass(tmp_path: Path) -> None:
    """Its class imported for type checking by that fix, or spelled through a module that re-exports it."""
    name: str
    source: str
    for name, source in SOCKETS.items():
        _ = _write(tmp_path / name, source)
    user: Path = _write(tmp_path / "serving.py", SERVING)
    assert (
        cli.main(["--fix", "-q", "--jobs=1", "--select=LVA001", str(user), str(tmp_path / "pkg")])
        == cli.EXIT_CLEAN
    )
    fixed: str = user.read_text(encoding=UTF8)
    assert all(line in fixed for line in SERVED), fixed


# A class reached through an overload, whose method returns another class the file doesn't name.
PLOTS: Final = {
    "plot/__init__.py": "",
    "plot/lines.py": """
        class Line:
            def data(self) -> bytes:
                return b""
    """,
    "plot/axes.py": """
        from plot.lines import Line


        class Axes:
            def plot(self) -> list[Line]:
                return [Line()]
    """,
    "plot/pyplot.py": """
        from typing import overload

        from plot.axes import Axes


        @overload
        def subplots(count: int) -> list[Axes]: ...
        @overload
        def subplots() -> Axes: ...
        def subplots(count: int | None = None) -> Axes | list[Axes]:
            return Axes() if count is None else [Axes()] * count
    """,
}
PLOTTING: Final = """
from plot import pyplot as plt


def run() -> None:
    ax = plt.subplots()
    lines = ax.plot()
    for line in lines:
        data = line.data()
"""
PLOTTED: Final = """
from plot import pyplot as plt
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from plot.axes import Axes
    from plot.lines import Line


def run() -> None:
    ax: Axes = plt.subplots()
    lines: list[Line] = ax.plot()
    line: Line
    for line in lines:
        data: bytes = line.data()
"""


def test_a_receiver_typed_by_an_overload_has_its_methods_types_imported_in_the_same_pass(
    tmp_path: Path,
) -> None:
    """What its method returns is imported for type checking too, and is a receiver's class in turn."""
    name: str
    source: str
    for name, source in PLOTS.items():
        _ = _write(tmp_path / name, source)
    user: Path = _write(tmp_path / "plotting.py", PLOTTING)
    assert cli.main(["--fix", "-q", "--jobs=1", str(user), str(tmp_path / "plot")]) == cli.EXIT_CLEAN
    assert user.read_text(encoding=UTF8) == textwrap.dedent(PLOTTED)
