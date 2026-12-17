"""The caches keyed by a module's tree or its nodes, emptied once each file's check is done.

Each is asked again and again within one file's check, and never of another file's nodes. An entry
keeps its node alive, and a tree's whole: left to fill, they held some 300 of the standard library's
trees past their check, 0.9 GiB where the check parses each file itself. The command empties them
after each file (`clear`, from `cli.collecting.sweep`).
"""

from typing import Protocol, TypeVar


class _Cache(Protocol):  # pylint: disable=too-few-public-methods
    """A cache that can be emptied: `functools.lru_cache`'s."""

    def cache_clear(self) -> None:
        """Empty it."""


_C = TypeVar("_C", bound=_Cache)
_PER_FILE: list[_Cache] = []


def per_file(cache: _C) -> _C:
    """Mark a cache as keyed by a tree or its nodes (see the module docstring).

    Returns:
      It, emptied with the others by `clear`.

    """
    _PER_FILE.append(cache)
    return cache


def clear() -> None:
    """Empty every cache keyed by a tree or its nodes: a file's check is done."""
    cache: _Cache
    for cache in _PER_FILE:
        cache.cache_clear()
