"""`--infer-with` in a scope: a binding typed by the type checkers' hints for it, where usable."""

import ast
import re
from collections.abc import Mapping
from types import EllipsisType, NoneType
from typing import TYPE_CHECKING, Final, TypeAlias

from constricter.fix.core.known import Guessed, Hints, Inference
from constricter.fix.values import hinted
from constricter.fix.values.doubts import Facts, bare, narrowing, none_tested, says_self, undeclared
from constricter.fix.values.inference import foreign_compared
from constricter.offences import UNSEEN
from constricter.rules.scoped import Reading
from constricter.source.annotations import dotted, is_composite, node_name, words
from constricter.source.flow import members
from constricter.source.walked import walk
from constricter.source.words import EVAL

if TYPE_CHECKING:
    from constricter.source.syntax import FunctionDef

_NONE: Final = "None"
_BOOL: Final = "bool"
_SELF_WORD: Final = re.compile(r"\bSelf\b")  # `Self` in an annotation, `typing.Self` too
_Values: TypeAlias = Mapping[str, ast.expr]  # a function's names bound once, each to its value
# The functions declaring no return, as the module spells them, and such members of a method's class.
_Untyped: TypeAlias = tuple[frozenset[str], frozenset[str]]
_SELF: Final = "self"
_LITERAL: Final = "Literal"
_CLASS_OF: Final = "type["  # how a hint writes a class object's type


def hint(scope: Reading, target: ast.Name, value: ast.expr | None = None) -> Inference | None:
    """Type `target` by the type checkers' hints for it (`--infer-with`): the first the file can use.

    `value`: what a plain assignment binds it to. One hinted `TypeAlias` is declared an alias,
    in a module body, where it's written as a type made of others (not a bare class's alias,
    which declared one loses the class's type parameters). Where a later checker's usable hint
    gives the same type, the fix rests on their agreement too (`hinted.AGREED`), a set of its own.
    Where any checker's hint holds a flag's one value beside other types (`hinted.flagged`), no
    checker's hint types it.

    Returns:
      The inference (a guess), or `None`.

    """
    where: tuple[int, int] = (target.lineno, target.end_col_offset or 0)
    composite: bool = (
        value is not None and scope.kind.function is None and is_composite(value) and _type_expression(value)
    )
    hints: tuple[Hints, ...] = scope.settings.hints
    flag: bool = any(each.kind == hinted.KIND and hinted.flagged(each.types.get(where, "")) for each in hints)
    place: int
    found: Hints
    for place, found in enumerate(hints):
        if flag and found.kind == hinted.KIND:
            continue
        # Not used at all where not offered: what follows from it would rest on it unseen.
        text: str | None = (
            found.types.get(where) if scope.settings.checks.fixes.allows(frozenset({found.kind})) else None
        )
        typed: str | None
        if text == hinted.ALIAS:
            if composite and (typed := hinted.type_alias(scope.settings.known, target.lineno)) is not None:
                return hinted.inference(typed, found)
            continue
        if text is None or (typed := _usable(scope, target, value, found, text)) is None:
            continue
        agreeing: int = 1
        other: Hints
        said: str | None
        for other in hints[place + 1 :] if _agreeable(scope, found) else ():
            said = other.types.get(where) if other.kind == hinted.KIND else None
            agreeing += said is not None and _usable(scope, target, value, other, said) == typed
        made: Inference = hinted.inference(typed, found, agreeing)
        if found.kind == hinted.KIND and _unseen(scope, value):
            made = made._replace(kinds=made.kinds | {UNSEEN})
        return made
    return None


def _unseen(scope: Reading, value: ast.expr | None) -> bool:
    """Check whether a value rests on a call of a checked function that declares no return.

    mealie's `repos.groups.get_by_slug_or_id(...)`, after `repos = get_repositories(session)`: mypy
    reads such a call as `Any`, and everything read from it, where the other checkers infer the
    function's return; their hint is a type the project's own mypy never checked (`UNSEEN`). So is
    what a method reads on `self` of a property declaring no return, or of an attribute stored from
    such a call (`self.repos.households.get_one(...)`: see `widened.unseen_members`). The value's
    root is followed through the calls, attributes, subscripts and awaits it's read through, and
    the function's names bound once, by a plain assignment, to their values. One of those names
    an earlier round of this run annotated by a guess (`Hints.guessed`) is followed too: mypy,
    which reads the call as `Any`, hints what's read from `repos` only once it's
    `repos: AllRepositories`, and that annotation is no more checked than the call was.

    Returns:
      Whether it does.

    """
    facts: Facts = scope.settings.facts
    owner: str = scope.settings.owners.get(id(scope.kind.function), "")
    untyped: _Untyped = (facts.untyped | facts.undeclared, facts.unseen.get(owner, frozenset()))
    if value is None or not any(untyped):
        return False
    guessed: Guessed = frozenset[tuple[int, str]]().union(*(found.guessed for found in scope.settings.hints))
    return _rooted(value, untyped, _assigned_once(scope.kind.function, guessed), frozenset())


def _rooted(node: ast.expr, untyped: _Untyped, assigned: _Values, seen: frozenset[str]) -> bool:
    """Follow a value to its root, as `_unseen` does, a name not twice.

    Returns:
      Whether it's a call of one of `untyped`'s functions, or a read of one of its members on `self`.

    """
    spelled: str | None = dotted(node.func) if isinstance(node, ast.Call) else None
    if spelled is not None and spelled in untyped[0] and spelled.partition(".")[0] not in assigned:
        return True
    inner: ast.expr
    name: str
    receiver: str
    match node:
        case ast.Attribute(value=ast.Name(id=receiver), attr=name) if (
            receiver == _SELF and name in untyped[1]
        ):
            return True
        case (
            ast.Call(func=inner)
            | ast.Attribute(value=inner)
            | ast.Subscript(value=inner)
            | ast.Await(value=inner)
        ):
            return _rooted(inner, untyped, assigned, seen)
        case ast.Name(id=name) if name in assigned and name not in seen:
            return _rooted(assigned[name], untyped, assigned, seen | {name})
        case _:
            return False


def _assigned_once(function: "FunctionDef | None", guessed: Guessed) -> dict[str, ast.expr]:
    """Find what a function's names bound once, by a plain assignment and nothing else, are bound to.

    `guessed`: the names an earlier round annotated by a guess, by line: each one's assignment is
    as plain as it was (see `_unseen`).

    Returns:
      Each such name's value; none at a module's level.

    """
    if function is None:
        return {}
    counts: dict[str, int] = {}
    values: dict[str, ast.expr] = {}
    node: ast.AST
    for node in walk(function):
        if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
            counts[node.id] = counts.get(node.id, 0) + 1
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name):
            values[node.targets[0].id] = node.value
        if (
            isinstance(node, ast.AnnAssign)
            and node.value is not None
            and isinstance(node.target, ast.Name)
            and (node.target.lineno, node.target.id) in guessed
        ):
            values[node.target.id] = node.value
    return {name: value for name, value in values.items() if counts.get(name) == 1}


def _type_expression(value: ast.expr) -> bool:
    """Check whether a subscript or a union could be a type: no number, no bytes, no call in it.

    nibabel's `MAX_FLOAT = sctypes["float"][-1]`, a class a dict's list holds, which a checker
    hints an alias: a value, not a type expression, which `TypeAlias` declared makes an error. A
    `Literal`'s values are its own.

    Returns:
      Whether it could.

    """
    literal: set[int] = {
        id(inner)
        for node in ast.walk(value)
        if isinstance(node, ast.Subscript) and node_name(node.value) == _LITERAL
        for inner in ast.walk(node.slice)
    }
    return not any(
        id(node) not in literal
        and (
            isinstance(node, ast.Call)
            or (isinstance(node, ast.Constant) and not isinstance(node.value, str | NoneType | EllipsisType))
        )
        for node in ast.walk(value)
    )


def _agreeable(scope: Reading, found: Hints) -> bool:  # a checker's hint, where its agreement is offered
    return found.kind == hinted.KIND and scope.settings.checks.fixes.allows(frozenset({hinted.AGREED}))


def _usable(scope: Reading, target: ast.Name, value: ast.expr | None, found: Hints, text: str) -> str | None:
    """Write a checker's hint `text` for `target` as the file can use it (see `hint`).

    Returns:
      The annotation, `None` added where the function tests for it; `None` where it can't be used.

    """
    where: tuple[int, int] = (target.lineno, target.end_col_offset or 0)
    typed: str | None = hinted.hinted(
        text,
        scope.settings.known,
        hinted.Site(
            scope.settings.checks.nesting,
            # A module body's annotation is evaluated there: only what's bound before it.
            target.lineno if scope.kind.function is None else None,
            isinstance(value, ast.BinOp),
        ),
        found.offered.get(where),
    )
    if typed is None:
        return None
    typed = _optional(scope, target.id, typed)
    if (
        # A generic class a checker prints bare has arguments it doesn't know.
        bare(typed, scope.settings.facts.generics)
        or hinted.renames(target.id, typed, local=scope.kind.function is not None)
        or _undeclared(scope, typed)
        or _misread(scope, target.id, typed)
        or _foreign_bool(scope, value, typed)
        | _misbinds(scope, target.id, typed)
        # Each of those reads the hint alone, so all four are asked.
        | _holds_its_type(value, typed)
        | _aliased_class(scope, value, typed)
    ):
        return None
    return typed


def _aliased_class(scope: Reading, value: ast.expr | None, annotation: str) -> bool:
    """Check whether a hint for a call's result names an alias of a class's type.

    uvicorn's `instance = self.app(scope)`, `app` an `ASGI2Application` (`type[ASGI2Protocol]`):
    basedpyright prints the instance by the alias its class was read through, which as an
    annotation names the class itself.

    Returns:
      Whether it does, whole or as a member of its union.

    """
    named: frozenset[str] = members(annotation) or frozenset({annotation})
    return isinstance(value, ast.Call) and bool(named & scope.settings.facts.class_aliases)


def _holds_its_type(value: ast.expr | None, annotation: str) -> bool:
    """Check whether a hint for a display names, as a type, a name the display holds.

    `[_pythonParser]`, hinted `list[_pythonParser]`, and `(str, bytes)` under `str = str`, hinted
    `tuple[str, bytes]`: basedpyright prints a class object read through a name the module binds
    to the class as that name, not as `type[...]`, so the hint says each one is an instance of
    itself.

    Returns:
      Whether it does, with no `type[...]` in it: one with any says which of them are classes.

    """
    held: list[ast.expr]
    match value:
        case ast.List(elts=held) | ast.Tuple(elts=held) | ast.Set(elts=held) | ast.Dict(values=held):
            names: set[str] = {each.id for each in held if isinstance(each, ast.Name)}
            return _CLASS_OF not in annotation and bool(names.intersection(words(annotation)))
        case _:
            return False


def _misbinds(scope: Reading, name: str, annotation: str) -> bool:
    """Check whether a hint names a module's variable, or is for a name the module declares otherwise.

    urllib3's `SSLContext = None`, before a `try:` imports the class: a variable to a type checker,
    so `context: SSLContext` is no type. pydantic's `if TYPE_CHECKING: IPvAnyAddress = ...`, beside
    an `else:` defining `class IPvAnyAddress`: at the module's level, the name is that declaration,
    and the hint (`str`, read from the alias's string) annotates nothing.

    Returns:
      Whether it does.

    """
    facts: Facts = scope.settings.facts
    if scope.kind.function is None and scope.kind.owner is None and name in facts.defined:
        return True
    tree: ast.Expression = ast.parse(annotation, mode=EVAL)  # as `hinted.hinted` wrote it
    rooted: set[int] = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    return any(
        isinstance(node, ast.Name) and id(node) not in rooted and node.id in facts.valued - facts.defined
        for node in ast.walk(tree)
    )


def _foreign_bool(scope: Reading, value: ast.expr | None, annotation: str) -> bool:
    """Check whether a `bool` hint is for a comparison of another class's value (see `foreign_compared`).

    A numpy value's comparison, printed `bool`, is a `numpy.bool` to mypy.

    Returns:
      Whether it is.

    """
    return (
        annotation == _BOOL
        and value is not None
        and foreign_compared(value, scope.settings.known, scope.inferred.types)
    )


def _optional(scope: Reading, name: str, annotation: str) -> str:
    """Add `None` to a hint for a name this scope's function compares with `None`, if it lacks one.

    The hint is the first value's type as the checker reads it; a test for `None` says the author
    expects one (`rec = fairy.record`, hinted `Record`, then `if rec is not None`), and the
    package's own checker may read the value as `Record | None`.

    Returns:
      The annotation, `None` added where the test says so.

    """
    function: FunctionDef | None
    if (function := scope.kind.function) is None or name not in none_tested(function):
        return annotation
    return annotation if _NONE in (members(annotation) or ()) else f"{annotation} | {_NONE}"


def _misread(scope: Reading, name: str, annotation: str) -> bool:
    """Check whether a hint is one this scope's function reads otherwise than declared.

    A union for a name it never tests: used as it is, it's taken for one of its members
    (`opt.cb`, hinted `Option | None`), which the union declared would make an error; tested
    (`if opt is None`), a checker narrows it. And any hint for a name it returns where its
    signature says `Self`: the checker hints the class, which isn't `Self`. And a hint naming
    `Self` where its signature doesn't: pyrefly takes `self` for `Self` everywhere
    (`type(self)(...)`, `self[mask]`), mypy only there, and for its class elsewhere. And one
    naming a type variable for a name it raises (`_raised_variable`).

    Returns:
      Whether it is.

    """
    function: FunctionDef | None
    if (function := scope.kind.function) is None:
        return False
    if _SELF_WORD.search(annotation) is not None and not says_self(function):
        return True
    if _raised_variable(scope, function, name, annotation):
        return True
    if len(scope.inferred.members(annotation)) > 1:  # an alias of a union is one
        return name not in narrowing(function)
    return says_self(function) and any(
        isinstance(node.value, ast.Name) and node.value.id == name
        for node in ast.walk(function)
        if isinstance(node, ast.Return)
    )


def _raised_variable(scope: Reading, function: "FunctionDef", name: str, annotation: str) -> bool:
    """Check whether a hint naming a type variable is for a name this scope's `function` raises.

    langchain-core's `first_exception = r`, under `if isinstance(r, Exception):`, where `r` is an
    `Output`: mypy prints a type variable narrowed by `isinstance` as the variable, so the hint is
    `Output | None`, and `raise first_exception` then raises what's no exception.

    Returns:
      Whether it is.

    """
    if not scope.settings.facts.type_vars.intersection(words(annotation)):
        return False
    return any(
        isinstance(raised, ast.Name) and raised.id == name
        for node in walk(function)
        if isinstance(node, ast.Raise)
        for raised in (node.exc, node.cause)
    )


def _undeclared(scope: Reading, annotation: str) -> bool:
    """Check whether a hint names a type variable this scope's function doesn't declare.

    See `undeclared`.

    Returns:
      Whether it does.

    """
    facts: Facts = scope.settings.facts
    function: FunctionDef | None = scope.kind.function
    owner: str | None = None if function is None else scope.settings.owners.get(id(function))
    return undeclared(annotation, function, facts.type_vars, facts.bound.get(owner or "", frozenset()))
