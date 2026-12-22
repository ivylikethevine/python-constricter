"""`--fix` for a name later bound to another type: widened to the type every value fits, or dropped."""

import textwrap
from typing import Final

from constricter import Checks, FixPolicy, Offence, check_source
from constricter.fix.core import fixes

SOURCE: Final = """
class C:
    def m(self):
        return 2.5


def f(items: list[int], flag: bool, text: str, c: C, other) -> None:
    a = 1
    if flag:
        a = None
    total = 0
    total += 0.5
    on = True
    on = 1
    b = 1
    b = text
    copied = b
    l = [1]
    l = ["x"]
    h = 1
    h = c.m()
    u = "x"
    u = other
    s = "x"
    s += other
    s %= other
    fac = 1.5
    fac *= other
    for i in items:
        pass
    i = None
    g = 1

    def inner() -> None:
        nonlocal g
        g = "x"
"""


def _found(checks: Checks | None = None) -> dict[str, tuple[str | None, bool]]:
    found: list[Offence] = check_source(textwrap.dedent(SOURCE), checks=checks or Checks())
    return {o.name: (o.fix, o.unsafe) for o in found if o.name not in {"m", "inner"}}


def test_a_later_binding_widens_the_first_ones_type() -> None:
    """The widest of every value's type, if it takes them all, with `| None` for a `None`; else nothing."""
    assert _found() == {
        "a": ("int | None", False),
        "total": ("float", False),
        "on": ("int", False),
        "b": (None, False),  # `int`, then `str`: no one type
        "copied": ("str", True),  # narrowed to what it was last bound to, which mypy doesn't do
        "l": (None, False),  # a generic fits only the same type arguments
        "h": ("float", True),  # a later binding's guess (a method's `return`s) makes it a guess
        "u": ("str", True),  # an unknown later value may be anything
        "s": ("str", False),  # text stays text by `+=`, `%=` and `*=`, whatever's added
        "fac": (None, False),  # a number by an operator with an unknown operand may be anything else
        "i": ("int | None", False),  # a loop target's declaration, then `None`
        "g": ("int", False),  # written from a nested function: out of sight, left alone
    }


def test_rebound_is_its_own_fix_kind() -> None:
    """Each widened fix says why (`rebound`, or `optional` for a `None`); `fix-ignore` turns them off."""
    found: list[Offence] = check_source(textwrap.dedent(SOURCE))
    kinds: dict[str, frozenset[str]] = {o.name: o.edit.kinds for o in found if o.edit is not None}
    assert kinds["total"] >= {"rebound"}
    assert kinds["a"] >= {"optional"}
    policy: FixPolicy = FixPolicy(ignore=frozenset({"rebound"}))
    ignored: dict[str, tuple[str | None, bool]] = _found(Checks(fixes=policy))
    assert ignored["total"] == (None, False)
    assert ignored["a"] == ("int | None", False)


def test_a_widened_fix_is_declared_before_the_first_binding() -> None:
    """Annotated where it's bound, mypy wouldn't narrow `x` to the `str` it's bound to; declared, it does."""
    source: str = textwrap.dedent(
        """\
        def f(flag: bool) -> str:
            x = "a"
            y = x.upper()
            if flag:
                x = None
            return y
        """,
    )
    offences: list[Offence] = [o for o in check_source(source) if o.fix]
    assert "".join(fixes.apply(source.splitlines(keepends=True), offences)) == textwrap.dedent(
        """\
        def f(flag: bool) -> str:
            x: str | None
            x = "a"
            y: str = x.upper()
            if flag:
                x = None
            return y
        """,
    )


def test_a_branch_rebinding_makes_later_copies_guesses() -> None:
    """`x = 1`, then `x = "a"` only under `if`: past it, `x` may be either, so a copy of it is a guess."""
    source: str = (
        "def f(flag: bool) -> None:\n    x = 1\n    if flag:\n        x = 'a'\n        y = x\n    z = x\n"
    )
    fixed: dict[str, tuple[str | None, bool]] = {o.name: (o.fix, o.unsafe) for o in check_source(source)}
    assert fixed["y"] == ("str", True)
    assert fixed["z"] == ("int", True)


def test_a_name_first_bound_to_no_known_type_is_a_guess_later() -> None:
    """It may still hold that value (another branch's): what's inferred from a later one's type is a guess."""
    source: str = textwrap.dedent(
        """\
        def f(index, flag, count):
            levels = index.multi()
            levels = ["a"]
            for lvl in levels:
                pass
            copy = levels
            item = index.first()
            for item in ["a"]:
                pass
            kept = item
            count = 3
            total = count
            if flag:
                size = 1
            else:
                size = 2
            same = size
        """,
    )
    found: list[Offence] = check_source(source)
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "levels": (None, False),
        "lvl": ("str", True),
        "copy": ("list[str]", True),
        "item": (None, False),
        "kept": ("str", True),  # a loop's target, bound before
        "total": ("int", True),  # a parameter no annotation types
        "size": ("int", False),
        "same": ("int", False),  # every binding typed: certain
    }
    trusting: Checks = Checks(fixes=FixPolicy(unsafe_select=frozenset({"rebound"})))
    assert {o.name: o.unsafe for o in check_source(source, checks=trusting) if o.fix} == {
        "lvl": False,
        "copy": False,
        "kept": False,
        "total": False,
        "size": False,
        "same": False,
    }


def test_a_name_bound_again_to_a_call_on_itself_has_no_fix() -> None:
    """`item = proper(item)` converts as often as not: a call on something else stays a guess."""
    source: str = """
    def g(text: str, proper, n: int) -> None:
        a = "x"
        a = proper(a)
        b = "x"
        b = proper(text)
        c = "x"
        c = proper(flag=c)
        d = 1
        d = abs(d)
        e = "x"
        e = e.convert()
        f = "x"
        f = proper.table.get(f) or proper.default
        h = "x"
        h = proper(h) if text else None
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "a": (None, False),
        "b": ("str", True),
        "c": (None, False),
        "d": ("int", False),  # of a known type: it fits
        "e": (None, False),  # its method
        "f": (None, False),  # an operand of `or`
        "h": (None, False),  # of a conditional expression
    }


def test_a_loops_target_bound_again_past_the_loop_has_no_fix() -> None:
    """Another use of the name: the loop's values say nothing of it. Inside the loop, it's a guess."""
    source: str = """
    def g(headers: dict[str, str], paths: list[str], read) -> None:
        for key, value in headers.items():
            print(key)
        for path in paths:
            value = read(path)
        for item in paths:
            item = read(paths)
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "key": ("str", False),
        "value": (None, False),
        "path": ("str", False),
        "item": ("str", True),
    }


def test_a_loops_target_bound_again_from_a_guessed_container_keeps_its_guess() -> None:
    """The later loop's values are the guess's too: as a second pass sees them once it's declared."""
    source: str = """
    def g() -> None:
        d = {"one": 1, 1j: 2j}
        for k in d:
            print(k)
        for k, v in d.items():
            print(k, v)
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "d": ("dict[str | complex, int | complex]", True),
        "k": ("str | complex", True),
        "v": ("int | complex", True),
    }


def test_a_name_bound_again_to_an_empty_display_of_another_class_has_no_fix() -> None:
    """`flag = any(xs)`, then `flag = {}`: a checker holds the `{}` to `bool`; one of its class fits."""
    source: str = """
    def g(xs: list[int], store: dict[int, dict[str, int]]) -> None:
        a = any(xs)
        store[0] = a = {}
        b = any(xs)
        b = set()
        c = [1]
        c = []
        d = any(xs)
        d = ()
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "a": (None, False),
        "b": (None, False),
        "c": ("list[int]", True),
        "d": (None, False),
    }


def test_a_name_bound_again_to_no_known_type_then_read_as_a_container_has_no_fix() -> None:
    """`build = make()`, then `build = resp.data` and `build["state"]`: a checker holds it to `Build`."""
    source: str = """
    class Build:
        pk: int = 0

    class Frame:
        def __getitem__(self, key: str) -> int:
            return 0

    def make() -> Build:
        return Build()

    def frame() -> Frame:
        return Frame()

    def g(resp) -> None:
        table = frame()
        table = resp.table
        print(table["a"])
        build = make()
        build = resp.data
        print(build["state"])
        kept = make()
        print(kept)
        kept = resp.data
        print(kept.pk)
        early = make()
        print(early)
        early = resp.data
        names = ["a"]
        names = resp.names
        print(names[0])
        own = make()
        own = own["a"]
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "table": ("Frame", True),  # its class takes a subscript
        "build": (None, False),
        "kept": ("Build", True),  # an attribute read, not an item's
        "early": ("Build", True),
        "names": ("list[str]", True),  # a list takes a subscript
        "own": ("Build", True),  # the item read is of the value before
    }


def test_a_class_taking_a_subscript_through_a_base_keeps_the_fix() -> None:
    """`class Table(dict)` takes `table["a"]` from `dict`; a base out of sight may give it too."""
    source: str = """
    import abc
    from elsewhere import Base

    class Table(dict):
        pass

    class Under(Table):
        pass

    class Unseen(Base):
        pass

    class Plain(abc.ABC):
        pk: int = 0

    def make() -> Under:
        return Under()

    def unseen() -> Unseen:
        return Unseen()

    def plain() -> Plain:
        return Plain()

    def g(resp) -> None:
        table = make()
        table = resp.table
        print(table["a"])
        other = unseen()
        other = resp.other
        print(other["a"])
        build = plain()
        build = resp.data
        print(build["state"])
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: o.fix for o in found} == {"table": "Under", "other": "Unseen", "build": None}


def test_a_later_with_or_loop_target_holds_the_first_bindings_fix() -> None:
    """Its known type fits the fix, or leaves none: `open(path)` then `open(path, "rb")` are two types."""
    source: str = """
    def g(path: str, names: list[str], counts: list[int]) -> None:
        with open(path) as a:
            print(a)
        with open(path, "rb") as a:
            print(a)
        with open(path) as b:
            print(b)
        with open(path) as b:
            print(b)
        for c in names:
            print(c)
        for c in counts:
            print(c)
    """
    found: list[Offence] = check_source(textwrap.dedent(source))
    assert {o.name: (o.fix, o.unsafe) for o in found} == {
        "a": (None, False),
        "b": ("TextIOWrapper", False),
        "c": (None, False),
    }


def test_a_name_one_arm_binds_to_no_known_type_has_none_past_the_statement() -> None:
    """It may hold either arm's value: an `if`'s, a `try`'s, a `match`'s; not an arm's that leaves."""
    source: str = textwrap.dedent(
        """\
        def f(index, flag):
            if flag:
                levels = index.multi()
            else:
                levels = ["a"]
            for lvl in levels:
                pass
            try:
                rows = index.rows()
            except ValueError:
                rows = ["a"]
            first = rows[0]
            match flag:
                case True:
                    cells = index.cells()
                case _:
                    cells = ["a"]
            cell = cells[0]
            if flag:
                names = index.names()
                return
            else:
                names = ["a"]
            name = names[0]
        """,
    )
    found: dict[str, tuple[str | None, bool]] = {o.name: (o.fix, o.unsafe) for o in check_source(source)}
    assert {name: found[name] for name in ("lvl", "first", "cell", "name")} == {
        "lvl": (None, False),
        "first": (None, False),
        "cell": (None, False),
        "name": ("str", True),
    }


def test_a_name_arms_bind_to_different_types_has_none_past_the_statement() -> None:
    """Typed anew in the arms, one type where they agree; none where they don't, nor where one leaves."""
    source: str = textwrap.dedent(
        """\
        class A:
            pass

        class B:
            pass

        def gen(klass):
            if klass is A:
                obj = A()
            else:
                obj = B()
            return obj

        def f(flag: bool) -> None:
            if flag:
                value = "a"
            else:
                value = 1
            other = value
            try:
                parsed = int("1")
            except ValueError:
                parsed = "x"
            caught = parsed
            match flag:
                case True:
                    picked = 1.0
                case _:
                    picked = "y"
            chosen = picked
            if flag:
                same = 1
            else:
                same = 2
            kept = same
            if flag:
                early = "z"
                return
            else:
                early = 3
            late = early
            built = gen(A)
        """,
    )
    found: dict[str, tuple[str | None, bool]] = {o.name: (o.fix, o.unsafe) for o in check_source(source)}
    assert {name: found[name] for name in ("other", "caught", "chosen", "kept", "late", "built")} == {
        "other": (None, False),
        "caught": (None, False),
        "chosen": (None, False),
        "kept": ("int", False),
        "late": ("int", True),
        "built": (None, False),
    }


def test_a_union_bound_to_no_known_type_has_none_until_its_branch_ends() -> None:
    """A checker narrows it to the value; past the branch it's the union again, as a guess."""
    source: str = textwrap.dedent(
        """\
        def f(index, flag: bool, line: int | str) -> None:
            if flag:
                line = index.first()
                a = line
                if index:
                    line = 1
            b = [line]
        """,
    )
    assert {o.name: (o.fix, o.unsafe) for o in check_source(source)} == {
        "a": (None, False),
        "b": ("list[int | str]", True),
    }
