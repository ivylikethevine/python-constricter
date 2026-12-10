"""Quoted annotations, read and written (constricter.source.quoted)."""

import ast

from constricter.source import quoted
from constricter.source.words import EVAL


def _annotation(text: str) -> ast.expr:
    return ast.parse(text, mode=EVAL).body


def test_a_literals_strings_stay_quoted_under_a_qualified_name() -> None:
    """`typing.Literal`'s strings are values, as `Literal`'s are; a quoted type beside it is unquoted."""
    written: dict[str, str] = {
        'typing.Literal["a"] | "Node"': "typing.Literal['a'] | Node",
        'Literal["a"] | list["Node"]': "Literal['a'] | list[Node]",
    }
    assert {text: quoted.written(_annotation(text)) for text in written} == written


def test_an_annotation_with_a_quote_or_a_backslash_is_quoted_as_python_writes_it() -> None:
    """Double quotes go around a plain annotation; one holding a quote or a backslash is escaped."""
    plain: str = "list[int]"
    assert quoted.quote(plain) == f'"{plain}"'
    quoting: str = 'Literal["a"]'
    assert quoted.quote(quoting) == repr(quoting)
    escaping: str = "Literal['a\\\\b']"
    assert quoted.quote(escaping) == repr(escaping)
    assert [ast.literal_eval(quoted.quote(text)) for text in (plain, quoting, escaping)] == [
        plain,
        quoting,
        escaping,
    ]
