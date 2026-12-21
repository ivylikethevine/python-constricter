"""The order the CLI checks files in: each after those whose unannotated functions it calls.

So their `return`s are known when it's checked (see `spelling.returned`); files calling each other's
functions (a cycle in the graph `linked.needs` gives) form one component. Without `by_name`, a
method called by its name alone (`loose.needs`) orders nothing: those edges make the longest chains
of a parallel check. A file calling one (`Plan.late`) is then checked again once the order is done,
where what it imports returns anew, and so are the files reading what that changed
(`Plan.readers`).
"""

from collections import Counter
from collections.abc import Iterator, Mapping, Sequence
from pathlib import Path
from typing import NamedTuple, TypeAlias

from constricter.empty import Empty
from constricter.fix.index import awaits, fixtures, linked, loose, managed, project
from constricter.fix.index.modules import SUFFIX
from constricter.fix.index.project import Index

_Visit: TypeAlias = tuple[str, Iterator[str]]  # a module in the graph, and its callees still to visit


class Plan(NamedTuple):
    """The order to check files in (see `plan`), and the module each one's `returned` goes to."""

    components: list[list[int]]  # files importing each other, by their index in the paths; callees first
    after: list[frozenset[int]]  # the components each one's files import unannotated functions from
    names: dict[int, str]  # each file's module name, if it's the only file with it
    of: dict[int, int]  # each file's component
    # Without `by_name`: the files calling another's methods by name alone, which may be checked
    # before it; and the files reading each module's returns, by any edge, by its name.
    late: frozenset[int] = frozenset()
    readers: Mapping[str, frozenset[int]] = Empty()

    def rechecked(self) -> frozenset[str]:
        """Name the modules a check may check again knowing others' returns anew (`Index.rechecked`).

        Returns:
          A cycle's, and the late files'.

        """
        return frozenset(
            self.names[at]
            for files in self.components
            for at in files
            if at in self.names and (len(files) > 1 or at in self.late)
        )


def plan(catalog: Index, paths: Sequence[Path], *, by_name: bool = True) -> Plan:
    """Order the files in `paths` for checking: each after the files whose unannotated functions it calls.

    Those it imports and calls (through re-exports, or an imported module), so their `return`s are known
    when it's checked (see `returned`); files calling each other's (a cycle) are one component. A
    file `catalog` doesn't have, or one of several with the same module name, is one on its own.
    Without `by_name`, a method called by its name alone orders nothing (see the module docstring).

    Returns:
      The components, callees first, and what each comes after; each file's module, and its
      component; and without `by_name`, the late files and each module's readers.

    """
    names: list[str | None] = [project.module_name(path) if path.suffix == SUFFIX else None for path in paths]
    counts: Counter[str | None] = Counter(names)
    unique: dict[str, int] = {
        name: at
        for at, name in enumerate(names)
        if name is not None and counts[name] == 1 and name in catalog.modules
    }
    by_names: dict[str, set[str]] = {
        name: (loose.needs(catalog, catalog.modules[name]) & unique.keys()) - {name}
        for name in sorted(unique)
    }
    graph: dict[str, list[str]] = {
        name: sorted(
            (
                linked.needs(catalog, catalog.modules[name])
                | (by_names[name] if by_name else set[str]())
                | managed.needs(catalog, catalog.modules[name])
                | awaits.needs(catalog, catalog.modules[name])
                | fixtures.needed(catalog, name)
            )
            & unique.keys(),
        )
        for name in sorted(unique)
    }
    components: list[list[int]] = []
    after: list[frozenset[int]] = []
    component: dict[str, int] = {}
    members: frozenset[str]
    for members in _Components(graph):  # callees' components first
        member: str
        for member in members:
            component[member] = len(components)
        after.append(
            frozenset(
                component[callee] for member in members for callee in graph[member] if callee not in members
            ),
        )
        components.append(sorted(unique[member] for member in members))
    at: int
    for at in sorted(set(range(len(paths))) - set(unique.values())):
        components.append([at])
        after.append(frozenset())
    return Plan(
        components,
        after,
        {at: name for name, at in unique.items()},
        {at: part for part, files in enumerate(components) for at in files},
        frozenset() if by_name else frozenset(unique[name] for name, callees in by_names.items() if callees),
        Empty() if by_name else _readers(unique, graph, by_names),
    )


def _readers(
    unique: Mapping[str, int],
    graph: Mapping[str, Sequence[str]],
    by_names: Mapping[str, set[str]],
) -> dict[str, frozenset[int]]:
    """Find the files reading each module's returns, by an edge of the order or a method's name.

    Returns:
      Each module's, by its name: the files' indexes.

    """
    readers: dict[str, set[int]] = {}
    name: str
    for name in sorted(unique):
        callee: str
        for callee in {*graph[name], *by_names[name]} - {name}:
            readers.setdefault(callee, set()).add(unique[name])
    return {callee: frozenset(each) for callee, each in readers.items()}


class _Components:
    """A graph's strongly connected components (Tarjan's, with a stack of its own: chains can be long)."""

    def __init__(self, graph: Mapping[str, Sequence[str]]) -> None:
        """Start on `graph`: each node's successors."""
        self.graph: Mapping[str, Sequence[str]] = graph
        self.order: dict[str, int] = {}  # each node visited, and when
        self.low: dict[str, int] = {}  # the earliest node on the stack each node reaches
        self.stack: list[str] = []
        self.on_stack: set[str] = set()

    def __iter__(self) -> Iterator[frozenset[str]]:
        """Find the components.

        Yields:
          Each component, after every component it reaches.

        """
        start: str
        for start in self.graph:
            yield from self.reached(start)

    def reached(self, start: str) -> Iterator[frozenset[str]]:
        """Visit what `start` reaches that isn't visited yet (nothing, if it's been visited itself).

        Yields:
          Each component it completes.

        """
        if start in self.order:
            return
        # Each entry: a node, and its successors still to visit; `None` at the bottom ends it.
        waiting: list[_Visit | None] = [None, self._visit(start)]
        entry: _Visit
        for entry in iter(waiting.pop, None):
            node: str = entry[0]
            successor: str | None
            if (successor := next(entry[1], None)) is not None:
                waiting.append(entry)
                if successor not in self.order:
                    waiting.append(self._visit(successor))
                elif successor in self.on_stack:
                    self.low[node] = min(self.low[node], self.order[successor])
                continue
            parent: _Visit | None
            if (parent := waiting[-1]) is not None:
                self.low[parent[0]] = min(self.low[parent[0]], self.low[node])
            if self.low[node] == self.order[node]:
                yield self._popped(node)

    def _visit(self, node: str) -> _Visit:
        """Put `node` on the stack.

        Returns:
          It, and its successors to visit.

        """
        self.order[node] = self.low[node] = len(self.order)
        self.stack.append(node)
        self.on_stack.add(node)
        return node, iter(self.graph[node])

    def _popped(self, node: str) -> frozenset[str]:
        """Take `node`'s component off the stack: `node` and what's above it.

        Returns:
          The component.

        """
        members: list[str] = [*iter(self.stack.pop, node), node]
        self.on_stack.difference_update(members)
        return frozenset(members)
