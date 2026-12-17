"""Quoted annotations: a string annotation as the expression it quotes, and a quoted part as its text."""

import ast
from functools import lru_cache
from typing import Final

from constricter.offences import BUILTIN_GENERICS, UNION_SYNTAX
from constricter.source.memos import per_file
from constricter.source.words import EVAL

_LITERAL: Final = "Literal"  # its strings are values, not quoted types
_ANNOTATED: Final = "Annotated"  # its first argument alone is a type
_QUOTES: Final = frozenset("'\"")
_QUALIFIERS: Final = frozenset({"ClassVar", "Final"})  # around an attribute's type


def _head(node: ast.expr) -> str:
    """Read the last name a subscript's head is written with (`Literal`, for `typing.Literal`).

    Returns:
      It.

    """
    return ast.unparse(node).rpartition(".")[2]


@per_file
@lru_cache(maxsize=256)
def parsed(annotation: ast.expr) -> ast.expr:
    """Unwrap a string annotation.

    `is_vague` and `depth` both call this on the same annotation; cached so it's parsed once.

    Returns:
      Its parsed expression, or the annotation itself if it isn't a string.

    """
    if isinstance(annotation, ast.Constant) and isinstance(annotation.value, str):
        try:
            return ast.parse(annotation.value, mode=EVAL).body
        except SyntaxError:
            return annotation
    return annotation


def written(annotation: ast.expr) -> str:
    """Write an annotation as text `--fix` infers from: a quoted one, or a quoted part, as what it quotes.

    `"list[Node]"` and `list["Node"]` are both `list[Node]`. Not a `Literal`'s strings, nor an
    `Annotated`'s metadata, which are values; nor a string that isn't an expression.

    Returns:
      The text.

    """
    text: str = ast.unparse(annotation)
    return ast.unparse(_unquoted(annotation)) if _QUOTES.intersection(text) else text


def unqualified(annotation: ast.expr) -> str:
    """Write an attribute's annotation (see `written`), less the `ClassVar` or `Final` around its type.

    Returns:
      The text; nothing for a bare `Final`, which leaves the type to the value.

    """
    name: str
    inner: ast.expr
    match annotation:
        case ast.Name(id=name) | ast.Attribute(attr=name) if name in _QUALIFIERS:
            return ""
        case ast.Subscript(value=ast.Name(id=name) | ast.Attribute(attr=name), slice=inner) if (
            name in _QUALIFIERS
        ):
            return unqualified(inner)
        case _:
            return written(annotation)


def _unquoted(node: ast.expr) -> ast.expr:
    """Rebuild an annotation with each quoted type in it read as an expression (see `written`).

    Returns:
      The annotation: a new tree wherever it differs (the module's own is shared).

    """
    head: ast.expr
    inner: ast.expr
    first: ast.expr
    rest: list[ast.expr]
    parts: list[ast.expr]
    left: ast.expr
    right: ast.expr
    found: ast.expr = node
    match node:
        case ast.Constant(value=str()):
            found = parsed(node)
            found = found if found is node else _unquoted(found)
        case ast.Subscript(value=head) if _head(head) == _LITERAL:
            pass
        case ast.Subscript(value=head, slice=ast.Tuple(elts=[first, *rest])) if _head(head) == _ANNOTATED:
            found = ast.Subscript(head, ast.Tuple([_unquoted(first), *rest]))
        case ast.Subscript(value=head, slice=inner):
            found = ast.Subscript(head, _unquoted(inner))
        case ast.Tuple(elts=parts):
            found = ast.Tuple([_unquoted(part) for part in parts])
        case ast.List(elts=parts):
            found = ast.List([_unquoted(part) for part in parts])
        case ast.BinOp(left=left, op=ast.BitOr(), right=right):
            found = ast.BinOp(_unquoted(left), ast.BitOr(), _unquoted(right))
        case _:
            pass
    return found


def quote(annotation: str) -> str:
    """Quote an annotation: in double quotes, unless it has one or a backslash (a `Literal`'s string).

    Returns:
      It, as a string literal.

    """
    plain: bool = not {'"', "\\"} & set(annotation)
    return f'"{annotation}"' if plain else ast.unparse(ast.Constant(annotation))


@lru_cache(maxsize=4096)  # a module's fixes are a few types, each asked again and again
def newer(annotation: str, oldest: tuple[int, int] | None) -> bool:
    """Check whether `annotation` is written as Pythons from `oldest` on don't all read a type.

    A union by `|` before 3.10, any subscript before 3.9 (a builtin or standard-library class's).

    Returns:
      Whether it is; never where `oldest` isn't known, or the annotation is quoted already.

    """
    if oldest is None or oldest >= UNION_SYNTAX or annotation.startswith(('"', "'")):
        return False
    return any(
        (isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr))
        or (oldest < BUILTIN_GENERICS and isinstance(node, ast.Subscript))
        for node in ast.walk(ast.parse(annotation, mode=EVAL))
    )
