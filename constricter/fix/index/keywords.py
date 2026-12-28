"""The keywords an installed class's methods taking `**kwargs` name, for `--fix` (see `Classes.keywords`).

A call on a checked subclass passing a keyword past them reaches what only an override reads
(streamlink's `schema=`, read by its `HTTPSession.request()`, given to `requests.Session.get`), so
the method's declared return isn't what the call gives.
"""

import ast
from collections.abc import Iterable, Mapping
from typing import TYPE_CHECKING, Final

from constricter.fix.index.modules import Module
from constricter.fix.index.project import DEPTH
from constricter.fix.index.stubs.declared import Class, Declarations, Param, Signature
from constricter.source.annotations import dotted
from constricter.source.words import EVAL

if TYPE_CHECKING:
    from constricter.fix.core.known import Origin

_BY_KEYWORD: Final = frozenset({"e", "k"})  # the parameters a call may pass by keyword (see `Param`)
_KWARGS: Final = "w"  # a signature's `**kwargs` (see `Param`)
_UNPACK: Final = "Unpack"
_TYPED_DICT: Final = "TypedDict"
_DOT: Final = "."


def opened(
    modules: Mapping[str, Module],
    line: tuple[Module, str],
    names: Iterable[str],
) -> dict[str, frozenset[str]]:
    """Name the keywords an installed class's methods' signatures take, for each of `names` taking `**kwargs`.

    Those it defines once (see `Class.opened`): its named parameters, and the keys of a `TypedDict`
    its `**kwargs` is declared to unpack (`Unpack[GetKwargs]`), where the index reads them.

    Returns:
      Each of `names` that takes `**kwargs`, with them.

    """
    declared: Declarations | None = line[0].declared
    # One defined under a test of the Python version, say, isn't read.
    signatures: Mapping[str, Signature] = (
        {} if declared is None or line[1] not in declared.classes else declared.classes[line[1]].opened
    )
    return {method: _named(modules, line[0], signatures[method]) for method in signatures.keys() & names}


def _named(modules: Mapping[str, Module], module: Module, signature: Signature) -> frozenset[str]:
    """Name the keywords a signature taking `**kwargs` names (see `opened`).

    Returns:
      Its parameters a call may pass by keyword, and its `Unpack`ed `TypedDict`'s keys.

    """
    named: set[str] = {param[0] for param in signature.params if param[1] in _BY_KEYWORD}
    unpacked: frozenset[str] = frozenset()
    param: Param
    for param in signature.params:
        if param[1] == _KWARGS and param[3] is not None:
            node: ast.expr = ast.parse(param[3], mode=EVAL).body
            if isinstance(node, ast.Subscript) and (dotted(node.value) or "").rpartition(_DOT)[2] == _UNPACK:
                unpacked = _typed_dict_keys(modules, module, ast.unparse(node.slice), DEPTH) or unpacked
    return frozenset(named | unpacked)


def _typed_dict_keys(
    modules: Mapping[str, Module],
    module: Module,
    text: str,
    depth: int,
) -> frozenset[str] | None:
    """Read a `TypedDict`'s keys, its bases' too, as `module` names it (`_t.GetKwargs`).

    Returns:
      Them; `None` where the index reads it or a base not, or past `depth` bases.

    """
    found: tuple[Module, Class] | None
    if (found := _declared_class(modules, module, text, depth)) is None:
        return None
    keys: set[str] = set(found[1].attributes)
    base: str
    for base in found[1].bases:
        if base.rpartition(_DOT)[2] == _TYPED_DICT:
            continue
        more: frozenset[str] | None
        if (more := _typed_dict_keys(modules, found[0], base, depth - 1) if depth else None) is None:
            return None
        keys |= more
    return frozenset(keys)


def _declared_class(
    modules: Mapping[str, Module],
    module: Module,
    text: str,
    depth: int,
) -> tuple[Module, Class] | None:
    """Find the installed module's class `text` names in `module`, through its imports, for type checking too.

    Returns:
      Its module and its record (see `Declarations.classes`); `None` for one the index hasn't read.

    """
    declared: Declarations | None = module.declared
    if declared is not None and text in declared.classes:
        return module, declared.classes[text]
    first: str
    rest: str
    first, _, rest = text.partition(_DOT)
    origin: Origin | None = module.names.get(first) or module.guarded.get(first)
    if origin is None or not depth:
        return None
    path: list[str] = [
        *([origin[0]] if origin[0] else []),
        *([origin[1]] if origin[1] else []),
        *(rest.split(_DOT) if rest else []),
    ]
    onward: Module | None = modules.get(_DOT.join(path[:-1]))
    if onward is None or onward is module:
        return None
    return _declared_class(modules, onward, path[-1], depth - 1)
