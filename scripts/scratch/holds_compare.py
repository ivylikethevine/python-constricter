"""Hold values to annotations by `witness.holds`, beartype's `is_bearable` and typeguard's `check_type`.

  uv run --no-project --cache-dir local/uv-cache-session --python local/.venv/bin/python \
      --with beartype --with typeguard python -m scripts.scratch.holds_compare

From the repository's root (`-m` puts it on the path, for `constricter`). Each case is one the
witness's docstring or tests name: plain classes, unions, literals, containers (where the three
look into them differently), and the cases the witness can't tell of by design (a test's mock or
stand-in, an in-memory file, a class made again, a type variable with no bound). Prints each case's
three verdicts (`True`, `False`, `None` for can't tell, `error` for one that raised), then how
often each library agrees with the witness. Seconds, one process.
"""

import collections
import io
import sys
import types
import typing
from collections.abc import Callable
from pathlib import Path
from typing import Annotated, Final, Literal, NewType, Protocol, TypedDict, TypeVar
from unittest import mock

import beartype
from beartype import BeartypeConf, BeartypeStrategy
from beartype.door import is_bearable
from typeguard import CollectionCheckStrategy, TypeCheckError, check_type

from constricter import witness

_Verdict = bool | None | str
_Case = tuple[str, object, object]

UserId = NewType("UserId", int)
Bounded = TypeVar("Bounded", bound=str)
Free = TypeVar("Free")


class Sized(Protocol):
    """A protocol `isinstance` can't check: no `runtime_checkable`."""

    def size(self) -> int: ...


class Box:
    """Has `Sized`'s member."""

    def size(self) -> int:
        return 1


class Row(TypedDict):
    """A typed dict."""

    name: str


def _made() -> type:
    class Again:  # a class made anew at each call: the witness matches it by module and name
        pass

    return Again


_LONG: Final = [*range(50), "fifty", *range(51, 100)]  # a bad element past the first


def _cases() -> list[_Case]:
    first: type = _made()
    second: type = _made()
    return [
        ("int is int", 1, int),
        ("bool is int", True, int),
        ("int as float", 1, float),
        ("None in an optional", None, int | None),
        ("str not int", "a", int),
        ("literal member", "a", Literal["a", "b"]),
        ("literal non-member", "c", Literal["a", "b"]),
        ("list of ints", [1, 2], list[int]),
        ("list, its first wrong", ["a", 2], list[int]),
        ("list, its second wrong", [1, "a"], list[int]),
        ("list, its 51st wrong", _LONG, list[int]),
        ("set, one wrong", {1, 2, "a"}, set[int]),
        ("dict", {"a": 1}, dict[str, int]),
        ("dict, a value wrong", {"a": 1, "b": "x"}, dict[str, int]),
        ("tuple by parts", (1, "a"), tuple[int, str]),
        ("tuple, a part wrong", (1, 2), tuple[int, str]),
        ("tuple, length wrong", (1,), tuple[int, str]),
        ("tuple of ints", (1, 2, 3), tuple[int, ...]),
        ("deque", collections.deque([1]), collections.deque[int]),
        ("annotated", 1, Annotated[int, "meta"]),
        ("type of", int, type[int]),
        ("callable", len, Callable[[str], int]),
        ("newtype", 1, UserId),
        ("bounded typevar", "a", Bounded),
        ("unbound typevar", 1, Free),
        ("typed dict", {"name": "a"}, Row),
        ("protocol, members there", Box(), Sized),
        ("protocol, members not", 1, Sized),
        ("mock as int", mock.Mock(), int),
        ("mock as Path", mock.MagicMock(), Path),
        ("namespace as Path", types.SimpleNamespace(), Path),
        ("StringIO as TextIO", io.StringIO(), typing.TextIO),
        ("StringIO as TextIOWrapper", io.StringIO(), io.TextIOWrapper),
        ("class made again", first(), second),
        ("Any", object(), typing.Any),
        ("object", 1, object),
    ]


def _bear(value: object, hint: object) -> _Verdict:
    try:
        return bool(is_bearable(value, hint))
    except Exception as error:  # noqa: BLE001 - a hint beartype refuses is a verdict here
        return f"error: {type(error).__name__}"


def _bear_full(value: object, hint: object) -> _Verdict:
    """Ask beartype with every element checked and `int` taken as a `float` (`BeartypeConf`)."""
    try:
        conf: BeartypeConf = BeartypeConf(strategy=BeartypeStrategy.On, is_pep484_tower=True)
        return bool(is_bearable(value, hint, conf=conf))
    except Exception as error:  # noqa: BLE001 - a hint or a setting beartype refuses is a verdict here
        return f"error: {type(error).__name__}"


def _guard(value: object, hint: object) -> _Verdict:
    try:
        _ = check_type(value, hint, collection_check_strategy=CollectionCheckStrategy.ALL_ITEMS)
    except TypeCheckError:
        return False
    except Exception as error:  # noqa: BLE001
        return f"error: {type(error).__name__}"
    return True


def _cell(verdict: _Verdict) -> str:
    return str(verdict)


def main() -> int:
    """Print each case's verdicts, then the agreement counts.

    Returns:
      The exit status.

    """
    rows: list[tuple[str, _Verdict, _Verdict, _Verdict, _Verdict]] = [
        (label, witness.fits(value, hint), _bear(value, hint), _bear_full(value, hint), _guard(value, hint))
        for label, value, hint in _cases()
    ]
    width: int = max(len(row[0]) for row in rows)
    print(f"beartype {beartype.__version__}; `full`: every element, and an `int` as a `float`")
    print(f"{'case':<{width}}  {'witness':<8} {'beartype':<28} {'beartype full':<28} {'typeguard':<16}")
    agree: list[int] = [0, 0, 0]
    for label, own, bear, full, guard in rows:
        marks: str = "".join(" " if other == own else "*" for other in (bear, full, guard))
        agree[0] += bear == own
        agree[1] += full == own
        agree[2] += guard == own
        print(
            f"{label:<{width}}  {_cell(own):<8} {_cell(bear):<28} {_cell(full):<28} {_cell(guard):<16} {marks}"
        )
    print(
        f"agree with the witness: beartype {agree[0]}/{len(rows)}, beartype full {agree[1]}/{len(rows)},"
        f" typeguard {agree[2]}/{len(rows)}",
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
