"""The command line's arguments: each one's name, help and default, and how its value is read."""

import argparse
from collections.abc import Callable
from enum import StrEnum
from pathlib import Path
from typing import Final

from constricter import __version__
from constricter.cli.config import (
    DEFAULT_BASELINE,
    unknown_codes,
    unknown_fix_kinds,
    unknown_widen_kinds,
    widen_kinds,
)
from constricter.cli.lsp.protocol import SERVERS
from constricter.cli.paths import STDIN
from constricter.cli.report import Format
from constricter.offences import LEVELS, MAX_LENGTH, MESSAGES, NESTING, TRACED, VAGUE

_PROG: Final = "constricter"
_DESCRIPTION: Final = "Report local variables that aren't typed where they're first bound."
_APPEND: Final = "append"
_DEFAULT_LEVEL: Final = "strict"
_STORE_TRUE: Final = "store_true"
_VERSION: Final = "version"
_ALL: Final = 100  # percent


class _Flag(StrEnum):
    """Each argument's name, as the command line spells it."""

    PATHS = "paths"
    EXCLUDE = "--exclude"
    GITIGNORE = "--gitignore"
    LEVEL = "--level"
    MAX = "--max"
    MAX_FIX = "--max-fix"
    FORMAT = "--format"
    TYPE_COMMENTS = "--type-comments"
    ALL_SCOPES = "--all-scopes"
    NESTING = "--nesting"
    MAX_LENGTH = "--max-length"
    VAGUE = "--vague"
    MIN_PYTHON = "--min-python"
    SELECT = "--select"
    EXTEND_SELECT = "--extend-select"
    IGNORE = "--ignore"
    FIX = "--fix"
    UNSAFE_FIXES = "--unsafe-fixes"
    LIKELY = "--likely"
    FIX_SELECT = "--fix-select"
    FIX_IGNORE = "--fix-ignore"
    UNSAFE_FIX_SELECT = "--unsafe-fix-select"
    FIX_WIDEN = "--fix-widen"
    FIX_PLAIN_BASES = "--fix-plain-bases"
    INFER_WITH = "--infer-with"
    INFER_MEMORY = "--infer-memory"
    INFER_IN_TURN = "--infer-in-turn"
    INFER_FRESH = "--infer-fresh"
    INFER_FROM = "--infer-from"
    DIFF = "--diff"
    SHOW_FIXES = "--show-fixes"
    STATISTICS = "--statistics"
    COVERAGE = "--coverage"
    FAIL_UNDER = "--fail-under"
    BASELINE = "--baseline"
    WRITE_BASELINE = "--write-baseline"
    EXPLAIN = "--explain"
    JOBS = "--jobs"
    JOBS_SHORT = "-j"
    STDIN_FILENAME = "--stdin-filename"
    EXIT_ZERO = "--exit-zero"
    OUTPUT_FILE = "--output-file"
    QUIET = "--quiet"
    QUIET_SHORT = "-q"
    VERSION = "--version"


class _Says(StrEnum):
    """What `--help` says of each argument."""

    PATHS = "files and directories (default: .); `-` reads standard input"
    EXCLUDE = "skip a path, file or directory matching this glob (repeatable), e.g. 'tests/fixtures/*'"
    GITIGNORE = "in a git checkout, skip what git ignores under a directory (--no-gitignore walks it whole)"
    LEVEL = "which codes are errors rather than warnings (default: strict)"
    MAX = "the strictest check: suffocate everywhere, all scopes, the opt-in codes (command line only)"
    MAX_FIX = "--max, --fix --unsafe-fixes, and every installed checker's hints (command line only)"
    FORMAT = "output format (default: text)"
    TYPE_COMMENTS = "count `x = 1  # type: int` as annotated"
    ALL_SCOPES = "also check module and class bodies (LVA004)"
    MIN_PYTHON = "the oldest Python the code runs on, whose syntax --fix writes (default: requires-python's)"
    SELECT = "report only these codes or prefixes (LVA001,LVA00)"
    EXTEND_SELECT = "also report these codes (an opt-in one, like LVA012, by its full code)"
    IGNORE = "don't report these codes or prefixes"
    FIX = "add the annotations a value makes unambiguous, in place"
    UNSAFE_FIXES = "with --fix or --diff: also apply guesses (a call to a class that may be generic)"
    LIKELY = "with --fix or --diff: also apply the guesses measured to hold (see docs/LIKELY.md)"
    FIX_SELECT = "offer only fixes these mechanisms decide (literal,copy,...; default: all)"
    FIX_IGNORE = "never offer a fix one of these mechanisms decided"
    UNSAFE_FIX_SELECT = "treat guesses from these mechanisms (constructor, narrow) as certain"
    FIX_WIDEN = "also write these wider types, each marked (untyped-parameters, unions, ...; all: every one)"
    FIX_PLAIN_BASES = "bases whose class bodies --fix annotates as a plain class's (pkg.Base,pkg,!pkg.Enum)"
    INFER_WITH = (
        "type what --fix can't with checkers' inferred types, as guesses (basedpyright,ty,pyrefly,mypy)"
    )
    INFER_MEMORY = "with --infer-with: the most memory each checker's servers use together (default: 8)"
    INFER_IN_TURN = (
        "with --infer-with: ask one checker at a time, each one's servers stopped before the next's"
    )
    INFER_FRESH = "with --infer-with: ask the checkers again, not for hints kept from an earlier run"
    INFER_FROM = "type what --fix can't with the types `python -m constricter.trace` recorded, as guesses"
    DIFF = "print what --fix would change, and change nothing"
    SHOW_FIXES = "after the report, list each fix and how the value decided it; with --fix, those made too"
    STATISTICS = "print counts per code instead of each offence (text)"
    COVERAGE = "print the share of first bindings that are typed, per file"
    FAIL_UNDER = "with --coverage (which it implies): exit 1 if the typed share is below PCT"
    BASELINE = "don't report the offences recorded in this baseline file"
    EXPLAIN = "explain a code and exit"
    JOBS = "check N files at a time (0: one per CPU; default: 1)"
    STDIN_FILENAME = (
        "with `-` as the path: the name to report standard input under (a `.ipynb` is a notebook)"
    )
    EXIT_ZERO = "exit 0 even when offences are errors"
    OUTPUT_FILE = "write the report to FILE, not stdout"
    QUIET = "don't print the text summary line"


class _Metavar(StrEnum):
    """What `--help` calls an option's value."""

    GLOB = "GLOB"
    LEVEL = "LEVEL"
    VERSION = "VERSION"
    CODES = "CODES"
    KINDS = "KINDS"
    BASES = "BASES"
    CHECKERS = "CHECKERS"
    GB = "GB"
    FILE = "FILE"
    PCT = "PCT"
    CODE = "CODE"
    PATH = "PATH"


def _at_least(minimum: int) -> Callable[[str], int]:
    """Make a reader of whole numbers, for `--nesting`, `--vague` and `--jobs`.

    Returns:
      A reader that rejects numbers below `minimum`.

    """

    def read(text: str) -> int:
        """Read `text`.

        Returns:
          The whole number `text` is.

        Raises:
          argparse.ArgumentTypeError: It isn't one.

        """
        if not text.removeprefix("-").isdigit() or int(text) < minimum:
            message: str = f"expected a whole number of at least {minimum}, not {text!r}"
            raise argparse.ArgumentTypeError(message)
        return int(text)

    return read


def _percent(text: str) -> float:
    """Read a percentage, 0 to 100.

    Returns:
      The percentage.

    Raises:
      argparse.ArgumentTypeError: `text` isn't one.

    """
    value: float
    try:
        value = float(text)
    except ValueError:
        value = -1.0
    if not 0 <= value <= _ALL:
        message: str = f"expected a percentage from 0 to 100, not {text!r}"
        raise argparse.ArgumentTypeError(message)
    return value


def _codes(text: str) -> list[str]:
    """Read a comma-separated list of codes or code prefixes (`LVA001,LVA00`).

    Returns:
      The codes, upper-cased.

    Raises:
      argparse.ArgumentTypeError: One matches no code.

    """
    codes: list[str] = [code.strip().upper() for code in text.split(",") if code.strip()]
    unknown: list[str]
    if unknown := unknown_codes(codes):
        message: str = f"no code starts with {', '.join(unknown)}"
        raise argparse.ArgumentTypeError(message)
    return codes


def _listed(text: str) -> list[str]:
    """Read a comma-separated list of names (`pkg.Base,!pkg.Enum`).

    Returns:
      Them.

    """
    return [name.strip() for name in text.split(",") if name.strip()]


def _fix_kinds(text: str) -> list[str]:
    """Read a comma-separated list of `--fix` mechanisms (`copy,constructor`).

    Returns:
      Them.

    Raises:
      argparse.ArgumentTypeError: One isn't a mechanism's id.

    """
    kinds: list[str] = [kind.strip() for kind in text.split(",") if kind.strip()]
    unknown: list[str]
    if unknown := unknown_fix_kinds(kinds):
        message: str = f"no --fix mechanism is called {', '.join(unknown)} (see docs/FIXES.md)"
        raise argparse.ArgumentTypeError(message)
    return kinds


def _widen_kinds(text: str) -> list[str]:
    """Read a comma-separated list of the wider types `--fix` may write (`untyped-parameters`), or `all`.

    Returns:
      Them.

    Raises:
      argparse.ArgumentTypeError: One isn't a widening's id.

    """
    kinds: list[str] = [kind.strip() for kind in text.split(",") if kind.strip()]
    unknown: list[str]
    if unknown := unknown_widen_kinds(kinds):
        message: str = f"no wider type is called {', '.join(unknown)} (see docs/FIXES.md)"
        raise argparse.ArgumentTypeError(message)
    return widen_kinds(kinds)


def _version(text: str) -> tuple[int, int]:
    """Read `--min-python`: a Python version (`3.11`).

    Returns:
      It.

    Raises:
      argparse.ArgumentTypeError: It isn't one.

    """
    major: str
    minor: str
    major, _, minor = text.partition(".")
    if not (major.isdigit() and minor.isdigit()):
        message: str = f"expected a Python version like 3.11, got {text!r}"
        raise argparse.ArgumentTypeError(message)
    return int(major), int(minor)


def _gigabytes(text: str) -> float:
    """Read `--infer-memory`: a positive number of gigabytes (GiB).

    Returns:
      It.

    Raises:
      argparse.ArgumentTypeError: It isn't one.

    """
    try:
        value: float = float(text)
    except ValueError:
        value = 0.0
    if not value > 0:
        message: str = f"expected a positive number of gigabytes, got {text!r}"
        raise argparse.ArgumentTypeError(message)
    return value


def memory_bytes(gigabytes: float | None) -> int | None:
    """Turn gigabytes (GiB) into bytes.

    Returns:
      Them, or `None` for none.

    """
    return None if gigabytes is None else int(gigabytes * (1 << 30))


def _checkers(text: str) -> list[str]:
    """Read `--infer-with`'s checkers: comma-separated, each once, in the order they're preferred.

    Returns:
      Them.

    Raises:
      argparse.ArgumentTypeError: One isn't a checker it knows.

    """
    checkers: list[str] = [checker.strip() for checker in text.split(",") if checker.strip()]
    unknown: list[str]
    if unknown := [checker for checker in checkers if checker not in SERVERS]:
        message: str = f"unknown checker {', '.join(unknown)} (known: {', '.join(sorted(SERVERS))})"
        raise argparse.ArgumentTypeError(message)
    return list(dict.fromkeys(checkers))


def build_parser() -> argparse.ArgumentParser:
    """Build the command line's parser, every argument with its help and default.

    Returns:
      It.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(
        prog=_PROG,
        description=_DESCRIPTION,
    )
    _ = parser.add_argument(
        _Flag.PATHS,
        nargs="*",
        type=Path,
        help=_Says.PATHS,
    )
    _ = parser.add_argument(
        _Flag.EXCLUDE,
        action=_APPEND,
        default=[],
        metavar=_Metavar.GLOB,
        help=_Says.EXCLUDE,
    )
    _ = parser.add_argument(
        _Flag.GITIGNORE,
        action=argparse.BooleanOptionalAction,
        default=True,
        help=_Says.GITIGNORE,
    )
    _ = parser.add_argument(
        _Flag.LEVEL,
        choices=LEVELS,
        default=_DEFAULT_LEVEL,
        help=_Says.LEVEL,
    )
    _ = parser.add_argument(
        _Flag.MAX,
        action=_STORE_TRUE,
        help=_Says.MAX,
    )
    _ = parser.add_argument(
        _Flag.MAX_FIX,
        action=_STORE_TRUE,
        help=_Says.MAX_FIX,
    )
    _ = parser.add_argument(
        _Flag.FORMAT,
        type=Format,
        choices=list(Format),
        default=Format.TEXT,
        help=_Says.FORMAT,
    )
    _ = parser.add_argument(
        _Flag.TYPE_COMMENTS,
        action=_STORE_TRUE,
        help=_Says.TYPE_COMMENTS,
    )
    _ = parser.add_argument(
        _Flag.ALL_SCOPES,
        action=_STORE_TRUE,
        help=_Says.ALL_SCOPES,
    )
    _ = parser.add_argument(
        _Flag.NESTING,
        type=_at_least(1),
        default=NESTING,
        metavar="N",
        help=f"report an annotation nested N deep (LVA006; default: {NESTING})",
    )
    _ = parser.add_argument(
        _Flag.MAX_LENGTH,
        type=_at_least(1),
        default=MAX_LENGTH,
        metavar="N",
        help=f"report a fixed-length tuple annotation of more than N types (LVA011; default: {MAX_LENGTH})",
    )
    _ = parser.add_argument(
        _Flag.VAGUE,
        type=_at_least(-1),
        default=VAGUE,
        metavar=_Metavar.LEVEL,
        help=(
            "how vague an annotation may be before it's LVA005 (and a fix isn't offered): -1 none, 0 one "
            f"Any inside a type that says the rest, N >= 1 N+1 of them, or one alone (default: {VAGUE})"
        ),
    )
    _ = parser.add_argument(
        _Flag.MIN_PYTHON,
        type=_version,
        metavar=_Metavar.VERSION,
        help=_Says.MIN_PYTHON,
    )
    _ = parser.add_argument(
        _Flag.SELECT,
        type=_codes,
        default=[],
        metavar=_Metavar.CODES,
        help=_Says.SELECT,
    )
    _ = parser.add_argument(
        _Flag.EXTEND_SELECT,
        type=_codes,
        default=[],
        metavar=_Metavar.CODES,
        help=_Says.EXTEND_SELECT,
    )
    _ = parser.add_argument(
        _Flag.IGNORE,
        type=_codes,
        default=[],
        metavar=_Metavar.CODES,
        help=_Says.IGNORE,
    )
    _ = parser.add_argument(
        _Flag.FIX,
        action=_STORE_TRUE,
        help=_Says.FIX,
    )
    _ = parser.add_argument(
        _Flag.UNSAFE_FIXES,
        action=_STORE_TRUE,
        help=_Says.UNSAFE_FIXES,
    )
    _ = parser.add_argument(
        _Flag.LIKELY,
        action=_STORE_TRUE,
        help=_Says.LIKELY,
    )
    _ = parser.add_argument(
        _Flag.FIX_SELECT,
        type=_fix_kinds,
        default=[],
        metavar=_Metavar.KINDS,
        help=_Says.FIX_SELECT,
    )
    _ = parser.add_argument(
        _Flag.FIX_IGNORE,
        type=_fix_kinds,
        default=[],
        metavar=_Metavar.KINDS,
        help=_Says.FIX_IGNORE,
    )
    _ = parser.add_argument(
        _Flag.UNSAFE_FIX_SELECT,
        type=_fix_kinds,
        default=[],
        metavar=_Metavar.KINDS,
        help=_Says.UNSAFE_FIX_SELECT,
    )
    _ = parser.add_argument(
        _Flag.FIX_WIDEN,
        type=_widen_kinds,
        default=[],
        metavar=_Metavar.KINDS,
        help=_Says.FIX_WIDEN,
    )
    _ = parser.add_argument(
        _Flag.FIX_PLAIN_BASES,
        type=_listed,
        default=[],
        metavar=_Metavar.BASES,
        help=_Says.FIX_PLAIN_BASES,
    )
    _ = parser.add_argument(
        _Flag.INFER_WITH,
        type=_checkers,
        default=[],
        metavar=_Metavar.CHECKERS,
        help=_Says.INFER_WITH,
    )
    _ = parser.add_argument(
        _Flag.INFER_MEMORY,
        type=_gigabytes,
        metavar=_Metavar.GB,
        help=_Says.INFER_MEMORY,
    )
    _ = parser.add_argument(
        _Flag.INFER_IN_TURN,
        action=_STORE_TRUE,
        help=_Says.INFER_IN_TURN,
    )
    _ = parser.add_argument(
        _Flag.INFER_FRESH,
        action=_STORE_TRUE,
        help=_Says.INFER_FRESH,
    )
    _ = parser.add_argument(
        _Flag.INFER_FROM,
        type=Path,
        metavar=_Metavar.FILE,
        help=_Says.INFER_FROM,
    )
    _ = parser.add_argument(
        _Flag.DIFF,
        action=_STORE_TRUE,
        help=_Says.DIFF,
    )
    _ = parser.add_argument(
        _Flag.SHOW_FIXES,
        action=_STORE_TRUE,
        help=_Says.SHOW_FIXES,
    )
    _ = parser.add_argument(
        _Flag.STATISTICS,
        action=_STORE_TRUE,
        help=_Says.STATISTICS,
    )
    _ = parser.add_argument(
        _Flag.COVERAGE,
        action=_STORE_TRUE,
        help=_Says.COVERAGE,
    )
    _ = parser.add_argument(
        _Flag.FAIL_UNDER,
        type=_percent,
        metavar=_Metavar.PCT,
        help=_Says.FAIL_UNDER,
    )
    _ = parser.add_argument(
        _Flag.BASELINE,
        type=Path,
        metavar=_Metavar.FILE,
        help=_Says.BASELINE,
    )
    _ = parser.add_argument(
        _Flag.WRITE_BASELINE,
        action=_STORE_TRUE,
        help=f"record every offence found in the baseline file (default: {DEFAULT_BASELINE}), and exit",
    )
    _ = parser.add_argument(
        _Flag.EXPLAIN,
        choices=[*MESSAGES, TRACED],
        metavar=_Metavar.CODE,
        help=_Says.EXPLAIN,
    )
    _ = parser.add_argument(
        _Flag.JOBS,
        _Flag.JOBS_SHORT,
        type=_at_least(0),
        default=1,
        metavar="N",
        help=_Says.JOBS,
    )
    _ = parser.add_argument(
        _Flag.STDIN_FILENAME,
        type=Path,
        default=STDIN,
        metavar=_Metavar.PATH,
        help=_Says.STDIN_FILENAME,
    )
    _ = parser.add_argument(_Flag.EXIT_ZERO, action=_STORE_TRUE, help=_Says.EXIT_ZERO)
    _ = parser.add_argument(
        _Flag.OUTPUT_FILE,
        type=Path,
        metavar=_Metavar.FILE,
        help=_Says.OUTPUT_FILE,
    )
    _ = parser.add_argument(_Flag.QUIET, _Flag.QUIET_SHORT, action=_STORE_TRUE, help=_Says.QUIET)
    _ = parser.add_argument(_Flag.VERSION, action=_VERSION, version=f"%(prog)s {__version__}")
    return parser
