"""Match the corpus runs git has kept to release tags, and table what each release fixed.

  local/.venv/bin/python -u scripts/scratch/release_runs.py [TAG ...]

Reads every `report.json` git has held under `corpus-runs/` (in any branch's history) and those on
disk. For each tag (default: v0.5.2 v0.5.1 v0.4.10 v0.3.6 v0.2.9) it picks, of the runs on the tag's
commit or an ancestor of it, or on code the same as the tag's, the one whose code is nearest the
tag's: the fewest lines of `constricter/` and `stdlib_tables/` differing between the
run's commit and the tag's, then a run that asked the `types` step, then one with no uncommitted
changes, then the widest corpora (mega, super, the rest). Prints the match per tag (the run, its
commit, the lines differing, its uncommitted changes' hash, its corpora, whether it asked `types`),
then one row per corpus with, per tag, `--fix`'s fixes / `--fix --unsafe-fixes`' fixes / the guesses
among those / the new type errors after `--fix --unsafe-fixes` (`-` where the run has no count).
Writes the same to `local/release-runs.md`. Reads only; about a minute (git reads each blob).

  local/.venv/bin/python -u scripts/scratch/release_runs.py --trend [TAG ...]

Every tag by default, matched the same way, a run kept for the one tag nearest its code. For each
corpus: how many releases have it, how often its pin changed, and how each count moved, summed over
the steps between consecutive releases on the same pin (constricter's own change, a pin's left out);
then each such step where fixes or unsafe fixes fell, or new type errors rose. Writes that to
`local/release-trends.md` and every count by corpus and release to `local/release-trends.csv`.
"""

import json
import re
import subprocess  # git, read-only
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias, cast

ROOT: Final = Path(__file__).resolve().parents[2]
OUTPUT: Final = ROOT / "local" / "release-runs.md"
TRENDS: Final = ROOT / "local" / "release-trends.md"  # `--trend`'s tables
SERIES: Final = ROOT / "local" / "release-trends.csv"  # and every count by corpus and release
_TREND: Final = "--trend"
TAGS: Final = ("v0.5.2", "v0.5.1", "v0.4.10", "v0.3.6", "v0.2.9")
CODE: Final = ("constricter", "stdlib_tables")  # what decides a run's counts
RUNS: Final = "corpus-runs"
REPORT: Final = "report.json"
TIERS: Final = {"mega": 0, "super": 1}  # wider first; any other tier after them
_LINES: Final = re.compile(r"(\d+) (?:insertion|deletion)")
_NONE: Final = "-"

_Row: TypeAlias = list[str]
_Table: TypeAlias = list[_Row]


class Counts(NamedTuple):
    """One corpus's counts in one run."""

    fixed: int | None  # `--fix`'s fixes
    unsafe: int | None  # `--fix --unsafe-fixes`' fixes
    guesses: int | None  # those beyond `--fix`'s
    errors: int | None  # new type errors after `--fix --unsafe-fixes`


class Run(NamedTuple):
    """A kept run: its folder's name, its settings, and each corpus's counts."""

    name: str
    commit: str
    changes: str
    corpora: str
    types: bool
    counts: dict[str, Counts]
    pins: dict[str, str]  # each corpus's version


def _git(*args: str) -> str:
    """Run git in the checkout.

    Returns:
      What it printed.

    """
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout


def _has(commit: str) -> bool:
    """Say whether the checkout has `commit`.

    Returns:
      Whether it does.

    """
    found: subprocess.CompletedProcess[str] = subprocess.run(
        ["git", "-C", str(ROOT), "cat-file", "-e", f"{commit}^{{commit}}"],
        capture_output=True,
        text=True,
        check=False,
    )
    return found.returncode == 0


def _number(text: str) -> int | None:
    """Read a table cell as a count.

    Returns:
      It, or `None` for an empty cell.

    """
    return int(text) if text.strip() else None


def _column(table: _Table, row: _Row, name: str) -> str:
    """Read a row's cell under the column `table`'s header names.

    Returns:
      Its text, empty where the header has no such column.

    """
    header: _Row = table[0]
    return row[header.index(name)] if name in header else ""


def _counts(tables: dict[str, _Table]) -> dict[str, Counts]:
    """Read each corpus's counts from a report's tables.

    Returns:
      Them, by corpus.

    """
    fixes: _Table = tables.get("fixes", [])
    types: _Table = tables.get("types", [])
    found: dict[str, dict[str, int | None]] = {}
    row: _Row
    for row in fixes[1:]:
        corpus: dict[str, int | None] = found.setdefault(row[0], {})
        fix: str = _column(fixes, row, "fix")
        if fix in {"certain", "unsafe"}:
            corpus[fix] = _number(_column(fixes, row, "fixed"))
    for row in types[1:]:
        if _column(types, row, "run") == "fix-unsafe":
            found.setdefault(row[0], {})["errors"] = _number(_column(types, row, "new") or "0")
    each: dict[str, Counts] = {}
    name: str
    values: dict[str, int | None]
    for name, values in found.items():
        certain: int | None = values.get("certain")
        unsafe: int | None = values.get("unsafe")
        guesses: int | None = None if certain is None or unsafe is None else unsafe - certain
        each[name] = Counts(certain, unsafe, guesses, values.get("errors"))
    return each


def _run(name: str, text: str) -> Run:
    """Read a run from its report's text.

    Returns:
      It.

    """
    report: dict[str, object] = cast("dict[str, object]", json.loads(text))
    settings: dict[str, object] = cast("dict[str, object]", report["run"])
    tables: dict[str, _Table] = cast("dict[str, _Table]", report.get("tables", {}))
    corpora: list[str] = cast("list[str]", settings.get("corpora", []))
    listed: object = report.get("corpora", {})
    pinned: dict[str, dict[str, str]] = cast(
        "dict[str, dict[str, str]]", listed if isinstance(listed, dict) else {}
    )
    return Run(
        name,
        str(settings.get("commit", "")),
        str(settings.get("changes", "")),
        ",".join(corpora),
        bool(settings.get("types", False)),
        _counts(tables),
        {corpus: str(entry.get("version", "")) for corpus, entry in pinned.items()},
    )


def kept() -> list[Run]:
    """Read every run report git has held under `corpus-runs/`, and those on disk.

    Returns:
      Each run once, by its folder's name.

    """
    texts: dict[str, str] = {}
    logged: str = _git(
        "log", "--all", "--diff-filter=A", "--format=%x00%H", "--name-only", "--", f"{RUNS}/*/{REPORT}"
    )
    block: str
    for block in logged.split("\0")[1:]:
        lines: list[str] = [line for line in block.splitlines() if line]
        path: str
        for path in lines[1:]:
            name: str = Path(path).parts[1]
            if name not in texts:
                texts[name] = _git("show", f"{lines[0]}:{path}")
    report: Path
    for report in sorted((ROOT / RUNS).glob(f"*/{REPORT}")):
        texts[report.parent.name] = report.read_text(encoding="utf-8")
    return [_run(name, text) for name, text in sorted(texts.items())]


def _differing(commit: str, tag: str) -> int:
    """Count the lines of `CODE` that differ between `commit` and `tag`.

    Returns:
      Insertions and deletions, both.

    """
    stat: str = _git("diff", "--shortstat", commit, tag, "--", *CODE)
    return sum(int(count) for count in _LINES.findall(stat))


def _before(commit: str, tag: str) -> bool:
    """Say whether `commit` is `tag`'s own or an ancestor of it.

    Returns:
      Whether it is.

    """
    found: subprocess.CompletedProcess[str] = subprocess.run(
        ["git", "-C", str(ROOT), "merge-base", "--is-ancestor", commit, tag],
        capture_output=True,
        text=True,
        check=False,
    )
    return found.returncode == 0


def matched(runs: list[Run], tag: str) -> tuple[Run, int] | None:
    """Pick the run whose code is nearest `tag`'s (see the module's docstring).

    A run counts where its commit is the tag's or an ancestor of it, or its code is the tag's.

    Returns:
      It and the lines differing, or `None` where no run counts.

    """
    target: str = _git("rev-parse", f"{tag}^{{commit}}").strip()
    ranked: list[tuple[int, bool, bool, int, Run]] = [
        (lines, not run.types, bool(run.changes), TIERS.get(run.corpora, len(TIERS)), run)
        for run in runs
        if run.commit and _has(run.commit)
        for lines in [_differing(run.commit, target)]
        if lines == 0 or _before(run.commit, target)
    ]
    if not ranked:
        return None
    best: tuple[int, bool, bool, int, Run] = min(ranked, key=lambda each: each[:4])
    return best[4], best[0]


def _cell(counts: Counts | None) -> str:
    """Write one corpus's counts in one run as a cell.

    Returns:
      Them, `/` apart.

    """
    if counts is None:
        return _NONE
    return " / ".join(_NONE if value is None else f"{value:,}" for value in counts)


def tables(tags: Sequence[str], runs: list[Run]) -> str:
    """Lay out each tag's match, then the counts by corpus and tag.

    Returns:
      Both, as Markdown.

    """
    picked: dict[str, tuple[Run, int] | None] = {tag: matched(runs, tag) for tag in tags}
    lines: list[str] = [
        "| Tag | Run | Run commit | Code lines differing | Uncommitted changes | Corpora | Types step |",
        "| --- | --- | --- | ---: | --- | --- | --- |",
    ]
    tag: str
    for tag in tags:
        match: tuple[Run, int] | None = picked[tag]
        if match is None:
            lines.append(f"| {tag} | {_NONE} | {_NONE} | {_NONE} | {_NONE} | {_NONE} | {_NONE} |")
            continue
        run: Run = match[0]
        lines.append(
            f"| {tag} | {run.name} | {run.commit} | {match[1]:,} | {run.changes or 'none'} | {run.corpora} "
            f"| {'yes' if run.types else 'no'} |",
        )
    corpora: list[str] = list(
        dict.fromkeys(name for match in picked.values() if match for name in match[0].counts)
    )
    lines += ["", "| Corpus | " + " | ".join(tags) + " |", "| --- |" + " ---: |" * len(tags)]
    corpus: str
    for corpus in corpora:
        cells: list[str] = [
            _cell(match[0].counts.get(corpus) if match else None) for match in picked.values()
        ]
        lines.append(f"| {corpus} | " + " | ".join(cells) + " |")
    lines += [
        "",
        "Each cell: `--fix`'s fixes / `--fix --unsafe-fixes`' fixes / the guesses among those / new type",
        f"errors after `--fix --unsafe-fixes`; `{_NONE}` where the run has no such count.",
    ]
    return "\n".join(lines) + "\n"


def releases(tags: Sequence[str], runs: list[Run]) -> list[tuple[str, Run, int]]:
    """Match each tag to a run, a run kept for the one tag whose code is nearest it (the later on a tie).

    Returns:
      Each kept tag, its run and the lines differing, in `tags`' order.

    """
    picked: list[tuple[str, Run, int]] = [
        (tag, *match) for tag in tags if (match := matched(runs, tag)) is not None
    ]
    nearest: dict[str, tuple[str, Run, int]] = {}
    each: tuple[str, Run, int]
    for each in picked:
        if each[1].name not in nearest or each[2] <= nearest[each[1].name][2]:
            nearest[each[1].name] = each
    chosen: set[str] = {each[0] for each in nearest.values()}
    return [each for each in picked if each[0] in chosen]


_Point: TypeAlias = tuple[str, Counts, str]  # a release's tag, a corpus's counts in its run, its pin


def _change(series: list[_Point], field: int) -> int | None:
    """Sum a count's steps between consecutive releases on the same pin: constricter's own change.

    Returns:
      It, or `None` where no such step has the count on both sides.

    """
    total: int = 0
    seen: bool = False
    before: _Point
    after: _Point
    for before, after in zip(series, series[1:], strict=False):
        old: int | None = before[1][field]
        new: int | None = after[1][field]
        if before[2] == after[2] and old is not None and new is not None:
            total += new - old
            seen = True
    return total if seen else None


def _wrong_way(corpus: str, series: list[_Point]) -> list[str]:
    """List the steps on one pin where fixes or unsafe fixes fell, or new type errors rose.

    Returns:
      Each, as a Markdown bullet.

    """
    found: list[str] = []
    names: tuple[str, ...] = ("fixes", "unsafe fixes", "", "new type errors")
    before: _Point
    after: _Point
    for before, after in zip(series, series[1:], strict=False):
        if before[2] != after[2]:
            continue
        field: int
        for field in (0, 1, 3):
            old: int | None = before[1][field]
            new: int | None = after[1][field]
            if old is None or new is None or old == new or (new > old) == (field != 3):  # noqa: PLR2004
                continue
            found.append(f"- {corpus}, {before[0]} to {after[0]}: {names[field]} {old:,} to {new:,}")
    return found


def _signed(value: int | None) -> str:
    """Write a change with its sign.

    Returns:
      It, or `-` for none.

    """
    return _NONE if value is None else f"{value:+,}" if value else "0"


def trends(tags: Sequence[str], runs: list[Run]) -> tuple[str, str]:
    """Lay out each corpus's direction over the releases with a kept run (see the module's docstring).

    Returns:
      The Markdown, and the CSV of every count by corpus and release.

    """
    chosen: list[tuple[str, Run, int]] = releases(tags, runs)
    lines: list[str] = ["| Tag | Run | Code lines differing | Types step |", "| --- | --- | ---: | --- |"]
    tag: str
    run: Run
    differing: int
    for tag, run, differing in chosen:
        lines.append(f"| {tag} | {run.name} | {differing:,} | {'yes' if run.types else 'no'} |")
    corpora: list[str] = list(dict.fromkeys(name for _, run, _ in reversed(chosen) for name in run.counts))
    lines += [
        "",
        "| Corpus | Releases | Pin changes | Fixes change | Unsafe fixes change | Guesses change "
        "| New type errors change |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    rows: list[str] = ["corpus,tag,run,pin,fixed,unsafe,guesses,errors"]
    wrong: list[str] = []
    corpus: str
    for corpus in corpora:
        series: list[_Point] = [
            (tag, run.counts[corpus], run.pins.get(corpus, ""))
            for tag, run, _ in chosen
            if corpus in run.counts
        ]
        pins: int = sum(before[2] != after[2] for before, after in zip(series, series[1:], strict=False))
        changes: list[str] = [_signed(_change(series, field)) for field in range(len(Counts._fields))]
        lines.append(f"| {corpus} | {len(series)} | {pins} | " + " | ".join(changes) + " |")
        wrong += _wrong_way(corpus, series)
        point: _Point
        for point in series:
            name: str = next(run.name for tag, run, _ in chosen if tag == point[0])
            values: str = ",".join("" if value is None else str(value) for value in point[1])
            rows.append(f"{corpus},{point[0]},{name},{point[2]},{values}")
    lines += [
        "",
        "Each change sums the steps between consecutive releases on the same pin of the corpus, so a",
        "pin's own change is left out; `-` where no such step has the count on both sides.",
        "",
        "Steps on one pin where fixes or unsafe fixes fell, or new type errors rose:",
        "",
        *(wrong or ["- none"]),
    ]
    return "\n".join(lines) + "\n", "\n".join(rows) + "\n"


def main(argv: Sequence[str]) -> int:
    """Print the tables, and write them to `OUTPUT`; with `--trend`, the trends to `TRENDS` and `SERIES`.

    Returns:
      The exit status.

    """
    runs: list[Run] = kept()
    if argv[:1] == [_TREND]:
        tags: list[str] = list(argv[1:]) or _git("tag", "--sort=v:refname", "--merged", "HEAD").split()
        text: str
        series: str
        text, series = trends(tags, runs)
        _ = TRENDS.write_text(text, encoding="utf-8")
        _ = SERIES.write_text(series, encoding="utf-8")
        print(text, end="")
        return 0
    text = tables(list(argv) or list(TAGS), runs)
    _ = OUTPUT.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
