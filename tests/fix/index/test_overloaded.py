"""`--fix` for calls to a checked file's function defined with `@overload`, where the arguments decide."""

import textwrap
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

from constricter.cli import command as cli
from constricter.fix.core.signatures import GENERIC_BINDS, GENERIC_BOUNDS
from constricter.fix.index import own_methods, project
from constricter.fix.index.stubs import stubbed
from constricter.source.words import UTF8

if TYPE_CHECKING:
    from constricter.fix.core.signatures import Accepts

_PY_GLOB: Final = "*.py"

FRAME: Final = """
from typing import Generic, Literal, TypeVar, overload

from pkg.kinds import Alias, Imported

T = TypeVar("T")


class Frame: ...


class Series: ...


class Box(Generic[T]): ...


@overload
def concat(objs: list[Frame], axis: int = ...) -> Frame: ...
@overload
def concat(objs: list[Series], axis: int = ...) -> Series: ...
def concat(objs, axis=0):
    return objs[0]


@overload
def load(path: str, *, raw: Literal[True]) -> bytes: ...
@overload
def load(path: str, *, raw: Literal[False] = ...) -> str: ...
def load(path, *, raw=False):
    return ""


@overload
def make(kind: Literal["f"]) -> Frame: ...
@overload
def make(kind: Literal["s"]) -> Series: ...
def make(kind):
    return Frame()


@overload
def wrap(x: int) -> Imported: ...
@overload
def wrap(x: str) -> str: ...
def wrap(x):
    return x


@overload
def named(x: int) -> Alias: ...
@overload
def named(x: str) -> str: ...
def named(x):
    return x


@overload
def boxed(x: int) -> Box[int]: ...
@overload
def boxed(x: str) -> Box: ...
def boxed(x):
    return Box()


@overload
def bare(x: int): ...
@overload
def bare(x: str) -> str: ...
def bare(x):
    return x


def own() -> None:
    k = load("p")
"""
KINDS: Final = """
from typing import TypeVar

Imported = TypeVar("Imported")
Alias = int | str
"""
USE: Final = """
from pkg.frame import Frame, Series, bare, boxed, concat, load, make, named, wrap


def use(frames: list[Frame], other, flag: bool) -> None:
    a = concat(frames)
    b = concat(other)
    c = load("p")
    d = load("p", raw=True)
    e = load("p", raw=flag)
    f = make("f")
    g = wrap("x")
    h = named(1)
    i = boxed(1)
    j = bare("x")
"""
FIXED: Final = (
    "    a: Frame = concat(frames)\n",  # by the checked files' classes its elements are
    "    b = concat(other)\n",
    "    c: str = load(",
    "    d: bytes = load(",
    "    e = load(",  # a `bool` that isn't a literal: either overload
    "    f: Frame = make(",
    "    g = wrap(",  # an overload returns a type variable: none of them is taken
    "    h: Alias = named(",
    "    i = boxed(",  # a generic class without its arguments
    "    j = bare(",  # an overload declares no return
)
OWN: Final = "    k: str = load("
PLAIN: Final = "from pkg.frame import make\n\n\ndef use() -> None:\n    made = make('s')\n"
PLAIN_FIXED: Final = (
    "if TYPE_CHECKING:\n    from pkg.frame import Series\n",
    "    made: Series = make('s')\n",
)


def _write(root: Path, name: str, source: str) -> Path:
    path: Path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")
    return path


def _project(root: Path) -> Path:
    _ = _write(root, "pkg/__init__.py", "")
    _ = _write(root, "pkg/kinds.py", KINDS)
    _ = _write(root, "pkg/frame.py", FRAME)
    return _write(root, "pkg/use.py", USE)


def test_a_call_its_arguments_decide_is_typed(tmp_path: Path) -> None:
    """By the overload they match, in the file defining it and in one importing it: certain fixes."""
    use: Path = _project(tmp_path)
    _ = cli.main(["--fix", "-q", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in FIXED), fixed
    assert OWN in (tmp_path / "pkg" / "frame.py").read_text(encoding=UTF8)


def test_a_class_the_file_doesnt_import_is_imported_for_type_checking(tmp_path: Path) -> None:
    """As another file's declared return is."""
    _ = _project(tmp_path)
    plain: Path = _write(tmp_path, "pkg/plain.py", PLAIN)
    _ = cli.main(["--fix", "-q", str(tmp_path)])
    fixed: str = plain.read_text(encoding=UTF8)
    assert all(part in fixed for part in PLAIN_FIXED), fixed


def test_without_imports_to_record_the_signatures_are_read_all_the_same(tmp_path: Path) -> None:
    """Asked without a record of the file's imports for type checking, as its tests do."""
    use: Path = _project(tmp_path)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert stubbed.overloaded(catalog, use).keys() == {"concat", "load", "make", "named"}


CLASHING_LIBRARY: Final = """
import types
from typing import overload


@overload
def optional(name: str, errors: str) -> types.ModuleType | None: ...
@overload
def optional(name: str) -> types.ModuleType: ...
def optional(name, errors="raise"):
    return None
"""
CLASHING_USE: Final = """
from pkg.optional import optional


def table() -> None:
    types: list[int] = [1]


def count() -> None:
    found = optional("x", errors="ignore")
"""


def test_an_overloads_return_the_file_cant_import_is_no_fix(tmp_path: Path) -> None:
    """`types` is the file's own local: `types.ModuleType` can't be imported there, nor written."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/optional.py", CLASHING_LIBRARY)
    use: Path = _write(tmp_path, "pkg/use.py", CLASHING_USE)
    _ = cli.main(["--fix", "-q", str(tmp_path)])
    assert use.read_text(encoding=UTF8) == textwrap.dedent(CLASHING_USE)


SHAPES: Final = """
from typing import Protocol, Self, TypeAlias, TypeVar, overload

from pkg.keys import Key

Number = TypeVar("Number", int, float)
Rebound: TypeAlias = str
Rebound = bytes


class Sized(Protocol):
    def __len__(self) -> int: ...


@overload
def pick(key: Key) -> int: ...
@overload
def pick(key: int) -> str: ...
def pick(key):
    return key


@overload
def sized(x: Sized) -> int: ...
@overload
def sized(x: int) -> str: ...
def sized(x):
    return x


@overload
def numeric(x: Number) -> bytes: ...
@overload
def numeric(x: str) -> bool: ...
def numeric(x):
    return x


@overload
def twice(x: Rebound) -> int: ...
@overload
def twice(x: int) -> str: ...
def twice(x):
    return x


class Frame:
    @overload
    def get(self, key: str) -> int: ...
    @overload
    def get(self, key: int) -> "Frame": ...
    def get(self, key):
        return key

    @overload
    def me(self, key: str) -> Self: ...
    @overload
    def me(self, key: int) -> int: ...
    def me(self, key):
        return self

    @overload
    def typed(self: "Frame", key: str) -> int: ...
    @overload
    def typed(self, key: int) -> str: ...
    def typed(self, key):
        return key

    @overload
    def odd(self, key: str): ...
    @overload
    def odd(self, key: int) -> int: ...
    def odd(self, key):
        return key

    @overload
    @staticmethod
    def bare() -> int: ...
    @overload
    @staticmethod
    def bare(key: int) -> str: ...
    @staticmethod
    def bare(key=0):
        return key


class Sub(Frame):
    pass


class Twice:
    pass


class Twice:
    @overload
    def get(self, key: str) -> int: ...
    @overload
    def get(self, key: int) -> str: ...
    def get(self, key):
        return key


def own(frame: Frame, sub: Sub, twice: Twice) -> None:
    held = frame.get("k")
    under = sub.get("k")
    same = sub.get(1)
    again = twice.get("k")
"""
KEYS: Final = "from typing import TypeAlias\n\nKey: TypeAlias = str | bytes\n"
CALLING: Final = """
import pkg.shapes
from pkg import shapes
from pkg.shapes import Frame


def use(frame: Frame, names: list[str], other: shapes.Frame) -> None:
    a = shapes.pick("a")
    b = shapes.pick(1)
    c = shapes.sized(names)
    d = shapes.sized(1)
    e = shapes.numeric(1.5)
    f = shapes.numeric("a")
    g = pkg.shapes.pick(b"a")
    h = shapes.twice(1)
    i = frame.get("k")
    j = frame.get(1)
    k = other.get(1)
    m = frame.me(1)
    n = frame.bare(1)
    o = frame.missing(1)
    p = frame.odd(1)
    q = frame.typed(1)
"""
CALLED: Final = (
    "    a: int = shapes.pick(",  # called through its module, imported from its package
    "    b: str = shapes.pick(",  # an alias another file declares: not what it stands for
    "    c: int = shapes.sized(",  # a protocol, by its members
    "    d: str = shapes.sized(",
    "    e: bytes = shapes.numeric(",  # a type variable's constraints
    "    f: bool = shapes.numeric(",
    "    g: int = pkg.shapes.pick(",
    "    h = shapes.twice(",  # a name bound twice is no alias
    "    i: int = frame.get(",  # a method's overloads, on a receiver typed as its class
    "    j: Frame = frame.get(",
    "    k: Frame = other.get(",
    "    m = frame.me(",  # an overload returns `Self`: none of them is taken
    "    n = frame.bare(",
    "    o = frame.missing(",
    "    p = frame.odd(",  # an overload declares no return
    "    q = frame.typed(",  # or its `self`
)
OWN_METHODS: Final = (
    "    held: int = frame.get(",
    "    under: int = sub.get(",  # its base's
    "    same = sub.get(",  # the base itself: its `Self`, maybe
    "    again = twice.get(",  # a class defined twice
)


def test_an_overload_is_matched_through_what_checked_files_declare(tmp_path: Path) -> None:
    """A parameter's alias, protocol or type variable; a method's overloads; a function through its module."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/keys.py", KEYS)
    shapes: Path = _write(tmp_path, "pkg/shapes.py", SHAPES)
    calling: Path = _write(tmp_path, "pkg/calling.py", CALLING)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    found: set[str] = set(own_methods.overloaded(catalog, calling, {}))
    assert found == {
        "Frame.get",
        "shapes.Frame.get",
        "pkg.shapes.Frame.get",
        "shapes.Sub.get",  # its base's
        "pkg.shapes.Sub.get",
    }
    assert set(own_methods.overloaded(catalog._replace(memo=None), calling, {})) == found  # an index by hand
    assert not own_methods.overloaded(catalog, tmp_path / "missing.py", {})
    assert catalog.modules["pkg.keys"].reads("Key")
    assert not catalog.modules["pkg.keys"].reads("TypeAlias")
    assert catalog.modules["pkg.calling"].kinds is None
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = calling.read_text(encoding=UTF8)
    assert all(line in fixed for line in CALLED), fixed
    fixed = shapes.read_text(encoding=UTF8)
    assert all(line in fixed for line in OWN_METHODS), fixed


VIEWED: Final = """
from typing import overload


class Array: ...


class Scalar:
    @overload
    def view(self, type: type[Array] = ...) -> "Scalar": ...
    @overload
    def view(self, dtype: str, type: type[Array] = ...) -> int: ...
    def view(self, *args, **kwargs):
        return self


def use(scalar: Scalar) -> None:
    viewed = scalar.view("i8")
    same = scalar.view()
"""

VIEWED_FIXED: Final = ("    viewed: int = scalar.view(", "    same: Scalar = scalar.view()")


def test_a_parameter_declared_alike_at_another_place_tells_the_overloads_apart(tmp_path: Path) -> None:
    """As numpy's `view`: `type` first in one overload, second in the other; `view("i8")` is the other's."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    viewed: Path = _write(tmp_path, "pkg/scalars.py", VIEWED)
    _ = cli.main(["--fix", "-q", str(tmp_path)])
    fixed: str = viewed.read_text(encoding=UTF8)
    assert all(line in fixed for line in VIEWED_FIXED), fixed


KINDED: Final = """
import functools
from typing import Type, TypeVar, overload

T = TypeVar("T")
W = TypeVar("W", bound="Widget")


class Widget: ...


class Static(Widget): ...


def query_one(selector: str, kind: type[T]) -> T:
    return kind()


def either(kind: type[T] | None = None) -> T:
    return kind()


def old(kind: Type[W]) -> W:
    return kind()


@functools.cache
def cached(kind: type[T]) -> T:
    return kind()


def again(kind: type[T]) -> T:
    return kind()


def again(kind):
    return kind()


@overload
def query(selector: str) -> Widget: ...
@overload
def query(selector: type[W]) -> W: ...
def query(selector):
    return Widget()


class Node:
    def query_one(self, selector: str, kind: type[T]) -> T:
        return kind()
"""
KINDED_USE: Final = """
import collections

from pkg.widgets import Node, Static, again, cached, either, old, query, query_one


def use(node: Node, kind) -> None:
    mine = query_one("#x", Static)
    builtin = query_one("#x", int)
    keyword = query_one("#x", kind=Static)
    optional = either(Static)
    typed = old(Static)
    method = node.query_one("#x", Static)
    by_text = query("#x")
    by_class = query(Static)
    generic = query_one("#x", collections.OrderedDict)
    unknown = query_one("#x", kind)
    outside = old(int)
    decorated = cached(Static)
    redefined = again(Static)
"""
KINDED_IMPORTED: Final = "Widget"
KINDED_FIXED: Final = (
    "    mine: Static = query_one(",
    "    builtin: int = query_one(",
    "    keyword: Static = query_one(",
    "    optional: Static = either(",
    "    typed: Static = old(",
    "    method: Static = node.query_one(",
    "    by_text: Widget = query(",  # an overload binding a type variable no longer refuses them all
    "    by_class: Static = query(",
    "    generic = query_one(",  # a generic class without its arguments
    "    unknown = query_one(",
    "    outside = old(",  # a builtin outside the type variable's bound
    "    decorated = cached(",
    "    redefined = again(",  # its last definition declares nothing
)


def test_a_class_passed_for_a_type_variable_types_the_call(tmp_path: Path) -> None:
    """`kind: type[T]) -> T` returns the class passed, as the call writes it: certain fixes."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/widgets.py", KINDED)
    use: Path = _write(tmp_path, "pkg/use.py", KINDED_USE)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    assert catalog.modules["pkg.widgets"].overloads.keys() == {
        "Node.query_one",
        "either",
        "old",
        "query",
        "query_one",
    }
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in KINDED_FIXED), fixed
    assert KINDED_IMPORTED in fixed.split("def use", 1)[0], fixed  # imported for `by_text`


_CONCRETE_KIND: Final = """
class Base:
    pass


def get_backend(engine: str | type[Base]) -> Base:
    return Base()


class Holder:
    def backend(self, engine: str | type[Base]) -> Base:
        return Base()
"""
_CONCRETE_USE: Final = """
from pkg.kinds import Holder, get_backend


def use(holder: Holder, engine):
    guessed = str(engine)
    backend = get_backend(guessed)
    held = holder.backend(guessed)
"""
_CONCRETE_FIXED: Final = ("    backend: Base = get_backend(", "    held: Base = holder.backend(")


def test_a_type_of_a_concrete_class_leaves_the_declared_return(tmp_path: Path) -> None:
    """`engine: str | type[Base]) -> Base` binds nothing: certain whatever its argument, as without `type`."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/kinds.py", _CONCRETE_KIND)
    use: Path = _write(tmp_path, "pkg/use.py", _CONCRETE_USE)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in _CONCRETE_FIXED), fixed


_BARE: Final = """
from typing import TypeVar

from pkg.variables import Kind

T = TypeVar("T")


class Holder:
    def unwrap(self, value: T) -> T:
        return value


def keep(value: Kind) -> Kind:
    return value


def first(values: list[T]) -> T:
    return values[0]


def wrap(value: T) -> list[T]:
    return [value]


def pair(values: list[T]) -> tuple[T, T]:
    return values[0], values[0]
"""
_BARE_USE: Final = """
from pkg.bare import Holder, first, keep, pair, wrap


def use(holder: Holder, loose) -> None:
    number = holder.unwrap(3)
    kept = keep("a")
    listed = first(["a"])
    unknown = keep(loose)
    wrapped = wrap(1)
    paired = pair(["a"])
"""
_BARE_FIXED: Final = (
    "    number: int = holder.unwrap(",
    "    kept: str = keep(",
    "    listed: str = first(",
    "    unknown = keep(",
    "    wrapped: list[int] = wrap(",
    "    paired: tuple[str, str] = pair(",
)


def test_a_type_variable_a_parameter_is_alone_binds_its_argument(tmp_path: Path) -> None:
    """`unwrap(value: T) -> T` is what its call passes; `first(values: list[T])` and `-> list[T]` too."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/variables.py", _VARIABLES)
    _ = _write(tmp_path, "pkg/bare.py", _BARE)
    use: Path = _write(tmp_path, "pkg/use.py", _BARE_USE)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in _BARE_FIXED), fixed


_KINDS: Final = """
from typing import Generic, ParamSpec, TypeVar

T = TypeVar("T")
S = TypeVar("S", str, bytes)
B = TypeVar("B", bound=int)
P = ParamSpec("P")


class Hook(Generic[P]):
    pass


def plain(values: list[T]) -> T:
    return values[0]


def constrained(values: list[S]) -> S:
    return values[0]


def bounded(values: list[B]) -> B:
    return values[0]


def spec(hook: Hook[P], value: T) -> T:
    return value


def maybe(values: list[T | None]) -> T:
    return values[0]
"""


_LISTED: Final = "builtins.list[T]"  # `list[T]` as a pattern


def test_a_parameter_naming_a_type_variable_in_a_generic_class_is_read_as_a_pattern(tmp_path: Path) -> None:
    """A bounded one's bound with it; none for a constrained one, a `ParamSpec`, or a union's member."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/kinds.py", _KINDS)
    catalog: project.Index = project.index(sorted(tmp_path.rglob(_PY_GLOB)))
    module: project.Module = catalog.modules["pkg.kinds"]
    taken: dict[str, Accepts] = {
        name: cast("Accepts", stubbed.read_signatures(catalog.modules, module, name)[0].params[0][3])
        for name in ("plain", "constrained", "bounded", "spec", "maybe")
    }
    assert taken["plain"].get(GENERIC_BINDS) == _LISTED
    assert GENERIC_BOUNDS not in taken["plain"]
    assert taken["bounded"].get(GENERIC_BOUNDS) == {"B": "builtins.int"}
    assert GENERIC_BINDS not in taken["constrained"]
    assert GENERIC_BINDS not in taken["spec"]
    assert GENERIC_BINDS not in taken["maybe"]


_VARIABLES: Final = """
from typing import TypeVar

Kind = TypeVar("Kind")
Guarded = TypeVar("Guarded")
Other = TypeVar("Other")
"""
_IMPORTED_VARIABLE: Final = """
from typing import TYPE_CHECKING, overload

from pkg.variables import Kind, Other

if TYPE_CHECKING:
    from pkg.variables import Guarded


class Widget:
    pass


def one(kind: type[Kind]) -> Kind:
    return kind()


def guarded(kind: "type[Guarded]") -> "Guarded":
    return kind()


def wrong(kind: type[Kind]) -> Other:
    return kind()


@overload
def query(selector: str) -> Widget: ...
@overload
def query(selector: type[Kind]) -> Kind: ...
def query(selector):
    return Widget()


@overload
def flagged(selector: str, flag=...) -> Widget: ...
@overload
def flagged(selector: type[Kind], flag=...) -> Kind: ...
def flagged(selector, flag=None):
    return Widget()
"""
_IMPORTED_USE: Final = """
from pkg.widgets import Widget, flagged, guarded, one, query, wrong


class Static(Widget):
    pass


def use() -> None:
    single = one(Static)
    deferred = guarded(Static)
    other = wrong(Static)
    by_class = query(Static)
    by_text = query("#x")
    unannotated = flagged(Static)
"""
_IMPORTED_FIXED: Final = (
    "    single: Static = one(",
    "    other = wrong(",
    "    by_class: Static = query(",
    "    by_text: Widget = query(",
    "    unannotated: Static = flagged(",
)


def test_a_type_variable_another_module_defines_binds_the_class_passed(tmp_path: Path) -> None:
    """As the module's own does; followed under `TYPE_CHECKING` too; one no parameter binds types nothing."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/variables.py", _VARIABLES)
    _ = _write(tmp_path, "pkg/widgets.py", _IMPORTED_VARIABLE)
    use: Path = _write(tmp_path, "pkg/use.py", _IMPORTED_USE)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in _IMPORTED_FIXED), fixed


_INHERITED_KIND: Final = """
from typing import TYPE_CHECKING, TypeVar, overload

T = TypeVar("T")


class Node:
    def query_one(self, selector: str, kind: type[T]) -> T:
        return kind()

    if TYPE_CHECKING:
        @overload
        def checked(self, selector: str) -> int: ...
        @overload
        def checked(self, selector: type[T]) -> T: ...

    def checked(self, selector):
        return selector


class Mid(Node):
    pass


class Replaced(Node):
    def query_one(self, selector, kind):
        return kind


class Unfollowed(UNKNOWN, Node):
    pass
"""
_INHERITED_USE: Final = """
from pkg.nodes import Mid, Node, Replaced, Unfollowed


class Leaf(Mid):
    def own(self) -> None:
        mine = self.query_one("#x", int)


def use(mid: Mid, replaced: Replaced, unfollowed: Unfollowed, leaf: Leaf) -> None:
    inherited = mid.query_one("#x", int)
    hidden = replaced.query_one("#x", int)
    past = unfollowed.query_one("#x", int)
    deeper = leaf.query_one("#x", str)
    by_class = mid.checked(str)
    by_text = leaf.checked("#x")
"""
_INHERITED_FIXED: Final = (
    "        mine: int = self.query_one(",
    "    inherited: int = mid.query_one(",
    "    hidden = replaced.query_one(",
    "    past = unfollowed.query_one(",
    "    deeper: str = leaf.query_one(",
    "    by_class: str = mid.checked(",  # under `if TYPE_CHECKING:`
    "    by_text: int = leaf.checked(",
)


def test_a_subclass_takes_its_base_s_method_bound_by_the_class_passed(tmp_path: Path) -> None:
    """Through the checked files' bases, but past no class that binds the name or base it can't follow."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/nodes.py", _INHERITED_KIND)
    use: Path = _write(tmp_path, "pkg/use.py", _INHERITED_USE)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    fixed: str = use.read_text(encoding=UTF8)
    assert all(line in fixed for line in _INHERITED_FIXED), fixed


_SHARED_KEYWORDS: Final = """
from typing import TYPE_CHECKING, Generic, Literal, TypedDict, Unpack, overload

if TYPE_CHECKING:
    from pkg.labels import Label
    from pkg.variables import Kind


class Frame:
    pass


class Reader:
    pass


if TYPE_CHECKING:

    class _Shared(TypedDict, Generic[Kind], total=False):
        names: list[Kind]
        index: Label | Literal[False] | None

else:
    _Shared = dict


@overload
def read(path: str, *, lazy: Literal[True], **kwds: Unpack[_Shared[Kind]]) -> Reader: ...
@overload
def read(path: str, *, lazy: Literal[False] = ..., **kwds: Unpack[_Shared[Kind]]) -> Frame: ...
@overload
def read(path: str, *, lazy: bool = ..., **kwds: Unpack[_Shared[Kind]]) -> Frame | Reader: ...
def read(path, *, lazy=False, **kwds):
    return Reader() if lazy else Frame()
"""
_LABELS: Final = """
from collections.abc import Hashable, Sequence
from typing import TypeAlias

Label: TypeAlias = Hashable | Sequence[Hashable]
"""
_SHARED_USE: Final = """
from pkg.readers import read


def use(path: str) -> None:
    frame = read(path, index=0)
    lazy = read(path, lazy=True, index=0)
"""

_SHARED_FIXED: Final = """
from pkg.readers import read
from typing import TYPE_CHECKING
if TYPE_CHECKING:
    from pkg.readers import Frame
    from pkg.readers import Reader


def use(path: str) -> None:
    frame: Frame = read(path, index=0)
    lazy: Reader = read(path, lazy=True, index=0)
"""


def test_a_parameter_every_signature_shares_takes_any_argument_past_a_type_variable_no_return_names(
    tmp_path: Path,
) -> None:
    """Pandas's `read_csv(path, index_col=0)`: `**kwds: Unpack[_read_shared[HashableT]]` in each overload."""
    _ = _write(tmp_path, "pkg/__init__.py", "")
    _ = _write(tmp_path, "pkg/variables.py", _VARIABLES)
    _ = _write(tmp_path, "pkg/labels.py", _LABELS)
    _ = _write(tmp_path, "pkg/readers.py", _SHARED_KEYWORDS)
    use: Path = _write(tmp_path, "pkg/use.py", _SHARED_USE)
    _ = cli.main(["--fix", "-q", "--jobs=1", str(tmp_path)])
    assert use.read_text(encoding=UTF8) == textwrap.dedent(_SHARED_FIXED)
