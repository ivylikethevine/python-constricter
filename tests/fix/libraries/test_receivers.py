"""An argument's type matched against a parameter's pattern naming type variables (`argument_matches`)."""

from collections.abc import Mapping
from types import MappingProxyType
from typing import Final

import pytest

from constricter.fix.core.known import Known, LibraryNames
from constricter.fix.libraries.receivers import MAYBE, NO, YES, argument_matches, unioned, variables_of


def _known(lineage: Mapping[str, tuple[str, ...]]) -> Known:
    """Know the classes `lineage` names, each by where it and its ancestors are defined.

    Returns:
      It.

    """
    names: LibraryNames = LibraryNames(frozenset(), {}, None, lineage=MappingProxyType(lineage))
    return Known({}, frozenset(), {}, {}, names=names)


_LINES: Final = {
    "Box": ("pkg.Box", "builtins.object"),
    "Check": ("pkg.Check", "pkg.Model", "builtins.object"),
}


@pytest.mark.parametrize(
    ("text", "pattern", "bounds", "expected"),
    [
        ("list[int]", "builtins.list[T]", {}, (YES, {"T": "int"})),
        ("dict[str, int]", "builtins.dict[K, T]", {}, (YES, {"K": "str", "T": "int"})),
        ("Box[int]", "builtins.list[T]", {}, (MAYBE, {})),  # another class: not for this pattern
        ("dict[str, int]", "builtins.dict[T, T]", {}, (MAYBE, {})),  # bound two ways
        ("list[Check]", "builtins.list[T]", {"T": "pkg.Model"}, (YES, {"T": "Check"})),
        ("list[Box]", "builtins.list[T]", {"T": "pkg.Model"}, (NO, {"T": "Box"})),  # outside its bound
        ("list[Box]", "builtins.list[T]", {"T": ""}, (MAYBE, {"T": "Box"})),  # a bound that can't be written
    ],
)
def test_an_argument_binds_a_patterns_type_variables_by_their_places(
    text: str,
    pattern: str,
    bounds: dict[str, str],
    expected: tuple[str, dict[str, str]],
) -> None:
    """Every class fits, then each bound is held: what binds stands even where a bound may not hold."""
    assert argument_matches(text, pattern, bounds, _known(_LINES)) == expected


@pytest.mark.parametrize(
    ("pattern", "expected"),
    [
        ("_DTypeT | numpy._HasDType[_DTypeT]", True),
        ("builtins.list[T | None]", True),
        ("builtins.type[_T] | django.db.models.query.QuerySet[_T] | None", False),
    ],
)
def test_a_type_variable_a_union_holds_is_found(pattern: str, *, expected: bool) -> None:
    """A type checker binds it to part of an argument's type: not matched by place."""
    assert unioned(pattern) is expected


def test_a_patterns_type_variables_are_its_bare_names() -> None:
    """Not a dotted path's first part."""
    assert variables_of("builtins.dict[K, django.db.models.query.QuerySet[T]] | None") == {"K", "T"}
