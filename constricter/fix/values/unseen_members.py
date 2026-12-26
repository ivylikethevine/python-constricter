"""What a class's instances hold that a type checker reading no body takes for anything.

A property (or a `cached_property`) declaring no return, and an attribute a method stores a call's
result in on `self`, where the function called declares no return: mealie's `self.repos`, and
`self.db = get_repositories(session)`. Read here from one class's body; gathered through its bases
by `constricter.rules.widened.unseen_members` (the module's own) and
`constricter.fix.index.beyond.unseen` (another checked file's).
"""

import ast
from collections import Counter
from collections.abc import Collection, Mapping
from typing import Final, NamedTuple

from constricter.empty import Empty
from constricter.source.annotations import dotted, node_name
from constricter.source.syntax import FUNCTION_DEFS, FunctionDef
from constricter.source.walked import classes, walk

_SELF: Final = "self"
_PROPERTIES: Final = frozenset({"property", "cached_property"})  # what makes a method an attribute's read


class Unseen(NamedTuple):
    """One class's own: its properties declaring no return, and what its methods store calls in.

    `stores`: each attribute a method stores a call's result in on `self`, with the functions
    called, as written (`db`, with `get_repositories`): unseen where one of them declares no return.
    """

    properties: frozenset[str] = frozenset()
    # A plain `dict`, not a `MappingProxyType`: the CLI's worker processes are sent it, pickled.
    stores: Mapping[str, frozenset[str]] = Empty()


def read_class(node: ast.ClassDef) -> Unseen:
    """Read a class's `Unseen` from its body.

    Returns:
      It.

    """
    methods: list[FunctionDef] = [stmt for stmt in node.body if isinstance(stmt, FUNCTION_DEFS)]
    stores: dict[str, set[str]] = {}
    receiver: str
    name: str
    func: ast.expr
    spelled: str | None
    method: FunctionDef
    for method in methods:
        each: ast.AST
        for each in walk(method):
            match each:
                case ast.Assign(
                    targets=[ast.Attribute(value=ast.Name(id=receiver), attr=name)],
                    value=ast.Call(func=func),
                ) if receiver == _SELF and (spelled := dotted(func)) is not None:
                    stores.setdefault(name, set()).add(spelled)
                case _:
                    pass
    return Unseen(
        frozenset(
            method.name
            for method in methods
            if method.returns is None
            and not method.type_comment
            and any(node_name(decorator) in _PROPERTIES for decorator in method.decorator_list)
        ),
        {name: frozenset(called) for name, called in stores.items()},
    )


def own_members(found: Unseen, bound: Collection[str], untyped: Collection[str]) -> set[str]:
    """Name a class's own unseen members, where `untyped` are the functions declaring no return.

    `bound`: the names its body binds, which a stored attribute among them is declared by.

    Returns:
      Its properties, and the attributes it stores a call of one of `untyped` in and doesn't bind.

    """
    stored: set[str] = {name for name, called in found.stores.items() if not called.isdisjoint(untyped)}
    return set(found.properties) | (stored - set(bound))


def by_class(tree: ast.Module) -> dict[str, Unseen]:
    """Read each class a module defines once that has a property or a store of its own.

    Returns:
      Each one's `Unseen`, by its name.

    """
    defined: list[ast.ClassDef] = list(classes(tree))
    count: Counter[str] = Counter(node.name for node in defined)
    found: dict[str, Unseen] = {node.name: read_class(node) for node in defined if count[node.name] == 1}
    return {name: each for name, each in found.items() if each.properties or each.stores}
