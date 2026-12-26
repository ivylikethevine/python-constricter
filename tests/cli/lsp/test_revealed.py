"""`--infer-with=mypy`: a type as `reveal_type` prints it, read as a hint."""

from typing import Final

import pytest

from constricter.cli.lsp import revealed
from constricter.fix.core.known import Offered

_USER: Final = "user"
_SHAPE_IMPORT: Final = "from shapes.models import Shape"
_MOVIE: Final = "Movie"
_MOVIE_IMPORT: Final = "from films import Movie"
_PARAMETERS: Final = ("text", "own", "shown", "imports")
_MANY: Final = 400  # more members than `ast.unparse` nests calls for


@pytest.mark.parametrize(
    _PARAMETERS,
    [
        ("builtins.int", _USER, "int", ()),
        ("int", _USER, "int", ()),
        ("re.Match[builtins.str] | None", _USER, "Match[str] | None", ("from re import Match",)),
        ("shapes.models.Shape", _USER, "Shape", (_SHAPE_IMPORT,)),
        ("shapes.models.Shape", "shapes.models", "Shape", ()),
        ("builtins.dict[builtins.str, shapes.models.Shape]", _USER, "dict[str, Shape]", (_SHAPE_IMPORT,)),
        ("shapes.Box[builtins.int]", _USER, "Box[int]", ("from shapes import Box",)),
        ("tuple[builtins.int, builtins.str]", _USER, "tuple[int, str]", ()),
        ("tuple[()]", _USER, "tuple[()]", ()),
    ],
)
def test_a_class_is_shown_bare_and_its_module_offered(
    text: str,
    own: str,
    shown: str,
    imports: tuple[str, ...],
) -> None:
    """A full name says where the class is defined: a builtin's and the file's own take no import."""
    assert revealed.hint(text, own) == (shown, Offered(shown, imports) if imports else None)


@pytest.mark.parametrize(
    _PARAMETERS,
    [
        ("Union[builtins.int, builtins.str]", _USER, "int | str", ()),
        ("Optional[shapes.models.Shape]", _USER, "Shape | None", (_SHAPE_IMPORT,)),
        ("Literal['a?']?", _USER, "Literal['a?']", ()),
        ("Literal['fallback=']", _USER, "Literal['fallback=']", ()),
        ("Literal[Color.RED]", _USER, "Literal[Color.RED]", ()),
        ("Literal[colors.Color.RED]?", _USER, "Literal[Color.RED]", ("from colors import Color",)),
        (
            "tuple[builtins.str, builtins.int, fallback=urllib.parse.ParseResult]",
            _USER,
            "ParseResult",
            ("from urllib.parse import ParseResult",),
        ),
        ("TypedDict(films.Movie, {'name': builtins.str})", _USER, _MOVIE, (_MOVIE_IMPORT,)),
        ("TypedDict('films.Movie', {'name': builtins.str})", _USER, _MOVIE, (_MOVIE_IMPORT,)),
        ("TypedDict(Movie, {})", _USER, _MOVIE, ()),
    ],
)
def test_what_mypy_prints_its_own_way_is_written_as_an_annotation(
    text: str,
    own: str,
    shown: str,
    imports: tuple[str, ...],
) -> None:
    """A union by name, a literal with its `?`, a named tuple by its fields, a `TypedDict` by its keys."""
    assert revealed.hint(text, own) == (shown, Offered(shown, imports) if imports else None)


@pytest.mark.parametrize(
    "text",
    ["TypedDict({'name': builtins.str})", "TypedDict('not a name', {})", "Overload(shapes.make)"],
)
def test_a_call_that_names_no_class_is_left_as_printed(text: str) -> None:
    """What isn't an annotation is `hinted`'s to drop: a `TypedDict` with no name, any other call."""
    assert revealed.hint(text, _USER) == (text, None)


@pytest.mark.parametrize(
    "text",
    ["types.ModuleType", "types.UnionType[builtins.str, pathlib.PurePath]", "types.UnionType"],
)
def test_what_mypy_reveals_of_a_module_or_a_union_alias_is_no_hint(text: str) -> None:
    """Annotated so, a module's members are hidden from mypy, and the alias is no longer a type."""
    assert revealed.hint(text, _USER) is None


@pytest.mark.parametrize(
    "text",
    [
        "Literal['left'] | Literal['right']",
        "Union[Literal['left'], Literal['right']]",
        "Literal['left', 'right']",
        "Literal[1]? | Union[Literal[2], Literal[colors.Color.RED]]",
    ],
)
def test_two_or_more_literals_alone_are_no_hint(text: str) -> None:
    """An alias of literals, revealed as its members: widened, it passes nowhere the alias is asked for.

    A name passed nowhere keeps them: nothing asks an alias of it.
    """
    assert revealed.hint(text, _USER) is None
    assert revealed.hint(text, _USER, passed=False) is not None


@pytest.mark.parametrize(
    ("text", "shown"),
    [
        ("Literal['left']?", "Literal['left']"),
        ("Literal['left'] | Literal['right'] | None", "Literal['left'] | Literal['right'] | None"),
        ("Union[Literal['left'], builtins.int]", "Literal['left'] | int"),
        ("builtins.list[Literal['left', 'right']]", "list[Literal['left', 'right']]"),
    ],
)
def test_one_literal_or_literals_beside_another_type_are_a_hint(text: str, shown: str) -> None:
    """Only a type that is literals and nothing else has none."""
    assert revealed.hint(text, _USER) == (shown, None)


def test_a_type_holding_modules_is_a_hint() -> None:
    """Only the name bound to the module itself has none: a list of them is a variable's type."""
    shown: str = "list[ModuleType]"
    offered: Offered = Offered(shown, ("from types import ModuleType",))
    assert revealed.hint("builtins.list[types.ModuleType]", _USER) == (shown, offered)


@pytest.mark.parametrize(
    "text",
    ["def (x: builtins.int) -> builtins.str", "<partial list[?]>", "T`-1", "a.Event | b.Event"],
)
def test_a_type_python_cant_parse_or_naming_two_classes_alike_is_no_hint(text: str) -> None:
    """A signature, a partial type and a type variable don't parse; two modules' `Event` are one name."""
    assert revealed.hint(text, _USER) is None


@pytest.mark.parametrize(
    ("text", "shown"),
    [
        ("builtins.list[fallback=builtins.int | None]", "list[fallback @ int | None]"),
        ("-(builtins.int | None)", "-(builtins.int | None)"),
    ],
)
def test_a_union_under_another_operator_is_written_as_python_writes_it(text: str, shown: str) -> None:
    """What no annotation holds is left as printed: a union in it keeps its brackets, or has none."""
    assert revealed.hint(text, _USER) == (shown, None)


def test_a_union_of_hundreds_is_read_as_one_of_two() -> None:
    """Its members are read one after another: matplotlib's `rcParams` keys are 330 literals to mypy."""
    keys: list[str] = [f"Literal['{number}']" for number in range(_MANY)]
    shown: str = f"set[{' | '.join(keys)}]"
    assert revealed.hint(f"builtins.{shown}", _USER) == (shown, None)
    assert revealed.hint(" | ".join(keys), _USER) is None
    classes: list[str] = [f"Shape{number}" for number in range(_MANY)]
    printed: str = ", ".join(f"shapes.{name}" for name in classes)
    read: tuple[str, Offered | None] | None = revealed.hint(f"Union[{printed}, None]", _USER)
    assert read is not None
    assert read[0] == " | ".join([*classes, "None"])
    assert read[1] == Offered(read[0], tuple(f"from shapes import {name}" for name in classes))
