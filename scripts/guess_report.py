"""Sum up a corpus run's `guesses.jsonl`: each guess mechanism's count, blamed errors and run-time record.

  local/.venv/bin/python -m scripts.guess_report --from FOLDER  # the tables, from a run's folder
  local/.venv/bin/python -m scripts.guess_report --differ KIND  # the guesses of KIND a value differed from
  local/.venv/bin/python -m scripts.guess_report --blamed KIND  # those a type checker blames
  local/.venv/bin/python -m scripts.guess_report --exposed KIND # those whose error is the code's own
  local/.venv/bin/python -m scripts.guess_report --likely       # the sets that pass `LIKELY.md`'s bars
  local/.venv/bin/python -m scripts.guess_report --step infer-union --likely  # the union's fixes' sets

With no `--from`, every listing kept in `local/scratch/guesses/` (what older runs wrote). With no
`--step`, the `fix-unsafe` rows (a row with no `fix` is one): the `infer-union` rows hold the
guesses' fixes again, with the checkers' hints and the trace's fixes, so the two aren't summed.

A guess's kinds are its mechanisms, joined by `+`. A table by the whole set, then one by each
mechanism in it (a guess counts under each of its own). For each: the guesses, those in packages
whose own type checker ran, the errors blamed on them and how many guesses they're blamed on, and
apart from both the guesses with an error of the code's own that typing the name surfaced
(exposed: an error is traced to it, and every value a traced test bound held to the annotation,
so the annotation is what the value was); then those a traced test bound to a value that could be
held to the annotation (told), those whose every such value was an instance of what it says
(held), and those one of whose values wasn't (differed). The blamed bar counts no exposed guess.
The certain fixes' row comes first: what a guess's share is read against.
"""

import json
import sys
from collections import defaultdict
from pathlib import Path
from typing import Final, NotRequired, TypedDict, cast

from constricter.cli.lsp.protocol import Json
from constricter.source.words import UTF8
from tests.corpus import archive

_ANNOTATION: Final = "annotation"
_CERTAIN_TITLE: Final = "Certain fixes, all together"
_CHECKED: Final = "checked"
_ERRORS: Final = "errors"
_FIX: Final = "fix"
_KINDS: Final = "kinds"
_LIKELY_TIER: Final = "likely"
_LIKELY_TITLE: Final = "Likely: the whole sets that pass"
_LINE: Final = "line"
_LISTINGS: Final = "*.jsonl"
_MECHANISM_TITLE: Final = "Guesses, by each mechanism in the set"
_NAME: Final = "name"
_PACKAGE: Final = "package"
_PATH: Final = "path"
_SEEN: Final = "seen"
_SET_END: Final = "}),"
_SET_START: Final = "    frozenset({"
_SET_TITLE: Final = "Guesses, by the whole set (20 or more)"
_TIER_TITLE: Final = "Guesses, by tier"
_UNSAFE: Final = "unsafe"

OUT: Final = Path(__file__).resolve().parents[1] / "local" / "scratch" / "guesses"
TOLD: Final = 20  # the bindings a traced run must have told of
HELD: Final = 0.95  # the share of them that must have held
BLAMED: Final = 0.1  # the most guesses blamed by a type checker, per 100 checked
SOURCE: Final = "--from"  # then a corpus run's folder: its `listings.jsonl`'s guesses, or its `guesses.jsonl`
STEP: Final = "--step"  # then the fix step whose rows to read: `fix-unsafe` (the default) or `infer-union`
LIKELY: Final = "--likely"
DIFFER: Final = "--differ"
BLAME: Final = "--blamed"
EXPOSE: Final = "--exposed"
UNSAFE: Final = "fix-unsafe"
_VERDICT: Final = "verdict"
_COLUMNS: Final = (
    "Kind",
    "Guesses",
    "Packages",
    "Checked",
    "Blamed errors",
    "Guesses blamed",
    "Per 100",
    "Exposed",
    "Told",
    "Held",
    "Share",
    "Differed",
)


class Guess(TypedDict):
    """A fix as a run's guesses listing has it."""

    kinds: str  # its mechanisms, joined by `+`
    unsafe: bool  # a guess, not a certain fix
    likely: bool
    package: str
    path: str
    line: int
    name: str
    annotation: str
    checked: bool  # its package's own type checker ran
    errors: int  # the errors blamed on it
    verdict: list[int]  # the traced values that held, and those that differed
    seen: Json
    fix: NotRequired[str]  # its step; `fix-unsafe` where it has none


def read(folder: Path | None) -> list[Guess]:
    """Read the guesses with a verdict: a run folder's, or every listing kept in `OUT`.

    Returns:
      Them.

    """
    if folder is not None and (folder / archive.LISTED).is_file():  # a committed run's: in its listings
        return [_guess(row) for row in archive.listed(folder, archive.GUESSES) if _VERDICT in row]
    chosen: list[Path] = [folder / "guesses.jsonl"] if folder is not None else sorted(OUT.glob(_LISTINGS))
    found: list[Guess] = []
    path: Path
    for path in chosen:
        text: str = path.read_text(encoding=UTF8)
        # A file an older census wrote has no verdicts: its package's newest run kept no fixes.
        rows: list[archive.Record] = [
            cast("archive.Record", json.loads(line)) for line in text.splitlines() if line
        ]
        found += [_guess(row) for row in rows if _VERDICT in row]
    return found


def _guess(row: object) -> Guess:
    return cast("Guess", row)


def stepped(rows: list[Guess], step: str) -> list[Guess]:
    """Keep the rows of one fix step.

    Returns:
      Them.

    """
    return [row for row in rows if row.get(_FIX, UNSAFE) == step]


def told(row: Guess) -> bool:
    """Say whether a traced run bound the name to a value it could be held to.

    Returns:
      Whether one held or differed.

    """
    return bool(row[_VERDICT][0] or row[_VERDICT][1])


def held(row: Guess) -> bool:
    """Say whether every value a traced run bound held to the annotation.

    Returns:
      Whether some held and none differed.

    """
    return bool(row[_VERDICT][0]) and not row[_VERDICT][1]


def exposed(row: Guess) -> bool:
    """Say whether an error traced to the guess is the code's own, which typing the name surfaced.

    Returns:
      Whether a type checker has an error on it and every value a traced run bound held to the
      annotation: the annotation is what the value was, so the error was there before it.

    """
    return bool(row[_ERRORS]) and held(row)


def blamed(row: Guess) -> bool:
    """Say whether a type checker's error is blamed on the guess.

    Returns:
      Whether one is traced to it and no run says the annotation is right (see `exposed`).

    """
    return bool(row[_ERRORS]) and not held(row)


def table(title: str, groups: dict[str, list[Guess]], least: int) -> list[str]:
    """Lay out a table of the groups with `least` rows or more, the largest first.

    Returns:
      Its lines.

    """
    said: list[str] = [
        f"\n{title}\n",
        f"| {' | '.join(_COLUMNS)} |",
        f"| --- |{' ---: |' * (len(_COLUMNS) - 1)}",
    ]
    kind: str
    each: list[Guess]
    for kind, each in sorted(groups.items(), key=lambda item: -len(item[1])):
        if len(each) < least:
            continue
        checked: list[Guess] = [row for row in each if row[_CHECKED]]
        at_fault: list[Guess] = [row for row in checked if blamed(row)]
        judged: list[Guess] = [row for row in each if told(row)]
        fit: int = sum(held(row) for row in judged)
        rate: str = f"{100 * len(at_fault) / len(checked):.2f}" if checked else "-"
        share: str = f"{fit / len(judged):.1%}" if judged else "-"
        cells: list[str] = [
            f"`{kind}`",
            f"{len(each):,}",
            str(len({row[_PACKAGE] for row in each})),
            f"{len(checked):,}",
            str(sum(row[_ERRORS] for row in at_fault)),
            str(len(at_fault)),
            rate,
            str(sum(exposed(row) for row in checked)),
            f"{len(judged):,}",
            f"{fit:,}",
            share,
            str(len(judged) - fit),
        ]
        said.append(f"| {' | '.join(cells)} |")
    return said


def _line(row: Guess) -> str:
    where: str = f"{row[_PACKAGE]} {row[_PATH]}:{row[_LINE]} {row[_NAME]}: {row[_ANNOTATION]}"
    return f"{where} [{row[_KINDS]}] errors={row[_ERRORS]} verdict={row[_VERDICT]} seen={row[_SEEN]}"


def listed(rows: list[Guess], kind: str, flag: str) -> list[str]:
    """List the guesses of a kind a value differed from (`--differ`), or with a checker's error.

    One blamed on it (`--blamed`), or one of the code's own that it surfaced (`--exposed`).

    Returns:
      A line each.

    """
    return [
        _line(row)
        for row in rows
        if row[_UNSAFE]
        and kind in {row[_KINDS], *row[_KINDS].split("+")}
        and (
            (flag == DIFFER and row[_VERDICT][1])
            or (flag == BLAME and blamed(row))
            or (flag == EXPOSE and exposed(row))
        )
    ]


def likely(groups: dict[str, list[Guess]]) -> dict[str, list[Guess]]:
    """Find the whole sets that pass the three bars.

    Returns:
      Them, by kind.

    """
    found: dict[str, list[Guess]] = {}
    kind: str
    each: list[Guess]
    for kind, each in groups.items():
        checked: list[Guess] = [row for row in each if row[_CHECKED]]
        judged: list[Guess] = [row for row in each if told(row)]
        fit: int = sum(held(row) for row in judged)
        at_fault: int = sum(blamed(row) for row in checked)
        if (
            len(judged) >= TOLD
            and fit > HELD * len(judged)
            and (not checked or 100 * at_fault < BLAMED * len(checked))
        ):
            found[kind] = each
    return found


def passing(guesses: list[Guess], whole: dict[str, list[Guess]]) -> list[str]:
    """Lay out the whole sets that pass the bars, and each as `offences.LIKELY` writes it.

    Returns:
      The lines.

    """
    sets: dict[str, list[Guess]] = likely(whole)
    count: int = sum(len(each) for each in sets.values())
    said: list[str] = table(_LIKELY_TITLE, sets, 0)
    said.append(
        f"\n{len(sets)} sets, {count:,} of {len(guesses):,} guesses ({100 * count / len(guesses):.1f}%)\n",
    )
    said += [
        _SET_START + ", ".join(f'"{one}"' for one in kind.split("+")) + _SET_END for kind in sorted(sets)
    ]
    return said


def report(every: list[Guess], argv: list[str]) -> list[str]:
    """Lay out what `argv` asks of the rows: the bars' sets, a kind's guesses, or every table.

    Returns:
      The lines to print.

    """
    guesses: list[Guess] = [row for row in every if row[_UNSAFE]]
    whole: dict[str, list[Guess]] = defaultdict(list)
    each: dict[str, list[Guess]] = defaultdict(list)
    row: Guess
    for row in guesses:
        whole[row[_KINDS]].append(row)
        kind: str
        for kind in row[_KINDS].split("+"):
            each[kind].append(row)
    if argv == [LIKELY]:
        return passing(guesses, whole)
    if argv:
        return listed(every, argv[1], argv[0])
    tiers: dict[str, list[Guess]] = {
        "likely": [row for row in guesses if row[_LIKELY_TIER]],
        "other": [row for row in guesses if not row[_LIKELY_TIER]],
    }
    packages: int = len({row[_PACKAGE] for row in every})
    return [
        f"{len(every):,} fixes in {packages} packages: {len(guesses):,} guesses",
        *table(_CERTAIN_TITLE, {"(certain)": [row for row in every if not row[_UNSAFE]]}, 0),
        *table(_TIER_TITLE, tiers, 0),
        *table(_MECHANISM_TITLE, each, 1),
        *table(_SET_TITLE, whole, TOLD),
    ]


def _option(argv: list[str], option: str) -> str | None:
    return argv[argv.index(option) + 1] if option in argv else None


def main(argv: list[str]) -> int:
    """Print what `argv` asks.

    Returns:
      0.

    """
    source: str | None = _option(argv, SOURCE)
    step: str = _option(argv, STEP) or UNSAFE
    option: str
    for option in (SOURCE, STEP):
        if option in argv:
            argv = [arg for index, arg in enumerate(argv) if option not in {arg, argv[index - 1]}]
    every: list[Guess] = stepped(read(Path(source) if source is not None else None), step)
    line: str
    for line in report(every, argv):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
