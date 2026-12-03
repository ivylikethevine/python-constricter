"""LVA017: a string literal written where it's used, not named once (opt-in).

A string literal is reported where it's an operand: compared by `==`, `!=`, `in` or `not in` (or an
element of the tuple, list or set display something is sought in), matched by a `case`, passed to a
call, subscripted with, returned, or joined by `+` or given to `%`. Such a value has no name: each
copy is typed again by hand, and a type checker holds none of them to the others.

Left alone, as no value of the program's: an annotation's strings (a `cast`'s type, a `Literal`'s
members, a `TypeAlias`'s value and a `type` statement's too), what makes a type (`TypeVar("T")`,
`NewType`, a functional `NamedTuple`), a dunder name (`"__main__"`) and what binds one (`__all__`),
a `%` format's template, and a string of one character or none. An f-string's text is no literal.

Named already, and clean whatever it holds: the value of a `Final` constant, of an enum's member,
and of a module's constant, an upper-case name the module binds once.

The code only reports: a fix would have to name the constant.
"""

import ast
import re
from collections.abc import Iterator
from typing import Final, NamedTuple, Self, cast

from constricter.fix.values.called import ENUM_FACTORIES, TYPING_FACTORIES
from constricter.fix.values.doubts import bound_once, is_constant
from constricter.offences import UNNAMED_LITERAL, Offence, at
from constricter.source.annotations import node_name
from constricter.source.declarations import imported_from
from constricter.source.syntax import FUNCTION_DEFS
from constricter.source.walked import classes, of_type

_SHOWN: Final = 40  # the most of a literal a message quotes
_ELLIPSIS: Final = "..."
_DUNDER: Final[re.Pattern[str]] = re.compile(r"__\w+__")
_ENUM_MODULES: Final = frozenset({"enum"})
_ENUM_ENDINGS: Final = ("Enum", "Flag")  # how `enum`'s classes' names end
_TYPE_MODULES: Final = frozenset({"enum", "typing", "typing_extensions"})
# What makes a type or names one, by its own name: however it was imported.
_TYPE_MAKERS: Final = frozenset({*TYPING_FACTORIES, *ENUM_FACTORIES, "ForwardRef", "cast", "namedtuple"})
# The builtin classes a subscript of is a type: a string in one is a forward reference.
_GENERICS: Final = frozenset({"dict", "frozenset", "list", "set", "tuple", "type"})
_FINAL: Final = "Final"
_TYPE_ALIAS: Final = "TypeAlias"  # the annotation, and the node class of `type X = ...` (Python 3.12+)
_TYPE_PARAMS: Final = "type_params"  # a `def`'s, a class's or a `type` statement's own (Python 3.12+)
_COMPARED: Final = (ast.Eq, ast.NotEq, ast.In, ast.NotIn)
_SOUGHT_IN: Final = (ast.In, ast.NotIn)
_DISPLAYS: Final = (ast.Tuple, ast.List, ast.Set)
_OPERATIONS: Final = (
    ast.Compare,
    ast.Call,
    ast.Subscript,
    ast.Return,
    ast.BinOp,
    ast.MatchValue,
    ast.MatchMapping,
)


def unnamed(tree: ast.Module) -> list[Offence]:
    """Report each string literal written as an operand (see the module docstring).

    Returns:
      One offence (LVA017) a literal, named by its text, cut short where it's long.

    """
    left: set[int] = _left_alone(tree)
    found: dict[int, Offence] = {}
    node: ast.AST
    for node in of_type(tree, *_OPERATIONS):
        operand: ast.expr
        for operand in _operands(node):
            if (
                isinstance(operand, ast.Constant)
                and isinstance(operand.value, str)
                and id(operand) not in left
                and _counts(operand.value)
            ):
                found[id(operand)] = Offence(*at(operand), _shown(operand.value), UNNAMED_LITERAL)
    return list(found.values())


def _counts(text: str) -> bool:
    """Check whether a literal's text is one to name: longer than a character, and no dunder name.

    Returns:
      Whether it is.

    """
    return len(text) > 1 and _DUNDER.fullmatch(text) is None


def _shown(text: str) -> str:
    return text if len(text) <= _SHOWN else f"{text[: _SHOWN - len(_ELLIPSIS)]}{_ELLIPSIS}"


def _operands(node: ast.AST) -> Iterator[ast.expr]:
    """Walk the operands of one operation: what a string literal is reported as.

    Yields:
      Each, a literal or not; a `%`'s template isn't one.

    """
    returned: ast.expr
    match node:
        case ast.Compare():
            yield from _compared(node)
        case ast.Call():
            yield from [*node.args, *[keyword.value for keyword in node.keywords]]
        case ast.Subscript():
            yield node.slice
        case ast.Return(value=ast.expr() as returned):
            yield returned
        case ast.BinOp(op=ast.Add()):
            yield from [node.left, node.right]
        case ast.BinOp(op=ast.Mod()):
            yield from [node.right, *_elements(node.right)]
        case ast.MatchValue():
            yield node.value
        case ast.MatchMapping():
            yield from node.keys
        case _:
            pass


def _compared(node: ast.Compare) -> Iterator[ast.expr]:
    """Walk what a comparison holds to each other by `==`, `!=`, `in` or `not in`.

    Yields:
      Both sides of each such operator, and the elements of a display something is sought in.

    """
    sides: list[ast.expr] = [node.left, *node.comparators]
    place: int
    operator: ast.cmpop
    for place, operator in enumerate(node.ops):
        if isinstance(operator, _COMPARED):
            yield from sides[place : place + 2]
        if isinstance(operator, _SOUGHT_IN):
            yield from _elements(sides[place + 1])


def _elements(node: ast.expr) -> list[ast.expr]:
    """List a tuple, list or set display's elements.

    Returns:
      Them; none for anything else.

    """
    return node.elts if isinstance(node, _DISPLAYS) else []


def _left_alone(tree: ast.Module) -> set[int]:
    """Find every node of the module no literal is reported in.

    Returns:
      Their `id`s: each annotation's, type's and named value's, and all inside them.

    """
    roots: list[ast.AST] = [*_annotations(tree), *_types(tree), *_named(tree), *_dunders(tree)]
    return {id(inner) for root in roots for inner in ast.walk(root)}


def _annotations(tree: ast.Module) -> Iterator[ast.AST]:
    """Walk what the module writes as a type, where a string is a forward reference.

    Yields:
      Each annotation, each alias's value, each type parameter and each subscript of a type.

    """
    typing: _Typing = _Typing.of(tree)
    node: ast.AST
    annotation: ast.expr
    for node in of_type(tree, ast.arg, ast.AnnAssign, ast.Subscript, ast.ClassDef, *FUNCTION_DEFS):
        match node:
            case ast.arg(annotation=ast.expr() as annotation):
                yield annotation
            case ast.AnnAssign():
                yield node.annotation
                if node_name(node.annotation) == _TYPE_ALIAS and node.value is not None:
                    yield node.value
            case ast.Subscript() if typing.subscripted(node.value):
                yield node.slice
            case ast.FunctionDef() | ast.AsyncFunctionDef() | ast.ClassDef():
                yield from _signature(node)
            case _:
                pass
    stmt: ast.stmt
    for stmt in tree.body:
        if type(stmt).__name__ == _TYPE_ALIAS:  # `type X = ...`, which Python 3.11's `ast` doesn't have
            yield stmt


def _signature(node: ast.FunctionDef | ast.AsyncFunctionDef | ast.ClassDef) -> Iterator[ast.AST]:
    """Walk a definition's own types: its return's, and its type parameters' bounds.

    Yields:
      Each.

    """
    if not isinstance(node, ast.ClassDef) and node.returns is not None:
        yield node.returns
    yield from cast("list[ast.AST]", getattr(node, _TYPE_PARAMS, []))


class _Typing(NamedTuple):
    """How a module names what `typing`, `typing_extensions` and `enum` give.

    `names`: what it imports from them, as it binds each; `modules`: the modules themselves, as it
    binds them (`import typing as t`).
    """

    names: frozenset[str]
    modules: frozenset[str]

    @classmethod
    def of(cls, tree: ast.Module) -> Self:
        """Read a module's top-level imports of them.

        Returns:
          The names.

        """
        modules: set[str] = {
            alias.asname or alias.name
            for stmt in tree.body
            if isinstance(stmt, ast.Import)
            for alias in stmt.names
            if alias.name in _TYPE_MODULES
        }
        return cls(imported_from(tree, _TYPE_MODULES), frozenset(modules))

    def gives(self, node: ast.expr) -> bool:
        """Check whether an expression names one of theirs: `Literal`, `typing.Annotated`, `t.cast`.

        Returns:
          Whether it does.

        """
        name: str
        match node:
            case ast.Name(id=name):
                return name in self.names
            case ast.Attribute(value=ast.Name(id=name)):
                return name in self.modules
            case _:
                return False

    def subscripted(self, head: ast.expr) -> bool:
        """Check whether a subscript's head is a type's: one of theirs, or a builtin class by its name.

        Returns:
          Whether it is: `Literal`, `typing.Annotated`, `list`.

        """
        return self.gives(head) or (isinstance(head, ast.Name) and head.id in _GENERICS)


def _types(tree: ast.Module) -> Iterator[ast.AST]:
    """Walk the calls that make a type or name one, whose strings are its name and its parts.

    Yields:
      Each call of what `typing` or `enum` gives the module, or of what's named as their own.

    """
    typing: _Typing = _Typing.of(tree)
    node: ast.AST
    for node in of_type(tree, ast.Call):
        callee: ast.expr = cast("ast.Call", node).func
        if node_name(callee) in _TYPE_MAKERS or typing.gives(callee):
            yield node


def _named(tree: ast.Module) -> Iterator[ast.AST]:
    """Walk the values the module names once: a string in one is clean, an operand or not.

    Yields:
      Each `Final` constant's value, each enum member's, and each module constant's.

    """
    node: ast.AST
    for node in of_type(tree, ast.AnnAssign):
        declared: ast.AnnAssign = cast("ast.AnnAssign", node)
        final: ast.expr = (
            declared.annotation.value
            if isinstance(declared.annotation, ast.Subscript)
            else declared.annotation
        )
        if node_name(final) == _FINAL and declared.value is not None:
            yield declared.value
    enums: frozenset[str] = imported_from(tree, _ENUM_MODULES)
    owner: ast.ClassDef
    for owner in classes(tree):
        if any(node_name(base) in enums or node_name(base).endswith(_ENUM_ENDINGS) for base in owner.bases):
            yield from (member for member in owner.body if isinstance(member, ast.Assign | ast.AnnAssign))
    once: frozenset[str] = bound_once(tree)
    stmt: ast.stmt
    for stmt in tree.body:
        if any(is_constant(name) and name in once for name in _targets(stmt)):
            yield stmt


def _targets(stmt: ast.stmt) -> list[str]:
    """Name what a plain or annotated assignment binds.

    Returns:
      Its targets that are names; none for any other statement.

    """
    targets: list[ast.expr] = []
    match stmt:
        case ast.Assign():
            targets = stmt.targets
        case ast.AnnAssign() | ast.AugAssign():
            targets = [stmt.target]
        case _:
            pass
    return [target.id for target in targets if isinstance(target, ast.Name)]


def _dunders(tree: ast.Module) -> Iterator[ast.AST]:
    """Walk the statements that bind a dunder name, or call a method of one (`__all__.append`).

    Yields:
      Each.

    """
    node: ast.AST
    receiver: str
    for node in of_type(tree, ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Expr):
        match node:
            case ast.Expr(value=ast.Call(func=ast.Attribute(value=ast.Name(id=receiver)))):
                if _DUNDER.fullmatch(receiver):
                    yield node
            case ast.Assign() | ast.AnnAssign() | ast.AugAssign():
                if any(_DUNDER.fullmatch(name) for name in _targets(node)):
                    yield node
            case _:
                pass
