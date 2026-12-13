"""The flake8 and pylint plugins, run through the real tools as a project would run them."""

import ast
import textwrap
from collections.abc import Callable
from io import StringIO
from pathlib import Path
from typing import Final

import pytest
from astroid import nodes
from flake8.main.application import Application
from pylint.lint import PyLinter, Run
from pylint.reporters import CollectingReporter
from pylint.reporters.text import TextReporter

from constricter.offences import MAX_LENGTH, NESTING, VAGUE, Level
from constricter.plugins.flake8 import ConstricterChecker
from constricter.plugins.pylint import ConstricterChecker as PylintChecker
from constricter.source.words import UTF8

_FLAKE8_FIXTURE: Final = "flake8"

_ALL_SCOPES: Final = "all_scopes"
_CAN_BE_FINAL: Final = "can_be_final"
_LEVEL: Final = "level"
_LITERALS: Final = "literals"
_MAX_LENGTH: Final = "max_length"
_NARROWER: Final = "narrower"
_NESTING: Final = "nesting"
_TYPE_COMMENTS: Final = "type_comments"
_VAGUE: Final = "vague"

_CONSTRICT_OPTION: Final = "--constricter-level=constrict"
_SUFFOCATE_OPTION: Final = "--constricter-level=suffocate"

SOURCE: Final = """
def broken(items: list[int]) -> None:
    plain = 1
    other = 2  # noqa: LVA001
    third = 3  # pylint: disable=unannotated-local-variable
    typed = 4  # type: int
    for loop in items:
        pass
    for commented in items:  # type: int
        pass
"""
MESSAGE: Final = "local variable {!r} is not annotated where it's first bound"
LOOP: Final = "for/match variable 'loop' is untyped; declare it before the statement"
COMMENTED: Final = "for variable 'commented' is typed only by a type comment; declare it before the loop"


def _write(tmp_path: Path) -> Path:
    path: Path = tmp_path / "broken.py"
    _ = path.write_text(textwrap.dedent(SOURCE), encoding=UTF8, newline="\n")
    return path


@pytest.fixture(name=_FLAKE8_FIXTURE)
def _flake8_fixture(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> Callable[..., list[str]]:
    """Run flake8 in-process, undoing `parse_options` (which sets class state).

    Returns:
      Its output lines.

    """
    monkeypatch.setattr(ConstricterChecker, _LEVEL, Level.STRICT)
    monkeypatch.setattr(ConstricterChecker, _TYPE_COMMENTS, False)
    monkeypatch.setattr(ConstricterChecker, _ALL_SCOPES, False)
    monkeypatch.setattr(ConstricterChecker, _NESTING, NESTING)
    monkeypatch.setattr(ConstricterChecker, _NARROWER, ())
    monkeypatch.setattr(ConstricterChecker, _MAX_LENGTH, MAX_LENGTH)
    monkeypatch.setattr(ConstricterChecker, _VAGUE, VAGUE)
    monkeypatch.setattr(ConstricterChecker, _CAN_BE_FINAL, False)
    monkeypatch.setattr(ConstricterChecker, _LITERALS, False)

    def _run(*args: str) -> list[str]:
        application: Application = Application()
        application.run(["--select=LVA", *args])
        return capsys.readouterr().out.splitlines()

    return _run


def test_flake8_reports_errors_only_and_honours_noqa(
    tmp_path: Path,
    flake8: Callable[..., list[str]],
) -> None:
    """The flake8 plugin reports the level's errors (LVA001 at strict), minus `# noqa` lines."""
    path: Path = _write(tmp_path)
    assert flake8(str(path)) == [
        f"{path}:3:5: LVA001 {MESSAGE.format('plain')}",
        f"{path}:5:5: LVA001 {MESSAGE.format('third')}",
        f"{path}:6:5: LVA001 {MESSAGE.format('typed')}",
    ]


def test_flake8_options(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """`--constricter-level` adds codes; `--constricter-type-comments` counts type comments."""
    path: Path = _write(tmp_path)
    lines: list[str] = flake8(_SUFFOCATE_OPTION, "--constricter-type-comments", str(path))
    assert lines == [
        f"{path}:3:5: LVA001 {MESSAGE.format('plain')}",
        f"{path}:5:5: LVA001 {MESSAGE.format('third')}",
        f"{path}:7:9: LVA002 {LOOP}",
        f"{path}:9:9: LVA003 {COMMENTED}",
    ]


def test_flake8_lists_the_plugin(
    flake8: Callable[..., list[str]],
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`flake8 --version` names the plugin."""
    with pytest.raises(SystemExit):
        _ = flake8("--version")
    assert ConstricterChecker.name in capsys.readouterr().out


def test_flake8_checker_uses_flake8s_tree_without_type_comments() -> None:
    """A file with no `# type:` comment is checked on the tree flake8 already parsed."""
    source: str = "def f() -> None:\n    x = 1\n"
    checker: ConstricterChecker = ConstricterChecker(ast.parse(source), source.splitlines(keepends=True))
    assert [(line, col) for line, col, _, _ in checker.run()] == [(2, 4)]


def _pylint(path: Path, *args: str) -> list[str]:
    output: StringIO = StringIO()
    _ = Run(
        [
            "--load-plugins=constricter.plugins.pylint",
            "--disable=all",
            "--enable=constricter",
            "--disable=could-be-final",  # enabling the checker enables its opt-in messages too
            "--disable=unannotated-instance-attribute",
            "--disable=missing-return-type",
            "--disable=missing-parameter-type",
            "--disable=unnamed-string-literal",
            "--msg-template={line}:{column}: {msg_id} {symbol} {msg}",
            "--score=n",
            *args,
            str(path),
        ],
        reporter=TextReporter(output),
        exit=False,
    )
    return [line for line in output.getvalue().splitlines() if not line.startswith("*")]


def test_pylint_reports_errors_only_and_honours_disable(tmp_path: Path) -> None:
    """The pylint plugin reports the level's errors (C9101 at strict), minus disabled and `# noqa` lines."""
    prefix: str = "C9101 unannotated-local-variable"
    assert _pylint(_write(tmp_path)) == [
        f"3:4: {prefix} {MESSAGE.format('plain')}",
        f"6:4: {prefix} {MESSAGE.format('typed')}",
    ]


def test_pylint_options(tmp_path: Path) -> None:
    """`constricter-level` adds C9102/C9103; `constricter-type-comments` counts type comments."""
    lines: list[str] = _pylint(_write(tmp_path), "--constricter-level=3", "--constricter-type-comments=y")
    assert lines == [
        f"3:4: C9101 unannotated-local-variable {MESSAGE.format('plain')}",
        f"7:8: C9102 untyped-for-or-match-variable {LOOP}",
        f"9:8: C9103 comment-typed-for-variable {COMMENTED}",
    ]


def test_pylint_decodes_a_module_by_its_coding_declaration(tmp_path: Path) -> None:
    """A latin-1 module with its PEP 263 line is read as the CLI reads it, not as UTF-8."""
    path: Path = tmp_path / "latin.py"
    latin: bytes = (
        b"# -*- coding: latin-1 -*-\ndef f() -> None:\n    caf\xe9 = 1\n"  # spellchecker: disable-line
    )
    _ = path.write_bytes(latin)
    assert _pylint(path) == [f"3:4: C9101 unannotated-local-variable {MESSAGE.format('café')}"]


def test_pylint_checker_skips_a_module_without_source() -> None:
    """A module astroid built without a file is skipped."""
    reporter: CollectingReporter = CollectingReporter()
    linter: PyLinter = PyLinter(reporter=reporter)
    PylintChecker(linter).process_module(nodes.Module("in_memory", file=None))
    assert not reporter.messages


def test_all_scopes_option(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """`all-scopes` makes both plugins report LVA004 / C9104 for module variables."""
    path: Path = tmp_path / "module.py"
    _ = path.write_text("LIMIT = 1\n", encoding=UTF8, newline="\n")
    member: str = "module or class variable 'LIMIT' is not annotated where it's first bound"
    assert not flake8(str(path))
    assert flake8("--constricter-all-scopes", str(path)) == [f"{path}:1:1: LVA004 {member}"]
    assert _pylint(path, "--constricter-all-scopes=y") == [
        f"1:0: C9104 unannotated-module-or-class-variable {member}",
    ]


def test_vague_and_nested_annotations_at_suffocate(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """At `suffocate`, both plugins report LVA005 / C9105 and, at the set nesting, LVA006 / C9106."""
    path: Path = tmp_path / "annotated.py"
    _ = path.write_text("def f() -> None:\n  x: list[list[Any]] = []\n", encoding=UTF8, newline="\n")
    vague: str = "the annotation of 'x' is vague: Any, object, or a generic without its parameters"
    nested: str = "the annotation of 'x' nests too deeply; name a part of it with a `type` alias"
    assert flake8(_SUFFOCATE_OPTION, "--constricter-nesting=2", str(path)) == [
        f"{path}:2:6: LVA005 {vague}",
        f"{path}:2:6: LVA006 {nested}",
    ]
    assert _pylint(path, _SUFFOCATE_OPTION, "--constricter-nesting=2") == [
        f"2:5: C9105 vague-annotation {vague}",
        f"2:5: C9106 deeply-nested-annotation {nested}",
    ]


def test_a_mismatched_value_at_constrict(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """At `constrict`, both plugins report LVA009 / C9109, naming the value's type."""
    path: Path = tmp_path / "mismatched.py"
    _ = path.write_text("def f() -> None:\n  x: int = 0\n  x = 'a'\n", encoding=UTF8, newline="\n")
    message: str = "'x' is bound to `str` here, which doesn't fit its annotation"
    assert flake8(_CONSTRICT_OPTION, str(path)) == [f"{path}:3:3: LVA009 {message}"]
    assert _pylint(path, _CONSTRICT_OPTION) == [f"3:2: C9109 mismatched-value-type {message}"]


def test_narrowing_codes_at_suffocate(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """At `suffocate`, both plugins report LVA008 / C9108 and LVA010 / C9110."""
    path: Path = tmp_path / "narrowable.py"
    source: str = "def f() -> None:\n  total: float = 0\n  label: int | str = 3\n"
    _ = path.write_text(source, encoding=UTF8, newline="\n")
    narrowable: str = "'total' only ever holds `int`; its annotation could narrow to that"
    unused: str = "'label''s annotation allows `str`, which no value it's bound to ever is"
    assert flake8(_SUFFOCATE_OPTION, str(path)) == [
        f"{path}:2:3: LVA008 {narrowable}",
        f"{path}:3:3: LVA010 {unused}",
    ]
    assert _pylint(path, _SUFFOCATE_OPTION) == [
        f"2:2: C9108 narrowable-annotation {narrowable}",
        f"3:2: C9110 unused-union-member {unused}",
    ]


def test_both_plugins_take_a_type_hierarchy(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """`constricter-narrower` (`int=`: an `int` no longer fits `float`) reaches both plugins."""
    path: Path = tmp_path / "hierarchy.py"
    _ = path.write_text("def f() -> None:\n  total: float = 0\n", encoding=UTF8, newline="\n")
    message: str = "'total' is bound to `int` here, which doesn't fit its annotation"
    assert flake8(_CONSTRICT_OPTION, "--constricter-narrower=int=", str(path)) == [
        f"{path}:2:3: LVA009 {message}",
    ]
    assert _pylint(path, _CONSTRICT_OPTION, "--constricter-narrower=int=") == [
        f"2:2: C9109 mismatched-value-type {message}",
    ]


def test_both_plugins_take_a_max_length(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """`constricter-max-length` reaches both plugins (LVA011 / C9111, errors at `suffocate`)."""
    path: Path = tmp_path / "long.py"
    _ = path.write_text("def f() -> None:\n  a: tuple[int, int, int] = t()\n", encoding=UTF8, newline="\n")
    message: str = "the annotation of 'a' lists a tuple of 3 elements; name them (a NamedTuple)"
    assert flake8(_SUFFOCATE_OPTION, "--constricter-max-length=2", str(path)) == [
        f"{path}:2:6: LVA011 {message}",
    ]
    assert _pylint(path, _SUFFOCATE_OPTION, "--constricter-max-length=2") == [
        f"2:5: C9111 long-tuple-annotation {message}",
    ]


def test_both_plugins_take_a_vague_level(tmp_path: Path, flake8: Callable[..., list[str]]) -> None:
    """`constricter-vague` reaches both plugins: LVA005 / C9105 only past it."""
    path: Path = tmp_path / "vague.py"
    source: str = "from typing import Any\n\n\ndef f() -> None:\n  a: tuple[str, Any] = t()\n"
    _ = path.write_text(source, encoding=UTF8, newline="\n")
    message: str = "the annotation of 'a' is vague: Any, object, or a generic without its parameters"
    assert flake8(_SUFFOCATE_OPTION, str(path)) == [f"{path}:5:6: LVA005 {message}"]
    assert flake8(_SUFFOCATE_OPTION, "--constricter-vague=0", str(path)) == []
    assert _pylint(path, _SUFFOCATE_OPTION) == [f"5:5: C9105 vague-annotation {message}"]
    assert _pylint(path, _SUFFOCATE_OPTION, "--constricter-vague=0") == []


def test_lva012_only_when_selected_by_its_full_code(
    tmp_path: Path,
    flake8: Callable[..., list[str]],
) -> None:
    """LVA012 is opt-in: flake8 reports it when `select`/`extend-select` names it in full; pylint, enabled."""
    path: Path = tmp_path / "once.py"
    _ = path.write_text("def f() -> None:\n    limit: int = 3\n", encoding=UTF8)
    final: str = "'limit' is bound once and never rebound; it could be `Final`"
    assert flake8(_SUFFOCATE_OPTION, str(path)) == []
    assert flake8(_SUFFOCATE_OPTION, "--extend-select=LVA012", str(path)) == [
        f"{path}:2:5: LVA012 {final}",
    ]
    assert _pylint(path, _SUFFOCATE_OPTION, "--enable=unannotated-local-variable") == []
    assert _pylint(path, _SUFFOCATE_OPTION, "--enable=could-be-final") == [
        f"2:4: C9112 could-be-final {final}",
    ]


def test_lva013_only_when_selected_by_its_full_code(
    tmp_path: Path,
    flake8: Callable[..., list[str]],
) -> None:
    """LVA013 is opt-in as LVA012 is, and neither selects the other."""
    path: Path = tmp_path / "box.py"
    _ = path.write_text("class C:\n    def __init__(self) -> None:\n        self.x = 0\n", encoding=UTF8)
    message: str = "instance attribute 'self.x' is not annotated where it's first stored"
    assert flake8(str(path)) == []
    assert flake8("--extend-select=LVA012", str(path)) == []
    assert flake8("--extend-select=LVA013", str(path)) == [f"{path}:3:9: LVA013 {message}"]
    assert _pylint(path, "--enable=unannotated-instance-attribute") == [
        f"3:8: C9113 unannotated-instance-attribute {message}",
    ]


def test_lva015_only_when_selected_by_its_full_code(
    tmp_path: Path,
    flake8: Callable[..., list[str]],
) -> None:
    """LVA015 is opt-in as LVA014 is, and a method's receiver is no parameter to annotate."""
    path: Path = tmp_path / "twice.py"
    _ = path.write_text("class C:\n    def twice(self, n):\n        return n + n\n", encoding=UTF8)
    message: str = "parameter 'n' is not annotated"
    returns: str = "function 'twice' declares no return type"
    assert flake8(str(path)) == []
    assert flake8("--extend-select=LVA014", str(path)) == [f"{path}:2:5: LVA014 {returns}"]
    assert flake8("--extend-select=LVA015", str(path)) == [f"{path}:2:21: LVA015 {message}"]
    assert _pylint(path, "--enable=missing-parameter-type") == [
        f"2:20: C9115 missing-parameter-type {message}",
    ]


def test_lva017_only_when_selected_by_its_full_code(
    tmp_path: Path,
    flake8: Callable[..., list[str]],
) -> None:
    """LVA017 is opt-in as LVA012 is, an error at `suffocate` alone; pylint's is C9117."""
    path: Path = tmp_path / "named.py"
    _ = path.write_text('def f(kind: str) -> bool:\n    return kind == "plain"\n', encoding=UTF8)
    message: str = (
        "string literal 'plain' is written where it's used; name it once (a `Final` constant, an enum member)"
    )
    assert flake8(_SUFFOCATE_OPTION, str(path)) == []
    assert flake8("--extend-select=LVA017", str(path)) == []  # a warning below `suffocate`
    assert flake8(_SUFFOCATE_OPTION, "--extend-select=LVA017", str(path)) == [
        f"{path}:2:20: LVA017 {message}",
    ]
    assert _pylint(path, _SUFFOCATE_OPTION) == []
    assert _pylint(path, _SUFFOCATE_OPTION, "--enable=unnamed-string-literal") == [
        f"2:19: C9117 unnamed-string-literal {message}",
    ]
