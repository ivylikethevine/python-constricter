"""A type checker's hint read as an annotation: whether it is one, and its literals widened.

What `constricter.fix.values.hinted` judges a hint's text by, before the names in it.
"""

import ast
import builtins
from collections.abc import Mapping
from typing import Final

from constricter.fix.core.imports import BUILTINS
from constricter.source.annotations import ABSTRACT
from constricter.source.words import Word

_LITERAL: Final = "Literal"
_NONE: Final = "None"
# `collections.abc`'s classes, which a checker prints bare (not `Set`: that's `AbstractSet` to it).
_ABSTRACT: Final = sorted(ABSTRACT | {"Hashable", "MappingView", "Sized"})
# Classes a checker prints by their bare names, and where each is from.
WELL_KNOWN: Final = {
    **{name: f"collections.abc.{name}" for name in _ABSTRACT},
    **{
        name: f"collections.{name}" for name in ("ChainMap", "Counter", "OrderedDict", "defaultdict", "deque")
    },
    **{name: f"re.{name}" for name in ("Match", "Pattern")},
    **{name: f"pathlib.{name}" for name in ("Path", "PosixPath", "PurePath", "WindowsPath")},
    **{
        name: f"io.{name}"
        for name in ("BufferedRandom", "BufferedReader", "BufferedWriter", "BytesIO", "FileIO", "StringIO")
    },
    **{name: f"datetime.{name}" for name in ("date", "datetime", "time", "timedelta", "timezone")},
    **{name: f"subprocess.{name}" for name in ("CompletedProcess", "Popen")},
    "ArgumentParser": "argparse.ArgumentParser",
    "Decimal": "decimal.Decimal",
    "Fraction": "fractions.Fraction",
    "Logger": "logging.Logger",
    "Namespace": "argparse.Namespace",
    "UUID": "uuid.UUID",
    "stat_result": "os.stat_result",
}
# Nodes an annotation is made of: names, attributes, subscripts and their parts, and unions.
_ANNOTATION_NODES: Final = (
    ast.Name,
    ast.Attribute,
    ast.Subscript,
    ast.Tuple,
    ast.List,
    ast.Constant,
    ast.BinOp,
    ast.BitOr,
    ast.Load,
    ast.Starred,  # `tuple[str, *tuple[str, ...]]`
)
_WIDER: Final = {"LiteralString": "str"}
_INT: Final = "int"
# What ty intersects a type with where a truth test narrowed it: `str & ~AlwaysFalsy`.
_TRUTHINESS: Final = frozenset({"AlwaysFalsy", "AlwaysTruthy"})


def is_annotation(root: ast.expr, unions: Mapping[str, str]) -> bool:
    """Check that an expression is an annotation, and says something: not a bare `None`.

    Names, attributes, subscripts and unions, whose only constants are `None` and `...`: not a call
    (`Module("os")`), a signature, or a string. `unions`: the module's type aliases of a union, as
    it spells them (see `Indirect.unions`).

    Returns:
      Whether it is.

    """
    return (
        all(isinstance(node, _ANNOTATION_NODES) for node in ast.walk(root))
        and all(node.value in {None, Ellipsis} for node in ast.walk(root) if isinstance(node, ast.Constant))
        and not (isinstance(root, ast.Constant) and root.value is None)
        and not _mixes(root, unions)
    )


def _mixes(root: ast.expr, unions: Mapping[str, str]) -> bool:
    """Check whether an annotation has a union inside it (`dict[str, int | bytes]`): a mixed container's.

    Its elements are read as one member or another, which no test of the name narrows. An alias of
    a union (`list[Scalar]`, pandas's `Scalar = Union[str, int, ...]`) is one too.

    Returns:
      Whether it does.

    """
    chain: set[int] = _chain(root)
    inner: set[int] = {
        id(name)
        for node in ast.walk(root)
        if isinstance(node, ast.Subscript)
        for name in ast.walk(node.slice)
        if isinstance(name, ast.Name)
    }
    return any(
        (isinstance(node, ast.BinOp) and id(node) not in chain)
        or (isinstance(node, ast.Name) and id(node) in inner and node.id in unions)
        for node in ast.walk(root)
    )


def homogeneous(root: ast.expr) -> ast.expr | None:
    """Widen a tuple with an unpacked variadic part beside other elements to the variadic tuple alone.

    For a concatenation, which basedpyright types precisely (`tuple[str, ...] + (name,)` is
    `tuple[*tuple[str, ...], str]`) where mypy reads typeshed's `tuple[str, ...]` and rejects the
    precise type declared; a display (`(name, *names)`) every checker types precisely. Every other
    element of the variadic part's type widens to it.

    Returns:
      The annotation; `None` where an element is of another type, which no plain tuple holds.

    """
    node: ast.AST
    for node in ast.walk(root):
        if not (isinstance(node, ast.Subscript) and isinstance(node.slice, ast.Tuple)):
            continue
        starred: list[ast.Starred] = [part for part in node.slice.elts if isinstance(part, ast.Starred)]
        element: ast.expr | None
        if len(starred) != 1 or len(node.slice.elts) == 1 or (element := _variadic(starred[0].value)) is None:
            continue
        kept: str = ast.unparse(element)
        if any(ast.unparse(part) != kept for part in node.slice.elts if not isinstance(part, ast.Starred)):
            return None
        node.slice = ast.Tuple([element, ast.Constant(Ellipsis)])
    return root


def _variadic(node: ast.expr) -> ast.expr | None:
    """Read the element type of a variadic tuple, `tuple[T, ...]`.

    Returns:
      `T`, or `None` for anything else (`Ts`, a type variable tuple).

    """
    element: ast.expr
    match node:
        case ast.Subscript(
            value=ast.Name(id=Word.TUPLE),
            slice=ast.Tuple(elts=[element, ast.Constant(value=builtins.Ellipsis)]),
        ):
            return element
        case _:
            return None


def _chain(root: ast.expr) -> set[int]:
    """Find the nodes joining an annotation's outermost union: `A | B` in `A | B | C`.

    Returns:
      Their identities.

    """
    return {id(root)} | _chain(root.left) if isinstance(root, ast.BinOp) else set()


def widen(node: ast.expr) -> ast.expr | None:
    """Widen every `Literal` in an annotation to its values' types, and a union's repeats away.

    Returns:
      The annotation, or `None` if a `Literal` holds something that isn't a plain value.

    """
    name: str
    value: ast.expr
    inner: ast.expr
    elements: list[ast.expr]
    match node:
        case ast.Subscript(value=ast.Name(id=name), slice=inner) if name == _LITERAL:
            members: list[ast.expr] = inner.elts if isinstance(inner, ast.Tuple) else [inner]
            return _union([_literal_type(member) for member in members])
        case ast.BinOp(op=ast.BitOr() | ast.BitAnd()):
            return _joined(node)
        case ast.Subscript(value=value, slice=inner):
            widened: ast.expr | None = widen(inner)
            # A class's own argument may be bound to the literals (`Reader[Literal["frame"]]`).
            # Compared as written: a node built here has no `ctx` before Python 3.13, so its dump differs.
            same: bool = widened is not None and (_holds(value) or ast.unparse(widened) == ast.unparse(inner))
            return ast.Subscript(value, widened) if widened is not None and same else None
        case ast.Tuple(elts=elements) | ast.List(elts=elements):
            parts: list[ast.expr | None] = [widen(element) for element in elements]
            kept: list[ast.expr] = [part for part in parts if part is not None]
            rebuilt: ast.expr = ast.Tuple(kept) if isinstance(node, ast.Tuple) else ast.List(kept)
            return rebuilt if len(kept) == len(parts) else None
        case ast.Name(id=name):
            return ast.Name(_WIDER.get(name, name))
        case _:
            return node


def _holds(head: ast.expr) -> bool:
    """Check whether a subscript's head is a container of any type: a builtin, or `collections.abc`'s.

    Returns:
      Whether it is.

    """
    return isinstance(head, ast.Name) and (head.id in BUILTINS or head.id in WELL_KNOWN)


def _joined(node: ast.BinOp) -> ast.expr | None:
    """Widen a union's members; or read an intersection with a truthiness as its one other member.

    Returns:
      The annotation, or `None` for a member that widens to none, or any other intersection.

    """
    if isinstance(node.op, ast.BitOr):
        return _union([widen(member) for member in union_members(node)])
    types: list[ast.expr] = [part for part in union_members(node, ast.BitAnd) if not _truthiness(part)]
    return widen(types[0]) if len(types) == 1 else None


def _literal_type(member: ast.expr) -> ast.expr | None:
    """Type one `Literal` value: `1` is `int`, `-1` too, `"a"` is `str`, `Color.RED` is `Color`.

    Returns:
      Its type, or `None` for anything else.

    """
    owner: ast.expr
    value: bool | int | str | bytes
    match member:
        case ast.Constant(value=None):
            return member
        case ast.Constant(value=bool() | int() | str() | bytes() as value):
            return ast.Name(type(value).__name__)
        case ast.UnaryOp(op=ast.USub(), operand=ast.Constant(value=int())):
            return ast.Name(_INT)
        case ast.Attribute(value=owner):
            return owner
        case _:
            return None


def union_members(node: ast.expr, joined: type[ast.operator] = ast.BitOr) -> list[ast.expr]:
    """Flatten a union (`A | B | C`) into its members; or, `joined` by `&`, an intersection.

    Returns:
      Them, in order.

    """
    if isinstance(node, ast.BinOp) and isinstance(node.op, joined):
        return [*union_members(node.left, joined), *union_members(node.right, joined)]
    return [node]


def _truthiness(node: ast.expr) -> bool:
    """Check whether an intersection's member only says its value is true, or false (`~AlwaysFalsy`).

    Returns:
      Whether it does.

    """
    name: str
    match node:
        case ast.UnaryOp(op=ast.Invert(), operand=ast.Name(id=name)):
            return name in _TRUTHINESS
        case _:
            return False


def _union(members: list[ast.expr | None]) -> ast.expr | None:
    """Join members into a union, each once, in order (`None` last, as it's conventionally written).

    Returns:
      The union (a single member alone), or `None` if any member is.

    """
    seen: dict[str, ast.expr] = {}
    member: ast.expr | None
    for member in members:
        if member is None:
            return None
        part: ast.expr
        for part in union_members(member):
            _ = seen.setdefault(ast.unparse(part), part)
    ordered: list[ast.expr] = sorted(seen.values(), key=lambda part: ast.unparse(part) == _NONE)
    union: ast.expr = ordered[0]
    for member in ordered[1:]:
        union = ast.BinOp(union, ast.BitOr(), member)
    return union
