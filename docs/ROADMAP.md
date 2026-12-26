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
measure before building. What a run costs on 16CPU/60GB: the seven corpora's basic run 35 minutes
([basic-corpora.md](runs/basic-corpora.md)); a mega run of the 55 before the 12 applications 74 to
105 minutes, the longest with every suite's released tests run again; `mega-fixes`
(`tests/corpus/runs/mega-fixes.toml`, the fix steps and type checks alone against the latest mega
run's records, `scripts/run_fixes_diff.py`) 12 to 14 minutes, measuring none of the bars; an `alt`
run of the 6 applications about 6, `alt-apps-extended` of the other 6 about 22. A new item takes 66.

## Where it stands

- Verified by CI on each pull request to `main`: the test matrix's Python 3.11 to 3.14, 3.14t and
  PyPy 3.11 on Linux, 3.11 and 3.14 on macOS and Windows, the compiled builds on 3.11 and 3.14 on
  each, and the corpus jobs; CodeQL and Security beside it. The profile jobs run on a push to
  `main`. What the corpus finds and
  fixes, by the mega runs, read into items 2 and 10 and recorded in [RUNS.md](RUNS.md).
- Not done or not run: the mutation run's triage (6, on hold: of 5,886 survivors 1,626 settled by a
  rule, 44 killed by the suite in fresh processes, 24 read with 21 killed, 4,192 left, about 40
  hours), which the rerun of named mutants waits on (15, built). Locally, the unit suite on Python
  3.11 fails 8 `distutils` cases of `test_every_table_function_exists` in that venv, and the 3.14t
  and PyPy venvs lack `filelock` from the `test` group, so `tests/corpus` and `tests/scripts` don't
  import there; CI installs it.
- Open questions: which bindings a second pass still fixes after one checker's hints (a few on the
  standard library, pip, celery and yt-dlp; none after the union's), which needs a hinted step and
  a second pass run again. The questions answered since are in the Decisions below and in
  [COMPLETED.md](COMPLETED.md#corpus).

## Order of work

- 59 is set aside for now (Decisions, 2026-12-25); 61 is read on the pull request runs that
  follow.
- The next mega run reads 2 and 10 again, a quarter hour each, and 54's `declared` sets against
  their bars.
- 58g: to decide again, an annotation naming a builtin a module imports from another, 52 fixes by
  its measure. The next run asking mypy reads the three built: the names of loops, `with`s and
  unpackings, a literal hint kept for a name passed nowhere, and an error that isn't the
  assignment's leaving the hint.
- 65, `reads` across files, after those.

## Now

### Built, waiting on a run

#### 2. sqlalchemy's four `test_compare` failures after `infer-union`

Four tests of `test/sql/test_compare.py` (`CacheKeyTest::test_cache_key`, and
`CompareAndCopyTest`'s `test_all_present`, `test_compare_labels` and `test_copy_internals`) fail
after `infer-union` alone on some mega runs (`mega-10-29-2026-2241`, `mega-11-05-2026-0219`,
`mega-11-10-2026-2235`, `mega-11-16-2026-1443`), by the suite's order, not a fix. The file registers
`sqlite_foo` for `Insert` as it's imported (`dml.Insert.argument_for("sqlite", "foo", None)`), in a
registry the process shares, and `test/sql/test_metadata.py`'s `DialectKWArgTest` clears it after
each of its tests (`Index._kw_registry.clear()`); a pytest-xdist worker (`--dist loadfile`) given
`test_metadata.py` first refuses the argument in all four ("Argument 'sqlite_foo' is not accepted
by dialect 'sqlite' on behalf of `Insert`"), where in one process the suite's plugin runs
`test_compare.py` first. It's the union's step because its tests always run
(`suite_steps.union`), and once, where a fixed step's failures run again before they're called new
(`suite_steps.weighed`). Built: the four named in the catalog (`[corpus.sqlalchemy.suite.differs]`)
with the registry their order clears, by the names the runs record them under (a test holds to
`mega-11-16-2026-1443`'s record), the union's own failures named as the other steps' are (a test
with a failure no other run has). Done when a mega run where they fail lists them apart, not as
new; they passed on the twelve mega and super runs since the catalog entry (`mega-12-23-2026-1948`:
29,521 passed after the union's step, none failed). A quarter hour to read
the run that shows it; coverage unchanged.

#### 10. Two checkers' agreement, read again

A hint two checkers give alike (`agreed+checker`) passed [LIKELY.md](LIKELY.md)'s three bars on
`mega-11-06-2026-0441`, then failed the blamed one once each checker read the corpus's own settings
and environment; decided 2026-11-17, it left the likely fixes, to come back once a mega run passes
all three. What was built against what it's blamed for, and measured on the way, is in
[COMPLETED.md](COMPLETED.md#corpus): a hint of `NotImplementedType` alone refused, an enum sentinel
declared `Final`, an error blamed on the argument it names, a flag's `Literal` not widened. Read
with `scripts/guess_report.py --from FOLDER --step infer-union`:

| Run                    | Checked | Guesses blamed | Blamed per 100 |   Told | Held (%) |
| ---------------------- | ------: | -------------: | -------------: | -----: | -------: |
| `mega-11-06-2026-0441` |  10,081 |              8 |           0.08 |  9,149 |     97.9 |
| `mega-11-11-2026-1113` |  12,662 |             23 |           0.18 | 11,238 |     96.1 |
| `mega-11-16-2026-1443` |  12,659 |             17 |           0.13 | 11,226 |     96.1 |
| `mega-11-17-2026-1924` |  12,390 |             17 |           0.14 | 10,968 |     98.4 |
| `mega-11-20-2026-1208` |  12,389 |             13 |          0.105 | 10,983 |     98.4 |
| `mega-11-27-2026-1715` |  12,387 |             16 |           0.13 | 10,986 |     98.4 |
| `mega-11-28-2026-1105` |  12,382 |             13 |          0.105 | 10,986 |     98.3 |
| `mega-12-06-2026-1527` |  12,384 |             13 |          0.105 | 10,983 |     98.4 |
| `mega-12-16-2026-2258` |  12,384 |             13 |          0.105 | 10,984 |     98.4 |
| `mega-12-19-2026-0325` |   9,580 |             14 |           0.15 |  8,491 |     98.2 |
| `mega-12-19-2026-1958` |  10,307 |             24 |           0.23 |  8,853 |     98.1 |
| `mega-12-21-2026-1347` |  10,174 |             24 |           0.24 |  8,806 |     98.0 |
| `mega-12-22-2026-1225` |   9,788 |             19 |           0.19 |  8,860 |     98.1 |
| `mega-12-23-2026-1948` |   9,703 |             12 |           0.12 |  8,777 |     98.4 |

The bars are 20 told, over 95% held and under 0.1 blamed per 100 checked: 12 blamed would pass at
about 12,400 checked, 9 at the 9,580 of `mega-12-19-2026-0325`, whose step checked about 2,800
fewer than the runs before (read since: hints are asked only for what `--fix` leaves untyped, and
the mechanisms built in between typed about 3,000 of pandas's and 600 of xarray's first). The 13
on `mega-12-06-2026-1527` are on 10 corpora: pandas 3 (`creso_infer: int` in two tests,
`year: int`), litestar 2, and one each on sqlalchemy, hypercorn, urllib3, strawberry-graphql,
sphinx, altair, nibabel (`mode`) and narwhals (`_how`). The last two are a checker's `str` hint where
the value is one of some string `Literal`s; refusing that kind was measured and not built
(2026-11-18: it withdraws 65 to 183 fixes for those 2 errors). On `mega-12-23-2026-1948`, the name
clashes and numpy's `bool` gone and mealie's unchecked ones marked `unseen`
([COMPLETED.md](COMPLETED.md#--fix)), the 12 left are on 9 corpora: pandas 4 (`creso_infer` twice,
`year`, a test's `expected: DataFrame`), litestar 2, and one each on sqlalchemy, strawberry-graphql,
sphinx, altair, nibabel (`mode`) and narwhals (`_how`), each an exposure or one of those two `str`
hints; 9 would pass at its 9,703 checked. Exposure is counted apart since (Decisions, 2026-12-25:
`scripts/guess_report.py`'s `Exposed`, a guess with an error whose every traced value held to the
annotation, which the blamed bar leaves out). Read so, `mega-12-23-2026-1948` has 7 blamed of 9,703
(0.07 per 100) and 5 exposed: sqlalchemy's `token`, litestar's 2, and the two `str` hints, whose
values are `str`s. The 7 blamed: pandas's `year` and strawberry's `field_type`, whose values
differed, and 5 no test told of (pandas's `creso_infer` twice and `expected`, sphinx's, altair's).
That passes the three bars, on a run made before the count: a gate covers its own commit, so the
next mega run decides. How: agreement read again on each mega run (`mega-fixes.toml` asks no
checker, so only a mega run reads it). Done when a mega run passes all three bars, and
`agreed+checker` goes back into `offences.LIKELY`. A quarter hour a run; coverage unchanged.

#### 54. An untyped package's class attributes and classmethods, as guesses

`declared` reads an untyped package's function and method returns (and item 44, done, one `type[T]`
signature); "its classes' attributes, its classmethods and its overloads aren't offered"
(`FIXES.md`). Where a package is installed without stubs (pandas in dask's and xarray's
environments, Django in readthedocs'), `df.columns` or `DataFrame.from_records(...)` stay untyped.
Measured: 660 bindings with no fix (reason `member` or `receiver`) naming a pandas class on dask
(610) and xarray (50), by their text, an upper bound. How: read an untyped package's class-body
annotations and classmethods' declared returns as `declared` guesses, as its functions' are. About 4
hours; coverage up by part of the 660, and as much where Django is installed without stubs.
Built: class-body annotations (`installed.as_untyped`'s `attributes`, read by `Returned`). On dask
(16CPU/60GB, one worker) no fix gained or lost and 11 `pd.DataFrame` guesses gain `declared`:
pandas binds `DataFrame.columns` and `.index` to `AxisProperty(...)`, annotating neither. Built
since: classmethods' and staticmethods' declared returns, called on the class (`installed.as_untyped`
keeps `sides`, `sides.calls` names the untyped package's calls, which join `returned` as `declared`
guesses). On dask in its suite's environment (16CPU/60GB, one worker): 5,835 fixes to 5,841, none
lost, the 6 `pd.DataFrame.from_dict` (3), `from_records`, `pd.MultiIndex.from_product` and
`pd.Categorical.from_codes`. Done when a mega run's `declared` set holds its bars. On
`mega-12-22-2026-1225`'s union step `declared` is in 300 guesses on 7 corpora, none blamed, 22 told
and all held, but only 8 checked; its largest set, `declared+returned` (217), has 10 told, short of
the 20 the bars ask. Left: a descriptor's `__get__` return, overloaded in pandas's `AxisProperty`,
so out of reach until untyped packages' overloads are read.

#### 61. The SARIF schema's fetch, refused by a busy host

`test_sarif_links_rules_and_offers_certain_fixes` validates the SARIF log against SchemaStore's
schema, fetched by each test leg into `local/` from a pinned URL. On two pull request runs in a row
the fetch answered `HTTP Error 503: Backend.max_conn reached` on one test leg (Linux 3.14, then
Windows 3.13), which failed that leg, `Build` and `Tested` skipped behind it. Built: the fetch is
tried three times, 2 and 4 seconds apart, a refusal's response closed, before the last refusal is
raised in CI or skips the test elsewhere (`tests/cli/test_output.py`'s `_fetched`, two tests with a
host refusing twice and every time). Done when three pull request runs in a row lose no leg to it;
if one does, the schema cached between the legs is next. Minutes to read a run; coverage unchanged.

### Small: under 4 hours

#### 59. A macOS leg no runner took, cancelled at 20 minutes

On `main`, CI's macOS 3.14 compiled leg was cancelled 20 minutes after it was queued, where the
other compiled legs take 4 to 7 minutes: no runner took it. It ran no step, so its 30-minute timeout
never counted, and its check run says "The job was not acquired by Runner of type hosted even after
multiple attempts", beside GitHub's notice of capacity constraints on macOS arm64 runners. Three of
that run's four macOS test legs waited 10 to 12 minutes for a runner, and the pull request's run
before it lost its macOS 3.12 test leg the same way. Nothing in the workflow cancels it (the run's
concurrency group had no newer run); `Build` and `Tested` are skipped behind a cancelled leg, so
the run fails. Lost again since, on a pull request's next two runs: its macOS 3.11, 3.12 and 3.13
test legs, then its macOS 3.11 and 3.14 compiled legs and its 3.11 test leg, then its macOS 3.14
compiled leg and its 3.13 test leg, each with the same check run text: 10 legs on 5 runs. Built
since: a run has four macOS legs, not six, its test legs on 3.11 and 3.14 alone as the compiled
ones are (Windows the same), and 16 jobs fewer in all, the profile's seven on a push to `main`
alone and a smaller corpus's check and fix in one job. The first run so lost two of its four the
same way, its macOS 3.11 test and compiled legs: 12 legs on 6 runs, and fewer legs didn't spare
them. Set aside for now (Decisions, 2026-12-25): GitHub's runners, lost on other projects' runs
too. Left: each run's failed jobs run again. Done
when the leg passes on `main` in the other legs' time; if legs are lost again, counted here before
anything more is built for it. Minutes; coverage unchanged.

### Measurement

Root causes left behind a refusal or a guess kept out of `--likely`: each item finds the cause from
the blamed errors and the code, then fixes it, or records why it can't be.

#### 58. Typing tools declined or never evaluated, looked at again

Each was set aside on what the tool and the project were then; both have moved since (the index
reads installed packages, hints pass a filter, the witness and `--check` hold a type to a run).
Each subitem reads the tool's current release first, then measures it on the corpora it was
declined on, against `--fix` as it is now, and ends in a decision recorded under Decisions or a
build item. A tool is a corpus step, a hint source, a `scripts/scratch/` comparison, or an optional
extra: no runtime dependency the package needs (Decisions, 2026-12-21).

Nine are decided, each staying as it was with nothing built (Decisions, 2026-12-25): RightTyper,
MonkeyType and PyAnnotate, beartype, autotyping and infer-types, the model-based predictors, plain
Pyright, LibCST, pyrefly's `stubgen` and numpydoc Returns sections, what each was read and measured
at in [COMPLETED.md](COMPLETED.md#project). One is left:

- **58g. mypy as a hint source**: built, `--infer-with mypy`
  ([COMPLETED.md](COMPLETED.md#--fix)): 113 more fixes on healthchecks with its own settings, 98
  resting on mypy's hint. Left, each to decide:
  - the bindings it reveals: plain assignments alone, where the servers hint a loop's, a `with`'s
    and an unpacking's names too. Built 2026-12-25, uncounted: a reveal after an unpacking for
    each name, and at the start of a loop's or a `with`'s body for the names its header binds
    (`reveal._bindings`); on a file of loops over a generic function's and `itertools.groupby`'s
    values, 4 names no other source types take mypy's. Left: read on the next run asking mypy;
  - what its corpus runs (`tests/corpus/runs/super-mypy.toml`, read in
    [COMPLETED.md](COMPLETED.md#--fix)) leave, what they proposed built:
    - sphinx's one error blamed on a hint of mypy's, right by typeshed against the project's own
      declaration: nothing proposed;
    - the fixes the four rules on its hints took beside the names they were built for, 86 on 17
      corpora, read with mypy's output: 55 were wrong annotations, and three things are left to
      decide. The 12 right ones an error where the name is assigned again took, 10 by one that
      isn't about the name (`[arg-type]`, `[attr-defined]`, `[operator]`) and 2 joins by an
      `[assignment]` one: whether such an error should take the hint, the error's code not
      parting them from the wrong ones (one of those is a `[dict-item]`). Decided 2026-12-25: only
      an error about the assignment takes it, once mypy's error is read for the wrong ones not yet
      probed and each is of such a code. Read for every fix the step lost between the two runs
      (`scripts/scratch/again_codes.py`, 100 on 22 corpora): 52 have an error where the name is
      assigned again, 41 an `[assignment]` or a `[dict-item]` one, the wrong ones read all among
      them, and 11 only another's (`[arg-type]` 8, `[attr-defined]` 2, `[operator]` 1), where mypy
      took the later value for the first one's type. Built: only an error that says the value
      doesn't fit (`reveal._MISFITS`: `[assignment]`, `[dict-item]`, `[list-item]`), or one
      printed with no code, takes the hint; those 11 come back, the 2 joins don't. Left: read on
      the next run asking mypy. The literals' 19, 8 of
      them on type-checked corpora with no error blamed: whether a name passed nowhere its alias
      is asked for keeps the hint. Decided 2026-12-25: it keeps it. Built: a name the file only
      compares, tests, formats or reads a member or an item of keeps two or more literals' hint
      (`reveal._passed`, `revealed.hint`'s `passed`); with mypy itself, a name only compared takes
      its alias's `str`, one printed none. Left: how many of the 19 come back, and with what
      errors, read on the next run asking mypy, the records alone not saying which names are
      passed. An annotation naming `bytes` or `str` in a module that imports
      them from another, which mypy reads as that module's (pip's `pat`, through requests's
      `compat`): what a fix or a hint writes there. Decided 2026-12-25: nothing, the fix refused,
      where measuring it on the 17 corpora withdraws fewer than 50 fixes; at 50 or more, asked
      again. Measured on `super-mypy-12-24-2026-2236`'s `fix-unsafe`, `infer-mypy` and
      `infer-union` fixes (`scripts/scratch/imported_builtins.py`), not built: 52 name a `str`
      or a `bytes` their module imports (pip's vendored requests 39, requests 13), 60 with
      twisted's `set` and `frozenset`, 115 with any builtin class's name (django's `Warning`, its
      own class, 37 with healthchecks'; the `exceptiongroup` backport's classes 18). To decide
      again;
    - the standard library (mypy refuses a file named as a standard module, `abc.py`) and
      streamlink (an assertion of its own mypy 2.3.1's on a `match` with a starred subject): the
      step warns, nothing proposed.

Left: 58g's one question to decide again, and the next run's read of what was built. Done when
each has its decision and its measure. Coverage up by what the run shows.

Gaps `FIXES.md` states, against what the tool does elsewhere:

#### 65. What a function reads of a parameter, across files, looked at again

`reads` types a parameter by the one class with every member the function reads of it, a class's
members being what its body and its own module's bases bind, so a class in another file is short
of its bases' there. Given every base's (roadmap item 57, done, in
[COMPLETED.md](COMPLETED.md#--fix)) with a base taken over its subclasses across files, pandas
gained 26 fixes and lost 7 right ones, 4 of the gained written as an abstract base where the value
is its subclass (`pd.core.generic.NDFrame` for a `DataFrame`); left as it was. Built since: a
second look only where no class matches by today's tables, taking the one class alone that has
what's read through every base (`reads._through_bases`), which loses none: pydantic unchanged,
pandas 2 fixes gained, 1 a `--likely` guess before and an `--unsafe-fixes` one now, resting on
`reads`. Left, for the rest of the 26: what would part two classes that both have what's read (the
class the caller passes, where the index knows the calls; the one the test's fixture or
parametrization makes), and whether a base is taken only where the file itself defines or
subclasses it. The change first tried is kept as a patch outside the tree; rebuilt from this item,
not from it. Measured on pydantic and pandas with the signature code
(`scripts/scratch/fix_diff.py --option=--extend-select=LVA015`). Done when a rule is found that
parts them and loses none of pandas's right guesses, or the item is closed as it stands. About 4
hours; coverage up by part of the 26.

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
  argument), which no test holds word for word. Left so (Decisions, 2026-12-25): wording isn't
  behaviour, and no snapshot test holds it.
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
that file as equivalent or left with its reason. Item 15 reruns under
mutmut the survivors a test was written for; what mutmut can't reach is done
([COMPLETED.md](COMPLETED.md#project)). About 40 hours; coverage unchanged.

### Built, waiting on item 6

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

### Ongoing

#### 12. Revisit the disabled rules

The [disabled rules](CONTRIBUTING.md#disabled-rules), as tools change (last checked 2026-12-25,
no release of theirs since 2026-12-21, when basedpyright's allowance of fastjsonschema as untyped was turned off, 2.22.3's `validate`
annotated; none else to turn on: zizmor's `self-repository` still waits on actionlint, whose newest
is still 1.7.12, rejecting `$/`, and on Scorecard reading `$/` as a third-party action;
scorecard-action v2.6.0 and zizmor 1.33.1, the repo's, are still the newest (`gh release list`);
harden-runner's block policy is proven in `build.yml`'s wheels, and the weekly link check stays on
`audit`, its links going anywhere; astroid 4.4.2, the newest, ships no `py.typed` (none at its
tag's `astroid/`, its notes naming no typing change), the repo locked to 4.3.4; the ruff pairs,
`S101` in the tests, pylint's three records and the typos exclusions hold by their nature). About
an hour a pass.

## Decisions

- `typeguard` only as an optional extra for `--check`: the package has no dependency (5, done).
- 2026-12-21: a runtime dependency is allowed where it's optional (an extra, as `check` is), never
  one the package needs to install or run without it (58).
- Weighed and left for a check's peak: `msgspec` or `orjson` for the pickled index, more
  `__slots__`, `sys.intern` of the annotations' text (7, done).
- 2026-12-17: the index keeps no tree for the check, which parses each file again (5s of the
  standard library's 69 in one process) for 0.5 GiB of its peak; the resume is kept (7, done).
- Tried and dropped for a parallel check: a worker checking files ahead of their turn (slower), and
  the method-name edges dropped with late rechecks (no faster), both 2026-10-27 (8).
- 2026-12-19: the method-name edges dropped with rechecks where what a file knows changed, reverted:
  slower with every CPU (the standard library 21.4s against 18.7s, pandas 38.1s against 19.8s),
  the measures kept in [COMPLETED.md](COMPLETED.md#command-and-output) (8a).
- 2026-12-21: the late order dropped again, with resumed rechecks: the standard library 18.5s
  against 19.0s, pandas 30.2s against 19.9s with every CPU; the resumes kept for a cycle's rounds
  (8a, done).
- 2026-12-21: an installed private class is written as its nearest public base where the function
  reads nothing the base lacks, not as the private class imported for type checking, which strict
  pyright reports (41).
- 2026-12-21: naming the stub packages a project lacks (42) was built already: `--statistics` and
  `--show-fixes` list them (`report.stub_sets`; readthedocs: django-stubs for 326 calls). The item
  removed.
- 2026-12-21, measured and dropped: typing `__init__`'s parameters by the constructor calls (43). Of
  the 2,645 unfixed `self.x` reads on the 55 corpora with a checkout here, 160 are set by an
  `__init__` parameter alone, and none has every call passing it a literal of one type
  (`scripts/scratch/init_callers.py`). The item removed.
- Measured and not worth building: the traced parameters' types as `callers`' seeds (9).
- 2026-11-06: none of 9's four refusals built for now; the exhausted union first if any is (9).
  2026-11-17: kept so, the item moved to Later: 5 new errors in about 3,200 traced fixes.
- 2026-12-19: declined for now, a callee's return read again with each call's arguments (27,
  removed): on `mega-12-19-2026-0325`, of the unfixed calls to a checked function, those whose
  `return`s rest on its parameters are 5 on pydantic and 770 on pandas, a checker's hint typing 3
  and 50 of them (`scripts/scratch/returns_by_arguments.py`).
- 2026-12-19: declined, types predicted by a model (Type4Py, TypeT5 and the like), the item
  removed: the project's types are deterministic and need no resource from outside it, and none of
  them is either (11).
- 2026-12-22: pytype stays out, discontinued: its repository archived (last commit 2026-03-16), its
  last release 2024.10.11 (58f, removed).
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
- 2026-12-18: the four likely sets short of a bar on `mega-12-16-2026-2258` leave `LIKELY` at once,
  not kept for a later run, two of them to come back once a run shows they pass (23 and 34, done:
  both came back on the next).
- 2026-12-18: `--likely` reaches users who don't pass the flag by an opt-in config key and a second
  pre-commit hook, not by default: an existing setup writes what it did (31, done).
- 2026-12-19: the witness's ordinary checks go to typeguard where its optional extra is installed,
  the witness's own can't-tell checks kept in front; beartype set aside, reading one element of a
  container (36, done).
- 2026-12-19: of autotyping's and infer-types' signature rules, only a parameter typed by its
  literal default is taken (38, done); a return on a function with bare parameters stays unwritten, a
  signature being written whole (37, done).
- 2026-12-25: a name bound again to a value of no known type closed with its hinted check kept,
  the 16 errors left being 48's exposure and 10's disagreement between checkers (46, done).
- 2026-12-25: an argument of a class under an installed typed class isn't followed in overload
  matching: of the checked overloads' 290 parameters naming another package's class, none is one
  a project subclasses and passes, and about 36 calls could match at all (53, removed).
- 2026-12-25: an error that typing a name surfaces in code that had it already is counted apart
  from the blamed ones, and from every other count: a guess with an error whose every traced value
  held to the annotation is exposed (`scripts/guess_report.py`), and the blamed bar counts none
  of them; a guess no test told of stays blamed (48, done).
- 2026-12-25: a first binding's fix is refused where the name is bound again to a value of no known
  type and read as a container, its class under an untyped package's class (44). Refusing a
  `declared` guess by the attributes its class's bodies bind, tried and reverted: 216 fixes
  withdrawn on readthedocs, none of its 7 errors gone. Those 7 are left as they are, no `declared`
  guess refused for a class under an untyped package's (44, done).
- 2026-12-25: for `reads`, a class with a base out of sight keeps its known members, as now, and
  is no rival for every read (57). `reads` itself is left as it is for now: given every base's
  members with a base taken across files, pandas lost 7 right guesses and gained 4 abstract bases
  among 26 (57, done; 65 looks at it again).
- 2026-12-25: the mutation run's 407 wording survivors (273 `--help` texts, 134 fix reasons) are
  left, with no snapshot test of either: wording isn't behaviour (6).
- 2026-12-25: the macOS legs no runner takes are set aside for now, GitHub's own, seen on other
  projects' runs too; a run's lost legs are run again (59).
- 2026-12-25: a hinted step whose hints were all read from the store, starting no server, is kept
  out of the fit that sizes hinted steps (64, done).
- 2026-12-25: a local empty `collections.deque()` is typed by what's added at either end, a
  `filled` guess as a list's; one given a `maxlen` or an iterable isn't (56, done).
- 2026-12-25: `reads`' second look, the one class alone with what's read through every base, is
  kept for now, with the fix it moves from `--likely` to `--unsafe-fixes` on pandas (65, open for
  the rest).
- 2026-12-25: CI's coverage gate is on Python 3.14 alone, on each OS; Linux 3.12 and 3.13 run the
  tests without it, differing from 3.14 in nothing it would tell, and 3.11 as before (62, done).
- 2026-12-25: the nine typing tools looked at again stay as they were, nothing built: RightTyper
  declined, 0.2.0 finishing neither suite (58a); MonkeyType and PyAnnotate out (58b); beartype set
  aside, typeguard behind the `check` extra (58c); of autotyping's and infer-types' rules only a
  parameter typed by its literal default (58d); model-based predictors declined (58e); nothing
  built from plain Pyright's hover (58h); LibCST out of the edits (58i); pyrefly's `stubgen` as
  set aside 2026-11-04 (58j); nothing built from numpydoc Returns sections (58k). All done.
- 2026-12-25: the parallel check closed short of its bar, the standard library in under 9s with
  every CPU: it checks in 17.3s on 16CPU/60GB, and its first round alone needs 7.1s on 16 workers
  however the files are ordered (8, done).

## Done

In [COMPLETED.md](COMPLETED.md), what was built and measured, and [CHANGELOG.md](CHANGELOG.md), by
release.
