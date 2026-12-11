# Roadmap

What's next. What's done, and what was measured on the way, is in [COMPLETED.md](COMPLETED.md).

By size (smallest first) and, within each, by value: the bindings with no fix an item could reach,
of the 140,562 on the seven corpora at 0.4.0, or of the 23,647 on pydantic, sqlalchemy and django
for an item that needs `--infer-with`; what only makes a run or a check faster comes last. An item's
size is the hours an Opus 5.5 agent would work on it, tests and docs included, apart from what it
waits on (a full corpus run, a package's suite): each ends with that estimate, after what it is,
why, how and when it's done, and with the coverage it's expected to add: its fixes as a share of the
252,637 offences the 0.4.0 run found on the seven corpora, a guess from the item's reach, not a
measurement. What an item cites from the census (`corpus_untyped`) is the 0.4.0 run's on the seven
corpora or the 0.4.0-rc.3 mega run's on all 47; its finer counts are as first measured. Where an
item cites a sample, it's 41 directories of the standard library, pandas, django and sqlalchemy,
each checked alone: 28,931 bindings with no fix. First what's built and waits on a run, last what to
measure before building.

## Where it stands

2026-12-10, at `335a2a2` on `dev`, the commit `origin/dev` and `origin/main` are at (PRs #104 and
105, merged that day): past tag `v0.4.10` (PR #102, the last release, 2026-12-04), none of it
released, by the deletion of 32 one-off scratch scripts (21), item 22's first pass, the run folders
`mega-12-06-2026-1527` replaces no longer tracked, filelock 4.3.2 in `uv.lock`, the CodeQL and
Scorecard workflows' and plan-scan's update, and a test fixture's LF newlines for Windows. v0.4.10
holds LVA017 (13), constricter's own strings named for it, item 6's first tests, plan-scan in the
Docs job and `scripts/check.sh`. `v0.4.9` (PR #101) was tagged but never published: its Release
run failed 2026-12-03 with two macOS compiled wheels (cp313, cp314) cancelled, so PyPI and the
GitHub release were skipped; v0.4.10 shipped its code.

- The latest mega run is `mega-12-06-2026-1527` (`8601efa`, a clean tree, 102 minutes on
  16CPU/60GB with every suite's released tests run again for the new tag, no step failed), the
  first over the corpus runner since its strings were named: offences the same as
  `mega-11-28-2026-1105`'s, and every fix's counts but the checker-inferred steps' (19 rows, each
  by a few, where the two November runs differed in 31); the suites' new type errors the same 663,
  two langchain-core errors blamed on each other's fix; the union step's guesses 91,668 for
  91,697, `constructor` blamed 15 and `method` 1 as before; no new test failure but nibabel's
  `infer-trace`, one test gone, and urllib3's `EADDRINUSE` error not seen; sqlalchemy's four passed
  again (2: 29,521 passed after `infer-union`, as released); agreement 13 blamed of 12,384, 0.105
  per 100, one over its bar still (10).
- The mega run before is `mega-11-28-2026-1105` (`22f7a6f`, a clean tree, 74 minutes on
  16CPU/60GB, no step failed): the suites' new type errors 663 from `mega-11-27-2026-1715`'s 694,
  the flag refusal's (10); agreement 13 blamed of 12,382, 0.105 per 100, one over its bar (10);
  sqlalchemy's four passed again (2); in the union step urllib3's one new test error (its dummy
  server's `EADDRINUSE` retry, as on `alt-fresh-11-22-2026-1703`) and nibabel's two. Only
  `mega-11-27-2026-1715` of the mega runs since `mega-11-16-2026-1443` is in
  [COMPLETED.md](COMPLETED.md#corpus); the others are read here and in the items.
- Items 1, 3 (with 3a and 3b), 4, 14 and 17 to 20 are done ([COMPLETED.md](COMPLETED.md#corpus)),
  13 ([COMPLETED.md](COMPLETED.md#rules)) and 21 ([COMPLETED.md](COMPLETED.md#project)) too. Item
  22, LVA017 in the tests and the tools, has had its first pass, at `8601efa` (3,713 to 1,699), and
  a second, uncommitted on `335a2a2` (to 1,513): `tests/corpus/sizing.py`'s 6 are what's left of
  it. A new item is 23.
- Verified: CI, CodeQL and Security green on `main` at `335a2a2` (GitHub, 2026-12-10), the test
  matrix's Python 3.11 to 3.14, 3.14t and PyPy 3.11 on Linux, 3.11 to 3.14 on macOS and Windows,
  the compiled builds on 3.11 and 3.14 on each, and the corpus and profile jobs included. The last
  Release run is `v0.4.10`'s, green. `mega-12-06-2026-1527` ran the corpus runner as item 22's
  pass left it, and covers the naming's 91 files.
- No local run covers `335a2a2` (16CPU/60GB): the whole suite and lint outside the sandbox and
  `tests/corpus` on Python 3.11 last ran on `28c1bb6`, 2026-11-22. In the sandbox, on item 22's
  first pass, 2026-12-06: the whole suite (5,721 passed but 13 `--jobs` cases) and
  `tests/ci_local.py lint docs` but what the sandbox fails (flake8's workers, `reuse lint`,
  `uv lock --check`; `pre-commit try-repo` copies no untracked module), the touched tests on 3.11.
  The unit suite on Python 3.11 fails 8 `distutils` cases of `test_every_table_function_exists` in
  that venv, as its runs since 2026-11-17 did. The local 3.14t and PyPy venvs predated `filelock`
  in the `test` group on 2026-12-06, so `tests/corpus` and `tests/scripts` didn't import there; CI
  installs it.
- What a run costs on 16CPU/60GB: the seven corpora's basic run 35 minutes
  (`basic-11-03-2026-2103`, [basic-corpora.md](runs/basic-corpora.md)); a mega run of all 55 74 to
  102 minutes, the longest with every suite's released tests run again; `mega-fixes`
  (`tests/corpus/runs/mega-fixes.toml`, the fix steps and type checks alone against the latest mega
  run's records, `scripts/run_fixes_diff.py`) 12 to 14 minutes, measuring none of the bars; an
  `alt-fresh` run of the 8 alt corpora about 7.
- The latest super run is `super-11-28-2026-1231` (`9ac9f68`, a clean tree), made in four stages
  hours apart, 50 minutes in all, no step failed: item 1 is done
  ([COMPLETED.md](COMPLETED.md#corpus)). The 6 new test failures it lists on botocore after every
  fix are no fix's: a developer's AWS settings, which no suite is given any more
  ([COMPLETED.md](COMPLETED.md#corpus)). botocore's released tests run afresh without them
  (`botocore-11-29-2026-1704`) fail none, the record later runs take; the earlier runs' 7 failures,
  on the same checkout, are still among the samples a fix's failures are weighed against.
- Not done or not run: the mutation run's triage, begun and deferred 2026-12-02 (6: of 5,886
  survivors 1,626 settled by a rule, 44 killed by the suite in fresh processes, 24 read with 21
  killed, 4,192 left, about 40 hours), which the rerun of named mutants waits on (15, built); the
  two modules mutmut can't reach (16); the peak and parallel timings again, which predate
  2026-10-28 (7, 8).
- Open questions, not looked into: the 41 a second pass still fixes after the hints on
  `mega-11-27-2026-1715` (the standard library's 4, 6 and 9, celery's 6, dask's 5 after
  basedpyright's where they were after pyrefly's), and twisted's 12 of `mega-11-16-2026-1443`;
  that run's matplotlib hinted steps' 99, 98 and 33 fewer fixes; nibabel's union step failing 2
  tests where it failed 1; whether a step whose hints were read from the store should count as
  measured (asked afresh after a run that read them so, pip's `infer-basedpyright` held 4.1 GB
  given 0.64 on `mega-11-11-2026-1113`, which took 95 minutes for 80).
- Decided 2026-11-28: a hint widening a declared `Literal` refused
  (10), and item 13's operands, exemptions, declarations and no fix. Decided 2026-12-02: item 6's
  triage deferred, on hold. Nothing waits on a decision; items 9 and 11 are in Later.

## Order of work

- 22: about an hour left, `tests/corpus/sizing.py`'s 6 literals, which wait on the module going
  under pylint's 1,000 lines; the tests are named through.
- 10: agreement read again on each mega run (0.105 blamed for under 0.1 on `mega-12-06-2026-1527`,
  as on the two runs before). 2: confirmed by a mega run where sqlalchemy's four fail; they passed
  on `mega-12-06-2026-1527`. Both wait on the next mega run, a quarter hour each to read.
- 16: about 5 hours, what mutmut can't reach; 6's triage is on hold, and 15's rerun waits on it.
- 7, then 8: memory and speed, last by this file's rule; each timed again first.

## Now

### Built, waiting on a run

#### 2. sqlalchemy's four `test_compare` failures after `infer-union`

On `mega-11-10-2026-2235` sqlalchemy's suite fails four tests after `infer-union` and after no other
step: `test/sql/test_compare.py`'s `CacheKeyTest::test_cache_key`, and `CompareAndCopyTest`'s
`test_all_present`, `test_compare_labels` and `test_copy_internals`. They failed in that step on
`mega-10-29-2026-2241` and `mega-11-05-2026-0219` too, and passed in it on the seven mega runs since
2026-10-30 that aren't these, `mega-11-11-2026-1113` the latest, with 9, 13, 14 and 16 workers where
it failed with 10 and 11; they fail in it again on `mega-11-16-2026-1443`. Found 2026-11-11, and no
fix's: the suite's own order.
`test/sql/test_compare.py` registers `sqlite_foo` for `Insert` as it's imported
(`dml.Insert.argument_for("sqlite", "foo", None)`), in a registry the process shares, and
`test/sql/test_metadata.py`'s `DialectKWArgTest` clears that registry after each of its tests
(`Index._kw_registry.clear()`). Every worker imports both files to collect them, so a worker
pytest-xdist gives `test_metadata.py` before `test_compare.py` (`--dist loadfile`: by which is free)
refuses the argument in all four, as this run's one worker did: "Argument 'sqlite_foo' is not
accepted by dialect 'sqlite' on behalf of `Insert`", the message of 2026-11-05. On the checkout at
its tag, no fix applied, registering the argument, clearing the registry and building the statement
raises the same. In one process the suite's plugin sorts the tests, so `test_compare.py` always runs
first. It's the union's step each time because that one always runs: its tests stand for each fix's
where they're the released tests' (`suite_steps.union`), so the others ran only on the two of the
eight kept runs where its four failed. A fixed step's failures run again before they're called new
(`suite_steps.weighed`); the union's tests run once, so its report lists the four as new. Decided
2026-11-17: the four named in the catalog (`[corpus.sqlalchemy.suite.differs]`), with the
registry their order clears; the union's tests not run again. Built that day, by the names the runs
record them under; done when a mega run where they fail lists them apart, not as new (they passed
on `mega-11-17-2026-1924`, `mega-11-20-2026-1208`, `mega-11-27-2026-1715`, `mega-11-28-2026-1105`
and `super-11-28-2026-1231`, with 11 workers, and on `mega-12-06-2026-1527`, so it's still to
see). A quarter hour to read
the run that shows it; coverage unchanged.

#### 15. Rerun named mutants

Item 6's survivors, once a test is written for each worth killing, are run again to show the tests
kill them, not the whole run again. How: `scripts/mutation.py` takes mutant names
(`mutmut run NAME...`, which runs those alone) and a file of them, as `mutmut results` lists them;
the copy is made afresh, its mutants generated again (10 to 40 seconds), and the tree removed after
unless `--keep`. With a name or two and `--keep`, it also makes the tree item 6's triage reads each
mutant's change in (`mutmut show NAME`, the command it prints) without running them all. Built
2026-11-29, with each named mutant's outcome in `local/mutation/rerun-<date>.txt` and exit 1 when
one isn't killed; run on 90 of item 6's survivors from `cli/lsp` and `fix/index` with no test
written for them, 5 and a half minutes with 14 workers on 16CPU/60GB, all 90 survived again and a
made-up name was reported. The tests it runs are HEAD's, so a new one is committed first. Done when
a rerun of item 6's tested survivors gives each one killed. Minutes a rerun; coverage unchanged.

### Medium: 4 to 8 hours

#### 16. Mutation testing where mutmut can't reach

Item 6's run leaves out two modules and two tests, since mutmut 3.8 can't work there: the language
servers' guard (`cli/lsp/guard.py`) runs on the interpreter a venv is made from, with no mutmut to
import; `trace.py`'s `sys.monitoring` callbacks read the traced code's frame one up from theirs,
where mutmut's trampolines put frames; and `test_trace.py`'s
`test_pytest_xdists_workers_are_recorded` and `test_a_runs_forked_children_are_recorded` run
`constricter` in subprocesses from a temporary directory, where mutmut's code finds no `setup.cfg`.
How: a `scripts/scratch/` script that writes each of mutmut's mutations of a file into a copy of
the checkout one at a time, with no trampoline, and runs the tests that cover it (the guard's,
the trace's, those two included); triage the survivors as item 6 does. Done when the two modules'
mutants are each killed or recorded as equivalent. About 5 hours beside the runs; coverage
unchanged.

#### 22. LVA017 in the tests and the tools

LVA017 names a string written where it's used; `constricter/` has none since 2026-12-02, but
`tests/` had 3,293 and `scripts/` with `tests/scripts/` 420 once item 21 moved the tools there
(3,713 in all, 2026-12-06): 655 of them `"utf-8"`, which `constricter/source/words.py` names as
`UTF8`. How: every `"utf-8"` written `UTF8`; then each module's other repeated strings named once
(a `Final` constant, or the one `tests/corpus/pipeline.py` and `run_config.py` already have for a
step's or a tier's name), but test data: the source a test checks, and the output it expects.
Done when what's left is test data. Started 2026-12-06. About 5 hours; coverage unchanged.

A first pass, 2026-12-06, left 1,699 of the 3,713: 650 `"utf-8"` written `UTF8` (`tests/ci_local.py`
and the fake language server, which import nothing of the package's, name their own); `scripts/`
named through, 0 left; the corpus runner's modules named through but 4 `case` patterns' literals (a
name there captures) and `tests/corpus/sizing.py`'s 6 (it's at pylint's 1,000 lines, as
`tests/cli/lsp/test_hints.py` now is); in the tests, the runner's own names for steps, versions and
tiers, every literal a file repeats that isn't test data, and every one whose place says it's a name
(an attribute `monkeypatch` patches, an environment variable, `getattr`'s, an `encoding`). Left: in
`tests/fix/` (845), `tests/rules/` (89) and `tests/source/` (28) the names and annotations of the
source a test checks, test data; in the other tests (737) test data beside single-use names whose
role only reading tells, the last of the item. The tools: `scripts/scratch/name_literals.py` names
what a table of rules says, from constricter's report; `scripts/scratch/named_by_place.py` writes
the rules for the literals a place names. Whole suite as before (5,721 passed but the sandbox's 13
`--jobs` cases), `tests/ci_local.py lint docs` but the sandbox's three, the touched tests on 3.11.

A second pass, 2026-12-10, left 1,513 of the 1,699, 186 named: in the other tests 551 of the 737
are left, test data but 14. Named: the keys of what a test reads back (SARIF's, Code Climate's, the
language server's, a run's report and its tables), the names pytest takes (a fixture's,
`usefixtures`', a `parametrize`'s), the attributes and environment variables `test_hints.py`
patches and its fake server's behaviours, steps, outcomes and mechanisms, an option a test only
uses, a `skip`'s reason, and what the package or the runner already declares (`recording.FILES`,
`BINDINGS` and `PATH`, `words.ASCII`, `archive.RECORDS`, `LISTING` and `GUESSES`, `pipeline.ROWS`
and `IMPLIED`, `corpus_guesses.SEEN`, `offences.CONSTRUCTOR` and `MEMBER`). Counted as test data:
an option a plugin's test is about (`--constricter-nesting=2`), a checked source's names and
annotations, a file's name, a message matched. `test_hints.py`, at 1,000 lines, gave its 7 tests of
the hint store and the remembered hangs to a new `tests/cli/lsp/test_stored.py`, and is at 925
named. Three `"utf-8"` after a non-ASCII character on their line, which `name_literals` doesn't
find by the report's column, are written `UTF8` by hand. The 14: `tests/corpus/sizing.py`'s 6 still
(3 `"ascii"`, `"psutil"` and two reasons a step waits: the module is at 1,000 lines), the 4 `case`
patterns, `corpus_sources.py`'s `filter="data"` (a literal, which the security lint reads) and 3
`parametrize` names whose values are lists (`test_trace.py`'s `target` and `argv`,
`test_recording.py`'s `value`): ruff's PT007 takes a named one for several names and wants tuples.
`scripts/scratch/literal_context.py` shows each reported literal beside its lines. The touched
tests in the sandbox: 642 passed on 3.14 but 5 `--jobs` cases the sandbox fails, 645 passed and 2
skipped on 3.11; `tests/ci_local.py lint docs` but the sandbox's three, flake8 in one process
clean. Left: `sizing.py`'s 6, once the module is 5 lines under pylint's 1,000. About an
hour; coverage unchanged.

#### 7. A check's peak, past the resumed files

The standard library's check in one process (2026-10-24, 16CPU/60GB, `scripts/scratch/peak_rss.py`) peaked
at 2.65 GiB: every file's tree, and its whole finished check (scopes, bindings, inferences: 84,624
scopes), kept for a second round that resumes 242 of its 1,867 files. Both are now kept only for a
module with an open function, the only one a resume can start from (the others checked again, 33,
are parsed again), and a module's own node no longer keeps its tree in the shared walk: 2.03 GiB at
41.2s, from 40.5s, findings the same on the standard library, pydantic and pandas
(`scripts/scratch/equivalence.sh`). What's left, each weighed: no check kept at all, 1.97 GiB for 46.3s (the
resumed files start over); the index keeping only the resumable files' trees too, 2.00 GiB for 43.6s
(the peak is the index's end, 1.59 GiB of trees, and what the check frees is reused, not returned);
no tree kept anywhere, 3.43 GiB for 52.4s (each tree parsed again and the resumes lost). Also
weighed and left: `msgspec` or `orjson` for the pickled index, more `__slots__`, `sys.intern` of the
annotations' text. Measured by phase on 2026-10-24 (`scripts/scratch/peak_phases.py`, its memory sampled
each quarter second, one process beside a mega run, so its seconds don't count): the index ends at
1.59 GiB, the first check round at 2.00; with the index keeping no tree (`--no-index-trees`) the
index ends at 0.57 GiB, but the first round still reaches 2.02, with no resume kept. Of what the
first round allocates, 0.74 GiB is still held as it ends (`--trace-check`, tracemalloc): the index's
modules copied as each round links what its files return (`linked.with_returned`, 0.09), each file's
results and source text (0.10), the order's class edges (`loose.needs`, 0.06). The allocator isn't
what holds the rest: under `PYTHONMALLOC=malloc` with glibc's `malloc_trim` after each file's check
(`--trim`), which gives free pages back from anywhere, the peak is 2.19 GiB (2.20 untrimmed, 2.04
under pymalloc, 42s to 44s on a quiet 16CPU/60GB), so the memory is held, not freed. What holds it:
688 of the standard library's 1,862 modules (21 of its 35 MiB of source) have an open function and
keep their tree and whole first check for a resume, of which 242 resume. Under 1.5 GB then needs the
resume kept from less than the whole check (each function's scope rebuilt from its findings, the
tree parsed again), or kept only for a module some caller types a parameter of, known once its
callers are checked. Built on 2026-10-27, the latter's cheap half: a check is kept only for a module
whose open functions a checked file calls, itself included (`callers.resumable`, once for the index;
`Outside.resumable`), 556 of the standard library's 688 modules with one; its peak 2.06 GiB from
2.15 at 48s in one process on 16CPU/60GB (the tree after the day's changes: 2.15 where 2.03 was
measured on 10-24), the listing identical. What's left is the resume kept from less than the whole
check. Each timing here predates the changes since 2026-10-28: time it again first. About 6 hours;
coverage unchanged.

#### 8. A parallel check, past its longest chain

With every CPU the standard library checks in 13.5 and 13.9s and in 47.6s in one process
(2026-10-27, 16CPU/60GB), pandas in 11.3s and 50s; 29s in two processes, 18s in four, 13.7s and
12.9s in eight, so about 10s of each doesn't shorten with more (pandas's and the scaling timed
before a method's lookups were kept for a run: time them again first). It isn't the main process
(indexing, ordering and telling the workers take 2 to 3s) but the order: a file waits for those
whose unannotated functions it calls, 29 deep in the standard library, and pandas's 217 files that
call each other go round up to four times before the other 1,200 start. Most of those edges are by a
method's name alone (`loose.needs`: 12,704 of the standard library's, to 3,400 by an imported
function). Tried, and slower: a worker with nothing to do checking files ahead of their turn, each
confirmed when its turn came (16.0s from 14.4s: most are checked twice, and 25 of pandas's findings
then differed). Left to try: an edge only where the receiver's class is known to be the other
module's; and a file checked again from where its first check ended when what it imports returns
anew, as it is when its parameters are typed. Done when the standard library checks in under 9s with
every CPU, its findings the same. Measured 2026-10-23 (`scripts/scratch/order_edges.py`, the check order
rebuilt as `order.plan` builds it): the method-name edges make every long chain, pandas's 224 files
(39% of its bytes) and the standard library's 84, 6 and 14 without them; keeping one only where a
class the file names has the method keeps 9,155 of pandas's 9,182 and 13,024 of the standard
library's 13,091 (`import pkg` names every class of the package), and an edge by the receiver's
class at check time can't keep the output the same. With the method-name edges dropped from the
order the standard library checked in 11.4 and 11.6s on 2026-10-27, so the order holds 2s of the
13.5, and the other 8.5 over the 3s of CPU time shared out are the main process (the index, 2 to
3s), the workers' start and the largest files; the 9s bar isn't the order's to meet. Tried on
2026-10-27, and no faster: those edges dropped with workers, and the files calling a method by its
name checked again once the order was done, where what they import returned anew, then those reading
what changed. The standard library's findings were the same as the ordered check's and one
process's, but it took 13.3s against 13.4s with every CPU (16 workers, forked inside the sandbox, on
16CPU/60GB), and 13.0s with every file's check kept for a resume: the late rounds offered 1,255
files and checked 345 again, 2.4s, the order's 2s back, where 11 files' findings differ without the
edges. What's left of that path is a recheck only where a binding with no fix waited on the method
now known, which a check's results don't name: their reasons are kinds (`member`, `receiver`), not
the class and method. Each timing here predates the changes since 2026-10-28: time them again first.
About 8 hours; coverage unchanged.

### Measurement

#### 10. Two checkers' agreement, read again

A hint two checkers give alike is likely (`agreed+checker`): on `mega-11-06-2026-0441` it passed
[LIKELY.md](LIKELY.md)'s three bars, 97.9% of 9,149 told held and 8 of 10,081 read blamed (0.08 in
each 100). On `mega-11-11-2026-1113`, each checker reading the corpus's own settings and
environment, the suites' own checks blame 35 new errors on it, 14 on the run before (sphinx 7,
narwhals 5, httpx 4): the checkers agree more often, and on the same wrong name. On
`mega-11-16-2026-1443`, with a hint dropped where it names another thing than the file binds the
name to ([COMPLETED.md](COMPLETED.md#corpus)), they blame 20. Read on 2026-11-17
(`scripts/guess_report.py --from FOLDER --step infer-union`), it fails the blamed bar on both
later runs:

| Run                    | Guesses | Checked | Guesses blamed | Blamed per 100 |   Told | Held (%) |
| ---------------------- | ------: | ------: | -------------: | -------------: | -----: | -------: |
| `mega-11-06-2026-0441` |  14,445 |  10,081 |              8 |           0.08 |  9,149 |     97.9 |
| `mega-11-11-2026-1113` |  18,170 |  12,662 |             23 |           0.18 | 11,238 |     96.1 |
| `mega-11-16-2026-1443` |  18,144 |  12,659 |             17 |           0.13 | 11,226 |     96.1 |

The bars are 20 told, over 95% held and under 0.1 blamed per 100 checked. On the latest run the 17
blamed are spread over 11 corpora, narwhals' `default_col` three times (`_duckdb`, `_ibis`,
`_spark_like`), pandas' `creso_infer: int` in two tests; 5 fewer would pass the bar. Of the 436 a
traced value differed from, 318 are pandas's, about 230 of them a comparison's result hinted
`NotImplementedType` (`result = cat == cat`, a `Series` at run time), 33 on the 11-06 run: the
corpus's own environment gives both checkers the dunder's declared `NotImplementedType` arm. Without
them the held share would be about 98%. Decided 2026-11-17, both: `agreed` leaves the likely
fixes now; a checker's hint of `NotImplementedType` alone is refused (266 of the checkers'
differing hints on the latest run name it); and `agreed` is read again on the next mega run, to
come back once it passes all three bars (narwhals' three `default_col` blamed, if one cause, are
what keeps it over the blamed bar). Built that day: `agreed+checker` out of `offences.LIKELY`, and
`hinted._unimplemented` refusing a hint that's `NotImplementedType` alone; LIKELY.md, FIXES.md and
the changelog say so. Read on `mega-11-17-2026-1924` (`20d9297`, 79 minutes on 16CPU/60GB, no step
failed): `agreed+checker`, a guess, holds 98.4% of 10,968 told (from 96.1%; 177 differing, from
436, the `NotImplementedType` hints gone) but 17 of 12,390 checked are blamed, 0.14 in each 100, so
it stays out of the likely fixes; narwhals has 5 of the 17, pandas 3, litestar 2. The likely tier
holds 99.5% with 0.08 blamed, and the suites' new type errors are 710 as before, agreement's 20 now
a guess's. narwhals' five read 2026-11-18, two causes, neither the blamed fix's own. Four
(`default_col` in `_duckdb`, `_ibis` and `_spark_like`, `extra_kwargs` in `_polars/expr.py`) are
ty's hint `NO_DEFAULT: _NoDefault = _NoDefault.no_default` (`_utils.py:2232`, kind `checker`, no
error blamed on it): typed as its enum, the sentinel loses its literal, so pyright no longer
narrows `default is NO_DEFAULT` and reports the `default` each `replace_strict` passes on as still
possibly `Literal[_NoDefault.no_default]`; mypy narrows either way. Three more of ty's step's
errors, blamed on no fix (`_arrow/series.py`, `_dask/expr.py`, `expr.py`), are the same. The
fifth, `result: DataFrame | LazyFrame` (`_polars/namespace.py:172`), is mypy's on the next
statement's `pl.concat(..., how=_how)`, after `_how: str` (line 167, also `agreed+checker`) widened
a conditional of `Literal`s. An error is blamed on the fix at its line, not the one whose type it
names. Blamed on the hints that cause them, agreement keeps 13 of 12,390, 0.105 in each 100,
one over the bar. Two proposals, neither built: a hint refused that types a name bound to an enum
member as the enum (a sentinel `is` narrows against); and blame given to the fix whose name the
error's expression reads, where it isn't the line's. The first measured 2026-11-18 on
`mega-11-17-2026-1924` (`scripts/scratch/enum_sentinels.py`, seconds on 16CPU/60GB): 34 checker
hints type `NAME = E.member` as an enum `E` on 14 corpora, every one a single checker's (`checker`,
never `agreed`). 14 are a function's locals (black's `changed: Changed = Changed.NO`, rebound to
another member), where the enum is the right type. 20 are module constants bound once on 8 corpora
(websockets' 10 `Opcode`, `Side` and `State` members, attrs' `NOTHING`, dask's and xarray's
`no_default`, pytest's `HIDDEN_PARAM`, aiohttp's `sentinel` and two `WSMsgType`s), 17 compared
against somewhere. Only narwhals' brings errors: 8 in each of ty's and the union's steps, 7 naming
`Literal[_NoDefault.no_default]` and `extra_kwargs`', all pyright's. Of the other seven corpora
only websockets' suite runs a checker, mypy, which narrows by an enum-typed name too. Refusing a
module constant's hint bound once withdraws 20 fixes for narwhals' 8 in each step; a function's local isn't
a sentinel and keeps its hint. Decided 2026-11-18: such a constant declared `Final` rather than
refused, which pyright and mypy both keep the member's `Literal` for. Built that day
(`doubts.sentinel`): a module's constant its own scope binds once (`doubts.bound_once`: a class's
member of the same name, as websockets' `OPEN = State.OPEN`, isn't the module's), bound to a member
of an enum the module defines (`doubts.enums`: a class with a base named `...Enum` or `...Flag`, or
such a factory's call), hinted the enum, is declared `Final`, a guess resting on the hint, read as
the enum; an enum another module defines keeps its hint (aiohttp's two `WSMsgType`s). Measured the
same day, `_how`'s kind: a checker's `str` hint shown as string `Literal`s
(`scripts/scratch/literal_hints.py --store`, matching the hint store's texts, about two minutes on
16CPU/60GB) is 183 of the run's 3,218 checker `str` hints on 27 corpora (131 `agreed`), 65 passed to
a call in their scope, 97 told by a traced run and none differing; errors come from 2, nibabel's
`mode` (`memmap`'s `Literal` mode) and narwhals' `_how`, both `agreed`. Refusing them withdraws 183
fixes, or 65 if only those passed to a call, for those 2: not built. narwhals' `_time_unit`, `tu`
and `unit` are another kind, ty's `str` where the project's checker sees `Any`. Read on
`mega-11-20-2026-1208` (`9ffc314`, 78 minutes on 16CPU/60GB): with `Final` in, narwhals' new type
errors are 7 in ty's step and 12 in the union's, from 15 and 20, its fixes the same, and the
suites' 694 from 710; `agreed+checker` holds 98.4% of 10,983 told with 13 of 12,389 blamed, 0.105
per 100, one over the bar, as expected. Approved and built 2026-11-20 (`tests/corpus/blame.py`,
moved out of `corpus_suite`): an error naming the argument it's about (mypy's `Argument "how" to
"concat"` or `Argument 2 to "f"`, Pyright's `parameter "time_unit"`) is blamed, where a call on its
line passes that argument as a bare name, on that name's fix before it in its scope or the
module's, before the fix on its line; an argument that's an expression, follows an unpacking, or
isn't passed is blamed as before. narwhals' `_how` error then falls on `_how: str`, not `result`;
both are `agreed+checker`, so agreement's 13 blamed stand on that run. Read on
`mega-11-27-2026-1715` (`54d2435`, 93 minutes on 16CPU/60GB), the first run with it:
`agreed+checker` holds 98.4% of 10,986 told with 16 of 12,387 blamed, 0.13 per 100. narwhals'
error falls on `_how` as expected; the three more are websockets' `proxy: str | bool | None`
(`asyncio`, `sync` and `trio` clients), each mypy's `Argument 1 to "parse_proxy"` of
`str | Literal[False]`, blamed on `mega-11-20-2026-1208` on the certain `proxy_parsed: Proxy` of its
line and the same errors there. `proxy = self.proxy` copies a parameter declared
`str | Literal[True] | None`; the hint widens `Literal[True]` to `bool`, so after `if proxy is True`
mypy still sees `False`. Two of the three checkers hint `Literal[True] | str | None` there, which
`hinted` widened to the third's `str | bool | None`. Approved and built 2026-11-28
(`hinted.flagged`): where any checker's hint is a union holding one of `Literal[True]` and
`Literal[False]` beside a member that isn't `None`, none `bool` or naming `Any` or `Unknown`, no
checker's hint types the name (a traced run's still does); an optional flag's `Literal[True] | None`
is `bool | None` as before. Measured on `mega-11-27-2026-1715`'s union step against the hint store
(`scripts/scratch/bool_literal_hints.py`, about two minutes on 16CPU/60GB): it withdraws 21 of the
1,034 checker fixes naming `bool` (10 `agreed`; a traced run held 16, differed from 1), 6 of them
blamed for 11 new type errors (urllib3's `redirect_location` 6, sphinx's `versioning_condition` 2,
websockets' `proxy` 3); agreement then 13 of about 12,377, 0.105 per 100, still one over the bar.
`mega-fixes.toml` asks no checker, so a mega run reads it. Read on `mega-11-28-2026-1105`
(`22f7a6f`, 74 minutes on 16CPU/60GB, no step failed) against `mega-11-27-2026-1715`
(`scripts/scratch/type_errors_diff.py`): the suites' new type errors 663 from 694, only urllib3's
(18 fewer), websockets' (9) and sphinx's (4) changed, the union step's 184 from 195; the hinted
steps withdraw the flagged fixes on 12 corpora (websockets' `proxy`, litestar's `quiet_console`,
celery's `MP_LOG`, textual's scrollbars); the union step's fixes 52 withdrawn and 43 added, most on
corpora no flag reaches (networkx, seaborn, pygments, sqlalchemy), not looked into.
`agreed+checker` holds 98.3% of 10,986 told with 13 of 12,382 blamed, 0.105 per 100: still one
over the bar. Read on `mega-12-06-2026-1527` (`8601efa`, 102 minutes on 16CPU/60GB, no step
failed): `agreed+checker` holds 98.4% of 10,983 told with 13 of 12,384 blamed, 0.105 per 100, still
one over the bar. The 13 are on 10 corpora: pandas 3 (`creso_infer: int` in two tests, `year: int`),
litestar 2, and one each on sqlalchemy, hypercorn, urllib3, strawberry-graphql, sphinx, altair,
nibabel (`mode`) and narwhals (`_how`). Left: agreement read again on each mega run, to come back
once it passes, a quarter hour a run. Coverage unchanged.

## On hold

Item 6, deferred 2026-12-02 to a later date; item 15's rerun, built, waits on it.

### Deferred

#### 6. Mutation testing

Line coverage is held at 100% (`fail_under`), so it no longer says which lines run without a test
checking what they do; a mutant the suite survives does. How: `mutmut` over `constricter/`, its
tests run without the corpus suites, in a `scripts/scratch/` script with its output under `local/`; triage
the survivors and write tests for those worth killing. Done when a full run's survivors are each
killed or recorded as equivalent. `scripts/mutation.py`: mutmut 3.8 on a worktree of HEAD
under `local/mutation/`, the unit tests alone, `--only` for a first pass. Its
copy takes `stdlib_tables/` (and the generated `partial.json`) and `.pre-commit-hooks.yaml`, which
the tests read; its pytest arguments go one a line, as mutmut reads them; and it deselects the two
tests that read the package's source as text, which mutmut rewrites; and it leaves unmutated a
`case` pattern's negative number (`unchecked.py`'s `conversion=-1`), which mutmut 3.8 turns into an
invalid `+1`. So all 160 files mutate to valid Python, 43,411 mutants. It leaves two modules
unmutated: the language servers' guard, run on the interpreter a venv is made from, which has no
mutmut; and `trace.py`, whose `sys.monitoring` callbacks read the frame one up, where mutmut's
trampolines put theirs. It deselects the two trace tests whose subprocesses import `constricter`
from a temporary directory, where mutmut finds no `setup.cfg`. It mutates every line but those
`pragma: no cover` names, rather than only the covered ones: at 100% line coverage that's the same
mutants, and the coverage run took `sys.monitoring` from the trace tests. A function run only as
its module is imported (`classvars._builtin_bases`, the pylint plugin's `_option`) survives every
mutant, since mutmut forks each test run from a process that imported it unmutated: those are
recorded as such, not tested. With all of it, on a copy of `7867225` in the sandbox, every setup
step passed (42,613 mutants). mutmut runs pytest twice in one
process, so `test_trace.py`'s forked-child test now keeps `PYTEST_PLUGINS` it left set to itself. On
a copy of `12215c4` with those, `hinted.py` alone, 2 workers in the sandbox (16CPU/60GB): 764
mutants, 716 killed, 48 survived, 12 minutes in all. The whole run started 2026-11-29 11:54 on
`7867225` with 14 workers (16CPU/60GB) and ended at 16:25, 4 hours 31 minutes in all, mutmut exiting
0: of 42,613 mutants 36,691 killed (86.1%), 5,886 survived, 26 timed out and 10 had no test
(`__main__`'s `run`). The most survivors by module, a class's methods counted: `cli.options` 498,
`witness` 200, `cli.lsp.connection` 192, `fix.index.modules` 170, `fix.index.stubs.signatures` 151,
`rules.binding` 119. The list, as `mutmut results` gave it, is
[mutation-11-29-2026-1154.txt](runs/mutation-11-29-2026-1154.txt): each line a mutant's name
(`module.x_function__mutmut_N`) and how it ended.

The triage, begun 2026-12-02 on a tree kept at `1c1428c` (`mutation.py NAME --keep`), with two
scripts. `scripts/mutants.py` reads each survivor's change from the tree's `mutants/` folder
(seconds, no test run), names its kind and the call it's in, settles those a rule covers and writes
the rest by module under `local/mutation/triage/`. `scripts/mutant_tests.py` runs tests
against named mutants, each in a process of its own and the checkout's tests as they are, so a test
counts before it's committed; a kill is believed only where the same tests pass with no mutant.

- Settled by a rule, 1,626, none read one by one: 919 a `cast`'s type, which nothing reads at run
  time; 114 `zip`'s `strict`, which raises only on lengths the caller rules out; 99 in four
  functions run only as their module is imported, before mutmut forks a test run
  (`plugins.pylint._option` 50, `classvars._builtin_bases` 27 and `_is_base` 7, `stdlib._table` 15);
  57 a `match`'s last `case _: pass` left out; 30 an `encoding` that's the locale's (UTF-8 wherever
  the tests run) or a codec's name in other case.
- Wording, 407 of those 1,626, not equivalent: 273 a `--help` text (`help`, `metavar`,
  `description`) and 134 a fix's reason as `--show-fixes` prints it (`Inference`'s second
  argument), which no test holds word for word. To decide: a snapshot test of `--help` and one of
  the reasons, or left.
- Killed by the suite as it is, 44, in seven functions whose every mutant had survived
  (`flow._unwrapped`, `_union` and `_head`, `overloads._parameter`, `strings._names_in`,
  `walked._fields_of`, `stdlib.scalar_verdicts`): the tests mutmut mapped to them kill these in a
  process of their own. mutmut forks each test run from the process that ran the whole suite, which
  keeps what it cached, so a function behind a memo never ran mutated. Elsewhere its list is sound:
  of 61 of the survivors left (every 70th) run again so, the 60 outside those functions survive (59)
  or time out (1); 3 at once, 6 minutes on 16CPU/60GB, outside the sandbox. Inside it a `--jobs`
  test fails with no mutant, and 26 read as killed: the script reports those as `unsound`.
- Read one by one, 24 (`noqa`, `cli.baseline`, `source.quoted`, `cli.config`,
  `cli.report._described`): 21 killed by 9 tests, 2 left (a `newline` that's LF on Linux either
  way, which the same test tells apart on Windows), 1 equivalent. These and the 44 are in
  [mutation-11-29-2026-1154-read.txt](runs/mutation-11-29-2026-1154-read.txt), a mutant a line.
- Left to read, 4,192: 1,313 an operator (a condition forced true or false 467, `and` and `or`
  swapped 328, a `not` added 85), 1,109 a value replaced by `None`, 811 an argument left out, 569 a
  string, 298 a number, 92 other. The most by module: `fix.index.modules` 144,
  `fix.index.stubs.signatures` 131, `cli.lsp.connection` 124, `witness` 114.

At the 24's rate, about 100 an hour with their tests, the 4,192 are about 40 hours, not the 6 first
written here. Deferred 2026-12-02, as not worth that time now: the scripts, the 9 tests and the
record stay, and the kept tree is removed (`mutation.py NAME --keep` makes it again, 3 minutes with
2 workers on 16CPU/60GB). Left: the modules in that order, each survivor killed, or recorded in
that file as equivalent or left with its reason; the wording's decision. Item 15 reruns under
mutmut the survivors a test was written for; item 16 covers what mutmut can't. About 40 hours;
coverage unchanged.

## Later

### Large: more than 8 hours

#### 9. Types observed at run time, past what a parameter gives

`python -m constricter.trace` records what each binding of a function's locals held, by statement,
through pytest-xdist's workers and django's `runtests.py`, and `--infer-from` takes it
([done](COMPLETED.md#--fix)) only for a local a statement binds to a value taken from a parameter no
checker types, or from an attribute of `self` its class stores only such parameters in. Hints for
every local brought 32 new basedpyright errors with 127 fixes on pydantic (a checker types the value
wider than the run saw); under that rule none, and one fix there. Measured and not worth building:
the traced parameters' types as `callers`' seeds, for `--fix`'s own inference to type what's
computed from them (47 more fixes on pandas's `tests/frame/methods` and 125 more errors, a
parametrized `str` passed where pandas declares a `Literal`; a class's alone, 4 and 2). 79% of the
bindings with no fix are in functions with no annotations (in the 41 sampled directories, 13,992 of
28,931 are a method call, an attribute, a subscript or a copy of such a value). Left: no new error
at a traced binding. After the trace's fixes SQLAlchemy's mypy found 6 new errors and pandas's
checkers 3, three traced to a traced fix (`fk: ForeignKey`, passed where a `ForeignKeyConstraint` is
taken; `index: Index`; `loc: int`, then iterated): a local whose value a parameter gives, typed
narrower than its function uses it. On the mega corpora's suites they bring 4 more: 3 of pint's
(`quantity: Quantity` in `numpy_func.py`, "Class definition for "Quantity" depends on itself") and
one of altair's, blamed on a certain `call` fix (`normalized_engine: str`, `mimebundle.py`) that
brings none without the trace. Done when those aren't offered and none like them is left on the mega
corpora's suites. On the mega run of 2026-10-29 at 22:41 (`d160aa8`) 6 of the 462 new type errors
are a traced fix's, of 3,206 such fixes: `fk` and `index` as above, pint's 2, and nibabel's 2; `loc`
and altair's are gone. Built on 2026-10-30: a `@classmethod`'s first parameter is its class by any
name (`traced._receivers`), so nibabel's `file_map = klass.filespec_to_file_map(filename)`, declared
to return a `Mapping`, has no traced `dict[str, FileHolder]`: `mega-10-30-2026-0857` has 17 traced
fixes fewer on nibabel, each in a `@classmethod` whose first parameter is `klass`, and that error
gone, none new: 5 of its 461 new type errors are a traced fix's (`fk`, `index`, pint's 2, nibabel's
`value`); on `mega-11-05-2026-0219` the same 5 of 450. Read by position, a plain method's first
parameter would withdraw 9 of pygments' too, but a lexer's `analyse_text(text)` is made static by
its metaclass, so `text` is a value like any other's. About 10 hours; coverage down by the traced
fixes withdrawn. What's left, each a proposal, since it withdraws fixes; decided 2026-11-06, none
built for now, the first the one worth building:

- **A union the function's tests exhaust**: nibabel's `value: ast.Constant | ast.UnaryOp`
  (`ascconv._get_value`), which tests `isinstance` against each member and raises past them, so its
  last test is always true to mypy (`redundant-expr`). Refuse a traced union where the function
  tests the name against every member: of 36 traced unions without `None`, this one brought an
  error.
- **A class whose definition imports the fixed module**: pint's `quantity: Quantity`, imported for
  type checking into `numpy_func.py`, which `Quantity`'s own definition depends on through the numpy
  facet. Refuse an import added for a class whose module imports the fixed one; needs the index's
  import graph, and such cycles are common and mostly harmless.
- **A declared type the run contradicts**: sqlalchemy's `fk: ForeignKey`, right by the run, but
  passed to `skip_fn`, declared `Callable[[ForeignKeyConstraint], bool]` where the docstring says
  each `ForeignKey` is passed. Refusing it means checking a fix against the parameter it's passed
  to, as LVA009 checks a value against its annotation.
- `index: Index`, then `index.table`, a `Table | None` that `_verify_index_table` raises on, passed
  where a `FromClause` is declared: typing the local exposes what a body checked against `Any` let
  by, which no rule here avoids, as for a written return (the signature codes,
  [COMPLETED.md](COMPLETED.md#corpus)).

### To measure, some time

#### 11. Types from a model

Type4Py, TypeWriter, DLTPy, Typilus, HiTyper, TypeT5 and TypeGen predict types (TypyBench and
TypeEvalPy score them), but none is deterministic, and each needs a model or an API. Only as a file
`--infer-from` reads, through the hint filter and the witness, as any guess is. Done when one is
measured on pydantic against the checkers' hints: the fixes, the new errors. Not measured
2026-11-11, for want of a model: `type4py` isn't on PyPI (its model is a container's, or its hosted
API, which would be sent pydantic's source); HiTyper 1.0.3 installs, but its predictions are
Type4Py's, passed in, and what's left without them is static; TypeT5 is a checkout with torch and a
model to download, run on CPUs here. To decide first: which one, and whether a download of some
gigabytes or a hosted API is wanted for it. About 6 hours once one runs; coverage unknown until
measured.

### Ongoing

#### 12. Revisit the disabled rules

The [disabled rules](CONTRIBUTING.md#disabled-rules), as tools change (last checked 2026-11-27,
none to turn on: zizmor's `self-repository` still waits on actionlint, whose newest is still
1.7.12, rejecting `$/`; scorecard-action v2.6.0 (Scorecard 5.7.0) and zizmor 1.33.1 (a fix for a
`services:` expression) are out, the repo since 2026-11-29 (PR #97) on v2.6.0 and zizmor 1.33.0,
and none of their notes touch the `$/` form; harden-runner's
block policy is proven in `build.yml`'s wheels, its run on `dev` of 2026-11-16 passing on every
macOS and Windows job; astroid 4.3.4, still the newest, ships no `py.typed`; fastjsonschema 2.22.3,
still the newest, ships one, locked, so mypy reads it, while basedpyright still allows it as
untyped, `validate`'s parameters being unannotated). About an hour a pass.

## Decisions

- `typeguard` only as an optional extra for `--check`: the package has no dependency (5, done).
- Weighed and left for a check's peak: `msgspec` or `orjson` for the pickled index, more
  `__slots__`, `sys.intern` of the annotations' text (7).
- Tried and dropped for a parallel check: a worker checking files ahead of their turn (slower), and
  the method-name edges dropped with late rechecks (no faster), both 2026-10-27 (8).
- Measured and not worth building: the traced parameters' types as `callers`' seeds (9).
- 2026-11-06: none of 9's four refusals built for now; the exhausted union first if any is (9).
  2026-11-17: kept so, the item moved to Later: 5 new errors in about 3,200 traced fixes.
- 2026-11-17: no model's types tried for now, the item in Later: none is deterministic, each needs a
  download of gigabytes or a hosted API sent the project's source, and the checkers' hints cover
  the ground; to revisit if those plateau (11).
- 2026-11-17: `agreed+checker` leaves the likely fixes, failing the blamed bar, until a run passes
  all three; a hint of `NotImplementedType` is refused (10).
- 2026-11-17: a first run's unmeasured hinted step isn't sized by its environment's packages:
  `Plan.fitted` corrects it as it runs (3, done). Reversed 2026-11-20, below.
- 2026-11-17: LVA016 stays a code; a cast that narrows a JSON document to the part a test uses is
  kept and marked `# noqa: LVA016`, not widened (5, done).
- 2026-11-17: the union step's tests aren't run again before their failures are called new: a
  suite's order-dependent tests are named in the catalog instead (2).
- 2026-11-18: a module constant bound once to a member of an enum the module defines, hinted the
  enum, is declared `Final` rather than its hint refused (10).
- 2026-11-18, measured and not built: refusing a checker's `str` hint shown as string `Literal`s,
  which withdraws 65 to 183 fixes for 2 errors (10).
- 2026-11-20: a stale checker's servers (pyrefly's) started anew each round; ty's and
  basedpyright's kept, their hints the same either way (4, done).
- 2026-11-20, approved: a suite's unmeasured tests start on a step's CPUs (3, done), and an error
  naming an argument is blamed on the fix of the name passed as it (10).
- 2026-11-20: an unmeasured hinted step is sized by a fit to measured peaks that counts what the
  corpus imports from its environment, kept apart from the servers' own measure, which caps a real
  server's heap (3, done).
- 2026-11-28: trio's catalog entry takes `at-once = 7`, its fixed test runs side by side (14,
  done). Closed at 19% over its proved shortest; CPUs held for the longest line's head not built.
- 2026-11-28: a checker's hint is refused where it widens a `Literal` the value's declared type
  holds (10).
- 2026-11-28: the string-literal code counts comparisons, call arguments, subscripts, returns and
  `+` or `%`; exempts docstrings, annotations, dunder names, format text and strings of 0 or 1
  characters; is satisfied by a `Final` constant, an enum member or a module constant, not a
  `Literal` parameter; and only reports (13).
- 2026-12-02: the mutation run's triage deferred to a later date, not worth about 40 hours for its
  4,192 survivors now; its wording survivors' snapshot tests left undecided with it (6).

## Done

In [COMPLETED.md](COMPLETED.md), what was built and measured, and [CHANGELOG.md](CHANGELOG.md), by
release.
