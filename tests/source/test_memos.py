"""The caches keyed by a tree or its nodes, emptied after each file's check."""

import ast
import re
from collections.abc import Callable, Iterator
from functools import lru_cache
from pathlib import Path
from typing import Final

import pytest

import constricter
from constricter.cli import collecting
from constricter.source import memos
from constricter.source.words import UTF8

_PER_FILE: Final = "_PER_FILE"
_PER_FILE_NAME: Final = "per_file"
_CACHES: Final = frozenset({"lru_cache", "cache"})
_PY_GLOB: Final = "*.py"
_THREE: Final = 3
_NINE: Final = 9
# A parameter's annotation that takes a tree or its nodes, as the package writes them.
_NODE: Final = re.compile(r"\bast\.|\b(?:FunctionDef|ClassDef|Module)\b")


def _square(number: int) -> int:
    return number * number


def test_a_cache_marked_per_file_is_emptied_by_clear(monkeypatch: pytest.MonkeyPatch) -> None:
    """`clear` empties every cache `per_file` marked, and only those."""
    monkeypatch.setattr(memos, _PER_FILE, [])
    marked: Callable[[int], int] = memos.per_file(lru_cache(maxsize=4)(_square))
    unmarked: Callable[[int], int] = lru_cache(maxsize=4)(_square)
    assert marked(_THREE) == unmarked(_THREE) == _NINE
    memos.clear()
    assert marked.cache_info().currsize == 0  # type: ignore[attr-defined]
    assert unmarked.cache_info().currsize == 1  # type: ignore[attr-defined]


def test_a_sweep_after_a_file_empties_them(monkeypatch: pytest.MonkeyPatch) -> None:
    """The command's sweep after each file's check empties them: nothing keeps that file's tree."""
    monkeypatch.setattr(memos, _PER_FILE, [])
    marked: Callable[[int], int] = memos.per_file(lru_cache(maxsize=4)(_square))
    _ = marked(_THREE)
    collecting.sweep()
    assert marked.cache_info().currsize == 0  # type: ignore[attr-defined]


def _decorators(func: ast.FunctionDef) -> Iterator[str]:
    """Name a function's decorators, a call's by what it calls: `lru_cache` for `@lru_cache(maxsize=4)`.

    Yields:
      Each, without its module.

    """
    decorator: ast.expr
    for decorator in func.decorator_list:
        called: ast.expr = decorator.func if isinstance(decorator, ast.Call) else decorator
        yield ast.unparse(called).rpartition(".")[2]


def _keyed_by_nodes(source: str) -> Iterator[tuple[ast.FunctionDef, bool]]:
    """Find a module's cached functions whose parameters take a tree or its nodes.

    Yields:
      Each, and whether it's marked `per_file`.

    """
    node: ast.AST
    for node in ast.walk(ast.parse(source)):
        if not isinstance(node, ast.FunctionDef):
            continue
        names: list[str] = list(_decorators(node))
        arguments: list[ast.arg] = [*node.args.posonlyargs, *node.args.args, *node.args.kwonlyargs]
        if _CACHES.intersection(names) and any(
            argument.annotation is not None and _NODE.search(ast.unparse(argument.annotation))
            for argument in arguments
        ):
            yield node, _PER_FILE_NAME in names


def test_every_cache_keyed_by_a_node_is_marked_per_file() -> None:
    """A cache keyed by a tree or its nodes keeps the tree alive past its file's check unless marked."""
    package: Path = Path(constricter.__file__).parent
    found: list[tuple[str, bool]] = [
        (f"{path.relative_to(package)}:{func.name}", marked)
        for path in sorted(package.rglob(_PY_GLOB))
        for func, marked in _keyed_by_nodes(path.read_text(encoding=UTF8))
    ]
    assert found
    assert [name for name, marked in found if not marked] == []
