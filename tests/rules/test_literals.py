"""LVA017 (opt-in): a string literal written as an operand, where a name declared once belongs."""

import sys
import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter import Checks, Offence, check_source
from constricter.cli import command as cli
from constricter.source.words import UTF8

UNNAMED_LITERAL: Final = "LVA017"
# Each literal the code reports is spelled `r-...`, in the order it's reported; no other is.
SOURCE: Final = '''
"""A docstring is no operand."""
import enum
import typing as t
from collections import namedtuple
from enum import Enum
from enum import StrEnum as Named
from typing import Final, Literal, NewType, TypeAlias, TypeVar, cast

__all__ = [str("run")]
__all__ += [str("later")]
__all__.append("more")
print("r-module")

T = TypeVar("T", bound="Node")
UserId = NewType("UserId", int)
Point = namedtuple("Point", "x y")
Shape = Enum("Shape", "ROUND SQUARE")
Mode: TypeAlias = Literal["read", "write"]
Pair: TypeAlias = Box["Node"]
Nodes = list["Node"]
Wide = t.Optional["Node"]
SEPARATOR: Final = str("named")
KINDS = frozenset(("alpha", "beta"))
TABLE: dict[str, int] = {"alpha": len("alpha")}
REBOUND = str("r-rebound")
REBOUND = str("r-again")
lowered = str("r-lowered")


class Colour(Named):
    RED = str("red")
    BLUE: str = str("blue")


class Shade(enum.Enum):
    DARK = str("dark")


class Node:
    limit: Final[str] = str("limit")
    plain: str = str("r-plain")
    table: dict[str, str]


def run(node: Box["Node"], mode: Literal["read"] = "read", *names: str) -> Box["Node"]:
    """A function's docstring is none either."""
    local: Final = str("local")
    item: Box["Node"] = cast("Box[Node]", node)
    if mode == "r-equal" or "r-unequal" != mode or mode == "r-chained" == mode:
        return "r-returned"
    if mode in ("r-sought", "r-also") or mode not in {"r-absent"} or "r-within" in names or mode in names:
        return
    data: dict[str, str] = {}
    data.setdefault("r-method", ".")
    data["r-key"] = data.get("r-argument", ".") + node.table["r-attribute"] + run(item)["r-called"]
    text = "%s and %s" % ("r-given", mode) + "r-joined"
    text = text % "r-alone" + str(len(text) - 1) + str(keyword="r-keyword")
    if __name__ == "__main__" or mode > "greater":
        text = f"{mode}: {data['r-inner']}"
    match mode:
        case "r-case" | "r-other":
            pass
        case {"r-mapped": "r-value"}:
            pass
        case _:
            pass
    return str("r-0123456789012345678901234567890123456789", "")
'''
_REPORTED: Final = [
    "r-module",
    "r-rebound",
    "r-again",
    "r-lowered",
    "r-plain",
    "r-equal",
    "r-unequal",
    "r-chained",
    "r-returned",
    "r-sought",
    "r-also",
    "r-absent",
    "r-within",
    "r-method",
    "r-key",
    "r-argument",
    "r-attribute",
    "r-called",
    "r-given",
    "r-joined",
    "r-alone",
    "r-keyword",
    "r-inner",
    "r-case",
    "r-other",
    "r-mapped",
    "r-value",
    "r-01234567890123456789012345678901234...",
]
_ALIASES: Final = """
type Pair = Box["Node"]


def first[T: Box["Node"]](items: list[T]) -> T:
    return items[0]


class Held[T: Box["Node"]]:
    pass
"""


def _unnamed(source: str) -> list[str]:
    found: list[Offence] = check_source(textwrap.dedent(source), checks=Checks(literals=True))
    return [o.name for o in found if o.code == UNNAMED_LITERAL]


def test_a_string_literal_written_as_an_operand_is_reported() -> None:
    """A comparison's, a `case`'s, a call's, a subscript's, a `return`'s, and `+`'s or `%`'s.

    Not an annotation's or a type's, a dunder name, a `%` template, a string of one character or
    none, nor any in a `Final` constant's value, an enum member's or a module constant's.
    """
    assert _unnamed(SOURCE) == _REPORTED


def test_off_unless_selected() -> None:
    """Without `Checks(literals=True)` there's no LVA017 at all."""
    assert all(o.code != UNNAMED_LITERAL for o in check_source(textwrap.dedent(SOURCE)))


@pytest.mark.skipif(sys.version_info < (3, 12), reason="`type` statements are Python 3.12+")
def test_a_type_statements_and_a_type_parameters_strings_are_types() -> None:
    """`type X = ...` and a bound in `def f[T: ...]` or `class C[T: ...]` are annotations."""
    assert not _unnamed(_ALIASES)


@pytest.mark.parametrize(
    ("args", "reported"),
    [
        ([], False),
        (["--select=LVA0"], False),  # a prefix never selects an opt-in code
        (["--extend-select=LVA012"], False),  # nor does another opt-in code
        (["--max"], False),  # a style of writing strings: left to its own selection
        (["--select=LVA017"], True),
        (["--extend-select=LVA017"], True),
    ],
)
def test_the_command_reports_it_only_when_named(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
    args: list[str],
    reported: bool,  # ruff: ignore[boolean-type-hint-positional-argument]  # a parameter pytest fills in
) -> None:
    """`--select` or `--extend-select` must name LVA017 in full; it's an error only at `suffocate`."""
    path: Path = tmp_path / "named.py"
    _ = path.write_text('def f(kind: str) -> bool:\n    return kind == "plain"\n', encoding=UTF8)
    assert cli.main(["-q", *args, str(path)]) == cli.EXIT_CLEAN
    assert (UNNAMED_LITERAL in capsys.readouterr().out) == reported
    if reported:
        assert cli.main(["-q", "--level=suffocate", *args, str(path)]) == cli.EXIT_FOUND
        message: str = "string literal 'plain' is written where it's used; name it once"
        assert f"{path}:2:20: error: {UNNAMED_LITERAL} {message}" in capsys.readouterr().out


def test_it_has_no_fix(tmp_path: Path) -> None:
    """`--fix` leaves the literal as written: naming the constant is the author's."""
    path: Path = tmp_path / "named.py"
    source: str = 'def f(kind: str) -> bool:\n    return kind == "plain"\n'
    _ = path.write_text(source, encoding=UTF8)
    _ = cli.main(["-q", "--fix", "--unsafe-fixes", "--extend-select=LVA017", str(path)])
    assert path.read_text(encoding=UTF8) == source


def test_explain_says_it_is_opt_in(capsys: pytest.CaptureFixture[str]) -> None:
    """`--explain LVA017` says it's only reported when selected."""
    with pytest.raises(SystemExit):
        _ = cli.main(["--explain", UNNAMED_LITERAL])
    assert capsys.readouterr().out.endswith("suffocate: error (only when selected)\n")
