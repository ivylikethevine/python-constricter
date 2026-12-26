"""`--infer-with=mypy`: a type as mypy's `reveal_type` prints it, read as a hint (see `reveal`).

mypy prints a class by its full name (`re.Match[str] | None`, `shapes.models.Shape`), which says
where it's defined: the hint shows the bare name, and what it offers (see `Offered`) is the import
that name takes, as a language server's edits say. Which of those are taken is
`constricter.fix.index.offers`' to judge, as any checker's: a full name whose last part isn't its
module's own (a nested class, `shapes.Outer.Inner`) imports nothing the index has.

Read as text, by what mypy's versions print:

- `builtins.int` is `int`, and a class of the hinted file's own module its bare name, no import;
- `Union[int, None]` and `Optional[int]`, printed where the project's oldest Python has no `X | Y`,
  are `int | None`;
- a literal's `?` (`Literal['a']?`, the value mypy last saw there) is dropped, and an enum's
  member named by its class (`Literal[colors.Color.RED]` is `Literal[Color.RED]`): widening it is
  `constricter.fix.values.hinted`'s;
- a named tuple, printed by its fields (`tuple[str, int, fallback=urllib.parse.ParseResult]`), is
  its class, and a `TypedDict` printed by its keys (`TypedDict(films.Movie, {'name': str})`) its
  own, where it has a name.

Anything else is left as printed, which no file can hold: a function's signature (`def (x: int) ->
str`, a class object's too), a partial type (`<partial list[?]>`), a type variable (``T`-1``). A
type naming two classes by one name (`a.Event | b.Event`) is no hint at all. Nor is what mypy
reveals of a name that isn't a variable's: one bound to a module (`types.ModuleType`, an annotation
that hides the module's members from mypy) and a union's alias (`types.UnionType[int, str]`, one
that ends the alias). Nor two or more literals alone (`Literal['left'] | Literal['right']`) of a
name the file passes on: mypy reveals an alias of literals as its members, a closed set the hint
would widen to a type (`str`) that passes nowhere the alias is asked for. A name only compared,
tested, formatted or read a member of is passed nowhere, and keeps it.
"""

import ast
import functools
import re
from typing import Final, TypeAlias, cast

from constricter.fix.core.known import Offered
from constricter.source.annotations import dotted
from constricter.source.walked import children
from constricter.source.words import EVAL

_BUILTINS: Final = "builtins"
_DOT: Final = "."
_LITERAL: Final = "Literal"
_OPTIONAL: Final = "Optional"
_UNION: Final = "Union"
_UNIONS: Final = frozenset({_UNION, _OPTIONAL})
_TUPLE: Final = "tuple"
_TYPED_DICT: Final = "TypedDict"
_STRING: Final = "string"
_UNSURE: Final = "?"
_FALLBACK: Final = "fallback@"  # a named tuple's `fallback=`, as an operator Python parses
# What mypy reveals of a module's name and of a union's alias (subscripted by its members).
_NOT_VARIABLES: Final = frozenset({"types.ModuleType", "types.UnionType"})
# A string, which is kept whole; a literal's `?`; a named tuple's `fallback=`.
_TOKEN: Final = re.compile(r"""(?P<string>'(?:[^'\\]|\\.)*'|"(?:[^"\\]|\\.)*")|\?|\bfallback=""")
# A union's stand-in (see `_shown`): a name of the union's number, between marks no type's text
# has, in a union with itself.
_MARK: Final = "\0"
_PART: Final = re.compile(rf"{_MARK}(\d+){_MARK} \| {_MARK}\1{_MARK}")
# Each bare name a type takes from another module: the modules it's printed in (one, or it's two classes).
_Origins: TypeAlias = dict[str, set[str]]


def hint(text: str, own: str, *, passed: bool = True) -> tuple[str, Offered | None] | None:
    """Read a type mypy revealed in the module `own` as a hint: what it shows, and what it offers.

    `passed`: whether the name is passed on (an argument, a returned or a stored value), where an
    alias of literals may be asked for.

    Returns:
      The type by its classes' bare names, with the imports they take, if any; `None` for a type
      Python can't parse, a module's or a union alias's, two or more literals alone of a name
      passed on, or one naming two classes by one name.

    """
    try:
        root: ast.expr = ast.parse(_TOKEN.sub(_written, text), mode=EVAL).body
    except SyntaxError:
        return None
    if dotted(root.value if isinstance(root, ast.Subscript) else root) in _NOT_VARIABLES:
        return None
    if passed and sum(_literals(root) or [0]) > 1:
        return None
    origins: _Origins = {}
    shown: str = _shown(_read(root, origins))
    if any(len(modules) > 1 for modules in origins.values()):
        return None
    imports: tuple[str, ...] = tuple(
        f"from {module} import {name}"
        for name, modules in origins.items()
        for module in modules
        if module != own
    )
    return shown, (Offered(shown, imports) if imports else None)


def _literals(node: ast.expr) -> list[int] | None:
    """Count the values of each literal a revealed type is a union of, as mypy's versions print one.

    `Literal['a'] | Literal['b']`, `Union[Literal['a'], Literal['b']]`, `Literal['a', 'b']`.

    Returns:
      Each literal's count; `None` where a member isn't a literal.

    """
    form: str | None = None
    if isinstance(node, ast.Subscript) and isinstance(node.value, ast.Name):
        form = node.value.id
    inner: list[ast.expr] | None = _members(node)
    if inner is None and isinstance(node, ast.Subscript) and form == _UNION:
        inner = list(node.slice.elts) if isinstance(node.slice, ast.Tuple) else [node.slice]
    if inner is None and isinstance(node, ast.Subscript) and form == _LITERAL:
        return [len(node.slice.elts) if isinstance(node.slice, ast.Tuple) else 1]
    if inner is None:
        return None
    counted: list[list[int] | None] = [_literals(each) for each in inner]
    return None if None in counted else [count for each in counted if each is not None for count in each]


def _members(node: ast.expr) -> list[ast.expr] | None:
    """Flatten a union written with `|`, which Python parses as a union of two, each one too.

    Without a call for each member: mypy prints matplotlib's `rcParams` keys as a union of 330
    literals, and one of some hundreds has more members than Python has frames to nest.

    Returns:
      Its members, in its order; `None` where `node` isn't one.

    """
    if not isinstance(node, ast.BinOp) or not isinstance(node.op, ast.BitOr):
        return None
    members: list[ast.expr] = []
    waiting: list[ast.expr | None] = [None, node]  # `None` at its bottom ends it
    each: ast.expr
    for each in iter(waiting.pop, None):
        if isinstance(each, ast.BinOp) and isinstance(each.op, ast.BitOr):
            waiting += [each.right, each.left]
        else:
            members.append(each)
    return members


def _shown(node: ast.expr) -> str:
    """Write an annotation's expression as text, a union's members one after another (see `_members`).

    `ast.unparse` nests a call for each member, so it writes the rest, each union in it a union
    of one name with itself that stands for the union's text: in brackets where the union is.

    Returns:
      It, as `ast.unparse` writes it whole.

    """
    unions: list[str] = []
    whole: ast.Expression = ast.Expression(node)
    waiting: list[ast.AST | None] = [None, whole]  # `None` at its bottom ends it
    parent: ast.AST
    for parent in iter(waiting.pop, None):
        field: str
        for field in parent._fields:
            setattr(parent, field, _stood(cast("object", getattr(parent, field, None)), unions))
        waiting += children(parent)
    return _PART.sub(lambda found: unions[int(found[1])], ast.unparse(whole.body))


def _stood(value: object, unions: list[str]) -> object:
    """Stand a union in a node's field, or each one in its list, by a stand-in (see `_shown`).

    Returns:
      The field's value with them: each union's text is added to `unions`, its stand-in named by
      its place there.

    """
    if isinstance(value, list):
        return [_stood(each, unions) for each in cast("list[object]", value)]
    members: list[ast.expr] | None
    if (members := _members(value) if isinstance(value, ast.expr) else None) is None:
        return value
    unions.append(" | ".join(_shown(each) for each in members))
    name: ast.Name = ast.Name(f"{_MARK}{len(unions) - 1}{_MARK}", ast.Load())
    return ast.BinOp(name, ast.BitOr(), name)


def _written(found: re.Match[str]) -> str:
    """Write one of `_TOKEN`'s matches as Python parses it.

    Returns:
      A string as it is, nothing for a literal's `?`, `_FALLBACK` for a named tuple's `fallback=`.

    """
    if found[_STRING] is not None:
        return found[0]
    return "" if found[0] == _UNSURE else _FALLBACK


def _read(node: ast.expr, origins: _Origins) -> ast.expr:
    """Rewrite a revealed type's expression as an annotation's, noting each class's module in `origins`.

    Returns:
      It.

    """
    spelled: str | None = dotted(node)
    if isinstance(node, ast.Attribute) and spelled is not None:
        return _named(spelled, origins)
    if isinstance(node, ast.Subscript):
        return _subscript(node, origins)
    members: list[ast.expr] | None
    if (members := _members(node)) is not None:
        return functools.reduce(_either, [_read(each, origins) for each in members])
    if isinstance(node, ast.BinOp):
        return ast.BinOp(_read(node.left, origins), node.op, _read(node.right, origins))
    if isinstance(node, ast.Call):
        return _typed_dict(node, origins)
    return node


def _named(spelled: str, origins: _Origins) -> ast.expr:
    """Write a class printed by its full name as its bare one, noting its module in `origins`.

    Returns:
      The name: a builtin's, or one with no module, noted nowhere.

    """
    module: str
    name: str
    module, _, name = spelled.rpartition(_DOT)
    if module and module != _BUILTINS:
        origins.setdefault(name, set()).add(module)
    return ast.Name(name, ast.Load())


def _subscript(node: ast.Subscript, origins: _Origins) -> ast.expr:
    """Rewrite a subscript: a literal's members, a union written with `|`, a named tuple as its class.

    Returns:
      It.

    """
    form: str | None = node.value.id if isinstance(node.value, ast.Name) else None
    whole: bool = isinstance(node.slice, ast.Tuple)
    members: list[ast.expr] = list(node.slice.elts) if isinstance(node.slice, ast.Tuple) else [node.slice]
    if form == _LITERAL:
        named: list[ast.expr] = [_member(each, origins) for each in members]
        return ast.Subscript(node.value, _joined(named, whole=whole), ast.Load())
    read: list[ast.expr] = [_read(each, origins) for each in members]
    if form in _UNIONS and read:
        read += [ast.Constant(None)] if form == _OPTIONAL else []
        return functools.reduce(_either, read)
    last: ast.expr | None = members[-1] if members else None
    if form == _TUPLE and isinstance(last, ast.BinOp) and isinstance(last.op, ast.MatMult):
        return _read(last.right, origins)
    return ast.Subscript(_read(node.value, origins), _joined(read, whole=whole), ast.Load())


def _either(left: ast.expr, right: ast.expr) -> ast.expr:
    """Write a union of two.

    Returns:
      It.

    """
    return ast.BinOp(left, ast.BitOr(), right)


def _joined(members: list[ast.expr], *, whole: bool) -> ast.expr:
    """Write a subscript's members as it had them: a tuple where it was one (`whole`), else the one.

    Returns:
      It.

    """
    return ast.Tuple(members, ast.Load()) if whole else members[0]


def _member(node: ast.expr, origins: _Origins) -> ast.expr:
    """Rewrite a literal's member: an enum's by its class's bare name, any other as it is.

    Returns:
      It.

    """
    spelled: str | None = dotted(node)
    if not isinstance(node, ast.Attribute) or spelled is None:
        return node
    owner: str
    member: str
    owner, _, member = spelled.rpartition(_DOT)
    return ast.Attribute(_named(owner, origins), member, ast.Load())


def _typed_dict(node: ast.Call, origins: _Origins) -> ast.expr:
    """Rewrite a `TypedDict` printed by its keys as its own name, where it has one.

    Returns:
      The name (mypy prints it bare, or quoted before 2.0); any other call as it is.

    """
    first: ast.expr | None = None
    if isinstance(node.func, ast.Name) and node.func.id == _TYPED_DICT and node.args:
        first = node.args[0]
    if isinstance(first, ast.Constant) and isinstance(first.value, str):
        quoted: str = first.value
        return _named(quoted, origins) if all(part.isidentifier() for part in quoted.split(_DOT)) else node
    if first is not None and dotted(first) is not None:
        return _read(first, origins)
    return node
