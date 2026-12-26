"""Where a type checker sees a value otherwise than `--fix` infers it, and what `--fix` does then.

- A copy, attribute or subscript of a union may be narrowed where it's read (`if x is not None:`,
  `isinstance`), which a type checker sees and `--fix` doesn't; so may a comprehension's elements, by
  its condition (`[c for c in cs if isinstance(c, Column)]`, whatever their type), and a read whose
  type a call takes as its own (`deque([x])`). Their fixes are guesses.
- An ALL_CAPS module-level name is a constant to pyright, which keeps its literal's type
  (`Literal["r"]`) where `str` would widen it: a guess too, where the module passes it to a call
  or a default (see `passed`), for a parameter that may take only some values.
- `self`, and a method declared to return `Self` called on `self` or `cls`, are `Self`, not the class
  (a subclass's `self` isn't its base): written as the module already spells `Self`, or not at all.
- A generic class the module defines, written bare (`list[Mapper]`, as `self` makes one), is missing
  its type arguments: not offered.
"""

import ast
import bisect
from collections import Counter
from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from functools import lru_cache
from types import MappingProxyType
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.fix.core.imports import checking, inner_imports, nested_classes, rebound_names
from constricter.fix.core.known import ImportPlan, Inference, Known, Passed, Public
from constricter.fix.values.narrowed import Regions, regions
from constricter.fix.values.shapes import COMPREHENSIONS, Comprehension, is_none
from constricter.offences import CONSTRUCTOR
from constricter.source.annotations import node_name, roots
from constricter.source.declarations import generic_classes
from constricter.source.flow import members
from constricter.source.memos import per_file
from constricter.source.quoted import parsed
from constricter.source.syntax import FunctionDef, Start, child_statements, own_nodes, within
from constricter.source.walked import classes, of_type, walk
from constricter.source.words import EVAL, Word

# What a copy, an attribute and a subscript of a narrowable union rest on, as guesses.
_Read: TypeAlias = type[ast.expr]
_READS: Final[dict[_Read, str]] = {
    ast.Name: "copy",
    ast.Attribute: "attribute",
    ast.Subscript: "subscript",
}
_READ_KINDS: Final = tuple(_READS)
# Where a function tests a value, a type checker may narrow it (`isinstance`, `is None`, a `TypeGuard`).
_TESTS: Final = (ast.If, ast.While, ast.Assert, ast.IfExp, ast.comprehension, ast.Match)
_SELF: Final = "Self"
_STDLIB: Final = "stdlib"  # the fix kind of what typeshed declares
_PLAIN: Final = (
    ast.Constant,
    ast.List,
    ast.Dict,
    ast.Set,
    ast.Tuple,
)  # a value no type checker takes for a type
_COMPREHENSION: Final = "comprehension"
_CLASS_TYPES: Final = frozenset({"type", "Type", "typing.Type"})  # what a class object's type is written with
_LITERAL: Final = "literal"
_NONE: Final = "None"
_OPTIONAL: Final = "Optional"
_UNIONS: Final = frozenset({"Optional", "Union"})
_SELF_ORIGINS: Final = frozenset({"typing.Self", "typing_extensions.Self"})
_SELF_ITSELF: Final = "{}"  # how a value that is `Self` is written, `{}` standing for it
_CLASS_OF: Final = "type[{}]"  # how `type(self)` is
_INSTANCE: Final = "self"  # a method's first parameter: any other name is a classmethod's class
_EXTENSIONS: Final = "typing_extensions"
_TYPING: Final = frozenset({"typing", _EXTENSIONS})
_ENUM_ENDINGS: Final = ("Enum", "Flag")  # how `enum`'s classes' names end (`IntEnum`, `StrEnum`, `IntFlag`)
_DEFINITIONS: Final = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
FINAL_KIND: Final = "final"  # the fix kind of a `Final` (LVA012's, or one that keeps a `Literal`)
TYPING_FINAL: Final = "typing.Final"


@dataclass(frozen=True, eq=False)  # hashed by identity: a module's, cached with each function
class Tests:
    """What a module's tests (see `_TESTS`) read, where a type checker may narrow it (see `tests`)."""

    starts: tuple[Start, ...] = ()  # where each read's test starts, in source order
    texts: tuple[str, ...] = ()  # each read, as source text


class Facts(NamedTuple):
    """What of a module decides what a type checker sees otherwise than `--fix` infers.

    Each class's methods declared to return a bare `Self` (`self_returns`), its generic classes
    (`generic_classes`), and the names it passes to a call or a default (`passed`).
    """

    selfish: Mapping[str, frozenset[str]] = MappingProxyType({})
    generics: frozenset[str] = frozenset()
    # Those generic classes it names that a type checker reads bare with their defaults, its own and
    # others' (see `binds_defaults`).
    defaulted_generics: frozenset[str] = frozenset()
    passed: frozenset[str] = frozenset()
    # What it imports under a top-level `if` on a flag (`TYPE_CHECKING`), unbound when it runs.
    checking: frozenset[str] = frozenset()
    tests: Tests = Tests()  # what its tests read (see `tests`)
    narrowed: Regions = MappingProxyType({})  # where each value is narrowed (see `narrowed.regions`)
    inner: tuple[int, ...] = ()  # the lines functions and lambdas start on, sorted (see `_inner_starts`)
    # The functions `@contextmanager` makes context managers, its own and those it imports: what
    # `with` gives of each, and what that rests on if it's a guess (see `entered`).
    managers: Mapping[str, Passed] = MappingProxyType({})
    type_vars: frozenset[str] = frozenset()  # its type variables, its own and those it imports
    # Those each class's bases name (`class Row(Generic[_TP])`), bound in its methods.
    bound: Mapping[str, frozenset[str]] = MappingProxyType({})
    # The names it binds more than once, and where (see `imports.rebound_names`): all a function
    # can shadow, each only where one of its bindings is.
    rebound: Mapping[str, Sequence[Start]] | None = None
    # Where its functions' own imports start, in source order (see `imports.inner_imports`).
    lazy: Sequence[Start] | None = None
    # The other checked files' functions it calls that declare no return (see `Outside.untyped`).
    untyped: frozenset[str] = frozenset()
    # Its own top-level functions that declare no return (see `rules.widened.undeclared`).
    undeclared: frozenset[str] = frozenset()
    # What each of its classes reads on `self` that declares no type (see `rules.widened.unseen_members`).
    unseen: Mapping[str, frozenset[str]] = MappingProxyType({})
    # What its top level binds to a plain value, and by `class` or `def` (see `top_level`).
    valued: frozenset[str] = frozenset()
    defined: frozenset[str] = frozenset()
    # Installed generic classes it names, a parameter of theirs with no default (`Outside`'s).
    installed_generics: frozenset[str] = frozenset()
    # Installed private classes its types name, each with its public base (`Outside`'s).
    publics: Mapping[str, Public] = MappingProxyType({})
    # The names it reads an attribute of (`run`, in `run.cache_clear()`), anywhere in it.
    attributed: frozenset[str] = frozenset()
    # Its functions' parameters' types, where a `Callable` can list them (see `callables.signatures`).
    positional: Mapping[str, tuple[str, ...]] = MappingProxyType({})
    # The classes defined in a class's body, and the class naming each (see `imports.nested_classes`).
    nested: Mapping[str, str] = MappingProxyType({})
    excused: tuple[int, ...] = ()  # the lines (from 0) a type-ignore comment is on, sorted (`late.excusing`)
    enums: frozenset[str] = frozenset()  # the enums its body defines (see `enums`)
    once: frozenset[str] = frozenset()  # what its own scope binds once (see `bound_once`)
    # Its aliases of a class's type (see `class_aliases`), and those it imports from checked files.
    class_aliases: frozenset[str] = frozenset()


def facts(
    tree: ast.Module,
    selfish: Mapping[str, frozenset[str]],
    generics: tuple[frozenset[str], frozenset[str]],
    managers: Mapping[str, Passed],
    type_vars: tuple[frozenset[str], frozenset[str]],
) -> Facts:
    """Read a module's `Facts`.

    `selfish`: its `self_returns`; `generics`: the generic classes it names that others define, and
    those others' it writes bare with their defaults; `managers`: its `entered.managers`, and those
    it imports; `type_vars`: its type variables, and those of them and of those it imports with a
    default (see `generic_classes`).

    Returns:
      Them.

    """
    own: frozenset[str] = generic_classes(tree, type_vars[1])
    return Facts(
        selfish=selfish,
        generics=own | generics[0],
        defaulted_generics=(generic_classes(tree) - own) | generics[1],
        passed=passed(tree),
        checking=checking(tree),
        tests=tests(tree),
        narrowed=regions(tree),
        inner=_inner_starts(tree),
        managers=managers,
        type_vars=type_vars[0],
        bound=_bound_vars(tree, type_vars[0]),
        rebound=rebound_names(tree),
        lazy=[(stmt.lineno, stmt.col_offset) for stmt in inner_imports(tree)],
        nested=nested_classes(tree),
        enums=enums(tree),
        once=bound_once(tree),
        valued=top_level(tree)[0],
        defined=top_level(tree)[1],
    )


@per_file
@lru_cache(maxsize=2)  # asked twice of each module, once a field
def top_level(tree: ast.Module) -> tuple[frozenset[str], frozenset[str]]:
    """Name what a module's top level (its `if` and `try` arms too) binds to a plain value, or declares.

    A name bound to a literal or a display (urllib3's `SSLContext = None`, before a `try:` imports
    the class) is a variable to a type checker, whatever else binds it: never a type. One a `class`
    or a `def` binds in one arm (pydantic's `class IPvAnyAddress` beside `if TYPE_CHECKING:`'s
    `IPvAnyAddress = IPvAnyAddressType`) is that declaration, whatever another arm binds it to.

    Returns:
      Those bound to a value, and those declared.

    """
    valued: set[str] = set()
    defined: set[str] = set()
    waiting: list[ast.stmt | None] = [None, *reversed(tree.body)]  # `None` ends it
    stmt: ast.stmt
    for stmt in iter(waiting.pop, None):
        value: ast.expr
        name: str
        targets: list[ast.expr]
        match stmt:
            case ast.ClassDef(name=name) | ast.FunctionDef(name=name) | ast.AsyncFunctionDef(name=name):
                defined.add(name)
            case ast.Assign(targets=targets, value=value) if isinstance(value, _PLAIN):
                valued.update(target.id for target in targets if isinstance(target, ast.Name))
            case ast.If() | ast.Try() | ast.TryStar():
                waiting.extend(reversed(list(child_statements(stmt))))
            case _:
                pass
    return frozenset(valued), frozenset(defined)


def class_aliases(tree: ast.Module) -> frozenset[str]:
    """Name a module's aliases of a class's type: `Application = type[Runs]`, a class object's.

    Bound at its top level (its `if` and `try` arms too), annotated or not. As an annotation one
    names the class, not an instance of it.

    Returns:
      Them.

    """
    found: set[str] = set()
    waiting: list[ast.stmt | None] = [None, *reversed(tree.body)]  # `None` ends it
    stmt: ast.stmt
    for stmt in iter(waiting.pop, None):
        name: str
        head: ast.expr
        match stmt:
            case (
                ast.Assign(targets=[ast.Name(id=name)], value=ast.Subscript(value=head))
                | ast.AnnAssign(target=ast.Name(id=name), value=ast.Subscript(value=head))
            ) if node_name(head) in _CLASS_TYPES:
                found.add(name)
            case ast.If() | ast.Try() | ast.TryStar():
                waiting.extend(reversed(list(child_statements(stmt))))
            case _:
                pass
    return frozenset(found)


def enums(tree: ast.Module) -> frozenset[str]:
    """Name the enums a module's body defines: a class with a base named as one, or a call making one.

    `class State(enum.IntEnum)`, `_SENTINEL = enum.Enum("_SENTINEL", "sentinel")`: a base or a
    factory whose name ends in `Enum` or `Flag`, as `enum`'s do.

    Returns:
      Their names.

    """
    found: set[str] = set()
    stmt: ast.stmt
    for stmt in tree.body:
        if isinstance(stmt, ast.ClassDef) and any(_enum_named(base) for base in stmt.bases):
            found.add(stmt.name)
        elif (
            isinstance(stmt, ast.Assign) and isinstance(stmt.value, ast.Call) and _enum_named(stmt.value.func)
        ):
            found.update(target.id for target in stmt.targets if isinstance(target, ast.Name))
    return frozenset(found)


def _enum_named(node: ast.expr) -> bool:  # `Enum`, `enum.IntFlag`, ...
    return node_name(node).endswith(_ENUM_ENDINGS)


def sentinel(name: str, value: ast.expr, hint: Inference, module: Facts, known: Known) -> Inference | None:
    """Declare a module's constant `Final`, not the enum a hint says, where it's bound to the enum's member.

    `NO_DEFAULT = _NoDefault.no_default`, hinted `_NoDefault`: declared so, the constant loses its
    member's `Literal` type, and pyright no longer narrows `x is NO_DEFAULT`; `Final` keeps it, to
    pyright and mypy. Only for a member of an enum the `module` defines (`enums`), bound once
    (`bound_once`), and where it can name `Final`; a guess resting on the hint still.

    Returns:
      The `Final` inference, or `None`.

    """
    plan: ImportPlan | None = known.names.plan
    enum: str | None = (
        value.value.id if isinstance(value, ast.Attribute) and isinstance(value.value, ast.Name) else None
    )
    spelled: str | None = None
    if (
        enum != hint.annotation
        or enum not in module.enums
        or name not in module.once
        or (spelled := None if plan is None else plan.spell(TYPING_FINAL)) is None
    ):
        return None
    return Inference(
        spelled,
        f"{hint.reason}, an enum's member: `Final` keeps its `Literal`",
        hint.kinds | {FINAL_KIND},
    )


def bound_once(tree: ast.Module) -> frozenset[str]:
    """Name what a module's own scope binds once, and no function declares `global`.

    A class's member of the same name (`OPEN = 1` in `State`, then `OPEN = State.OPEN`) isn't the
    module's; a function's `global X` may bind it again. A comprehension's target counts too.

    Returns:
      Their names.

    """
    counted: Counter[str] = Counter()
    declared: set[str] = set()
    node: ast.AST
    for node in own_nodes(tree.body):
        if isinstance(node, _DEFINITIONS):
            counted[node.name] += 1
            declared.update(
                name for each in walk(node) if isinstance(each, ast.Global) for name in each.names
            )
        elif isinstance(node, ast.Import | ast.ImportFrom):
            counted.update((alias.asname or alias.name).partition(".")[0] for alias in node.names)
        elif isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load):
            counted[node.id] += 1
    return frozenset(name for name, times in counted.items() if times == 1 and name not in declared)


def _bound_vars(tree: ast.Module, type_vars: frozenset[str]) -> dict[str, frozenset[str]]:
    """Map each class to the type variables its bases name, which its methods may use.

    Returns:
      Each such class's name, and them.

    """
    found: dict[str, frozenset[str]] = {}
    node: ast.ClassDef
    for node in classes(tree) if type_vars else ():
        named: frozenset[str] = frozenset(
            name.id for base in node.bases for name in walk(base) if isinstance(name, ast.Name)
        )
        if named & type_vars:
            found[node.name] = found.get(node.name, frozenset()) | (named & type_vars)
    return found


def undeclared(
    annotation: str,
    function: FunctionDef | None,
    known: frozenset[str],
    bound: frozenset[str],
) -> bool:
    """Check whether an annotation names a type variable its function doesn't declare.

    One of the module's (`known`) that neither the function's signature names nor its class binds
    (`bound`) is unbound there, to a type checker (`proc: type[Row[_TP]]`); a module body declares
    none.

    Returns:
      Whether it does.

    """
    named: frozenset[str] = roots(annotation) & known
    if not named or function is None:
        return bool(named)
    declared: set[str] = {
        node.id for part in _signature(function) for node in ast.walk(part) if isinstance(node, ast.Name)
    }
    return not named <= (bound | declared)


class Owner(NamedTuple):
    """The class a method belongs to, the name its instance (or class) goes by, and its `Self` methods."""

    name: str
    first: str  # `self`, or a classmethod's first parameter
    selfish: frozenset[str]  # its methods declared to return a bare `Self`, those it inherits too


def doubts(value: ast.expr, found: Inference, *, constant: bool, narrowed: frozenset[str]) -> frozenset[str]:
    """Find what makes `found`, a certain inference of `value`, a guess (see the module docstring).

    `constant`: whether the value is bound to an ALL_CAPS module-level name; `narrowed`: what the
    function tests somewhere (`isinstance(x, C)`, `x is None`, `is_c(x)`), where a type checker
    narrows it, whatever its type: the value itself, or a read whose type it takes (`found.reads`).

    Returns:
      The guessing mechanisms (`FIX_KINDS`) it then rests on; none if it stays certain.

    """
    kind: str | None = _READS.get(type(value))
    if kind is not None and (ast.unparse(value) in narrowed or len(members(found.annotation) or ()) > 1):
        return frozenset({kind})
    if narrowed.intersection(found.reads):
        return frozenset({_READS[ast.Name]})
    if (
        isinstance(value, COMPREHENSIONS)
        and any(g.ifs for g in value.generators)
        and (_has_union(found) or _sifted(value))
    ):
        return frozenset({_COMPREHENSION})
    if constant and _literal(value):
        return frozenset({_LITERAL})
    return frozenset()


def narrowed_first(value: ast.expr, found: Inference) -> bool:
    """Check whether code reading `value` almost always narrows it first, so `found` is best not offered.

    A copy, attribute or subscript of an `X | None`, and a filtered comprehension over one, is nearly
    always checked for `None` before it's used (an `assert`, an early `return`, a walrus), and a
    checker then takes it for the `X` it's narrowed to: declaring the union breaks that (but see
    `as_declared`). A bare `None` (a copy of a name only ever `None`) says nothing.

    Returns:
      Whether it is.

    """
    if found.annotation == _NONE:
        return True
    optional: bool = _NONE in (members(found.annotation) or ())
    filtered: bool = isinstance(value, COMPREHENSIONS) and any(g.ifs for g in value.generators)
    return (isinstance(value, _READ_KINDS) and optional) or (filtered and _has_none(found.annotation))


def as_declared(value: ast.expr, function: FunctionDef | None, found: Tests) -> bool:
    """Check whether a read (`x`, `self.x`, `d[k]`) has, to a type checker, the type it's declared.

    Nothing in its function narrows it: no test of it or of what it's read of (`self.conn`, in
    `self.conn.pool`), and no store of either, which narrows as a test does.

    Returns:
      Whether it has; not for a module's or a class body's read.

    """
    if function is None or not isinstance(value, _READ_KINDS):
        return False
    text: str = ast.unparse(value)
    return not any(
        text == each or text.startswith((f"{each}.", f"{each}["))
        for each in tested(function, found) | _stored(function)
    )


@per_file
@lru_cache(maxsize=64)  # asked of each read of an `X | None` in the function's scope
def _stored(function: FunctionDef) -> frozenset[str]:
    """List what a function stores, the functions inside it too: `x`, `self.x`, `d[k]`.

    Returns:
      Each, as source text.

    """
    return frozenset(
        ast.unparse(node)
        for node in walk(function)
        if isinstance(node, ast.Name | ast.Attribute | ast.Subscript) and not isinstance(node.ctx, ast.Load)
    )


def _sifted(value: Comprehension) -> bool:
    """Check whether a comprehension keeps only what's of some class: `[x for x in xs if isinstance(x, C)]`.

    Returns:
      Whether one of its conditions is an `isinstance` of a name it binds: its elements are narrowed.

    """
    bound: set[str] = {
        node.id for each in value.generators for node in ast.walk(each.target) if isinstance(node, ast.Name)
    }
    return any(
        _instance_checked(node) in bound
        for each in value.generators
        for test in each.ifs
        for node in ast.walk(test)
    )


def _instance_checked(node: ast.AST) -> str:  # the `x` of `isinstance(x, C)`, else nothing
    name: str
    match node:
        case ast.Call(func=ast.Name(id=Word.ISINSTANCE), args=[ast.Name(id=name), *_]):
            return name
        case _:
            return ""


def _has_none(annotation: str) -> bool:
    """Check whether an annotation allows `None` anywhere in it (`list[int | None]`, `list[Optional[str]]`).

    Returns:
      Whether it does.

    """
    # `annotation` is always `ast.unparse`'s own output, so it's always valid Python to parse back.
    return any(
        is_none(node) or (isinstance(node, ast.Name | ast.Attribute) and node_name(node) == _OPTIONAL)
        for node in ast.walk(ast.parse(annotation, mode=EVAL))
    )


def _inner_starts(tree: ast.Module) -> tuple[int, ...]:
    """List the lines the module's functions and lambdas start on, for `contains_inner` to look up.

    Returns:
      Them, sorted.

    """
    inner: list[FunctionDef | ast.Lambda] = cast(
        "list[FunctionDef | ast.Lambda]",
        of_type(tree, ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda),
    )
    return tuple(sorted(node.lineno for node in inner))


def contains_inner(function: FunctionDef, starts: tuple[int, ...]) -> bool:
    """Check whether a function has a function or lambda inside it, by the lines they start on.

    Returns:
      Whether one starts after its own line and by its last: most functions have none, and needn't
      be walked for one.

    """
    return bisect.bisect_right(starts, function.lineno) < bisect.bisect_right(
        starts,
        function.end_lineno or function.lineno,
    )


def tests(tree: ast.Module) -> Tests:
    """Find what the module's tests read, once for all its functions (see `tested`).

    Returns:
      Each name, attribute and subscript in a test (an `if`'s condition, a comprehension's, a
      `match`'s subject), as source text, by where its test starts.

    """
    found: list[tuple[Start, str]] = sorted(
        ((test.lineno, test.col_offset), ast.unparse(read))
        for node in of_type(tree, *_TESTS)
        for test in _tested_parts(node)
        for read in walk(test)
        if isinstance(read, _READ_KINDS)
    )
    return Tests(tuple(start for start, _ in found), tuple(text for _, text in found))


@per_file
@lru_cache(maxsize=64)  # asked by each assignment in the function's scope
def tested(function: FunctionDef, found: Tests) -> frozenset[str]:
    """List what a function tests, where a type checker may narrow it: `x`, `self.x`, `d[k]`.

    Its own tests and those of the functions inside it, its decorators' too; from the module's
    (`found`, see `tests`), by the function's span of the source.

    Returns:
      Each name, attribute and subscript in a test, as source text.

    """
    begin: Start | None = (
        (function.decorator_list[0].lineno, function.decorator_list[0].col_offset)
        if function.decorator_list
        else None
    )
    return frozenset(found.texts[within(found.starts, function, begin)])


@per_file
@lru_cache(maxsize=64)  # asked by each hinted union in the function's scope
def narrowing(function: FunctionDef) -> frozenset[str]:
    """List the names a function's tests narrow themselves: `x is None`, `isinstance(x, C)`, `if x`.

    Not one a test only reads (`if x.ready`), as `tested` lists too.

    Returns:
      Them.

    """
    return frozenset(
        name
        for node in walk(function)
        if isinstance(node, _TESTS)
        for test in _tested_parts(node)
        for name in _narrowed(test)
    )


def none_tested(function: FunctionDef) -> frozenset[str]:
    """List the names a function's tests compare with `None`: `x is None`, `x is not None`, `x == None`.

    Returns:
      Them.

    """
    return frozenset(
        compared.left.id
        for node in walk(function)
        if isinstance(node, _TESTS)
        for test in _tested_parts(node)
        for compared in walk(test)
        if isinstance(compared, ast.Compare)
        and isinstance(compared.left, ast.Name)
        and len(compared.comparators) == 1
        and isinstance(compared.comparators[0], ast.Constant)
        and compared.comparators[0].value is None
    )


def _narrowed(test: ast.expr) -> list[str]:
    """Find the names one test narrows, through `and`, `or` and `not`.

    Returns:
      Them.

    """
    name: str
    values: list[ast.expr]
    operand: ast.expr
    match test:
        case ast.BoolOp(values=values):
            return [name for value in values for name in _narrowed(value)]
        case ast.UnaryOp(op=ast.Not(), operand=operand):
            return _narrowed(operand)
        case (
            ast.Name(id=name)
            | ast.Compare(left=ast.Name(id=name), comparators=[ast.Constant(value=None)])
            | ast.Call(func=ast.Name(id=Word.ISINSTANCE), args=[ast.Name(id=name), *_])
        ):
            return [name]
        case _:
            return []


def _tested_parts(node: ast.AST) -> list[ast.expr]:
    """Find what one of `_TESTS` tests: an `if`'s condition, a comprehension's, a `match`'s subject.

    Returns:
      Them.

    """
    test: ast.expr
    ifs: list[ast.expr]
    match node:
        case ast.If(test=test) | ast.While(test=test) | ast.Assert(test=test) | ast.IfExp(test=test):
            return [test]
        case ast.comprehension(ifs=ifs):
            return list(ifs)
        case _:  # a `match` (see `_TESTS`)
            return [cast("ast.Match", node).subject]


def says_self(function: FunctionDef) -> bool:
    """Check whether a function's signature mentions `Self` (`-> Self`, `other: Self`, `list[Self]`).

    In any other method, mypy takes `self` for its class, not `Self`.

    Returns:
      Whether it does.

    """
    return any(
        node_name(node) == _SELF
        for annotation in _signature(function)
        for node in ast.walk(annotation)
        if isinstance(node, ast.Name | ast.Attribute)
    )


def _signature(function: FunctionDef) -> list[ast.expr]:
    """List the annotations of a function's signature: its parameters', and its return's.

    Returns:
      Them, one in quotes as the expression it quotes.

    """
    args: ast.arguments = function.args
    annotations: list[ast.expr | None] = [
        function.returns,
        *(
            arg.annotation
            for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs, args.vararg, args.kwarg)
            if arg
        ),
    ]
    return [parsed(annotation) for annotation in annotations if annotation is not None]


def passed(tree: ast.Module) -> frozenset[str]:
    """Find the names a module passes to a call (`f(X)`, `f(code=X)`) or gives a parameter as its default.

    Where a constant's `Literal` type matters: a parameter may take only some values
    (`code: Literal["invalid-type", ...]`), which `str` doesn't say.

    Returns:
      Them.

    """
    names: set[str] = set()
    node: ast.AST
    for node in of_type(tree, ast.Call, ast.arguments):
        values: list[ast.expr | None] = (
            [*node.args, *(keyword.value for keyword in node.keywords)]
            if isinstance(node, ast.Call)
            else [*cast("ast.arguments", node).defaults, *cast("ast.arguments", node).kw_defaults]
        )
        names.update(value.id for value in values if isinstance(value, ast.Name))
    return frozenset(names)


def is_constant(name: str) -> bool:
    """Check whether pyright takes a name for a constant: letters all capitals (`MAX`, `_DEFAULT_MODE`).

    Returns:
      Whether it does.

    """
    return name.upper() == name and any(char.isalpha() for char in name)


def corrected(
    value: ast.expr,
    found: Inference,
    owner: Owner | None,
    generics: frozenset[str],
    plan: ImportPlan | None,
) -> Inference | None:
    """Write `found` as a type checker sees it: `Self` where the value is one; nothing for a bare generic.

    Nor for a type written with a builtin the module shadows (`ImportPlan.shadowed`: `locale`'s
    `def str`, a Python 2 shim's `str = str` imported): a type checker reads the module's own name
    there, a function or a variable.

    Returns:
      The inference to offer, or `None` if there's none to.

    """
    if plan is not None and not roots(found.annotation).isdisjoint(plan.shadowed):
        return None
    written: str | None
    if (written := None if owner is None else _selfish(value, found, owner)) is not None:
        spelled: str | None = None if plan is None else spelled_self(plan)
        return (
            None
            if spelled is None
            else found._replace(annotation=written.format(spelled), reason=f"{found.reason}: `Self`")
        )
    return None if bare(found.annotation, generics) else found


def binds_defaults(
    value: ast.expr,
    found: Inference,
    function: FunctionDef | None,
    bound: tuple[frozenset[str], frozenset[str]],
    defaulted: frozenset[str],
) -> bool:
    """Check whether a constructor guess writes bare a class read with its defaults where its call binds them.

    `Context(request_context=ctx, server=self)` in a method of `Server(Generic[T])`, `ctx` a
    `RequestContext[T]`: a type checker binds `Context`'s parameters to `T` there, which the bare
    class, read with its defaults (`Context[dict[str, Any]]`), refuses. `bound`: the type variables
    the method's class binds, and the module's own and those it imports; `defaulted`: the classes
    read bare with their defaults (see `Facts.defaulted_generics`).

    Returns:
      Whether the call passes `self` or `cls` of a class binding type variables, or a parameter
      annotated with a type variable.

    """
    if CONSTRUCTOR not in found.kinds or found.annotation not in defaulted or function is None:
        return False
    if not isinstance(value, ast.Call):
        return False
    params: list[ast.arg] = [
        *function.args.posonlyargs,
        *function.args.args,
        *function.args.kwonlyargs,
        *(arg for arg in (function.args.vararg, function.args.kwarg) if arg is not None),
    ]
    typed: set[str] = {
        param.arg
        for param in params
        if param.annotation is not None
        and any(isinstance(node, ast.Name) and node.id in bound[1] for node in walk(param.annotation))
    }
    if bound[0] and params[:1] and params[0].annotation is None:
        typed.add(params[0].arg)  # `self` or `cls`, of a class binding type variables
    given: list[ast.expr] = [*value.args, *(keyword.value for keyword in value.keywords)]
    return any(isinstance(each, ast.Name) and each.id in typed for each in given)


def _selfish(value: ast.expr, found: Inference, owner: Owner) -> str | None:
    """Find how `value`'s type is written with `Self`, if it's one typed as the class.

    `self`, or a `Self` method called on `self`, `cls` or `type(self)`; `type(self)` or
    `self.__class__`, a `type[Self]`; what `cls()`, either of those called, or `__new__` given one
    constructs; a standard-library function's call given `self` that returns its class
    (`copy.copy(self)`); and a conditional of two of them (`self if inplace else self.copy()`).

    Returns:
      Its annotation, `{}` standing for `Self`; or `None` if it isn't one.

    """
    receiver: ast.expr
    method: str
    func: ast.expr
    args: list[ast.expr]
    template: str | None = None
    match value:
        case ast.Name() | ast.Call(func=ast.Name()) | ast.Attribute() if (
            template := _own(value, owner.first)
        ) is not None:
            pass
        case ast.Call(func=func) if _constructs(func, owner.first):
            template = _SELF_ITSELF
        case ast.Call(func=ast.Attribute(attr="__new__"), args=[func, *_]) if _constructs(func, owner.first):
            template = _SELF_ITSELF
        case ast.Call(func=ast.Attribute(value=receiver, attr=method)) if (
            method in owner.selfish and _own(receiver, owner.first) is not None
        ):
            template = _SELF_ITSELF
        # The class only by a type variable its argument binds: the standard library names no other's.
        case ast.Call(args=[*args]) if _STDLIB in found.kinds and any(
            _own(arg, owner.first) == _SELF_ITSELF for arg in args
        ):
            template = _SELF_ITSELF
        case ast.IfExp() if {_selfish(side, found, owner) for side in (value.body, value.orelse)} == {
            _SELF_ITSELF,
        }:
            template = _SELF_ITSELF
        case _:
            pass
    return template if template is not None and found.annotation == template.format(owner.name) else None


def _constructs(func: ast.expr, first: str) -> bool:
    """Check whether a callee is the method's own class: a classmethod's `cls`, or `type(self)`.

    Returns:
      Whether it is.

    """
    return (isinstance(func, ast.Name) and func.id == first != _INSTANCE) or _own(func, first) == _CLASS_OF


def _own(value: ast.expr, first: str) -> str | None:
    """Find how a method's own instance or class is typed with `Self`: `self` or `cls`, or its class.

    Its class: `type(self)`, or `self.__class__`.

    Returns:
      Its annotation, `{}` standing for `Self`; or `None` if `value` is neither.

    """
    name: str
    match value:
        case ast.Name(id=name) if name == first:
            return _SELF_ITSELF
        case (
            ast.Call(func=ast.Name(id=Word.TYPE), args=[ast.Name(id=name)])
            | ast.Attribute(value=ast.Name(id=name), attr="__class__")
        ) if name == first:
            return _CLASS_OF
        case _:
            return None


def spelled_self(plan: ImportPlan) -> str | None:
    """Name `Self` as the module already imports it (`Self`, `te.Self`, `typing.Self`).

    Through an import for type checking alone too, and `typing_extensions` before `typing`. Not an
    import added for it: `typing.Self` is Python 3.11's, and the module may run on older ones.

    Returns:
      The name, or `None` if it doesn't import it.

    """
    bound: dict[str, str] = {**plan.checking.bound, **plan.bound}
    modules: dict[str, str] = {origin: name for name, origin in bound.items() if origin in _TYPING}
    name: str | None = next((name for name, origin in bound.items() if origin in _SELF_ORIGINS), None)
    if name is None and modules:
        name = f"{modules.get(_EXTENSIONS) or next(iter(modules.values()))}.Self"
    return name


def bare(annotation: str, generics: frozenset[str]) -> bool:
    """Check whether an annotation names one of `generics` (as the module spells them) unsubscripted.

    Returns:
      Whether it does: `Box`, `util.OrderedSet`, but not `Box[int]`.

    """
    return bool(generics) and _bare(annotation, generics)


@lru_cache(maxsize=4096)  # a module's fixes are a few types, each asked again and again
def _bare(annotation: str, generics: frozenset[str]) -> bool:
    # `annotation` is always `ast.unparse`'s own output, so it's always valid Python to parse back.
    tree: ast.expr = ast.parse(annotation, mode=EVAL).body
    inner: set[int] = {
        id(node.value) for node in walk(tree) if isinstance(node, ast.Subscript | ast.Attribute)
    }
    return any(
        isinstance(node, ast.Name | ast.Attribute) and id(node) not in inner and ast.unparse(node) in generics
        for node in walk(tree)
    )


def _has_union(found: Inference) -> bool:
    """Check whether an annotation has a union anywhere in it (`list[int | None]`, `Optional[str]`).

    Returns:
      Whether it has.

    """
    # `found.annotation` is always `ast.unparse`'s own output, so it's always valid Python to parse back.
    return any(
        (isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr))
        or (isinstance(node, ast.Name) and node.id in _UNIONS)
        or (isinstance(node, ast.Attribute) and node.attr in _UNIONS)
        for node in ast.walk(ast.parse(found.annotation, mode=EVAL))
    )


def _literal(value: ast.expr) -> bool:
    """Check whether `value` is a literal whose own type a `Literal` can be (a string, a number, a `bool`).

    Returns:
      Whether it is.

    """
    match value:
        case ast.Constant(value=str() | bytes() | int()):  # `bool` is an `int`
            return True
        case ast.UnaryOp(op=ast.USub(), operand=ast.Constant(value=int())):
            return True
        case _:
            return False
