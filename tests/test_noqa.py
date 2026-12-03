"""`# noqa` comments and the lines they're on (constricter.noqa)."""

from constricter import noqa


def test_lines_end_where_python_ends_them() -> None:
    """A lone CR ends a line as LF and CRLF do, and each line keeps its ending."""
    assert noqa.lines("a\rb\r\nc\nd") == ["a\r", "b\r\n", "c\n", "d"]


def test_a_noqa_covers_each_code_it_names() -> None:
    """Codes are split at commas and spaces, in either case; a bare `# noqa` covers every code."""
    line: str = "x = 1  # noqa: LVA001, lva002 LVA004"
    assert noqa.suppressed(line, "LVA001")
    assert noqa.suppressed(line, "LVA002")
    assert noqa.suppressed(line, "LVA004")
    assert not noqa.suppressed(line, "LVA003")
    assert noqa.suppressed("x = 1  # NOQA", "LVA003")
    assert not noqa.suppressed("x = 1  # no", "LVA003")
