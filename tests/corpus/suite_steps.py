"""A run's steps on a corpus package's own suite: each starts once the fixes it reads are made.

Each works on a checkout of the suite's own (`suite_checkouts`) at its pinned tag, taken back to the tag's
source in between, with a fix step's patch applied for a fixed run: the very fix the run's other
outputs count. None is the tree the run's other steps copy, so none waits for them to have.

- `traced`, for a suite whose tests can be traced, with this checkout: the tests under a witness
  told every fix of `fix-unsafe` and, where the run fixes with every source at once, of each
  checker's hints (`witnessed`), each fix's verdict kept; and `infer-trace`, a fix by their trace;
- the parts of `tests` (`pipeline.part`): the package's own tests as released (or as an earlier
  run found them, `taken`), and after each of the run's fixes, the trace's too, each a step that
  starts once its fix is made, unless another fix's part stands for it
  (`suite_checkouts.standing`): first the one after every source's fixes at once (`union`, a fix
  step of its own), which stands for them all where it's the released tests', so that most suites'
  tests run twice, not eight times; then `tests`, which runs one fixed run again for each outcome
  with a failure new or gone, and keeps only what it fails both times and no released run did as
  the fix's (`weighed`); the union's own fixes are held to the witness's verdicts too, by
  annotation (`infer-union.verdicts.jsonl`);
- the parts of `types`, for a suite with type checks (`suite_checkouts.types`): its own checkers'
  errors as released and after each fix, the union's too, each new one traced to the fix it's
  about; then `types`, which gathers them.
"""

import itertools
import json
import os
import queue
import time
from collections import Counter
from collections.abc import Callable, Sequence
from concurrent.futures import ThreadPoolExecutor
from functools import partial
from pathlib import Path
from typing import Final, TypeAlias, cast

from constricter.offences import Tier
from constricter.source.words import UTF8
from tests.corpus import archive, blame, corpus_guesses, corpus_suite, launch
from tests.corpus.pipeline import (
    FIX_UNSAFE,
    FROM,
    IMPLIED,
    INFER,
    INFER_TRACE,
    INFER_UNION,
    RELEASED,
    TESTS,
    TRACED,
    TYPES,
    UNION,
    Job,
    Record,
    fix,
    fixing,
    part,
    parts,
    united,
)
from tests.corpus.run_config import DEV, Run, directory, started
from tests.corpus.suite_checkouts import (
    COUNTS,
    ENVIRONMENT,
    REFUSED,
    SKIPPED,
    checkouts,
    fixes_made,
    implied_by,
    patched_checkout,
    prepared,
    read_record,
    standing,
    stood_for,
    types,
    types_part,
)

_AGAIN: Final = "-again"
_AGAIN_2: Final = "again"
_DIFFERED: Final = "differed"
_FIXED: Final = "fixed"
_GONE: Final = "gone"
_HELD: Final = "held"
_INFER_IN_TURN_OPTION: Final = "--infer-in-turn"
_NEW: Final = "new"
_PATCH_SUFFIX: Final = ".patch"
_SAME: Final = "same"
_SAMPLES: Final = "samples"
_SECONDS: Final = "seconds"
_STOPPED: Final = "stopped"
_TAG: Final = "tag"
_TESTS_JSONL_SUFFIX: Final = ".tests.jsonl"
_TESTS_RELEASED_AGAIN_TXT: Final = "tests-released-again.txt"
_TESTS_RELEASED_TXT: Final = "tests-released.txt"
_TESTS_TRACED_TXT: Final = "tests-traced.txt"
_TOLD: Final = "told"
_VARIES: Final = "varies"
_VERDICTS_JSONL_SUFFIX: Final = ".verdicts.jsonl"

_Key: TypeAlias = tuple[tuple[tuple[str, int], ...], frozenset[str]]  # an outcome, hashable (`_key`)
_PARSER: Final = "parser"  # in a released part's record: what read the tests' output (`corpus_suite.parser`)
CONFIRMED: Final = "confirmed"  # in a taken record: the step whose outcome equals it (the traced tests)
_TRACED_KIND: Final = "traced"  # the mechanism of a fix that rests on a trace
_UNASKED: Final = "unasked"  # in the union's record: the fixes whose annotation the witness wasn't told
# The counts a test moves between, failing where it passed or passing where it was expected to fail
# (altair's does from run to run): a run's others say what else changed.
_MOVED: Final = frozenset({"passed", "failed", "error", "failures", "errors", "xfailed", "xpassed"})


def _outcome(outcome: corpus_suite.Outcome) -> Record:
    """Lay a test run's outcome out for a record.

    Returns:
      Its summary counts and the tests that failed.

    """
    return {"counts": outcome.counts, "failed": sorted(outcome.failed)}


def _others(outcome: corpus_suite.Outcome) -> dict[str, int]:
    return {kind: count for kind, count in outcome.counts.items() if kind not in _MOVED}


def weighed(
    runs: Sequence[corpus_suite.Outcome],
    released: Sequence[corpus_suite.Outcome],
    named: frozenset[str],
) -> Record:
    """Lay a fixed run's outcome out beside the released tests', and say what of it is the fix's.

    `runs`: the fixed run's outcomes, a second where its first had a failure new or gone against
    `released`, the released tests': this run's, those of earlier runs on the same checkout, the
    traced tests' and the released tests' run again. A suite's own failures come and go, so a
    failure is the fix's only if every fixed run has it and no released run does (`new`), and a
    released failure is gone only if every released run has it and no fixed run does (`gone`).
    `named`: the tests the catalog says a fix may change (`Suite.differs`), listed apart.

    Returns:
      The first run's counts and failures, and whether it's the released tests' (`same`); where it
      isn't, what's new and gone, the tests named among them, whether the run differs by a test not
      named (`differs`), and whether its other counts (the skipped, say) are some released run's
      (`calm`): where they aren't and no failure is new or gone, they moved as the released tests'
      own do between runs (sqlalchemy's skips, by its drivers' order).

    """
    none: list[str] = []
    found: Record = _outcome(runs[0]) | {"same": runs[0] == released[0], "new": none}
    if found[_SAME]:
        return found
    ever: frozenset[str] = released[0].failed.union(*(each.failed for each in released))
    always: frozenset[str] = released[0].failed.intersection(*(each.failed for each in released))
    new: frozenset[str] = runs[0].failed.intersection(*(each.failed for each in runs)) - ever
    gone: frozenset[str] = always - runs[0].failed.union(*(each.failed for each in runs))
    calm: bool = any(_others(runs[-1]) == _others(each) for each in released)
    return found | {
        "new": sorted(new - named),
        "gone": sorted(gone - named),
        "named": sorted((new | gone) & named),
        "differs": bool(new - named or gone - named),
        "calm": calm,
        "again": [_outcome(each) for each in runs[1:]],
    }


def _key(outcome: corpus_suite.Outcome) -> _Key:
    return tuple(sorted(outcome.counts.items())), outcome.failed


def hinted(run: Run) -> list[str]:
    """List the run's fix steps by a checker's hints, told to the witness where the run unites them.

    Returns:
      Their names (`infer-basedpyright`); none for a run with no `infer-union`.

    """
    return [f"{INFER}{checker}" for checker in run.steps.infer] if united(run) else []


def witnessed(job: Job) -> dict[str, list[blame.Fix]]:
    """Read the fixes the witness is told: `fix-unsafe`'s, and each checker's hints' (`hinted`).

    The union's fixes are those sources' in the run's order and the trace's (`union`), so a union
    fix's annotation is one of theirs at the binding, unless the trace's or a later pass's: the
    witness can judge the union before the trace it needs is made.

    Returns:
      Them, per file, as `fixes_made` reads a step's.

    """
    found: dict[str, list[blame.Fix]] = {}
    step: str
    for step in (FIX_UNSAFE, *hinted(job.run)):
        path: str
        listed: list[blame.Fix]
        for path, listed in fixes_made(job, step).items():
            found.setdefault(path, []).extend(listed)
    return found


def traced(job: Job) -> Record:
    """Trace the corpus package's tests under the witness, then fix a copy by their trace.

    The witness is told each fix of the run's `fix-unsafe` step and each checker's hints'
    (`witnessed`), and holds each fixed binding's value to each annotation as the tests bind it
    (`corpus_guesses`): the guesses' fixes' verdicts are kept, a line each, with the types the trace
    saw (`traced.verdicts.jsonl`); the union's are read as it's made (`union`). The fix by the trace
    is a fix step of its own, `infer-trace` (`--fix --unsafe-fixes --infer-from` the trace), which
    the suite's tests and type checks then run after as they do any other.

    Returns:
      The step's record: the traced tests' summary, outcome and seconds, and by tier the
      `fix-unsafe` fixes a test could tell of, those whose every value fit and those one of whose
      didn't.

    """
    suite: corpus_suite.Suite = cast("corpus_suite.Suite", job.tree.suite)
    base: Path = prepared(job, TRACED)
    made: dict[str, list[blame.Fix]] = fixes_made(job, FIX_UNSAFE)
    os.environ.update(job.tree.variables or {})
    os.environ[corpus_suite.TRACER_VARIABLE] = corpus_guesses.TRACER
    os.environ[corpus_guesses.WITNESS_VARIABLE] = corpus_guesses.expected(base, witnessed(job))
    start: float = time.perf_counter()
    ran: tuple[str, corpus_suite.Outcome] | None = corpus_suite.traced(
        base,
        suite,
        job.store.logged(job.tree.name, job.recorded, TRACED).with_name(_TESTS_TRACED_TXT),
    )
    seconds: float = time.perf_counter() - start
    if ran is None:
        return {"error": "nothing runs its tests traced"}
    step: str = INFER_TRACE
    by_trace: Record = fix(job, step, ("--unsafe-fixes", "--infer-from", str(base / corpus_suite.TRACE_FILE)))
    job.store.write(job.tree.name, job.recorded, step, by_trace)
    resting: int = sum(
        _TRACED_KIND in one.kinds.split("+") for one in itertools.chain(*fixes_made(job, step).values())
    )
    record: Record = {"summary": ran[0], "resting": resting, "seconds": round(seconds, 1)} | _outcome(ran[1])
    record[_STOPPED] = corpus_suite.stopped(ran[1])  # for running too long: its trace is a part of one
    return record | _judged(job, made, TRACED)


def _judged(job: Job, made: dict[str, list[blame.Fix]], step: str) -> Record:
    """Read the witness's verdict on each of the fixes `made` by `step`, and keep each, a line each.

    With the types the trace saw the binding hold (`<step>.verdicts.jsonl`). A fix whose annotation
    the witness wasn't told (the trace's, or one a later pass of the union wrote) has no verdict,
    and is counted apart (`unasked`).

    Returns:
      By tier, the fixes a traced test could tell of, those whose every value fit, those one of
      whose didn't, and those the witness wasn't asked about.

    """
    base: Path = prepared(job, TRACED)
    judged: corpus_guesses.Verdicts = corpus_guesses.verdicts(base)
    seen: corpus_guesses.Seen = corpus_guesses.kept(job, base, corpus_suite.TRACE_FILE)
    asked: frozenset[tuple[str, int, str, str]] = frozenset(
        (each.path, each.line, each.name, each.annotation)
        for each in itertools.chain.from_iterable(witnessed(job).values())
    )
    counts: dict[str, Counter[str]] = {key: Counter() for key in ("told", "held", "differed", _UNASKED)}
    lines: list[str] = []
    each: blame.Fix
    for each in itertools.chain.from_iterable(made.values()):
        verdict: corpus_guesses.Verdict = corpus_guesses.verdict(
            judged,
            each.path,
            each.line,
            each.name,
            each.annotation,
        )
        level: str = Tier.of(unsafe=each.unsafe, likely=each.likely).value
        counts[_TOLD][level] += bool(verdict.fit or verdict.differ)
        counts[_HELD][level] += bool(verdict.fit and not verdict.differ)
        counts[_DIFFERED][level] += bool(verdict.differ)
        counts[_UNASKED][level] += (each.path, each.line, each.name, each.annotation) not in asked
        lines.append(
            json.dumps(
                {
                    "path": each.path,
                    "line": each.line,
                    "name": each.name,
                    "annotation": each.annotation,
                    "tier": level,
                    "kinds": each.kinds.split("+"),
                    "verdict": list(verdict[:3]),  # fit, differing, unknown
                    "differed": list(verdict.differed),
                    "seen": list(corpus_guesses.held(seen, each.path, each.line, each.name)),
                },
            ),
        )
    _ = job.store.path(job.tree.name, job.recorded, step, _VERDICTS_JSONL_SUFFIX).write_text(
        "".join(f"{line}\n" for line in lines),
        encoding=UTF8,
    )
    return {key: dict(count) for key, count in counts.items() if key != _UNASKED or step != TRACED}


def _fixed_run(job: Job, step: str, kept: str, base: Path) -> corpus_suite.Outcome | str:
    """Run the suite's tests on checkout `base` with a fix step's patch applied, their output kept as `kept`.

    Returns:
      Their outcome; why the patch wasn't applied, where git refuses it.

    """
    refused: str | None
    if (refused := patched_checkout(job, step, base)) is not None:
        return refused
    return corpus_suite.tested(
        base,
        cast("corpus_suite.Suite", job.tree.suite),
        job.store.logged(job.tree.name, job.recorded, TESTS).with_name(f"tests-{step}{kept}.txt"),
        _data(job, f"{step}{kept}"),
    )


def _data(job: Job, run: str) -> Path:
    """Find where a test run's tests go, a line each (see `corpus_suite.Test`), beside its record.

    Returns:
      The path: `records/<corpus>/<version>/tests-<run>.tests.jsonl`.

    """
    return job.store.path(job.tree.name, job.recorded, f"{TESTS}-{run}", _TESTS_JSONL_SUFFIX)


def _ran(record: Record) -> corpus_suite.Outcome:
    return corpus_suite.Outcome(
        cast("dict[str, int]", record["counts"]),
        frozenset(cast("list[str]", record["failed"])),
    )


def earlier(job: Job, environment: str | None = None) -> list[Record]:
    """Find the suite's tests as released in earlier runs beside this one, at the suite's tag.

    Any version's: the released tests don't run constricter. Each read by this parser
    (`corpus_suite.parser`) and, where `environment` is given, run on a checkout installed the same
    (`corpus_suite.installed`); not one stopped for running too long.

    Returns:
      Their records, the latest first, each saying whose run it is (`from`): the run that ran the
      tests, where a run took its record from another.

    """
    suite: corpus_suite.Suite = cast("corpus_suite.Suite", job.tree.suite)
    name: str = part(TESTS, RELEASED)
    corpus: str = directory(job.tree.name)
    folders: list[Path] = sorted(archive.runs(job.store.root.parent), key=started, reverse=True)
    found: list[Record] = []
    folder: Path
    record: Record
    for folder, record in (
        (run, each)
        for run in folders
        if run.resolve() != job.store.root.resolve()
        for (where, _, step), each in archive.kept(run).items()
        if (where, step) == (corpus, name)
    ):
        keyed: bool = record.get(_TAG) == suite.tag and record.get(_PARSER) == corpus_suite.parser()
        if environment is not None and record.get(ENVIRONMENT) != environment:
            continue
        if keyed and not record.get(_STOPPED) and COUNTS in record:
            found.append(
                {key: each for key, each in record.items() if key != CONFIRMED}
                | {FROM: record.get(FROM, folder.name)},
            )
    return found


def confirmed(job: Job, record: Record) -> bool:
    """Check whether the traced tests' outcome equals a released `record`'s, from an earlier run.

    Returns:
      Whether it does: the released tests then need no run of their own.

    """
    trace: Record | None = read_record(job, TRACED)
    return trace is not None and COUNTS in trace and not trace.get(_STOPPED) and _ran(trace) == _ran(record)


def taken(job: Job) -> Record | None:
    """Take the suite's tests as released from the latest earlier run on the same checkout (`earlier`).

    Where the run doesn't run them (`tests-released = false`); or where it does, but the traced
    tests' outcome equals the record's (`confirmed`): the tests haven't changed.

    Returns:
      The record, saying whose it is and what confirmed it; `None` where they run.

    """
    base: Path = prepared(job, checkouts(job, part(TESTS, RELEASED))[0])
    found: list[Record]
    if not (found := earlier(job, corpus_suite.installed(base))):
        return None
    if not job.run.steps.tests_released:
        return found[0]
    return found[0] | {CONFIRMED: TRACED} if confirmed(job, found[0]) else None


def _tests_part(job: Job, name: str) -> Record:
    """Run a part of a suite's own tests on its checkout (`checkouts`): as released, or after a fix.

    None runs after tests stopped as released for running too long, nor one another fix's part
    stands for (`standing`).

    Returns:
      Its outcome, as released with how long it took and the keys a later run may take it by
      (the tag, the checkout's environment, the parser); the part that stands for it (`implied`);
      why it has none (`skipped`), or why the fix's patch wasn't applied.

    """
    suite: corpus_suite.Suite = cast("corpus_suite.Suite", job.tree.suite)
    base: Path = prepared(job, checkouts(job, name)[0])
    os.environ.update(job.tree.variables or {})  # what the suite's commands need set
    step: str
    if (step := name.removeprefix(f"{TESTS}-")) == RELEASED:
        corpus_suite.reset(base, suite)
        start: float = time.perf_counter()
        kept: Path = job.store.logged(job.tree.name, job.recorded, TESTS).with_name(_TESTS_RELEASED_TXT)
        ran: corpus_suite.Outcome = corpus_suite.tested(base, suite, kept, _data(job, RELEASED))
        took: float = round(time.perf_counter() - start, 1)
        keys: Record = {ENVIRONMENT: corpus_suite.installed(base), _PARSER: corpus_suite.parser()}
        return (
            {"tag": suite.tag, "seconds": took, "stopped": corpus_suite.stopped(ran)} | keys | _outcome(ran)
        )
    released: Record | None = read_record(job, part(TESTS, RELEASED))
    if released is None or released[_STOPPED]:
        return {SKIPPED: "the tests as released have no record, or ran too long"}
    if not job.store.path(job.tree.name, job.recorded, step, _PATCH_SUFFIX).exists():
        return {SKIPPED: "the fix made no patch"}
    stood: Record | None
    if (
        step != INFER_UNION
        and (stood := standing(job, TESTS, step, lambda ran: COUNTS in ran and _ran(ran) == _ran(released)))
        is not None
    ):
        return stood
    fixed: corpus_suite.Outcome | str = _fixed_run(job, step, "", base)
    corpus_suite.reset(base, suite)
    return {REFUSED: fixed} if isinstance(fixed, str) else _outcome(fixed)


def tests(job: Job) -> Record:
    """Gather the parts of a suite's own tests: as released, and after each fix the run made.

    The released tests' other runs are samples of them too (`_samples`): the traced tests', and
    the released tests' in earlier runs on the same checkout. Where a fixed run has a failure new
    or gone against them all, one fixed run with that outcome runs once more, side by side on the
    tests' checkouts, and the released tests too where no other run of theirs is there: what
    differs between the two says whose a failure is (`weighed`). A fixed run whose failures are the
    released tests' doesn't run again, whatever its other counts. Tests stopped as released for
    running too long have no fixed run.

    Returns:
      The step's record: each run's outcome, the samples, and whether the released tests vary.

    Raises:
      RuntimeError: the tests as released have no record: their part failed.

    """
    suite: corpus_suite.Suite = cast("corpus_suite.Suite", job.tree.suite)
    released_record: Record | None
    if (released_record := read_record(job, part(TESTS, RELEASED))) is None:
        message: str = "the tests as released have no record"
        raise RuntimeError(message)
    released: list[corpus_suite.Outcome] = [_ran(released_record)]
    record: Record = {"tag": suite.tag, "seconds": released_record[_SECONDS]}
    record |= {FROM: released_record[FROM]} if FROM in released_record else {}
    if released_record[_STOPPED]:
        return record | {"released": _outcome(released[0]), "fixed": {}, "stopped": True}
    samples: dict[str, corpus_suite.Outcome] = _samples(job, released_record)
    released += samples.values()
    patched: list[str]
    first: dict[str, corpus_suite.Outcome | str]
    implied: dict[str, Record]
    patched, first, implied = _gathered(job)
    runs: dict[str, corpus_suite.Outcome] = {
        step: ran for step, ran in first.items() if isinstance(ran, corpus_suite.Outcome)
    }
    named: frozenset[str] = told(suite, [*released, *runs.values()])
    again: dict[str, corpus_suite.Outcome | str]
    once: corpus_suite.Outcome | None
    again, once = _reruns(job, runs, released, named)
    if once is not None:
        released.append(once)
        record[_AGAIN_2] = _outcome(once)
    if again:
        named = told(suite, [*released, *runs.values(), *_both(*again.values())])
    record[_VARIES] = any(each != released[0] for each in released[1:])
    record[_SAMPLES] = {name: _outcome(each) for name, each in samples.items()}
    if united(job.run):
        record[UNION] = _union_run(job, released, (suite, named))
    return record | {
        "released": _outcome(released[0]),
        "fixed": _fixed((patched, first, implied), again, released, named),
    }


def _union_run(
    job: Job,
    released: Sequence[corpus_suite.Outcome],
    named: tuple[corpus_suite.Suite, frozenset[str]],
) -> Record:
    """Lay the tests after every source's fixes at once out beside the released tests' (`weighed`).

    `named`: the suite, and the tests it names that the other runs failed (`told`); those the union's
    run alone failed are named too, as the other runs (not among `parts`) don't see them.

    Returns:
      Its record: the run weighed, where it ran; else why it didn't (`skipped`, or the patch refused).

    """
    got: Record | None
    if (got := read_record(job, part(TESTS, INFER_UNION))) is None:
        return {SKIPPED: "it failed"}
    if COUNTS not in got:
        return got
    ran: corpus_suite.Outcome = _ran(got)
    return weighed([ran], released, named[1] | told(named[0], [ran]))


def union(job: Job) -> Record:
    """Fix a copy with every source at once: the guesses, each checker's hints, then the trace's.

    `--fix --unsafe-fixes --infer-with` the run's checkers in its order, in turn where the version can
    (`--infer-in-turn`), and `--infer-from` the traced tests' trace where the run made one. A binding
    more than one source types gets the first's, as a user asking for every source gets it. The
    suite's tests after it (`tests-infer-union`) stand for each fix's where they're the released tests'.
    Where the tests ran traced, each of its fixes is held to the witness's verdict on its annotation
    (`_judged`; the witness was told the guesses' and each checker's hints' fixes, `witnessed`), a
    line each (`infer-union.verdicts.jsonl`): what a set of mechanisms the union alone makes
    (`agreed+checker`) is measured by, to be likely.

    Returns:
      The step's record, as `pipeline.fix` keeps a fix step's; where the tests ran traced, with
      by tier the fixes a test could tell of, those that held, those that differed, and those the
      witness wasn't asked about.

    """
    extra: list[str] = ["--unsafe-fixes", "--infer-with", ",".join(job.run.steps.infer)]
    extra += launch.offered(job.version, _INFER_IN_TURN_OPTION)  # one checker's servers at a time
    trace: Record | None = read_record(job, TRACED)
    judged: bool
    if judged := trace is not None and COUNTS in trace:
        extra += ["--infer-from", str(prepared(job, TRACED) / corpus_suite.TRACE_FILE)]
    record: Record = fix(job, INFER_UNION, extra)
    if judged and record.get(_FIXED) is not None:
        record |= _judged(job, fixes_made(job, INFER_UNION), INFER_UNION)
    return record


def _reruns(
    job: Job,
    runs: dict[str, corpus_suite.Outcome],
    released: Sequence[corpus_suite.Outcome],
    named: frozenset[str],
) -> tuple[dict[str, corpus_suite.Outcome | str], corpus_suite.Outcome | None]:
    """Run one of `runs`, the fixed runs, again for each outcome with a failure new or gone.

    Against `released`, the released tests' runs; and those once more, where no other run of
    theirs is there.

    Returns:
      Each fixed run with such an outcome's second run (the one run for its outcome): its outcome,
      or why its patch wasn't applied; and the released tests', where they ran.

    """
    chosen: dict[_Key, str] = {}  # the fixed run that runs again for each outcome
    step: str
    ran: corpus_suite.Outcome
    for step, ran in runs.items():
        found: Record = weighed([ran], released, named)
        if found.get(_NEW) or found.get(_GONE):
            _ = chosen.setdefault(_key(ran), step)
    if not chosen:
        return {}, None
    more: dict[str, corpus_suite.Outcome | str] = _again(
        job,
        [*([RELEASED] if len(released) == 1 else []), *chosen.values()],
    )
    once: corpus_suite.Outcome | None = (
        cast("corpus_suite.Outcome", more.pop(RELEASED)) if RELEASED in more else None
    )
    return {step: more[chosen[_key(ran)]] for step, ran in runs.items() if _key(ran) in chosen}, once


def _fixed(
    gathered: tuple[list[str], dict[str, corpus_suite.Outcome | str], dict[str, Record]],
    again: dict[str, corpus_suite.Outcome | str],
    released: Sequence[corpus_suite.Outcome],
    named: frozenset[str],
) -> dict[str, Record]:
    """Lay each fixed run out beside the released tests' (`weighed`), as `_gathered` read the parts.

    A part another stands for is laid out as that one's, saying so.

    Returns:
      Each one's record, by its fix step, in the parts' order.

    """
    patched: list[str]
    first: dict[str, corpus_suite.Outcome | str]
    implied: dict[str, Record]
    patched, first, implied = gathered
    fixed: dict[str, Record] = {
        step: {"error": ran}
        if isinstance(ran, str)
        else weighed(_both(ran, again.get(step)), released, named)
        for step, ran in first.items()
    }
    none: list[str] = []
    same: Record = _outcome(released[0]) | {"same": True, "new": none}
    step: str
    for step in patched:
        if step in implied:
            fixed[step] = stood_for(fixed, implied[step], same)
    return {step: fixed.get(step, same) for step in patched}


def _samples(job: Job, released: Record) -> dict[str, corpus_suite.Outcome]:
    """Find the released tests' other runs: traced in this run, and as released in earlier runs.

    Those on a checkout installed as this run's `released` record's was (`earlier`).

    Returns:
      Each by whose it is: `traced`, or the earlier run's folder.

    """
    found: dict[str, corpus_suite.Outcome] = {}
    trace: Record | None = read_record(job, TRACED)
    if trace is not None and COUNTS in trace and not trace.get(_STOPPED):
        found[TRACED] = _ran(trace)
    environment: str | None = cast("str | None", released.get(ENVIRONMENT))
    record: Record
    for record in earlier(job, environment) if environment is not None else ():
        _ = found.setdefault(str(record[FROM]), _ran(record))
    return found


def _gathered(job: Job) -> tuple[list[str], dict[str, corpus_suite.Outcome | str], dict[str, Record]]:
    """Read the parts of a suite's tests after a fix.

    Returns:
      Each fix step that made a patch; each one's run: its outcome, or why its patch wasn't
      applied; and the record of each one another's part stands for.

    """
    patched: list[str] = []
    first: dict[str, corpus_suite.Outcome | str] = {}
    implied: dict[str, Record] = {}
    name: str
    for name in parts(job.run, TESTS)[1:]:
        got: Record = read_record(job, name) or {SKIPPED: "it failed"}
        if SKIPPED not in got:
            patched.append(name.removeprefix(f"{TESTS}-"))
        if REFUSED in got:
            first[patched[-1]] = str(got[REFUSED])
        elif COUNTS in got:
            first[patched[-1]] = _ran(got)
        elif IMPLIED in got:
            implied[patched[-1]] = got
    return patched, first, implied


def _again(job: Job, steps: Sequence[str]) -> dict[str, corpus_suite.Outcome | str]:
    """Run the tests as released (`RELEASED`) and after the fix `steps` once more, side by side.

    On the tests' checkouts, as many at once as there are.

    Returns:
      Each run's outcome, or why its patch wasn't applied, by its fix step.

    """
    suite: corpus_suite.Suite = cast("corpus_suite.Suite", job.tree.suite)
    free: queue.SimpleQueue[Path] = queue.SimpleQueue()
    name: str
    for name in checkouts(job, TESTS):
        free.put(prepared(job, name))
    kept: Path = job.store.logged(job.tree.name, job.recorded, TESTS).with_name(_TESTS_RELEASED_AGAIN_TXT)

    def again(step: str, base: Path) -> corpus_suite.Outcome | str:
        if step != RELEASED:
            return _fixed_run(job, step, _AGAIN, base)
        corpus_suite.reset(base, suite)
        return corpus_suite.tested(base, suite, kept, _data(job, f"{RELEASED}-again"))

    def run(step: str) -> corpus_suite.Outcome | str:
        base: Path = free.get()
        try:
            return again(step, base)
        finally:
            corpus_suite.reset(base, suite)
            free.put(base)

    pool: ThreadPoolExecutor
    with ThreadPoolExecutor(max(1, free.qsize())) as pool:
        return dict(zip(steps, pool.map(run, steps), strict=True))


def told(suite: corpus_suite.Suite, runs: Sequence[corpus_suite.Outcome]) -> frozenset[str]:
    """Find the tests `runs` failed that the catalog says a fix may change (`Suite.differs`).

    Returns:
      Each failed test it names: by itself, or by its file or its class (`tests/test_a.py`,
      `tests/test_a.py::TestA`).

    """
    listed: tuple[str, ...] = tuple(test for test, _ in suite.differs)
    return frozenset(
        test
        for each in runs
        for test in each.failed
        if test in listed or test.startswith(tuple(f"{part}::" for part in listed))
    )


def _both(*runs: corpus_suite.Outcome | str | None) -> list[corpus_suite.Outcome]:
    return [each for each in runs if isinstance(each, corpus_suite.Outcome)]


def waiting(job: Job) -> dict[str, Callable[[Job], Record]]:
    """List the steps `job`'s run asks for that wait for its fixes, each on checkouts of its own.

    Returns:
      Each by its name; none for a corpus with no suite.

    """
    suite: corpus_suite.Suite | None = job.tree.suite
    found: dict[str, Callable[[Job], Record]] = {}
    if suite is not None and job.run.steps.traced and corpus_suite.traceable(suite) and job.version == DEV:
        found[TRACED] = traced
    if suite is not None and job.run.steps.tests:
        found |= {name: partial(_tests_part, name=name) for name in parts(job.run, TESTS)}
        if united(job.run):
            found[INFER_UNION] = union
            found[part(TESTS, INFER_UNION)] = partial(_tests_part, name=part(TESTS, INFER_UNION))
        found[TESTS] = tests
    if suite is not None and suite.checks and job.run.steps.types:
        found |= {name: partial(types_part, name=name) for name in parts(job.run, TYPES)}
        if INFER_UNION in found:
            found[part(TYPES, INFER_UNION)] = partial(types_part, name=part(TYPES, INFER_UNION))
        found[TYPES] = types
    return found


def needs(job: Job) -> dict[str, frozenset[str]]:
    """Say which steps each suite step waits for: those whose records or patches it reads.

    A part after a fix waits for the fix (`infer-trace`'s, for the traced tests) and for its kind's
    part as released; a tier's for the guesses', and the guesses' for the trace's, whose run may
    stand for theirs (`standing`); each of the tests' for the part after every source's fixes at
    once, which may stand for them all, and that one for its fix (`infer-union`), which waits for
    the traced tests, whose trace it reads; the type checks' after the union for the union. The
    tests as released wait for the traced tests where those may confirm an earlier run's record of
    them (`taken`). Each kind's step waits for its parts, and the traced tests for `fix-unsafe`,
    whose fixes they hold, and for each checker's hints' where the run unites them (`hinted`).

    Returns:
      Each step's, by its name: only steps the run has.

    """
    names: dict[str, Callable[[Job], Record]] = waiting(job)
    every: frozenset[str] = frozenset((*names, *fixing(job.run)))
    found: dict[str, frozenset[str]] = (
        {TRACED: frozenset({FIX_UNSAFE, *hinted(job.run)}) & every} if TRACED in names else {}
    )
    confirmable: bool = TRACED in names and job.run.steps.tests_released and bool(earlier(job))
    joined: str = part(TESTS, INFER_UNION) if INFER_UNION in names else ""
    kind: str
    for kind in (TESTS, TYPES):
        if kind not in names:
            continue
        own: list[str] = parts(job.run, kind)
        found[kind] = frozenset(own) | ({joined} if kind == TESTS and joined else frozenset())
        found[own[0]] = frozenset({TRACED}) if kind == TESTS and confirmable else frozenset()
        if kind == TESTS and joined:
            found[INFER_UNION] = frozenset({TRACED}) & every
            found[joined] = frozenset({INFER_UNION, own[0]})
        if kind == TYPES and part(TYPES, INFER_UNION) in names:
            found[TYPES] |= {part(TYPES, INFER_UNION)}
            found[part(TYPES, INFER_UNION)] = frozenset({INFER_UNION, own[0]})
        name: str
        for name in own[1:]:
            step: str = name.removeprefix(f"{kind}-")
            stands: str = part(kind, FIX_UNSAFE) if implied_by(step) else ""
            stands = part(kind, INFER_TRACE) if step == FIX_UNSAFE and TRACED in names else stands
            made: str = TRACED if step == INFER_TRACE else step
            found[name] = frozenset({made, own[0], stands, joined if kind == TESTS else ""}) & every
    return found
