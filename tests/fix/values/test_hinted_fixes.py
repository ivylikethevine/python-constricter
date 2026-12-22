"""`--infer-with`: which of a type checker's hints become fixes, spelled how, and what they feed."""

import textwrap

import pytest

from constricter import Checks, Offence, check_source
from constricter.fix.core import fixes
from constricter.fix.core.known import Guarded, Hints, Outside
from constricter.offences import Edit, FixPolicy
from tests.fix.values.hinting import CHECKER, DEFAULT, checked, hinted_fixes


@pytest.mark.parametrize(
    ("hint", "fix"),
    [
        ("int", "int"),
        ("Literal[1]", "int"),
        ("Literal[-1, 2]", "int"),
        ("Literal['a', b'b']", "str | bytes"),
        ("Literal[True] | None", "bool | None"),
        ("None | Literal[1] | int", "int | None"),
        ("Literal[None, 1]", "int | None"),
        ("tuple[Literal[1], Literal['a']]", "tuple[int, str]"),
        ("list[LiteralString]", "list[str]"),
        ("Callable[[int], str]", "Callable[[int], str]"),
        ("Callable[..., None]", "Callable[..., None]"),
        ("Literal[Color.RED]", "Color"),
        ("os.stat_result", "os.stat_result"),
        ("stat_result", "os.stat_result"),
        ("Iterator[int]", "Iterator[int]"),
        ("Any", None),  # vague
        ("list[Unknown]", None),  # a name the file can't use
        ("OrderedDict[Any, Any]", None),
        ("None", None),  # says nothing
        ('Module("os")', None),  # not an annotation
        ("(x: int) -> str", None),  # a signature, not valid Python
        ("Self@C", None),
        ("Literal[f()]", None),
        ("list[Literal[f()]]", None),
        ("tuple[Literal[f()], int]", None),
        ("Literal['a'] | Literal[f()]", None),
        ('list["int"]', None),  # a string: its meaning isn't checked
        ("dict[str, dict[str, list[int]]]", None),  # as deep as LVA006 reports
        ("tuple[int, int, int, int, int]", None),  # as long as LVA011 reports
        ("_T", None),  # a type variable, or anything private
        ("dict[<class 'int'>, <class 'Color'>]", "dict[type[int], type[Color]]"),  # ty's class objects
        ("list[int | str]", None),  # a mixed container's elements: read as one member or another
        ("dict[str, list[int | None]]", None),
        ("Callable[[int], Literal['a']]", "Callable[[int], str]"),
        ("Box[Literal['a']]", None),  # a class's argument may be bound to the literals
        ("Box[int]", "Box[int]"),
        ("<class '<unknown>'>", None),
        ("type[_]", None),  # `_` is gettext's, or a throwaway: never the checker's class
        ("dict[int, <class 'A'> | ... omitted 11 union elements]", None),  # cut short
        ("type[Generic]", None),  # a special form itself, not a type
        ("Annotated", None),
        ("Annotated[int, Color]", "Annotated[int, Color]"),
        ("(str & ~AlwaysFalsy) | None", "str | None"),  # ty's: narrowed by a truth test
        ("int & ~AlwaysTruthy", "int"),
        ("Color & Sized", None),  # any other intersection isn't an annotation
        ("~AlwaysFalsy", None),
        ("tuple[str, *tuple[str, ...]]", None),  # Python 3.11's syntax, and no `Unpack` to write it with
        ("list[bool[bool]]", None),  # a builtin's name for another class: numpy's `bool`, printed bare
        ("os._Environ[str]", None),  # private
        ("Box.Inner", "Box.Inner"),  # a class's own class
        ("Box.make.Inner", None),  # a function's: no annotation can name it
        ("list[Never]", None),  # an empty display's: the type of no value
        ("typing.NoReturn", None),
    ],
)
def test_a_hint_is_widened_spelled_or_dropped(hint: str, fix: str | None) -> None:
    """A `Literal` is its values' types; what isn't a usable annotation is no fix."""
    source: str = """
    import os
    from enum import Enum
    from gettext import gettext as _
    from collections.abc import Callable, Iterator
    from typing import Annotated, Generic


    class Color(Enum):
        RED = 1


    class Box: ...


    def f(q) -> None:
        x = q.make()
        if not x:
            return
    """
    assert hinted_fixes(source, {"x": hint}) == [("x", fix, fix is not None)]


@pytest.mark.parametrize(
    ("hint", "fix"),
    [
        ("NotImplementedType", None),
        ("types.NotImplementedType", None),
        ("SimpleNamespace", "SimpleNamespace"),  # another of `types`' classes, imported alike
    ],
)
def test_a_binary_dunders_declared_return_alone_is_no_fix(hint: str, fix: str | None) -> None:
    """`NotImplementedType` alone, which checkers hint for `cat == cat` where `__eq__` declares it."""
    source: str = """
    import types
    from types import NotImplementedType, SimpleNamespace


    def f(q) -> None:
        x = q == q
    """
    assert hinted_fixes(source, {"x": hint}) == [("x", fix, fix is not None)]


@pytest.mark.parametrize(
    ("module", "fix"),
    [
        ("from re import Match", "Match[str]"),
        ("class Match: ...", None),  # its own class of that name: the checker's may be `re`'s
        ("Match = dict", None),
    ],
)
def test_a_well_known_name_the_module_binds_to_another_thing_is_no_fix(module: str, fix: str | None) -> None:
    """A checker prints `re.Match` as `Match`: a module's own `Match` may be what it means, or not."""
    source: str = f"{module}\n\n\ndef f(q) -> None:\n    x = q.make()\n"
    assert hinted_fixes(source, {"x": "Match[str]"}) == [("x", fix, fix is not None)]


@pytest.mark.parametrize(
    ("hint", "fix"),
    [
        ("datetime", None),  # `import datetime` binds the module: the hint's is the class
        ("socket", None),
        ("datetime.date", "datetime.date"),  # through the module
        ("list[datetime.date]", "list[datetime.date]"),
    ],
)
def test_a_module_for_its_class_is_no_fix(hint: str, fix: str | None) -> None:
    """A name `import` binds is a module, never the class of the same name a checker prints."""
    source: str = "import datetime\nimport socket\n\n\ndef f(q) -> None:\n    x = q.make()\n"
    assert hinted_fixes(source, {"x": hint}) == [("x", fix, fix is not None)]


def test_a_union_is_a_fix_only_for_a_name_its_function_tests() -> None:
    """Untested, the name is used as one member of the union, which declared would be an error."""
    untested: str = "def f(q) -> None:\n    x = q.find()\n    x.run()\n"
    assert hinted_fixes(untested, {"x": "int | None"}) == [("x", None, False)]
    assert hinted_fixes(untested, {"x": "int | str"}) == [("x", None, False)]
    read: str = "def f(q) -> None:\n    x = q.find()\n    if x.ready and len(x) > 1:\n        x.run()\n"
    assert hinted_fixes(read, {"x": "int | None"}) == [("x", None, False)]
    test: str
    for test in ("x is not None", "not x", "q and isinstance(x, int)", "x"):
        tested: str = f"def f(q) -> None:\n    x = q.find()\n    if {test}:\n        x.run()\n"
        assert hinted_fixes(tested, {"x": "int | None"}) == [("x", "int | None", True)]
    assert [o.fix for o in checked("x = find()\n", {"x": "int | None"}, Checks(all_scopes=True))] == [
        "int | None",
    ]


def test_an_alias_of_a_union_is_a_union() -> None:
    """A name the module binds to a union (pandas's `Scalar`) is read as it, bare or in a container."""
    untested: str = "def f(q) -> None:\n    x = q.find()\n    x.run()\n"
    tested: str = "def f(q) -> None:\n    x = q.find()\n    if isinstance(x, int):\n        x.run()\n"
    aliased: dict[str, str] = {"Scalar": "int | str"}
    hint: str
    source: str
    fix: str | None
    for hint, source, fix in (
        ("Scalar", untested, None),
        ("Scalar", tested, "Scalar"),
        ("list[Scalar]", tested, None),
        ("Point", untested, "Point"),
    ):
        hints: Hints = Hints(CHECKER, {(2, 5): hint})
        checking: dict[str, Guarded] = {name: Guarded(("t", name), None) for name in ("Scalar", "Point")}
        outside: Outside = Outside(hints=(hints,), unions=aliased, checking=checking)
        assert [o.fix for o in check_source(source, checks=DEFAULT, outside=outside)] == [fix], hint


def test_a_standard_library_name_the_module_lacks_is_no_fix() -> None:
    """A checker prints what its stubs have: `sys.OptExcInfo`, typeshed's alias, which `sys` doesn't bind."""
    source: str = "import sys\nimport os\n\n\ndef f(q) -> None:\n    x = q.make()\n"
    assert hinted_fixes(source, {"x": "sys.OptExcInfo"}) == [("x", None, False)]
    assert hinted_fixes(source, {"x": "sys.OptExcInfo | None"}) == [("x", None, False)]
    assert hinted_fixes(source, {"x": "os.stat_result"}) == [("x", "os.stat_result", True)]
    assert hinted_fixes(source, {"x": "list[os.stat_result]"}) == [("x", "list[os.stat_result]", True)]


@pytest.mark.parametrize(
    ("imports", "hint"),
    [("import turtle", "turtle.Turtle"), ("import _thread", "_thread.LockType")],
)
def test_a_standard_library_module_never_imported_here_says_nothing(imports: str, hint: str) -> None:
    """A module constricter won't import (`turtle`), or a private one, can't refute the hint: it stands."""
    source: str = f"{imports}\n\n\ndef f(q) -> None:\n    x = q.make()\n"
    assert hinted_fixes(source, {"x": hint}) == [("x", hint, True)]


@pytest.mark.parametrize(
    ("hint", "fix"),
    [
        ("tuple[*tuple[str, ...], str]", "tuple[str, ...]"),
        ("tuple[str, *tuple[str, ...]]", "tuple[str, ...]"),
        ("tuple[*tuple[str, ...], int]", None),
        ("tuple[*tuple[int, str], str]", "tuple[*tuple[int, str], str]"),
        ("tuple[int, str]", "tuple[int, str]"),
    ],
)
def test_a_concatenated_tuples_type_is_the_variadic_tuple(hint: str, fix: str | None) -> None:
    """A concatenation: basedpyright types it precisely, mypy reads typeshed's `tuple[str, ...]`."""
    newer: Checks = Checks(min_python=(3, 11))
    joined: str = "def f(q, b: str) -> None:\n    x = q.names() + (b,)\n"
    assert [o.fix for o in checked(joined, {"x": hint}, newer)] == [fix]
    displayed: str = "def f(q) -> None:\n    x = q.make()\n"
    assert [o.fix for o in checked(displayed, {"x": hint}, newer)] == [hint]


def test_a_name_compared_with_none_takes_none() -> None:
    """The author expects a `None` the hinted checker doesn't see; the package's own checker may."""
    source: str = "def f(q) -> None:\n    x = q.find()\n    if {} and x is not None:\n        x.run()\n"
    test: str
    for test in ("x is None", "x is not None", "x == None"):
        tested: str = f"def f(q) -> None:\n    x = q.find()\n    if {test}:\n        return\n    x.run()\n"
        assert hinted_fixes(tested, {"x": "int"}) == [("x", "int | None", True)], test
        assert hinted_fixes(tested, {"x": "int | None"}) == [("x", "int | None", True)], test
    assert hinted_fixes(source.format("q"), {"x": "int"}) == [("x", "int | None", True)]
    untested: str = "def f(q) -> None:\n    x = q.find()\n    if x:\n        x.run()\n"
    assert hinted_fixes(untested, {"x": "int"}) == [("x", "int", True)]


def test_self_is_a_fix_only_where_the_signature_says_self() -> None:
    """A checker may take `self` for `Self` in any method, as pyrefly does; mypy only where it's declared."""
    source: str = """
    from typing import Self


    class C:
        def plain(self) -> None:
            a = self.made()
            print(a)

        def selfish(self) -> Self:
            b = self.made()
            print(b)
            return self
    """
    assert hinted_fixes(source, {"a": "Self", "b": "Self"}) == [("a", None, False), ("b", "Self", True)]


def test_a_name_returned_as_self_has_no_fix() -> None:
    """The checker hints the class, which a signature saying `Self` doesn't take."""
    source: str = """
    from typing import Self


    class Box:
        def copy(self, q) -> Self:
            new = q.make()
            other = q.make()
            return new

        def plain(self, q) -> "Box":
            new = q.make()
            return new
    """
    assert hinted_fixes(source, {"new": "Box", "other": "Box"}) == [
        ("new", None, False),
        ("other", "Box", True),
        ("new", "Box", True),
    ]


def test_a_name_bound_again_to_another_or_no_known_type_has_no_fix() -> None:
    """A hint is the first value's type: a later value the checker wasn't asked about may be any."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    x = q.other()\n"
    first: Hints = Hints(CHECKER, {(2, 5): "int"})
    assert [o.fix for o in check_source(source, checks=DEFAULT, outside=Outside(hints=(first,)))] == [None]
    assert hinted_fixes(source, {"x": "int"}) == [("x", "int", True)]
    wider: str = "def f(q) -> None:\n    x = q.make()\n    x = 1.5\n"
    assert hinted_fixes(wider, {"x": "int"}) == [("x", None, False)]


def test_a_bool_hint_for_a_comparison_of_another_class_has_no_fix() -> None:
    """`np.nanmin(a) < b` printed `bool` is a `numpy.bool` to mypy: a class's comparison may give anything."""
    source: str = textwrap.dedent(
        """
        class Arr:
            pass

        def f(a: Arr, b: Arr, q) -> None:
            flag = a < b
            loose = q < 3
            tested = a is b
        """,
    )
    hinted: dict[str, str] = {"flag": "bool", "loose": "bool", "tested": "bool"}
    assert hinted_fixes(source, hinted) == [
        ("flag", None, False),
        ("loose", "bool", True),
        ("tested", "bool", False),
    ]


@pytest.mark.parametrize(
    ("hint", "fix", "shallow"),
    [
        ("tuple[str, *tuple[str, ...]]", "tuple[str, Unpack[tuple[str, ...]]]", False),
        ("tuple[*tuple[int, ...]]", "tuple[Unpack[tuple[int, ...]]]", False),
        ("tuple[str, *Pair]", "tuple[str, Unpack[Pair]]", True),
        ("Callable[[int, *tuple[str, ...]], None]", "Callable[[int, Unpack[tuple[str, ...]]], None]", False),
        ("tuple[int, str]", "tuple[int, str]", True),
    ],
)
@pytest.mark.parametrize("module", ["typing", "typing_extensions"])
def test_an_unpacked_tuple_is_written_with_unpack(hint: str, fix: str, module: str, *, shallow: bool) -> None:
    """Where the module imports `Unpack`: `*tuple[str, ...]` in a subscript is Python 3.11's syntax.

    `Unpack[...]` nests one deeper, as LVA006 counts it: a fix only if still `shallow` enough.
    """
    source: str = f"""
    from collections.abc import Callable
    from {module} import Unpack

    Pair = tuple[int, str]


    def f(q) -> None:
        x = q.make()
    """
    deeper: Checks = Checks(nesting=4)
    assert [o.fix for o in checked(source, {"x": hint}, deeper)] == [fix]
    assert [o.fix for o in checked(source, {"x": hint})] == [fix if shallow else None]
    other: str = source.replace("Unpack", "Self")
    assert [o.fix for o in checked(other, {"x": hint}, deeper)] == [fix if fix == hint else None]


@pytest.mark.parametrize(
    ("oldest", "kept"),
    [((3, 11), True), ((3, 14), True), ((3, 10), False), (None, False)],
)
def test_an_unpacked_tuple_is_kept_where_every_python_parses_it(
    oldest: tuple[int, int] | None,
    *,
    kept: bool,
) -> None:
    """As the checker printed it, for a project whose oldest Python (`min-python`) is 3.11 or later."""
    source: str = """
    def f(q) -> None:
        x = q.make()
    """
    hint: str = "tuple[str, *tuple[str, ...]]"
    found: list[Offence] = checked(source, {"x": hint}, Checks(min_python=oldest))
    assert [o.fix for o in found] == [hint if kept else None]


def test_a_type_variable_is_a_fix_only_where_its_function_declares_it() -> None:
    """A type variable ty prints with its scope is the variable; a fix where its function declares it.

    Where neither the function's signature nor its class names it, it's unbound.
    """
    source: str = """
    from typing import Generic, TypeVar

    Model = TypeVar("Model")
    T = TypeVar("T")
    top = make()


    def create_model(base: "type[Model]", q) -> None:
        a = q.make()


    def other(q) -> None:
        b = q.make()


    class Box(Generic[T]):
        def get(self, q) -> None:
            c = q.make()
            d = q.make()

            def inner() -> None:
                e = q.make()
    """
    hints: dict[str, str] = {
        "top": "type[Model]",
        "a": "type[Model@create_model]",
        "b": "type[Model@create_model]",
        "c": "list[T@Box]",
        "d": "list[Model@create_model]",
        "e": "list[T@Box]",
    }
    found: list[Offence] = checked(source, hints, Checks(all_scopes=True))
    assert {o.name: o.fix for o in found if o.name in hints} == {
        "top": None,  # a module body declares none
        "a": "type[Model]",
        "b": None,
        "c": "list[T]",  # its class's
        "d": None,
        "e": "list[T]",  # a function defined in the method reads its class's too
    }


def test_a_well_known_class_is_imported() -> None:
    """A class a checker prints by its bare name is imported, unless the file has it already."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    y = q.make()\n"
    offences: list[Offence] = checked(source, {"x": "Iterator[Path]", "y": "Iterator[Path]"})
    fixed: str = "".join(
        fixes.apply(source.splitlines(keepends=True), [o for o in offences if o.edit is not None]),
    )
    expected: str = (
        "from collections.abc import Iterator\n"
        "from pathlib import Path\n"
        "def f(q) -> None:\n"
        "    x: Iterator[Path] = q.make()\n"
        "    y: Iterator[Path] = q.make()\n"
    )
    assert fixed == expected


def test_a_taken_name_is_imported_by_its_module_or_not_at_all() -> None:
    """`Path` bound elsewhere gets `pathlib.Path`; with `pathlib` taken too, no fix.

    A name the module binds at its top level means what it binds there: the checker prints only a
    bare name, and a value of the module's own `Path` is as likely as one of `pathlib`'s.
    """
    source: str = "def g(Path, pathlib) -> None: ...\ndef f(q) -> None:\n    x = q.make()\n"
    assert hinted_fixes(source.replace(", pathlib", ""), {"x": "Path"}) == [("x", "pathlib.Path", True)]
    assert hinted_fixes(source, {"x": "Path"}) == [("x", None, False)]
    assert hinted_fixes("from mine import Path\n" + source, {"x": "Path"}) == [("x", "Path", True)]


def test_a_module_body_uses_only_what_is_bound_before() -> None:
    """A module-level annotation is evaluated where it is: a class defined later can't be used."""
    source: str = """
    x = make()
    class Early: ...
    y = make()
    """
    offences: list[Offence] = checked(source, {"x": "Early", "y": "Early"}, Checks(all_scopes=True))
    assert [(o.name, o.fix) for o in offences] == [("x", None), ("y", "Early")]


def test_a_constant_bound_once_to_its_own_enums_member_is_final() -> None:
    """Hinted its enum, the constant would lose its member's `Literal`: `x is OPEN` no longer narrows.

    Only a module's constant, bound once, to a member of an enum the module defines (a class, or
    `Enum(...)`'s); what's read of it is still the enum, a guess resting on the checker.
    """
    source: str = """
    import enum
    from kinds import Kind

    class State(enum.IntEnum):
        OPEN = 1

    _Sentinel = enum.Enum("_Sentinel", "token")
    class Zone: ...

    OPEN = State.OPEN
    TOKEN = _Sentinel.token
    AGAIN = State.OPEN
    AGAIN = State.OPEN
    UTC = Zone.utc
    KIND = Kind.A
    COPY = OPEN

    def f() -> None:
        state = State.OPEN
    """
    hinted: dict[str, str] = dict.fromkeys(("OPEN", "AGAIN", "state"), "State")
    hinted |= {"TOKEN": "_Sentinel", "UTC": "Zone", "KIND": "Kind"}
    offences: list[Offence] = checked(source, hinted, Checks(all_scopes=True))
    assert [(o.name, o.fix, o.unsafe) for o in offences if o.name in {*hinted, "COPY"}] == [
        ("OPEN", "Final", True),
        ("TOKEN", "Final", True),
        ("AGAIN", "State", True),  # bound again: no constant
        ("UTC", "Zone", True),  # no enum's
        ("KIND", "Kind", True),  # an enum out of sight
        ("COPY", "State", True),  # what's read of it: the enum
        ("state", "State", True),  # a local
    ]
    lines: list[str] = textwrap.dedent(source).splitlines(keepends=True)
    fixed: set[str] = set("".join(fixes.apply(lines, [o for o in offences if o.edit])).splitlines())
    assert {"from typing import Final", "OPEN: Final = State.OPEN", "COPY: State = OPEN"} <= fixed
    trusting: Checks = Checks(all_scopes=True, fixes=FixPolicy(unsafe_select=frozenset({"checker"})))
    assert not any(o.unsafe for o in checked(source, hinted, trusting) if o.name.isupper())


def test_another_name_for_a_class_stays_an_alias() -> None:
    """Declared a `type[C]`, a variable, it could no longer be an annotation: a lowercase local can."""
    source: str = "Number = int\nkind = int\n\n\ndef f(q) -> None:\n    Pair = q.pair\n    cls = q.kind\n"
    hinted: dict[str, str] = dict.fromkeys(("Number", "kind", "Pair", "cls"), "type[int]")
    offences: list[Offence] = checked(source, hinted, Checks(all_scopes=True))
    assert {o.name: o.fix for o in offences} == {
        "Number": None,
        "kind": None,
        "Pair": None,
        "cls": "type[int]",
    }


def test_a_function_uses_any_name_the_module_binds() -> None:
    """A local's annotation is never evaluated: a class the module defines after it will do."""
    source: str = "def f(q) -> None:\n    x = q.make()\nclass Late: ...\n"
    assert hinted_fixes(source, {"x": "Late"}) == [("x", "Late", True)]


def test_constricters_own_inference_comes_first() -> None:
    """Where `--fix` types a value itself, its own type stands, a guess or not."""
    source: str = "def f() -> None:\n    x = 1\n    y = Box(1)\n"
    assert hinted_fixes(source, {"x": "Literal[1]", "y": "Box[int]"}) == [
        ("x", "int", False),
        ("y", "Box", True),
    ]


def test_what_follows_from_a_hint_is_a_guess_too() -> None:
    """A copy of a hinted local is typed in the same pass, as a guess resting on the checker."""
    source: str = "def f(q) -> None:\n    x = q.make()\n    y = x\n"
    offences: list[Offence] = checked(source, {"x": "int"})
    assert [(o.name, o.fix, o.unsafe) for o in offences] == [("x", "int", True), ("y", "int", True)]
    trusted: list[Offence] = checked(
        source,
        {"x": "int"},
        Checks(fixes=FixPolicy(unsafe_select=frozenset({"checker"}))),
    )
    assert [o.unsafe for o in trusted] == [False, False]
    ignored: list[Offence] = checked(
        source,
        {"x": "int"},
        Checks(fixes=FixPolicy(ignore=frozenset({"checker"}))),
    )
    assert [o.fix for o in ignored] == [None, None]


def test_loop_with_and_unpacking_targets_are_declared() -> None:
    """A hinted name a statement binds some other way is declared before it."""
    source: str = """
    def f(q) -> None:
        for item in q:
            pass
        with q as held:
            pass
        first, second = q
    """
    offences: list[Offence] = checked(source, {"item": "int", "held": "str", "first": "bytes"})
    assert [(o.name, o.fix, o.edit.edit if o.edit else None) for o in offences] == [
        ("item", "int", Edit.DECLARE),
        ("held", "str", Edit.DECLARE),
        ("first", "bytes", Edit.DECLARE),
        ("second", None, None),
    ]


def test_a_late_fix_replaces_a_hints() -> None:
    """`None` then one type, or an empty container filled, is typed by `--fix` itself, not the hint."""
    source: str = """
    def f(n: int) -> None:
        x = None
        x = n
        y = []
        y.append(n)
    """
    assert hinted_fixes(source, {"x": "None", "y": "list[Unknown]"}) == [
        ("x", "int | None", False),
        ("y", "list[int]", True),
    ]
    assert hinted_fixes(source, {"x": "int | None", "y": "list[int]"}) == [
        ("x", "int | None", False),
        ("y", "list[int]", True),
    ]


def test_none_then_a_guess_is_a_guess() -> None:
    """`x = None`, then only a hinted value: `T | None`, a guess resting on the checker."""
    source: str = "def f(q) -> None:\n    x = None\n    x = q.make()\n"
    offences: list[Offence] = checked(source, {"x": "int"})
    assert [(o.fix, o.unsafe, o.edit.kinds if o.edit else None) for o in offences] == [
        ("int | None", True, frozenset({"optional", "checker"})),
    ]
    tested: str = """
    def f(q) -> None:
        x = None
        if q:
            x = q.make()
        if x is not None:
            x.run()
    """
    assert hinted_fixes(tested, {"x": "int"}) == [("x", "int | None", True)]


def test_a_class_body_is_never_fixed() -> None:
    """A dataclass's annotation is a field: a class body's hints change nothing."""
    source: str = "class C:\n    x = make()\n"
    assert [o.fix for o in checked(source, {"x": "int"}, Checks(all_scopes=True))] == [None]
