"""Cross-module `--fix` for a class another file re-exports, star-imports or a call returns.

Its methods are known, and the types they return imported for type checking, in the same run.
"""

import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter.cli import command as cli
from constricter.fix.index import project, spelling
from constricter.source.words import UTF8

_PY_GLOB: Final = "*.py"
_OTHER: Final = "class Thing:\n    pass\n"
_SELECT: Final = ("--all-scopes", "--select=LVA001,LVA004")


def _write(path: Path, source: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    return path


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
    _ = _write(tmp_path / "pkg" / "other.py", _OTHER)
    _ = _write(tmp_path / "pkg" / "older.py", _OTHER)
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
