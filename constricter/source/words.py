"""The strings many modules read Python by, each named once (importing nothing of constricter's).

A parse mode, an encoding, the two underscores a private or a dunder name starts with, and `Word`:
the names of the builtins, of `typing`'s aliases of them and of a method's receiver, which a `case`
matches by an enum's member, since a bare name in a pattern captures.
"""

from enum import StrEnum
from typing import Final

EVAL: Final = "eval"  # `ast.parse`'s mode for an expression
UTF8: Final = "utf-8"
ASCII: Final = "ascii"
DUNDER: Final = "__"
DEFAULT_VALUE: Final = "default_value"  # a type parameter's default, on its node (Python 3.13+)


class Word(StrEnum):
    """A name the checker knows a node by, for a pattern to match: compared, never written out."""

    SELF = "self"
    ISINSTANCE = "isinstance"
    GETATTR = "getattr"
    TYPE = "type"
    STR = "str"
    BYTES = "bytes"
    LIST = "list"
    DICT = "dict"
    SET = "set"
    FROZENSET = "frozenset"
    TUPLE = "tuple"
    TYPING_LIST = "List"
    TYPING_DICT = "Dict"
    TYPING_SET = "Set"
    TYPING_FROZENSET = "FrozenSet"
    TYPING_TUPLE = "Tuple"


def is_dunder(name: str) -> bool:
    """Check whether a name is a dunder's: `__all__`, `__slots__`.

    Returns:
      Whether it starts and ends with two underscores.

    """
    return name.startswith(DUNDER) and name.endswith(DUNDER)
