"""The command's options: parsed from the command line over `[tool.constricter]`'s defaults."""

import argparse
import os
import sys
from collections.abc import Callable, Sequence
from dataclasses import dataclass, field
from enum import Enum, StrEnum
from pathlib import Path
from typing import Final, Self, cast

from constricter import __version__, traced
from constricter.cli import baseline
from constricter.cli.config import (
    DEFAULT_BASELINE,
    config_defaults,
    project_root,
    unknown_codes,
    unknown_fix_kinds,
    unknown_widen_kinds,
    widen_kinds,
)
from constricter.cli.explain import explain
from constricter.cli.lsp.protocol import SERVERS, runs
from constricter.cli.paths import STDIN, excluded
from constricter.cli.report import Format, Result
from constricter.offences import (
    CAN_BE_FINAL,
    LEVELS,
    MAX_LENGTH,
    MESSAGES,
    NESTING,
    OPT_IN,
    PLAIN_BASES,
    TRACED,
    UNANNOTATED_ATTRIBUTE,
    UNANNOTATED_PARAMETER,
    UNANNOTATED_RETURN,
    UNNAMED_LITERAL,
    VAGUE,
    Checks,
    FixPolicy,
    Level,
    Offence,
    Tier,
)

_PROG: Final = "constricter"
_DESCRIPTION: Final = "Report local variables that aren't typed where they're first bound."
_APPEND: Final = "append"
_DEFAULT_LEVEL: Final = "strict"
_STORE_TRUE: Final = "store_true"
_VERSION: Final = "version"
_COMBINED: Final = "--fix, --diff, --write-baseline and --coverage can't be combined"
_ONLY_PATH: Final = "`-` (standard input) must be the only path"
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
    INFER_WITH = "type what --fix can't with checkers' inferred types, as guesses (basedpyright,ty,pyrefly)"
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


def _bytes(gigabytes: float | None) -> int | None:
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


def _parser() -> argparse.ArgumentParser:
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


class Mode(Enum):
    """What to do with what's found."""

    CHECK = "check"
    FIX = "fix"
    DIFF = "diff"
    WRITE_BASELINE = "write-baseline"
    COVERAGE = "coverage"


@dataclass(frozen=True)
class Input:
    """What to check: paths (`-` is standard input, reported as `stdin_name`) and globs to skip."""

    paths: list[Path]
    exclude: list[str]
    stdin_name: Path = STDIN
    trace: Path | None = None  # the trace whose types `--fix` guesses with (`--infer-from`)
    gitignore: bool = True  # under a directory in a git checkout, only what git tracks or would

    def name(self, path: Path) -> Path:
        """Name `path` for reports.

        Returns:
          The name it's reported, levelled and baselined under.

        """
        return self.stdin_name if path == STDIN else path


@dataclass(frozen=True)
class Filter:
    """Which offences are reported, and at which level."""

    level: Level
    per_path: dict[str, str]
    select: list[str]
    ignore: list[str]
    per_file_ignores: dict[str, list[str]] = field(default_factory=dict[str, list[str]])
    baseline_file: Path | None = None
    entries: baseline.Entries = field(default_factory=dict[str, dict[str, int]])

    def unbaselined(self, path: Path, offences: list[Offence]) -> tuple[list[Offence], int]:
        """Match `path`'s offences against the baseline.

        Returns:
          The offences it doesn't cover, and how many it does.

        """
        if self.baseline_file is None:
            return offences, 0
        return baseline.remaining(offences, self.entries.get(baseline.key(path, self.baseline_file), {}))

    def level_for(self, path: Path) -> Level:
        """Decide `path`'s level.

        Returns:
          The level of the first `per-path-levels` glob it matches, else `--level`'s.

        """
        text: str = path.as_posix()
        glob: str
        level: str
        for glob, level in self.per_path.items():
            if excluded(path, [glob], text):
                return LEVELS[level]
        return self.level

    def results(self, path: Path, offences: Sequence[Offence]) -> list[Result]:
        """Filter `path`'s offences.

        Returns:
          Those reported at its level.

        """
        level: Level = self.level_for(path)
        text: str = path.as_posix()
        ignored: tuple[str, ...] = (
            *self.ignore,
            *(
                code
                for glob, codes in self.per_file_ignores.items()
                if excluded(path, [glob], text)
                for code in codes
            ),
        )
        return [
            Result(path, o, level)
            for o in offences
            if o.is_reported(level)
            and (not self.select or o.code.startswith(tuple(self.select)))
            and not o.code.startswith(ignored)
        ]


@dataclass(frozen=True)
class Output:
    """How the report looks, where it goes, and how the command exits."""

    fmt: Format
    statistics: bool
    quiet: bool
    show_fixes: bool = False
    fail_under: float | None = None  # --coverage's threshold
    exit_zero: bool = False
    output_file: Path | None = None


class Guesses(Enum):
    """Which guesses `--fix` and `--diff` apply: none, `--likely`'s, or every one (`--unsafe-fixes`)."""

    NONE = "none"
    LIKELY = "likely"
    ALL = "all"

    @classmethod
    def of(cls, *, unsafe: bool, likely: bool) -> "Guesses":
        """Read the two flags.

        Returns:
          `ALL` with `--unsafe-fixes`, whatever `--likely` says.

        """
        return cls.ALL if unsafe else cls.LIKELY if likely else cls.NONE

    def applies(self, offence: Offence) -> bool:
        """Check whether `offence`'s fix is one to apply.

        Returns:
          Whether it is: a certain one always.

        """
        tier: Tier | None = offence.tier
        return (
            self is Guesses.ALL
            or tier in {None, Tier.CERTAIN}
            or (self is Guesses.LIKELY and tier is Tier.LIKELY)
        )


@dataclass(frozen=True)
class Options:  # pylint: disable=too-many-instance-attributes
    """The command's parsed options."""

    input: Input
    checks: Checks
    guesses: Guesses
    filter: Filter
    output: Output
    mode: Mode
    jobs: int
    infer_with: tuple[str, ...] = ()  # the type checkers whose inferred types `--fix` guesses with
    infer_memory: int | None = None  # bytes each checker's servers may use together (`--infer-memory`)
    infer_fresh: bool = False  # ask the checkers again, not for hints kept from an earlier run
    infer_in_turn: bool = False  # ask one checker at a time, not all at once (`--infer-in-turn`)

    @classmethod
    def parse(cls, argv: Sequence[str] | None) -> Self:
        """Parse `argv` over the defaults `pyproject.toml` sets; `--explain` prints and exits.

        Returns:
          The options.

        """
        parser: argparse.ArgumentParser = _parser()
        try:
            parser.set_defaults(**config_defaults(Path.cwd()))
        except ValueError as error:
            parser.error(str(error))
        args: argparse.Namespace = _maximal(parser.parse_args(argv))
        code: str | None
        if (code := cast("str | None", args.explain)) is not None:
            _ = sys.stdout.write(explain(code))
            parser.exit()
        paths: list[Path] = cast("list[Path]", args.paths) or [Path()]
        if STDIN in paths and len(paths) > 1:
            parser.error(_ONLY_PATH)
        mode: Mode = _mode(parser, args)
        return cls(
            input=Input(
                paths,
                cast("list[str]", args.exclude),
                cast("Path", args.stdin_filename),
                _trace(parser, cast("Path | None", args.infer_from)),
                gitignore=cast("bool", args.gitignore),
            ),
            checks=Checks(
                type_comments=cast("bool", args.type_comments),
                all_scopes=cast("bool", args.all_scopes),
                nesting=cast("int", args.nesting),
                max_length=cast("int", args.max_length),
                vague=cast("int", args.vague),
                narrower=tuple(
                    (name, tuple(wider))
                    for name, wider in cast("dict[str, list[str]]", getattr(args, "narrower", {})).items()
                ),
                final=CAN_BE_FINAL in {*_select(args), *cast("list[str]", args.extend_select)},
                attributes=UNANNOTATED_ATTRIBUTE in {*_select(args), *cast("list[str]", args.extend_select)},
                returns=UNANNOTATED_RETURN in {*_select(args), *cast("list[str]", args.extend_select)},
                parameters=UNANNOTATED_PARAMETER in {*_select(args), *cast("list[str]", args.extend_select)},
                literals=UNNAMED_LITERAL in {*_select(args), *cast("list[str]", args.extend_select)},
                fixes=FixPolicy(
                    frozenset(cast("list[str]", args.fix_select)),
                    frozenset(cast("list[str]", args.fix_ignore)),
                    frozenset(cast("list[str]", args.unsafe_fix_select)),
                    frozenset(cast("list[str]", args.fix_widen)),
                ),
                min_python=cast("tuple[int, int] | None", args.min_python),
                plain_bases=(*PLAIN_BASES, *cast("list[str]", args.fix_plain_bases)),
            ),
            guesses=Guesses.of(unsafe=cast("bool", args.unsafe_fixes), likely=cast("bool", args.likely)),
            filter=_filter(parser, args, mode),
            output=Output(
                fmt=cast("Format", args.format),
                statistics=cast("bool", args.statistics),
                quiet=cast("bool", args.quiet),
                show_fixes=cast("bool", args.show_fixes),
                fail_under=cast("float | None", args.fail_under),
                exit_zero=cast("bool", args.exit_zero),
                output_file=cast("Path | None", args.output_file),
            ),
            mode=mode,
            # Standard input can only be read once, in this process.
            jobs=1 if paths == [STDIN] else cast("int", args.jobs) or os.cpu_count() or 1,
            infer_with=tuple(cast("list[str]", args.infer_with)),
            infer_memory=_bytes(cast("float | None", args.infer_memory)),
            infer_fresh=cast("bool", args.infer_fresh),
            infer_in_turn=cast("bool", args.infer_in_turn),
        )


def _trace(parser: argparse.ArgumentParser, path: Path | None) -> Path | None:
    """Check that `--infer-from`'s file is a trace, read here once for the run.

    Returns:
      The path.

    """
    try:
        _ = None if path is None else traced.load(path)
    except ValueError as error:
        parser.error(str(error))
    return path


def _maximal(args: argparse.Namespace) -> argparse.Namespace:
    """Apply `--max-fix` (`--max`, every fix, every installed checker) and `--max`.

    `--max`: `suffocate` for every path (over `per-path-levels`), all scopes, the opt-in codes.

    Returns:
      The arguments.

    """
    if cast("bool", args.max_fix):
        args.max = args.fix = args.unsafe_fixes = True
        chosen: list[str] = cast("list[str]", args.infer_with)
        args.infer_with = [
            *chosen,
            *(checker for checker in SERVERS if checker not in chosen and runs(checker)),
        ]
    if cast("bool", args.max):
        args.level = Level.SUFFOCATE.name.lower()
        args.per_path_levels = {}
        args.all_scopes = True
        # LVA014 only selected by itself: it's ruff's ANN201 again, for its fix. LVA017 too: it
        # reports a style of writing strings, which no annotation settles.
        args.extend_select = [
            *cast("list[str]", args.extend_select),
            *sorted(OPT_IN - {UNANNOTATED_RETURN, UNANNOTATED_PARAMETER, UNNAMED_LITERAL}),
        ]
    return args


def _filter(parser: argparse.ArgumentParser, args: argparse.Namespace, mode: Mode) -> Filter:
    """Build the filter the options set, reading the baseline (the default one, if it exists).

    Returns:
      The filter.

    """
    default: Path = project_root(Path.cwd()) / DEFAULT_BASELINE
    baseline_path: Path | None = cast("Path | None", args.baseline) or (
        default if mode is Mode.WRITE_BASELINE or default.is_file() else None
    )
    entries: baseline.Entries = {}
    if baseline_path is not None and mode is not Mode.WRITE_BASELINE:
        try:
            entries = baseline.read(baseline_path)
        except ValueError as error:
            parser.error(str(error))
    return Filter(
        level=LEVELS[cast("str", args.level)],
        per_path=cast("dict[str, str]", getattr(args, "per_path_levels", {})),
        select=_select(args) + cast("list[str]", args.extend_select) if _select(args) else [],
        ignore=[c.upper() for c in cast("list[str]", args.ignore)],
        per_file_ignores=cast("dict[str, list[str]]", getattr(args, "per_file_ignores", {})),
        baseline_file=baseline_path,
        entries=entries,
    )


def _select(args: argparse.Namespace) -> list[str]:
    """Read `--select`.

    Returns:
      Its codes, upper-cased.

    """
    return [c.upper() for c in cast("list[str]", args.select)]


def _mode(parser: argparse.ArgumentParser, args: argparse.Namespace) -> Mode:
    """Decide the mode; more than one of `--fix`, `--diff` and `--write-baseline` is an error.

    Returns:
      What the options ask for.

    """
    modes: list[Mode] = [
        mode
        for mode, chosen in (
            (Mode.FIX, cast("bool", args.fix)),
            (Mode.DIFF, cast("bool", args.diff)),
            (Mode.WRITE_BASELINE, cast("bool", args.write_baseline)),
            (
                Mode.COVERAGE,
                cast("bool", args.coverage) or cast("float | None", args.fail_under) is not None,
            ),
        )
        if chosen
    ]
    if len(modes) > 1:
        parser.error(_COMBINED)
    return modes[0] if modes else Mode.CHECK
