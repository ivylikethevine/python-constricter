"""The command's options: parsed from the command line over `[tool.constricter]`'s defaults."""

import argparse
import os
import sys
from collections.abc import Sequence
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path
from typing import Final, Self, cast

from constricter import traced
from constricter.cli import arguments, baseline
from constricter.cli.config import (
    DEFAULT_BASELINE,
    config_defaults,
    project_root,
)
from constricter.cli.explain import explain
from constricter.cli.lsp.protocol import SERVERS, runs
from constricter.cli.paths import STDIN, excluded
from constricter.cli.report import Format, Result
from constricter.offences import (
    CAN_BE_FINAL,
    LEVELS,
    OPT_IN,
    PLAIN_BASES,
    UNANNOTATED_ATTRIBUTE,
    UNANNOTATED_PARAMETER,
    UNANNOTATED_RETURN,
    UNNAMED_LITERAL,
    Checks,
    FixPolicy,
    Level,
    Offence,
    Tier,
)

_COMBINED: Final = "--fix, --diff, --write-baseline and --coverage can't be combined"
_ONLY_PATH: Final = "`-` (standard input) must be the only path"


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
    def of(cls, *, unsafe: bool, likely: bool, configured: str | None = None) -> "Guesses":
        """Read the two flags over `fix-guesses` (`configured`), which they only widen.

        Returns:
          The wider of the flags' (`ALL` with `--unsafe-fixes`, whatever `--likely` says; `LIKELY`
          with `--likely`; else `NONE`) and `fix-guesses`' (`NONE` where it says nothing).

        """
        chosen: Guesses = cls.ALL if unsafe else cls.LIKELY if likely else cls.NONE
        return max(chosen, cls(configured or cls.NONE.value), key=_WIDTH.index)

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


_WIDTH: Final = (Guesses.NONE, Guesses.LIKELY, Guesses.ALL)  # each applies those before it too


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
        parser: argparse.ArgumentParser = arguments.build_parser()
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
            guesses=Guesses.of(
                unsafe=cast("bool", args.unsafe_fixes),
                likely=cast("bool", args.likely),
                configured=cast("str | None", getattr(args, "fix_guesses", None)),
            ),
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
            infer_memory=arguments.memory_bytes(cast("float | None", args.infer_memory)),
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
            *(
                checker
                for checker, server in SERVERS.items()
                # mypy only by name: no server's, but a whole run of the project's own each round.
                if checker not in chosen and not server.reveals and runs(checker)
            ),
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
