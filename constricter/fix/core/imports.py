"""Fixes that add an import: how a module can name a library type, and where an import goes."""

import ast
import bisect
import builtins
import re
import sys
from collections.abc import Callable, Iterator, Mapping, Sequence
from itertools import accumulate
from typing import Final, TypeAlias, TypeVar, cast
from weakref import WeakKeyDictionary

from constricter.fix.core.known import Checking, Guarded, ImportPlan, Origin, Returns
from constricter.source.annotations import dotted, roots
from constricter.source.syntax import FunctionDef, Start, generic_named, import_bindings
from constricter.source.walked import classes, of_type
from constricter.source.words import DUNDER

_IMPORTING: Final = " import "
_FROM: Final = "from "
_IMPORT: Final = "import "
_TYPE_CHECKING: Final = "TYPE_CHECKING"
_QUOTES: Final = ("'", '"')  # what starts a string in an annotation: a name in one isn't a class's
_STDLIB: Final = sys.stdlib_module_names
_T = TypeVar("_T")
_FUTURE: Final = "__future__"
_IMPORTORSKIP: Final = "pytest.importorskip"  # a module it names may be missing
_MODNAME: Final = "modname"  # its parameter
_DOT: Final = "."
BUILTINS: Final = frozenset(dir(builtins))
_NONE: Final[frozenset[str]] = frozenset()
_ANNOTATIONS: Final = "annotations"  # `from __future__ import annotations` postpones them all
# Each module's names, for as long as its tree lives: the index reads them, then the check.
_Taken: TypeAlias = tuple[frozenset[str], frozenset[str]]
_TAKEN: Final[WeakKeyDictionary[ast.Module, _Taken]] = WeakKeyDictionary()
_Rebound: TypeAlias = dict[str, list[Start]]
_REBOUND: Final[WeakKeyDictionary[ast.Module, _Rebound]] = WeakKeyDictionary()
_Import: TypeAlias = ast.Import | ast.ImportFrom
_Inner: TypeAlias = tuple[_Import, ...]
_INNER: Final[WeakKeyDictionary[ast.Module, _Inner]] = WeakKeyDictionary()
# The nodes that bind a name, but a `Name` (see `_stored`): all `_bindings` looks at.
_BINDERS: Final = (
    ast.arg,
    ast.FunctionDef,
    ast.AsyncFunctionDef,
    ast.ClassDef,
    ast.alias,
    ast.ExceptHandler,
    ast.MatchAs,
)


def plan(tree: ast.Module, imported_values: frozenset[str] = _NONE) -> ImportPlan:
    """Read what `tree` already imports, every name it binds, and where its imports end.

    Only imports that run count as binding a name to use (not those under `if TYPE_CHECKING:`: a
    module's own annotations are evaluated when it's imported); every name bound anywhere in the
    file is taken, so an added import never shadows one (nor a builtin). `imported_values`: the
    names it imports that another module binds as a value (`linked.values`), which with its own
    functions and assignments say which builtins it shadows.

    Returns:
      A fresh plan for the module's fixes.

    """
    taken: frozenset[str]
    values: frozenset[str]
    taken, values = taken_names(tree)
    bound: dict[str, str] = _bound(tree)
    defined: dict[str, int] = _defined(tree)
    return ImportPlan(
        bound,
        taken,
        _after(tree),
        defined,
        shadowed=_shadowed(tree) | (imported_values & BUILTINS),
        checking=Checking(
            _block(tree),
            _lazy(tree, bound),
            {
                name: origin
                for stmt in tree.body
                if isinstance(stmt, ast.If) and _is_checking(stmt.test)
                for name, origin, _ in import_bindings(stmt.body)
            },
        ),
        postponed=_postponed(tree),
        values=values,
        generic=generic_named(tree),
    )


def nested_classes(tree: ast.Module) -> dict[str, str]:
    """Name the classes defined in another class's body: bare, names of that body alone.

    Returns:
      Each, mapped to the class that names it anywhere (`_Names`: `Group`, for `Group._Names`): one
      of the module's own body, the only class defining that name; else to nothing.

    """
    top: frozenset[int] = frozenset(id(stmt) for stmt in tree.body)
    found: dict[str, str] = {}
    node: ast.ClassDef
    for node in classes(tree):
        stmt: ast.stmt
        for stmt in node.body:
            if isinstance(stmt, ast.ClassDef):
                found[stmt.name] = node.name if id(node) in top and stmt.name not in found else ""
    return found


def through(annotation: str, planned: ImportPlan, nested: Mapping[str, str]) -> str:
    """Spell `annotation` for a function: a class of a class's body through that class (`Group._Names`).

    Returns:
      It, each such class the module binds nowhere else named through its class, where one names it.

    """
    name: str
    for name in roots(annotation) & nested.keys() - planned.bound.keys() - planned.defined.keys():
        if nested[name] and not any(quote in annotation for quote in _QUOTES):
            annotation = re.sub(rf"(?<![\w.]){re.escape(name)}\b", f"{nested[name]}.{name}", annotation)
    return annotation


def _private(statement: str) -> bool:
    """Check whether an import to add takes a name its module keeps to itself (`from m import _T`).

    Not the standard library's, whose stubs name such classes in what they declare
    (`unittest.case._AssertRaisesContext`).

    Returns:
      Whether it does: one underscore before it, not a dunder's two.

    """
    module: str
    name: str
    module, _, name = statement.removeprefix(_FROM).rpartition(_IMPORTING)
    return name.startswith("_") and not name.startswith(DUNDER) and module.partition(".")[0] not in _STDLIB


def unwritable(annotation: str, planned: ImportPlan, nested: Mapping[str, str]) -> bool:
    """Check whether the module can't write `annotation`, whatever it imports.

    It names a class of `nested` (see `nested_classes`) the module binds nowhere else, which no
    function names bare; or an import it needs would take another module's private name.

    Returns:
      Whether it can't.

    """
    if roots(annotation) & nested.keys() - planned.bound.keys() - planned.defined.keys():
        return True
    return any(
        _private(statement)
        for statement in (*guarded_imports(annotation, planned), *imports_of(annotation, planned))
    )


def added_origin(statement: str) -> Origin:
    """Read what an import `ImportPlan.spell` added binds: `from m import T`, or `import m`.

    `import m.sub` binds `m`, as one in the source does (`syntax.import_bindings`).

    Returns:
      Its origin: `("m", "T")`, or `("m", None)`.

    """
    module: str
    name: str
    module, _, name = statement.removeprefix(_FROM).removeprefix(_IMPORT).partition(_IMPORTING)
    return (module, name) if name else (module.partition(_DOT)[0], None)


def added_dotted(statement: str) -> str:
    """Spell what an added import binds, dotted: `m.T` for `from m import T`, `m` for `import m`.

    Returns:
      It.

    """
    module: str
    name: str | None
    module, name = added_origin(statement)
    return f"{module}.{name}" if name else module


def present(found: ImportPlan, guarded: Mapping[str, Guarded]) -> frozenset[str]:
    """Name those of `guarded` the module imports already as their statements would.

    Under `if TYPE_CHECKING:`, or to run: a fix of its own may have added either.

    Returns:
      Each name whose import to add is one the module has.

    """
    return frozenset(
        name
        for name, each in guarded.items()
        if each.statement is not None
        and added_dotted(each.statement) in {found.checking.bound.get(name), found.bound.get(name)}
    )


def _is_checking(test: ast.expr) -> bool:
    """Check whether an `if`'s test is `TYPE_CHECKING` (or `typing.TYPE_CHECKING`).

    Returns:
      Whether it is.

    """
    return (isinstance(test, ast.Name) and test.id == _TYPE_CHECKING) or (
        isinstance(test, ast.Attribute) and test.attr == _TYPE_CHECKING
    )


def _block(tree: ast.Module) -> tuple[int, int]:
    """Find the body of the module's first top-level `if TYPE_CHECKING:` with no `else`.

    Returns:
      Its first and last line (from 1), or zeros.

    """
    return next(
        (
            (stmt.body[0].lineno, stmt.end_lineno or stmt.lineno)
            for stmt in tree.body
            if isinstance(stmt, ast.If) and _is_checking(stmt.test) and not stmt.orelse
        ),
        (0, 0),
    )


def checking(tree: ast.Module) -> frozenset[str]:
    """Name what the module imports under a top-level `if` on a flag, which may not run.

    `if TYPE_CHECKING:`, and any other name tested alone (`if MYPY_CHECK_RUNNING:`): what it imports
    may be unbound when the module runs.

    Returns:
      The names they bind.

    """
    return frozenset(
        alias.asname or alias.name.split(".", 1)[0]
        for stmt in tree.body
        if isinstance(stmt, ast.If) and isinstance(stmt.test, ast.Name | ast.Attribute)
        for node in stmt.body
        if isinstance(node, ast.Import | ast.ImportFrom)
        for alias in node.names
    )


def _postponed(tree: ast.Module) -> bool:
    """Check whether the module has `from __future__ import annotations`.

    Returns:
      Whether it has.

    """
    return any(
        isinstance(stmt, ast.ImportFrom)
        and stmt.module == _FUTURE
        and any(alias.name == _ANNOTATIONS for alias in stmt.names)
        for stmt in tree.body
    )


def _bound(tree: ast.Module) -> dict[str, str]:
    """Map the names the module's own imports bind (at its top, or under a top-level `if`/`try`).

    Returns:
      Each name, mapped to what it is: `os` for `import os` (`import os.path` binds `os`),
      `os.path` for `import os.path as p`, `io.BytesIO` for `from io import BytesIO`.

    """
    return {name: origin for name, origin, _ in import_bindings(_running(tree.body))}


def _shadowed(tree: ast.Module) -> frozenset[str]:
    """Name the builtins the module binds at its top level to a function or a value of its own.

    `def str(val)` (`locale`'s), `str = str` (a Python 2 shim): a type written with the name would
    name those, which a type checker refuses ("Variable not allowed in type expression"). A class
    of the name (`enum`'s `property`) is a class, named as any is.

    Returns:
      Them.

    """
    found: set[str] = set()
    stmt: ast.stmt
    for stmt in _running(tree.body):
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef | ast.Assign | ast.AnnAssign):
            found.update(name for name in _names(stmt) if name in BUILTINS)
    return frozenset(found)


def _defined(tree: ast.Module) -> dict[str, int]:
    """Map each name the module binds at its top level (or under a top-level `if`/`try`) to its line.

    Returns:
      Each name, and the line it's first bound on.

    """
    found: dict[str, int] = {}
    stmt: ast.stmt
    for stmt in _running(tree.body):
        name: str
        for name in _names(stmt):
            _ = found.setdefault(name, stmt.lineno)
    return found


def _names(stmt: ast.stmt) -> list[str]:
    """Name what one top-level statement binds, when it's plainly a name (not an unpacking's parts).

    Returns:
      The names.

    """
    name: str
    targets: list[ast.expr]
    match stmt:
        case ast.Import() | ast.ImportFrom():
            return [alias.asname or alias.name.split(".", 1)[0] for alias in stmt.names]
        case ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name) | ast.ClassDef(name=name):
            return [name]
        case ast.AnnAssign(target=ast.Name(id=name)):
            return [name]
        case ast.Assign(targets=targets):
            return [target.id for target in targets if isinstance(target, ast.Name)]
        case _:
            return []


def _running(body: list[ast.stmt]) -> Iterator[ast.stmt]:
    """Walk the module's top-level statements, into `if` and `try` blocks but not `if TYPE_CHECKING:`.

    Yields:
      Each statement.

    """
    stmt: ast.stmt
    test: ast.expr
    for stmt in body:
        yield stmt
        match stmt:
            case ast.If(test=test) if not _is_checking(test):
                yield from _running(stmt.body + stmt.orelse)
            case ast.Try() | ast.TryStar():  # its `finally:` always runs
                handled: list[ast.stmt] = [s for h in stmt.handlers for s in h.body]
                yield from _running(stmt.body + handled + stmt.orelse + stmt.finalbody)
            case _:
                pass


def inner_imports(tree: ast.Module) -> Sequence[ast.Import | ast.ImportFrom]:
    """Find the imports inside the module's functions: what one binds, it binds there alone.

    Returns:
      Them, in source order.

    """
    return _kept(_INNER, tree, _read_inner_imports)


def _read_inner_imports(tree: ast.Module) -> _Inner:
    return tuple(_inner_imports(tree))


def _inner_imports(tree: ast.Module) -> Iterator[ast.Import | ast.ImportFrom]:
    statements: list[_Import] = cast("list[_Import]", of_type(tree, ast.Import, ast.ImportFrom))
    functions: list[FunctionDef] = cast(
        "list[FunctionDef]",
        of_type(tree, ast.FunctionDef, ast.AsyncFunctionDef),
    )
    spans: list[tuple[Start, Start]] = sorted(
        ((node.lineno, node.col_offset), (node.end_lineno or node.lineno, node.end_col_offset or 0))
        for node in functions
    )
    starts: list[Start] = [start for start, _ in spans]
    # Where the last of the functions starting no later than each one ends.
    ends: list[Start] = list(accumulate((end for _, end in spans), max))
    stmt: _Import
    for stmt in sorted(statements, key=lambda node: (node.lineno, node.col_offset)):
        start: Start = (stmt.lineno, stmt.col_offset)
        before: int = bisect.bisect_left(starts, start)
        if before and start < ends[before - 1]:
            yield stmt


def _lazy(tree: ast.Module, bound: dict[str, str]) -> frozenset[str]:
    """Name the top-level packages only the module's functions import (see `ImportPlan.lazy`).

    And those it imports by `pytest.importorskip("mod")`, anywhere: they may be missing when it runs.

    Returns:
      Them.

    """
    running: set[str] = {origin.partition(".")[0] for origin in bound.values()}
    return (
        frozenset(
            module.partition(".")[0]
            for stmt in inner_imports(tree)
            for module in (
                [alias.name for alias in stmt.names]
                if isinstance(stmt, ast.Import)
                else [stmt.module or ""] * (not stmt.level)
            )
        ).union(_skipped(tree, bound))
        - running
    )


def _skipped(tree: ast.Module, bound: Mapping[str, str]) -> Iterator[str]:
    """Name the top-level packages `pytest.importorskip("mod")` imports, however the module names it.

    Yields:
      Each, once a call.

    """
    if not any(
        origin == _IMPORTORSKIP or _IMPORTORSKIP.startswith(origin + _DOT) for origin in bound.values()
    ):
        return  # no name it binds leads to the function: most modules, which don't import pytest
    node: ast.Call
    for node in cast("list[ast.Call]", of_type(tree, ast.Call)):
        callee: str | None = dotted(node.func)
        head: str
        rest: str
        head, _, rest = (callee or "").partition(_DOT)
        named: list[ast.expr] = [*node.args[:1], *(k.value for k in node.keywords if k.arg == _MODNAME)]
        if (
            head in bound
            and (f"{bound[head]}{_DOT}{rest}" if rest else bound[head]) == _IMPORTORSKIP
            and len(named) == 1
            and isinstance(named[0], ast.Constant)
            and isinstance(named[0].value, str)
        ):
            yield named[0].value.partition(_DOT)[0]


def taken_names(tree: ast.Module) -> tuple[frozenset[str], frozenset[str]]:
    """Find every name bound anywhere in the module: its own, a function's, a class's, a parameter's.

    Returns:
      Them all; and those bound by anything but an import or a class statement (an assignment, a
      parameter, a `def`), which name a value, not a class or module, somewhere.

    """
    return _kept(_TAKEN, tree, _read_taken_names)


def _read_taken_names(tree: ast.Module) -> _Taken:
    names: set[str] = {stored.id for stored in _stored(tree, ast.Store)}
    values: set[str] = set(names)
    name: str
    valued: bool
    for name, _, valued in _bindings(tree):
        names.add(name)
        if valued:
            values.add(name)
    return frozenset(names), frozenset(values)


def _bindings(tree: ast.Module) -> Iterator[tuple[str, Start, bool]]:
    """Walk the module's bindings that aren't a `Name`'s: imports, classes, functions, parameters, captures.

    Yields:
      Each one's name, where it starts, and whether it names a value (not a class or a module).

    """
    node: ast.AST
    name: str
    asname: str | None
    for node in of_type(tree, *_BINDERS):
        match node:
            case ast.ClassDef(name=name):
                yield name, (node.lineno, node.col_offset), False
            case ast.alias(name=name, asname=asname):
                yield asname or name.split(".", 1)[0], (node.lineno, node.col_offset), False
            case ast.arg(arg=name) | ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name):
                yield name, (node.lineno, node.col_offset), True
            case ast.ExceptHandler(name=str() as name) | ast.MatchAs(name=str() as name):
                yield name, (node.lineno, node.col_offset), True
            case _:
                pass


def _stored(tree: ast.Module, *contexts: type[ast.expr_context]) -> Iterator[ast.Name]:
    """Find the module's `Name`s used as `contexts` say (stored, deleted): most are read, and skipped at once.

    Yields:
      Each, in `of_type`'s order.

    """
    node: ast.Name
    for node in cast("list[ast.Name]", of_type(tree, ast.Name)):
        if isinstance(node.ctx, contexts):
            yield node


def rebound_names(tree: ast.Module) -> dict[str, list[Start]]:
    """Find the names the module binds more than once, anywhere in it, and where.

    One bound once (by its import, say) means the same thing throughout: no function shadows it.
    One bound again is shadowed only by a function one of its bindings is in.

    Returns:
      Each such name, and where each of its bindings starts, in source order.

    """
    return _kept(_REBOUND, tree, _read_rebound_names)


def _read_rebound_names(tree: ast.Module) -> _Rebound:
    found: dict[str, list[Start]] = {}
    stored: ast.Name
    for stored in _stored(tree, ast.Store, ast.Del):
        found.setdefault(stored.id, []).append((stored.lineno, stored.col_offset))
    name: str
    start: Start
    for name, start, _ in _bindings(tree):
        found.setdefault(name, []).append(start)
    return {name: sorted(starts) for name, starts in found.items() if len(starts) > 1}


def _kept(
    memo: "WeakKeyDictionary[ast.Module, _T]",
    tree: ast.Module,
    read: Callable[[ast.Module], _T],
) -> _T:
    """Read something of `tree` once, keeping it in `memo` while the tree lives.

    Returns:
      It.

    """
    found: _T | None
    if (found := memo.get(tree)) is None:
        found = memo[tree] = read(tree)
    return found


def _after(tree: ast.Module) -> int:
    """Find the line an added import goes after: the end of the imports the module starts with.

    After its docstring and `from __future__` imports, before anything else (and so before an
    `if TYPE_CHECKING:` block); the top of the file (0) if it starts with neither.

    Returns:
      That line (from 1), or 0.

    """
    after: int = 0
    stmt: ast.stmt
    index: int
    for index, stmt in enumerate(tree.body):
        is_docstring: bool = (
            index == 0
            and isinstance(stmt, ast.Expr)
            and isinstance(stmt.value, ast.Constant)
            and isinstance(stmt.value.value, str)
        )
        if not (is_docstring or isinstance(stmt, ast.Import | ast.ImportFrom)):
            break
        after = stmt.end_lineno or stmt.lineno
    return after


def exported_names(
    returns: Returns,
    guarded: Mapping[str, Guarded],
    added: Mapping[str, str],
) -> dict[str, Origin]:
    """Find what each name `returns`' types use refers to, where the module doesn't import it to run.

    Imported for type checking alone (`guarded`), or by an import its fixes add (`added`): a library
    type it doesn't import yet (`types.ModuleType`) is named for its importers too, or they'd type
    its calls only on a second pass, once the import is in the source.

    Returns:
      Each such name's origin.

    """
    return {
        name: guarded[name].origin if name in guarded else added_origin(added[name])
        for annotation in (
            *returns.calls.values(),
            *(a for m in returns.methods.values() for a in m.values()),
        )
        for name in roots(annotation)
        if name in guarded or name in added
    }


def bound_within(func: FunctionDef) -> frozenset[str]:
    """Name what a function's own body imports or defines as a class, at any depth.

    Returns:
      Each name: one nothing outside the function can spell.

    """
    found: set[str] = set()
    node: ast.AST
    for node in ast.walk(func):
        if isinstance(node, ast.ClassDef):
            found.add(node.name)
        elif isinstance(node, ast.Import | ast.ImportFrom):
            found.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
    return frozenset(found)


def imports_of(annotation: str, planned: ImportPlan) -> tuple[str, ...]:
    """Find the imports `annotation` needs: those `planned` added for a name it's written with.

    Returns:
      Their statements, sorted.

    """
    # `annotation` is always `ast.unparse`'s own output (or a name `plan` spelled), so it parses.
    return tuple(sorted({planned.added[root] for root in roots(annotation) if root in planned.added}))


def guarded_imports(annotation: str, planned: ImportPlan) -> tuple[str, ...]:
    """Find the imports under `if TYPE_CHECKING:` `annotation` needs (see `Guarded`).

    Returns:
      Their statements, sorted.

    """
    statements: Iterator[str | None] = (
        planned.guarded[root].statement for root in roots(annotation) if root in planned.guarded
    )
    return tuple(sorted({statement for statement in statements if statement is not None}))
