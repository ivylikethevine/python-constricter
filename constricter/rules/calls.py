"""What a module passes checked files' functions whose parameters aren't all annotated (`observed`).

Each call to one is recorded with what `--fix` knows each argument's type to be where it's made: in a
function, by that function's scope; elsewhere (a module or class body, a lambda), by the value alone.
Only a type made of builtins alone counts (`int`, `list[str]`, not a union): another's spelling may
mean nothing in the callee's module, and a union is what a check narrows. A guess counts, with what
it rests on: `--unsafe-fixes` writes it, and the next run would take it as certain. A function
used any way but called (a callback, a stored reference) escapes: its callers can't all be known.
A name the calling function binds itself isn't the module's function, whatever it's called.
"""

import ast
from collections.abc import Mapping, Sequence
from dataclasses import replace
from enum import StrEnum
from typing import Final, cast

from constricter.fix.core.known import (
    PARAM,
    Call,
    Callee,
    ImportPlan,
    Inference,
    Known,
    LibraryNames,
    Observed,
    Passed,
    Seeds,
)
from constricter.fix.index import annotated, callers, fixtures
from constricter.fix.libraries import stdlib
from constricter.fix.values import reads
from constricter.fix.values.guesses import guessing
from constricter.fix.values.inference import inference, scalar
from constricter.rules.scope import Scope, guesses_in
from constricter.rules.scoped import Seeded, Settings
from constricter.source.annotations import dotted
from constricter.source.decorators import FIXTURES, is_fixture
from constricter.source.decorators import spelled as decorated_as
from constricter.source.flow import members
from constricter.source.syntax import FunctionDef, Start, has_within, own_nodes
from constricter.source.walked import classes, of_type
from constricter.source.words import EVAL

_PARAMETRIZE: Final = "parametrize"
_TEST: Final = "test"  # how pytest's test functions' names start
_NONE: Final = "None"  # says nothing of what the parameter's other callers pass, nor what it's for
_DEFINED: Final = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)  # what binds a name, inside
_REQUEST: Final = "request"  # the parameter pytest gives a fixture its request by
_DOT: Final = "."  # in a class's spelling: what the module imports it through (`t.Row`)
_PARAMS: Final = "params"  # `pytest.fixture`'s keyword: the values `request.param` takes in turn
# A literal default's class, by its name, the annotation: not `None`'s, nor `complex`'s, nor `...`'s.
_DEFAULTED: Final = frozenset({"bool", "int", "float", "str", "bytes"})
_SIGNED: Final = (ast.USub, ast.UAdd)  # `-1`, `+1`: a number's sign around its literal
_NUMBERS: Final = frozenset({"int", "float"})  # what a sign goes on


class _Text(StrEnum):
    """The strings this module's `case`s match: a pattern reads a bare name as a capture."""

    PARAMETRIZE = _PARAMETRIZE


def observed(
    tree: ast.Module,
    scopes: Sequence[Scope],
    known: Known,
    callees: Mapping[str, Callee],
) -> Observed:
    """Find what the module passes, and does with, the functions in `callees` (as it spells them).

    Returns:
      Each one's calls, and those that escape.

    """
    named: list[tuple[ast.AST, str]]
    if not (named := _naming(tree, callees) if callees else []):
        return Observed()
    owner: dict[int, Scope]  # each such node's innermost function scope, by `id()`
    bound: dict[int, frozenset[str]]  # each of those functions' own names, by its scope's `id()`
    owner, bound = _owning(scopes, [node for node, _ in named])
    called: set[int] = {id(node.func) for node in cast("list[ast.Call]", of_type(tree, ast.Call))}
    calls: dict[Callee, list[Call]] = {}
    escaped: set[Callee] = set()
    node: ast.AST
    spelled: str
    for node, spelled in named:
        where: Scope | None = owner.get(id(node))
        if where is not None and spelled.partition(".")[0] in bound[id(where)]:
            continue
        if isinstance(node, ast.Call):
            calls.setdefault(callees[spelled], []).append(_call(node, where, known))
        elif id(node) not in called and isinstance(cast("ast.Name", node).ctx, ast.Load):
            escaped.add(callees[spelled])
    return Observed({callee: tuple(found) for callee, found in calls.items()}, frozenset(escaped))


def _owning(
    scopes: Sequence[Scope],
    named: Sequence[ast.AST],
) -> tuple[dict[int, Scope], dict[int, frozenset[str]]]:
    """Find the innermost function scope of each node in `named`, and what each such function binds.

    Only the functions one of them is in are walked: most have none.

    Returns:
      Each node's scope, by the node's `id()` (none for one outside any function's own body); and
      each of those scopes' function's own names, by the scope's `id()`.

    """
    wanted: set[int] = {id(node) for node in named}
    starts: list[Start] = sorted(
        (cast("ast.expr", node).lineno, cast("ast.expr", node).col_offset) for node in named
    )
    owner: dict[int, Scope] = {}
    bound: dict[int, frozenset[str]] = {}
    scope: Scope
    for scope in scopes:
        if scope.kind.function is not None and has_within(starts, scope.kind.function):
            nodes: list[ast.AST] = list(own_nodes(scope.kind.function.body))
            owner.update((id(node), scope) for node in nodes if id(node) in wanted)
            bound[id(scope)] = _bound(scope.kind.function, nodes)
    return owner, bound


def _naming(tree: ast.Module, callees: Mapping[str, Callee]) -> list[tuple[ast.AST, str]]:
    """Find the module's calls, names and attributes that spell one of `callees`.

    From its one shared walk, each looked at only if its last name is one of theirs.

    Returns:
      Each such node, with what it spells (a call's callee), calls first, each kind in the walk's order.

    """
    last: frozenset[str] = frozenset(spelled.rpartition(".")[2] for spelled in callees)
    found: list[tuple[ast.AST, str]] = []
    node: ast.AST
    for node in of_type(tree, ast.Call, ast.Name, ast.Attribute):
        target: ast.AST = node.func if isinstance(node, ast.Call) else node
        name: str = (
            target.id
            if isinstance(target, ast.Name)
            else target.attr
            if isinstance(target, ast.Attribute)
            else ""
        )
        spelled: str | None = dotted(cast("ast.expr", target)) if name in last else None
        if spelled is not None and spelled in callees:
            found.append((node, spelled))
    return found


def _bound(
    function: ast.FunctionDef | ast.AsyncFunctionDef,
    nodes: Sequence[ast.AST],
    *,
    imports: bool = True,
) -> frozenset[str]:
    """Name what a function binds itself: its parameters, and what it assigns or (`imports`) imports.

    Returns:
      Them.

    """
    args: ast.arguments = function.args
    params: list[ast.arg | None] = [*args.posonlyargs, *args.args, *args.kwonlyargs, args.vararg, args.kwarg]
    return frozenset(
        [
            *(arg.arg for arg in params if arg is not None),
            *(node.id for node in nodes if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load)),
            *(
                (alias.asname or alias.name).partition(".")[0]
                for node in nodes
                if imports and isinstance(node, ast.Import | ast.ImportFrom)
                for alias in node.names
            ),
            *(node.name for node in nodes if isinstance(node, _DEFINED)),
        ],
    )


def _call(call: ast.Call, where: Scope | None, known: Known) -> Call:
    """Read one call's arguments' types (see the module docstring).

    Returns:
      Them; a call unpacking `*args` or `**kwargs` is only marked so.

    """
    if any(isinstance(arg, ast.Starred) for arg in call.args) or any(k.arg is None for k in call.keywords):
        return Call(unpacked=True)
    return Call(
        tuple(_type(arg, where, known) for arg in call.args),
        tuple((keyword.arg or "", _type(keyword.value, where, known)) for keyword in call.keywords),
    )


def _type(value: ast.expr, where: Scope | None, known: Known) -> Passed | None:
    """Type one argument, with builtins alone (see the module docstring).

    Returns:
      Its type, and what it rests on if it's a guess; or `None`.

    """
    typed: Inference | None
    guess: tuple[bool, frozenset[str]]
    if where is None:
        typed = inference(value, known, {})
        guess = guessing(value, known, frozenset(), {}, {})
    else:
        typed = inference(value, where.settings.known, where.inferred.types)
        guess = guesses_in(where, [value])
    if typed is None or not plain(typed.annotation, known):
        return None
    return typed.annotation, guess[1] if guess[0] else frozenset()


def plain(annotation: str, known: Known) -> bool:
    """Check an annotation is made of builtins alone, none of them rebound, and isn't a union.

    Returns:
      Whether it is.

    """
    tree: ast.expr = ast.parse(annotation, mode=EVAL).body
    return (
        annotation != _NONE
        and len(members(annotation) or ()) == 1
        and all(
            isinstance(node, ast.Name) and known.is_builtin(node.id)
            for node in ast.walk(tree)
            if isinstance(node, ast.Name | ast.Attribute)
        )
    )


def keyed(tree: ast.Module, typed: Seeds) -> dict[int, Mapping[str, Passed]]:
    """Key what every call passes the module's top-level functions' parameters by each function's `id()`.

    A nested function or method of the same name isn't the one its callers call.

    Returns:
      Each function's parameters' types.

    """
    return {
        id(stmt): typed[stmt.name]
        for stmt in tree.body
        if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef) and stmt.name in typed
    }


def seed_parameters(scope: Scope, func: FunctionDef, named: Sequence[ast.arg]) -> None:
    """Type the unannotated parameters every call passes one type (see `fix.index.callers`), as guesses.

    Else one whose members the function reads are one class's the module has (see `fix.values.reads`).
    Then, of those with no default, one whose name the checked files annotate alike (see
    `fix.index.consistent`), but a test's or a fixture's, which pytest gives by name. Not one the
    function binds again itself, whose type a guess from outside it wouldn't be after.
    """
    seeded: Seeded = scope.settings.parameters or Seeded()
    typed: Mapping[str, Passed] = seeded.callers.get(id(func), {})
    injected: Mapping[str, Passed] = _injected(seeded, func, scope.settings.known)
    varied: Passed | None = _varied(func)
    unannotated: list[str] = [arg.arg for arg in named if arg.annotation is None]
    bare: frozenset[str] = (
        frozenset()
        if not seeded.named.keys() & unannotated or func.name.startswith(_TEST) or is_fixture(func)
        else frozenset(arg.arg for arg in annotated.required(func.args))
    )
    reading: frozenset[str] = reads.readable(
        seeded.reads,
        func,
        [name for name in unannotated if name not in scope.inferred.types],
    )
    # Its own nodes are walked only where a parameter may be given a type: most functions have none.
    if not (
        (varied is not None and any(arg.arg == _REQUEST for arg in named))
        or reading
        or any(
            name in typed or name in injected or (name in bare and name in seeded.named)
            for name in unannotated
        )
    ):
        return
    nodes: list[ast.AST] = list(own_nodes(func.body))
    rebound: set[str] = {
        node.id for node in nodes if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load)
    }
    read: dict[str, str] = _read(
        nodes,
        [name for name in unannotated if name in reading and name not in rebound],
        rebound | {arg.arg for arg in named},
        seeded.reads,
    )
    arg: ast.arg
    for arg in named:
        given: Passed | None = typed.get(arg.arg)
        if varied is not None and arg.arg == _REQUEST and arg.arg not in rebound:
            scope.inferred.learn(f"{arg.arg}{PARAM}", *varied)
        if arg.annotation is not None or arg.arg in rebound:
            continue
        if arg.arg in injected:
            scope.inferred.learn(arg.arg, *injected[arg.arg])
        elif given is not None and plain(given[0], scope.settings.known):
            scope.inferred.learn(arg.arg, given[0], frozenset({callers.KIND}) | given[1])
        elif arg.arg in read:
            _learn_read(scope, arg.arg, read[arg.arg], seeded.reads)
        elif arg.arg in seeded.named and arg.arg in bare:
            scope.inferred.learn(arg.arg, *seeded.named[arg.arg])


def seed_defaults(scope: Scope, func: FunctionDef, named: Sequence[ast.arg]) -> None:
    """Type the bare parameters no guess typed by their literal defaults, for LVA015 (see `default_type`).

    Certain, as a checker types one: `x=0` is an `int` in the function, so what it computes from `x`
    is typed too, and LVA015's fix writes it where the check ends with it so. Not one the function
    binds again, whose type its own bindings decide.
    """
    given: dict[int, ast.expr] = defaults(func.args)
    candidates: dict[str, str] = {}
    arg: ast.arg
    for arg in named:
        typed: str | None = default_type(given.get(id(arg)))
        if typed is not None and arg.annotation is None and arg.arg not in scope.inferred.types:
            candidates[arg.arg] = typed
    if not candidates:  # most functions: no bare parameter with a literal default
        return
    rebound: set[str] = {
        node.id
        for node in own_nodes(func.body)
        if isinstance(node, ast.Name) and not isinstance(node.ctx, ast.Load)
    }
    name: str
    for name, typed in candidates.items():
        if name not in rebound:
            scope.inferred.learn(name, typed, None)


def defaults(args: ast.arguments) -> dict[int, ast.expr]:
    """Pair each parameter that has a default with it: the positional ones' last, the keyword-only ones'.

    Returns:
      Each default, by its parameter's `id()`.

    """
    positional: list[ast.arg] = [*args.posonlyargs, *args.args]
    defaulted: list[ast.arg] = positional[len(positional) - len(args.defaults) :]
    found: dict[int, ast.expr] = {
        id(arg): default for arg, default in zip(defaulted, args.defaults, strict=True)
    }
    found.update(
        (id(arg), default) for arg, default in zip(args.kwonlyargs, args.kw_defaults, strict=True) if default
    )
    return found


def default_type(default: ast.expr | None) -> str | None:
    """Name a literal default's type: a `bool`, `int`, `float`, `str` or `bytes`, a number signed or not.

    Returns:
      It; `None` for no default, `None` itself, or anything else.

    """
    value: ast.expr | None = default
    if isinstance(value, ast.UnaryOp) and isinstance(value.op, _SIGNED):
        value = value.operand
        if not (isinstance(value, ast.Constant) and type(value.value).__name__ in _NUMBERS):
            return None  # `-True`, `-x`: no number's literal
    if not isinstance(value, ast.Constant):
        return None
    name: str = type(value.value).__name__
    return name if name in _DEFAULTED else None


def _learn_read(scope: Scope, name: str, owner: str, owned: Mapping[str, reads.Members]) -> None:
    """Type the parameter `name` as the class `reads` gave it, where the module can write that class."""
    spelled: str | None
    if (spelled := _spelled(owner, owned, scope.settings.known)) is not None:
        scope.inferred.learn(name, spelled, frozenset({reads.KIND}))


def _spelled(owner: str, owned: Mapping[str, reads.Members], known: Known) -> str | None:
    """Spell the class `reads` typed a parameter as: a module class as it is, a library one through an import.

    Returns:
      The name, or `None` where the module can't write a library class's (see `ImportPlan.spell`).

    """
    if owner in owned:
        return owner
    plan: ImportPlan | None = known.names.plan
    return None if plan is None else plan.spell(owner)


def _read(
    nodes: Sequence[ast.AST],
    untyped: Sequence[str],
    bound: set[str],
    owned: Mapping[str, reads.Members],
) -> dict[str, str]:
    """Type the parameters of `untyped` by what a function's `nodes` read of them (see `fix.values.reads`).

    `owned`: the module's classes' members. A class the function's own names (`bound`) shadow isn't its.

    Returns:
      Each typed one's class, by its name; none, without looking, where there's none to type.

    """
    if not untyped:
        return {}
    return {
        name: owner
        for name, owner in reads.typed(nodes, untyped, owned).items()
        if owner.partition(_DOT)[0] not in bound
    }


def _injected(seeded: Seeded, func: FunctionDef, known: Known) -> Mapping[str, Passed]:
    """Type the parameters pytest gives a test or a fixture: its fixtures' values, and `parametrize`'s.

    A fixture the module's tests can take (see `fix.index.fixtures`), by its name, or else one of
    pytest's own (`tmp_path`, a `Path`: see `fixtures.STDLIB_OWN`); and, before them, a name
    `@pytest.mark.parametrize` gives literals of one type, on the function or (`Seeded.marked`) its
    class. Guesses (`fixture`).

    Returns:
      Each such parameter's type and what it rests on; nothing for any other function.

    """
    if not (func.name.startswith(_TEST) or is_fixture(func)):
        return {}
    classed: Mapping[str, Passed] = seeded.marked.get(id(func), {})
    return {**_own(func, known), **seeded.fixtures, **classed, **_parametrized(func.decorator_list)}


def _own(func: FunctionDef, known: Known) -> dict[str, Passed]:
    """Type the parameters of `func` that name pytest's own fixtures (see `fixtures.STDLIB_OWN`).

    Returns:
      Each one's type, as the module can write it, a guess resting on `fixture`.

    """
    plan: ImportPlan | None = known.names.plan
    args: ast.arguments = func.args
    named: set[str] = {arg.arg for arg in (*args.posonlyargs, *args.args, *args.kwonlyargs)}
    found: dict[str, Passed] = {}
    name: str
    for name in sorted(fixtures.STDLIB_OWN.keys() & named):
        spelled: str | None
        if (spelled := None if plan is None else plan.spell(fixtures.STDLIB_OWN[name])) is not None:
            found[name] = (spelled, frozenset({fixtures.KIND}))
    return found


def marked(tree: ast.Module) -> dict[int, Mapping[str, Passed]]:
    """Type the names `@pytest.mark.parametrize` on a class gives each of its methods (see `_parametrized`).

    Returns:
      Each such method's, by its `id()`: those directly in a class decorated so.

    """
    found: dict[int, Mapping[str, Passed]] = {}
    node: ast.ClassDef
    for node in classes(tree):
        typed: dict[str, Passed]
        if typed := _parametrized(node.decorator_list):
            found.update(
                (id(stmt), typed)
                for stmt in node.body
                if isinstance(stmt, ast.FunctionDef | ast.AsyncFunctionDef)
            )
    return found


def _varied(func: FunctionDef) -> Passed | None:
    """Type what a fixture's `request.param` gives: its decorator's `params`, literals of one type.

    Returns:
      The type, a guess resting on `fixture` (a test's indirect `parametrize` may give another); or
      `None` for any other function, or `params` not written out so.

    """
    params: list[ast.expr] = [
        keyword.value
        for decorator in func.decorator_list
        if isinstance(decorator, ast.Call) and decorated_as(decorator) in FIXTURES
        for keyword in decorator.keywords
        if keyword.arg == _PARAMS
    ]
    cases: list[ast.expr] = list(params[0].elts) if params and isinstance(params[0], ast.List) else []
    return _one_scalar({scalar(case) for case in cases})


def _one_scalar(types: set[str | None]) -> Passed | None:
    """Type values of one scalar type, as a guess resting on `fixture`.

    Returns:
      It; `None` where they're of several types, of one not known, or `None`.

    """
    only: str | None = next(iter(types)) if len(types) == 1 else None
    return None if only is None or only == _NONE else (only, frozenset({fixtures.KIND}))


def _parametrized(decorators: Sequence[ast.expr]) -> dict[str, Passed]:
    """Type the names `@pytest.mark.parametrize` decorators give a function literals of one type each.

    `"n"` with `[1, 2]`, or `"n, s"` (or `("n", "s")`) with `[(1, "a"), (2, "b")]`.

    Returns:
      Each one's type, a guess resting on `fixture`.

    """
    found: dict[str, Passed] = {}
    decorator: ast.expr
    for decorator in decorators:
        names: list[str]
        rows: list[list[ast.expr]]
        names, rows = _cases(decorator)
        at: int
        name: str
        for at, name in enumerate(names):
            passed: Passed | None = _one_scalar(
                {scalar(row[at]) if len(row) == len(names) else None for row in rows},
            )
            if passed is not None:
                found[name] = passed
    return found


def _cases(decorator: ast.expr) -> tuple[list[str], list[list[ast.expr]]]:
    """Read a `parametrize` decorator: the names it gives values, and each case's values.

    Returns:
      Them; no names for any other decorator, or one whose names or cases aren't written out.

    """
    names: ast.expr
    cases: list[ast.expr]
    parts: list[ast.expr]
    text: str
    match decorator:
        case ast.Call(func=ast.Attribute(attr=_Text.PARAMETRIZE), args=[names, ast.List(elts=cases), *_]):
            pass
        case _:
            return [], []
    found: list[str]
    match names:
        case ast.Constant(value=str() as text):
            found = [part.strip() for part in text.split(",")]
        case ast.Tuple(elts=parts) | ast.List(elts=parts) if all(
            isinstance(part, ast.Constant) and isinstance(part.value, str) for part in parts
        ):
            found = [str(cast("ast.Constant", part).value) for part in parts]
        case _:
            return [], []
    if len(found) == 1:
        return found, [[case] for case in cases]
    return found, [list(case.elts) if isinstance(case, ast.Tuple | ast.List) else [] for case in cases]


def unshadowed(settings: Settings, function: FunctionDef) -> Settings:
    """Fit the standard-library names a function is checked knowing to what it binds itself.

    A parameter, local, import or nested definition named `getpid` isn't `os.getpid`, whatever the
    module imports; a name its own imports alone bind is what they import (`import os`, in its
    body). The functions inside it are checked knowing the same.

    Returns:
      The settings, with those names; the same settings if it binds none of them.

    """
    names: LibraryNames = settings.known.names
    rebound: Mapping[str, Sequence[Start]] | None = settings.facts.rebound
    lazy: Sequence[Start] | None = settings.facts.lazy
    # Most functions bind none: no name the module imports, and no import. They aren't walked.
    if (
        rebound is not None
        and lazy is not None
        and not has_within(lazy, function)
        and not any(has_within(rebound[name], function) for name in names.stdlib.keys() & rebound.keys())
    ):
        return settings
    nodes: list[ast.AST] = list(own_nodes(function.body))
    bound: frozenset[str] = _bound(function, nodes)
    own: dict[str, str] = _own_imports(nodes, _bound(function, nodes, imports=False))
    if not (names.stdlib.keys() & bound or own):
        return settings
    stdlib_names: dict[str, str] = {
        name: origin for name, origin in names.stdlib.items() if name not in bound
    } | own
    return replace(settings, known=replace(settings.known, names=names._replace(stdlib=stdlib_names)))


def _own_imports(nodes: Sequence[ast.AST], assigned: frozenset[str]) -> dict[str, str]:
    """Map the names a function's own imports bind to what they are in the standard library.

    Not a name it binds another way too (`assigned`), nor one two imports bind to different things.

    Returns:
      Each name, mapped to its dotted origin (see `stdlib.origins`).

    """
    origins: dict[str, set[str | None]] = {}
    node: ast.AST
    for node in nodes:
        if isinstance(node, ast.Import | ast.ImportFrom):
            known: dict[str, str] = stdlib.imported([node])
            alias: ast.alias
            for alias in node.names:
                name: str = (alias.asname or alias.name).partition(".")[0]
                origins.setdefault(name, set()).add(known.get(name))
    return {
        name: origin
        for name, found in origins.items()
        if name not in assigned and len(found) == 1
        for origin in found
        if origin is not None
    }
