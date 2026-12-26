"""The rules themselves (constricter.checker): what they report and what they exempt."""

import ast
import sys
import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter import (
    COMMENT_TYPED_TARGET,
    LEVELS,
    MISMATCHED_TYPE,
    NARROWABLE_TYPE,
    NESTED_TYPE,
    REDUNDANT_TYPE,
    UNANNOTATED,
    UNANNOTATED_MEMBER,
    UNTYPED_TARGET,
    UNUSED_UNION_MEMBER,
    VAGUE_TYPE,
    Checks,
    Coverage,
    Level,
    Offence,
    annotation_coverage,
    check_source,
    check_tree,
)
from constricter.cli.options import Guesses
from constricter.offences import Fix, Tier, errs, reports
from constricter.rules.checker import value_flow
from constricter.source.words import UTF8

_PY_GLOB: Final = "*.py"

EXEMPT: Final = """
import os
from os import path as p

G = 0


class Holder:
    count: int = 0

    def method(self, items: list[int]) -> int:
        total: int = 0
        i: int
        for i in items:
            total += i
        return total


async def coroutine(items: list[str], *args: str, **kwargs: str) -> str:
    global G
    G = 1
    import re
    first: str
    rest: list[str]
    others: dict[str, str]
    whole: str
    match items:
        case [first, *rest] if first:
            pass
        case {**others}:
            pass
        case str() as whole:
            pass
        case _:
            pass
    try:
        raise ValueError
    except ValueError as e:
        pass
    try:
        raise TypeError
    except* TypeError as eg:
        pass
    _ = print()
    with open(os.devnull):
        pass
    joined: str = ",".join(x for x in items)
    n: int
    more: list[int]
    n, *more = 1, 2, 3
    item: str
    async for item in aiter(items):
        pass
    fh: typing.TextIO
    async with open(os.devnull) as fh:
        pass
    while (n := n - 1) > 0:
        pass
    m: re.Match[str] | None
    assert (m := re.match("x", joined)) or True
    square: Callable[[int], int] = lambda v: (w := v * v)
    total: int = 0
    total += 1

    def nested(value: int) -> int:
        inner: int = value + n
        return inner

    if joined:
        return joined
    else:
        return str(m)
"""

OFFENDING: Final = """
def broken(items: list[int]) -> None:
    plain = 1
    a: int
    a, b = 1, 2
    first, *rest = items
    if (count := len(items)) > 0:
        pass
    with open("x") as fh:
        pass
    plain = 2
    a = count
"""

MEMBER_MESSAGE: Final = "module or class variable 'x' is not annotated where it's first bound"
HALF: Final = 50.0
ALL: Final = 100.0
X_MESSAGE: Final = "local variable 'x' is not annotated where it's first bound"


def _check(source: str) -> list[Offence]:
    return check_source(textwrap.dedent(source))


def _codes(source: str) -> list[tuple[str, str]]:
    return [(o.name, o.code) for o in _check(source)]


def test_exempt_bindings_and_declared_locals_pass() -> None:
    """Exempt and declared bindings report nothing, at any level."""
    assert _check(EXEMPT) == []


def test_each_unannotated_first_binding_is_reported_once_at_its_name() -> None:
    """Each unannotated first binding is reported once, at its name."""
    assert _check(OFFENDING) == [
        Offence(3, 4, "plain"),
        Offence(5, 7, "b"),
        Offence(6, 4, "first"),
        Offence(6, 12, "rest"),
        Offence(7, 8, "count"),
        Offence(9, 22, "fh"),
    ]


def test_the_message_names_the_variable() -> None:
    """The message quotes the variable's name."""
    assert Offence(1, 0, "x").message == X_MESSAGE


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        pytest.param(
            """
            def outer() -> None:
                class Local:
                    def method(self) -> None:
                        x = 1
            """,
            [Offence(5, 12, "x")],
            id="method-of-a-class-defined-in-a-function",
        ),
        pytest.param(
            """
            if True:
                def conditional() -> None:
                    x = 1
            try:
                import os
            except ImportError:
                def fallback() -> None:
                    y = 1
            """,
            [Offence(4, 8, "x"), Offence(9, 8, "y")],
            id="functions-inside-module-level-blocks",
        ),
        pytest.param(
            """
            class Outer:
                class Inner:
                    def method(self) -> None:
                        x = 1
            """,
            [Offence(5, 12, "x")],
            id="nested-classes",
        ),
        pytest.param(
            """
            def f(items: list[int]) -> None:
                values: list[int] = [y for x in items if (y := x)]
            """,
            [Offence(3, 46, "y")],
            id="walrus-in-a-comprehension-binds-the-function-local",
        ),
        pytest.param(
            """
            def f() -> None:
                def g() -> None:
                    x = 1
                x: int = 2
            """,
            [Offence(4, 8, "x")],
            id="nested-function-is-its-own-scope",
        ),
        pytest.param(
            """
            def f(flag: bool) -> None:
                if flag:
                    x = 1
                else:
                    x = 2
            """,
            [Offence(4, 8, "x")],
            id="first-binding-in-source-order",
        ),
        pytest.param(
            """
            def f(flag: bool) -> None:
                try:
                    pass
                except ValueError:
                    a = 1
                else:
                    b = 2
                finally:
                    c = 3
            """,
            [Offence(6, 8, "a"), Offence(8, 8, "b"), Offence(10, 8, "c")],
            id="every-try-block",
        ),
        pytest.param(
            """
            def f(obj: object) -> None:
                obj.attr = 1
                obj[0] = 2
            X = 1
            class C:
                y = 2
            """,
            [],
            id="attributes-subscripts-module-and-class-bodies",
        ),
    ],
)
def test_scopes(source: str, expected: list[Offence]) -> None:
    """Every function is its own scope, wherever it's defined."""
    assert _check(source) == expected


def test_its_own_source_follows_the_rule() -> None:
    """The package and its tests pass every code, module and class bodies included."""
    root: Path = Path(__file__).resolve().parents[2]
    package: Path = root / "constricter"
    sources: list[Path] = sorted(package.rglob(_PY_GLOB)) + sorted((root / "tests").rglob(_PY_GLOB))
    assert package / "rules" / "checker.py" in sources
    offences: list[str] = [
        f"{p}:{o.line}: {o.code} {o.name}"
        for p in sources
        for o in check_source(p.read_text(encoding=UTF8), checks=Checks(all_scopes=True))
    ]
    assert offences == []


def test_type_comments_count_only_when_enabled() -> None:
    """`# type:` comments type `=` and `with` bindings only when enabled."""
    source: str = textwrap.dedent(
        """
        def f(path: str) -> None:
            a = 1  # type: int
            with open(path) as fh:  # type: object
                pass
        """,
    )
    assert [o.name for o in check_source(source)] == ["a", "fh"]
    assert not check_source(source, checks=Checks(type_comments=True))


def test_for_and_match_variables() -> None:
    """Untyped for/match variables are LVA002; comment-typed for variables are LVA003."""
    source: str = """
    def f(items: list[int], obj: object) -> None:
        for a in items:
            pass
        for b, c in []:  # type: int, int
            pass
        d: int
        for d in items:
            pass
        e = 0
        for e in items:
            pass
        for _ in items:
            pass
        for obj.attr in items:
            pass
        match obj:
            case [g, *h]:
                pass
            case {"k": 1, **i}:
                pass
        j: str
        match obj:
            case str() as j:
                pass
    """
    assert _codes(source) == [
        ("a", UNTYPED_TARGET),
        ("b", COMMENT_TYPED_TARGET),
        ("c", COMMENT_TYPED_TARGET),
        ("e", UNANNOTATED),
        ("g", UNTYPED_TARGET),
        ("h", UNTYPED_TARGET),
        ("i", UNTYPED_TARGET),
    ]


def test_messages() -> None:
    """Each code's message names the variable and the fix."""
    codes: tuple[str, ...] = (UNTYPED_TARGET, COMMENT_TYPED_TARGET, REDUNDANT_TYPE)
    assert [Offence(1, 0, "x", code).message for code in codes] == [
        "for/match variable 'x' is untyped; declare it before the statement",
        "for variable 'x' is typed only by a type comment; declare it before the loop",
        "'x' is annotated again with the type it already has, in the same block",
    ]


@pytest.mark.parametrize(
    ("level", "errors"),
    [
        (Level.RELAXED, set[str]()),
        (Level.STRICT, {UNANNOTATED, UNANNOTATED_MEMBER}),
        (Level.CONSTRICT, {UNANNOTATED, UNANNOTATED_MEMBER, UNTYPED_TARGET, MISMATCHED_TYPE}),
        (
            Level.SUFFOCATE,
            {
                UNANNOTATED,
                UNANNOTATED_MEMBER,
                UNTYPED_TARGET,
                COMMENT_TYPED_TARGET,
                REDUNDANT_TYPE,
                MISMATCHED_TYPE,
            },
        ),
    ],
)
def test_levels(level: Level, errors: set[str]) -> None:
    """Each level makes one more code an error; the rest are warnings."""
    codes: tuple[str, ...] = (
        UNANNOTATED,
        UNANNOTATED_MEMBER,
        UNTYPED_TARGET,
        COMMENT_TYPED_TARGET,
        REDUNDANT_TYPE,
        MISMATCHED_TYPE,
    )
    assert {code for code in codes if Offence(1, 0, "x", code).is_error(level)} == errors


def test_a_fix_has_one_tier_which_says_what_applies_it() -> None:
    """Certain, a likely guess (by its whole set of mechanisms) or another guess; none with no fix."""
    plain: Offence = Offence(1, 0, "x", UNANNOTATED)
    certain: Offence = Offence(1, 0, "x", UNANNOTATED, edit=Fix("int", kinds=frozenset({"literal"})))
    likely: Offence = Offence(
        1,
        0,
        "x",
        UNANNOTATED,
        edit=Fix("T", unsafe=True, kinds=frozenset({"constructor"})),
    )
    guess: Offence = Offence(
        1,
        0,
        "x",
        UNANNOTATED,
        edit=Fix("T", unsafe=True, kinds=frozenset({"returned"})),
    )
    assert [each.tier for each in (plain, certain, likely, guess)] == [
        None,
        Tier.CERTAIN,
        Tier.LIKELY,
        Tier.GUESS,
    ]
    assert [each.likely for each in (plain, certain, likely, guess)] == [False, False, True, False]
    applied: dict[Guesses, list[bool]] = {
        guesses: [guesses.applies(each) for each in (plain, certain, likely, guess)] for guesses in Guesses
    }
    assert applied == {
        Guesses.NONE: [True, True, False, False],
        Guesses.LIKELY: [True, True, True, False],
        Guesses.ALL: [True, True, True, True],
    }
    assert (errs(UNTYPED_TARGET, Level.STRICT), reports(VAGUE_TYPE, Level.RELAXED)) == (False, False)


def test_a_hint_two_checkers_agree_on_is_likely_and_no_other_hint_is() -> None:
    """`agreed+checker` passes LIKELY.md's bars; one checker's alone, or with another mechanism, doesn't."""
    tiers: list[Tier | None] = [
        Offence(1, 0, "x", UNANNOTATED, edit=Fix("T", unsafe=True, kinds=frozenset(kinds))).tier
        for kinds in ({"agreed", "checker"}, {"checker"}, {"agreed", "checker", "constructor"})
    ]
    assert tiers == [Tier.LIKELY, Tier.GUESS, Tier.GUESS]


def test_levels_by_name_and_number() -> None:
    """The options take a level's name or its number."""
    assert LEVELS == {
        "relaxed": Level.RELAXED,
        "0": Level.RELAXED,
        "strict": Level.STRICT,
        "1": Level.STRICT,
        "constrict": Level.CONSTRICT,
        "2": Level.CONSTRICT,
        "suffocate": Level.SUFFOCATE,
        "3": Level.SUFFOCATE,
    }


def test_walrus_in_defaults_and_decorators_binds_the_enclosing_function() -> None:
    """A `:=` in a nested def's default or decorator binds in the enclosing function."""
    source: str = """
    def f() -> None:
        @print if (a := 1) else print
        def g(x: int = (b := 2)) -> None:
            pass
    """
    assert _codes(source) == [("a", UNANNOTATED), ("b", UNANNOTATED)]


def test_a_misplaced_type_comment_is_not_a_syntax_error() -> None:
    """A `# type:` comment Python rejects there is ignored; real syntax errors still raise."""
    assert _codes("def f() -> None:\n    print(1)  # type: int\n    x = 1\n") == [("x", UNANNOTATED)]
    with pytest.raises(SyntaxError):
        _ = check_source("def (:\n")


def test_a_rest_capture_is_reported_at_its_name() -> None:
    """`**rest` is reported at its name, even on a later line; without source, at its pattern."""
    source: str = textwrap.dedent(
        """
    def f(obj: object) -> None:
      match obj:
        case {"k": 1, **rest}:
          pass
        case {
          "a": 1,
          **more,
        }:
          pass
    """,
    )
    assert [(o.line, o.col, o.name) for o in check_source(source)] == [(4, 20, "rest"), (8, 8, "more")]
    tree: ast.Module = ast.parse(source)
    assert [(o.line, o.col) for o in check_tree(tree)] == [(4, 9), (6, 9)]


def test_a_rest_capture_skips_an_earlier_non_matching_one_on_the_same_line() -> None:
    """A nested pattern's `**capture` before the outer one's, on the same line, isn't mistaken for it."""
    source: str = textwrap.dedent(
        """
    def f(obj: object) -> None:
      match obj:
        case {"a": {"b": 1, **inner}, **outer}:
          pass
    """,
    )
    assert [(o.line, o.col, o.name) for o in check_source(source)] == [
        (4, 26, "inner"),
        (4, 36, "outer"),
    ]


def test_python2_compatible_modules_count_type_comments() -> None:
    """A `from __future__` import only Python 2 needs turns type comments on; others don't."""
    body: str = "def f() -> None:\n  x = 1  # type: int\n"
    assert not _codes("from __future__ import print_function\n" + body)
    assert _codes("from __future__ import annotations\n" + body) == [("x", UNANNOTATED)]


def test_all_scopes_checks_module_and_class_bodies() -> None:
    """With `all_scopes`, module and class bodies report LVA004; enums and dunders are exempt."""
    source: str = textwrap.dedent(
        """
    import enum
    __all__ = ["C"]
    LIMIT = 3
    TYPED: int = 4
    for item in []:
      pass


    class C:
      size = 1
      __slots__ = ()
      name: str = "c"


    class Colour(enum.Enum):
      RED = 1


    def f() -> None:
      class Local:
        inner = 2
    """,
    )
    assert _codes(source) == []
    assert [(o.name, o.code) for o in check_source(source, checks=Checks(all_scopes=True))] == [
        ("LIMIT", UNANNOTATED_MEMBER),
        ("item", UNTYPED_TARGET),
        ("size", UNANNOTATED_MEMBER),
        ("inner", UNANNOTATED_MEMBER),
    ]
    assert Offence(1, 0, "x", UNANNOTATED_MEMBER).message == MEMBER_MESSAGE


@pytest.mark.parametrize(
    ("annotation", "codes"),
    [
        ("Any", [VAGUE_TYPE]),
        ("typing.Any", [VAGUE_TYPE]),
        ("object", [VAGUE_TYPE]),
        ("list", [VAGUE_TYPE]),
        ("list[Any]", [VAGUE_TYPE]),
        ('"dict"', [VAGUE_TYPE]),
        ("Callable", [VAGUE_TYPE]),
        ("dict[str, int]", []),
        ("Callable[..., int]", []),
        ("tuple[int, ...]", []),
        ('"list[int]"', []),
        ('"not an expression ("', []),
        ("int | None", []),
    ],
)
def test_vague_annotations(annotation: str, codes: list[str]) -> None:
    """`Any`, `object` and generics without their parameters are LVA005."""
    source: str = f"def f() -> None:\n  x: {annotation}\n"
    assert [o.code for o in check_source(source)] == codes


@pytest.mark.parametrize(
    ("annotation", "nesting", "codes"),
    [
        ("dict[str, list[tuple[int, set[str]]]]", 5, []),
        ("dict[str, list[tuple[int, set[frozenset[str]]]]]", 5, [NESTED_TYPE]),
        ("list[int] | dict[str, list[int]]", 2, [NESTED_TYPE]),
        ('"list[list[int]]"', 2, [NESTED_TYPE]),
        ("Callable[[list[int]], int]", 3, []),
    ],
)
def test_nested_annotations(annotation: str, nesting: int, codes: list[str]) -> None:
    """An annotation whose subscripts nest `nesting` deep is LVA006."""
    source: str = f"def f() -> None:\n  x: {annotation} = []\n"
    assert [o.code for o in check_source(source, checks=Checks(nesting=nesting))] == codes


def test_vague_and_nested_are_reported_from_strict() -> None:
    """LVA005 and LVA006 aren't reported at `relaxed`, warn below `suffocate`, and error at it."""
    offence: Offence
    for offence in (Offence(1, 0, "x", VAGUE_TYPE), Offence(1, 0, "x", NESTED_TYPE)):
        assert [offence.is_reported(level) for level in Level] == [False, True, True, True]
        assert [offence.is_error(level) for level in Level] == [False, False, False, True]
    assert Offence(1, 0, "x").is_reported(Level.RELAXED)


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        pytest.param(
            """
            def f() -> None:
                x: int = 1
                x: int = 2
            """,
            [Offence(4, 4, "x", REDUNDANT_TYPE)],
            id="same-annotation-repeated-in-the-same-block",
        ),
        pytest.param(
            """
            def f() -> None:
                x: int = 1
                y: int = 2
                x: int = 3
            """,
            [Offence(5, 4, "x", REDUNDANT_TYPE)],
            id="still-redundant-across-an-unrelated-binding",
        ),
        pytest.param(
            """
            def f() -> None:
                x: int = 1
                x: str = "a"
            """,
            [Offence(4, 4, "x", MISMATCHED_TYPE)],  # not redundant, but a value that doesn't fit
            id="a-different-annotation-is-not-redundant",
        ),
        pytest.param(
            """
            def f(flag: bool) -> None:
                if flag:
                    x: int = 1
                else:
                    x: int = 2
            """,
            [],
            id="branches-that-never-run-together-are-not-compared",
        ),
        pytest.param(
            """
            def f() -> None:
                try:
                    x: int = 1
                except ValueError:
                    x: int = 2
                finally:
                    x: int = 3
            """,
            [],
            id="try-body-except-and-finally-are-separate-blocks",
        ),
        pytest.param(
            """
            def f() -> None:
                for _ in range(2):
                    x: int = 1
                    x: int = 2
            """,
            [Offence(5, 8, "x", REDUNDANT_TYPE)],
            id="a-loop-body-is-one-block",
        ),
    ],
)
def test_redundant_typing(source: str, expected: list[Offence]) -> None:
    """LVA007: a name annotated again with the type it already has, in the same block."""
    assert _check(source) == expected


def test_redundant_typing_is_reported_from_relaxed_and_errors_at_suffocate() -> None:
    """LVA007 warns at every level and only errors at `suffocate`, like LVA003."""
    offence: Offence = Offence(1, 0, "x", REDUNDANT_TYPE)
    assert [offence.is_reported(level) for level in Level] == [True, True, True, True]
    assert [offence.is_error(level) for level in Level] == [False, False, False, True]


@pytest.mark.skipif(sys.version_info < (3, 12), reason="`type` statements are Python 3.12+")
def test_a_type_alias_statement_binds_its_name() -> None:
    """`type X = ...` binds `X` with no annotation needed."""
    assert not _codes("def f() -> None:\n  type Alias = list[int]\n  Alias = 1\n")


def test_annotation_coverage_counts_first_bindings() -> None:
    """Coverage counts the first bindings the rules cover; typed ones, type comments included."""
    source: str = textwrap.dedent(
        """
    import os
    LIMIT = 1
    __all__ = ["f"]


    def f(items: list[int]) -> None:
      a: int = 1
      b = 2
      b = 3
      b: int = 4  # a later annotation doesn't count it again
      c: str
      for c in []:
        pass
      for d in items:  # type: int
        pass
      for e in items:
        pass
      _ = 4
    """,
    )
    assert annotation_coverage(source) == Coverage(3, 5)  # a, c, d typed; b, e not
    assert annotation_coverage(source, Checks(all_scopes=True)) == Coverage(3, 6)  # LIMIT; not __all__
    assert Coverage(3, 6).percent == HALF
    assert Coverage(0, 0).percent == ALL


def test_a_value_that_doesnt_fit_its_annotation_is_lva009() -> None:
    """LVA009 at each binding whose certain value doesn't fit the name's annotation; never fixed."""
    source: str = textwrap.dedent(
        """
    def f(count: int) -> None:
        count = "done"  # a parameter's annotation counts
        total: float = 0
        total = 2.5  # fits
        label: str = None
    """,
    )
    offences: list[Offence] = check_source(source)
    assert [(o.line, o.name, o.code, o.fix) for o in offences] == [
        (3, "count", MISMATCHED_TYPE, None),
        (6, "label", MISMATCHED_TYPE, None),
    ]
    expected: str = "'count' is bound to `str` here, which doesn't fit its annotation"
    assert offences[0].message == expected


def test_lva009_warns_below_constrict() -> None:
    """A real type error, but a new one: an error from `constrict`, a warning below it."""
    offence: Offence = Offence(1, 0, "x", MISMATCHED_TYPE)
    assert [offence.is_error(level) for level in Level] == [False, False, True, True]
    assert all(offence.is_reported(level) for level in Level)


def test_a_narrowable_annotation_and_an_unused_union_member() -> None:
    """LVA008 and LVA010, at the annotation, for a function's own names; reported from `constrict`."""
    source: str = textwrap.dedent(
        """
    def f() -> None:
        total: float = 0
        total += 1
        label: int | str = 3
    """,
    )
    offences: list[Offence] = check_source(source)
    assert [(o.line, o.col, o.name, o.code) for o in offences] == [
        (3, 4, "total", NARROWABLE_TYPE),
        (5, 4, "label", UNUSED_UNION_MEMBER),
    ]
    assert [o.message for o in offences] == [
        "'total' only ever holds `int`; its annotation could narrow to that",
        "'label''s annotation allows `str`, which no value it's bound to ever is",
    ]


@pytest.mark.parametrize("code", [NARROWABLE_TYPE, UNUSED_UNION_MEMBER])
def test_narrowing_codes_are_reported_from_constrict_and_error_at_suffocate(code: str) -> None:
    """Suggestions rather than bugs: silent at `relaxed` and `strict`, errors only at `suffocate`."""
    offence: Offence = Offence(1, 0, "x", code)
    assert [offence.is_reported(level) for level in Level] == [False, False, True, True]
    assert [offence.is_error(level) for level in Level] == [False, False, False, True]


REST: Final = "rest"
BYTES_SOURCE: Final = """\
def f(data: dict[str, int], items: list[int]) -> None:
    match data:
        case {"a": 1, **rest}:
            count: int = "x"
    total = 0
"""


@pytest.mark.parametrize("encoding", ["utf-8", "utf-8-sig"])
def test_every_entry_point_takes_bytes_as_it_takes_text(encoding: str) -> None:
    """`check_source`, `annotation_coverage` and `value_flow` give bytes what they give the text.

    A `**rest` capture reads the source's lines, to place it at its name.
    """
    data: bytes = BYTES_SOURCE.encode(encoding)
    assert check_source(data) == check_source(BYTES_SOURCE)
    assert [o.col for o in check_source(data) if o.name == REST] == [
        BYTES_SOURCE.splitlines()[2].index("rest"),
    ]
    assert annotation_coverage(data) == annotation_coverage(BYTES_SOURCE)
    assert value_flow(data) == value_flow(BYTES_SOURCE) != []
