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
run of the 6 applications about 6, `alt-apps-extended` of the other 6 about 22. A new item takes 70.

## Where it stands

- Verified by CI on each pull request to `main`: the test matrix's Python 3.11 to 3.14, 3.14t and
  PyPy 3.11 on Linux, 3.11 and 3.14 on macOS and Windows, coverage held to 100 on 3.14; the
  compiled builds on 3.11 and 3.14 on each; and the corpus jobs; CodeQL and Security beside it.
  The profile jobs run on a push to `main`. What the corpus finds and fixes, by the mega runs,
  read into item 2 and recorded in [RUNS.md](RUNS.md).
- Not done or not run: a run asking mypy with 58g's three builds; a mega run with `agreed+checker`
  and the four `reads` sets among the likely ones; the mutation run's triage (6, on hold: of 5,886
  survivors 1,626 settled by a rule, 44 killed by the suite in fresh processes, 24 read with 21
  killed, 4,192 left, about 40 hours), which the rerun of named mutants waits on (15, built).
  Locally, the unit suite on Python 3.11 fails 8 `distutils` cases of
  `test_every_table_function_exists` in that venv, and the 3.14t and PyPy venvs lack `filelock`
  from the `test` group, so `tests/corpus` and `tests/scripts` don't import there; CI installs it.
- Open questions: which bindings a second pass still fixes after one checker's hints (a few on
  the standard library, pip, celery and yt-dlp; none after the union's), read in each hinted
  step's `report.json` `left` on the next mega run. The questions answered since are in the
  Decisions below and in [COMPLETED.md](COMPLETED.md#corpus).

## Order of work

- 68, measured on pydantic and streamlink; 69 to read after. The next mega run shows 67 (done) on
  the whole of pandas.
- The next mega run reads 2 again, 54's `declared` sets against their bars, and what a second
  pass still fixes after each hinted step.
- The next run asking mypy reads 58g's three builds.
- 12 on its next pass.
- On hold: 59, set aside (Decisions, 2026-12-25); 6, deferred, with 15 behind it.

## Now

### To build

#### 68. An inherited method's declared return, where the call passes what only an override reads

streamlink's `HTTPSession` subclasses `requests.Session` and overrides `request()` to return the
validated data where given `schema=`; `get()` and `post()`, inherited, are declared
`-> Response`. Since installed typed bases are followed across files (`bc615d4`), each
`data = self.session.http.get(url, schema=...)` is fixed `Response`, mostly as certain
(`attribute+method`): 209 such fixes on streamlink (5 before), 24 new type errors on
`mega-12-25-2026-2245`, and one fix the trace contradicted (`rtpplay.py:40`, `str` and `None`
seen). Declined before at 5 fixes, as a declared return its arguments override (Decisions,
2026-12-19, reading a callee's return per call). Narrower: refuse an installed class's method's
declared return where the call passes a keyword its signature takes only through `**kwargs` and the
receiver is a checked subclass of that class; a plain `get(url)` stays `Response`. Done when
streamlink's `schema=` calls take no `Response`, the rest unchanged, measured on pydantic and
streamlink. About 3 hours; coverage down by the wrong fixes withdrawn.

#### 69. Certain fixes the trace contradicts

On `mega-12-25-2026-2245`, 319 of the 44,730 certain fixes a traced test saw held a value the
annotation doesn't admit (pandas 123, sphinx 31, sqlalchemy 28; `call` 76, `method` 43). Read a
sample of each mechanism for the wrong ones' shapes; some may be mocks or a subclass's values, not
wrong fixes. Also read there: pandas's two untraced errors at `indexing.py:2108` and `:2127`
(since 0.4.6), and `test_win_type.py:112`'s `Window | Rolling`, a declared return `win_type`
narrows (since 0.5.1). Done when each shape has a rule proposed or a reason it's left. About 2 hours
to read; coverage unchanged until a rule.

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
new; they passed on the thirteen mega and super runs since the catalog entry
(`mega-12-25-2026-2245`: 29,521 passed after the union's step, none failed). A quarter hour to read the run that shows it;
coverage unchanged.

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
the 20 the bars ask. The same on `mega-12-25-2026-2245`'s unsafe step: 293 guesses on 7 corpora,
none blamed of 8 checked, 21 told and all held, `declared+returned` 10 told. Left: a descriptor's
`__get__` return, overloaded in pandas's `AxisProperty`,
so out of reach until untyped packages' overloads are read.

#### 58. Typing tools declined or never evaluated, looked at again

Nine of the ten are decided, each staying as it was with nothing built (Decisions, 2026-12-25; what
each was read and measured at is in [COMPLETED.md](COMPLETED.md#project)). A tool is a corpus step,
a hint source, a `scripts/scratch/` comparison, or an optional extra: no runtime dependency the
package needs (Decisions, 2026-12-21). Left, **58g, mypy as a hint source**: built,
`--infer-with mypy` ([COMPLETED.md](COMPLETED.md#--fix): 113 more fixes on healthchecks with its
own settings, 98 resting on mypy's hint), with what its corpus runs
(`tests/corpus/runs/super-mypy.toml`) left.

Built, each read on the next run asking mypy:

- **The names of loops, `with`s and unpackings**: a reveal after an unpacking for each name, and
  at the start of a loop's or a `with`'s body for the names its header binds (`reveal._bindings`),
  where only plain assignments were asked. Uncounted: on a file of loops over a generic
  function's and `itertools.groupby`'s values, 4 names no other source types take mypy's.
- **Only an error about the assignment takes a hint**: of the 86 fixes the four rules on its
  hints took beside the names they were built for (17 corpora, 55 of them wrong annotations), an
  error where the name is assigned again took 12 right ones, 10 by one that isn't about the name
  and 2 joins by an `[assignment]` one. Read for every fix the step lost between the two runs
  (`scripts/scratch/again_codes.py`, 100 on 22 corpora): 52 have an error where the name is
  assigned again, 41 an `[assignment]` or a `[dict-item]` one, the wrong ones read all among
  them, and 11 only another's (`[arg-type]` 8, `[attr-defined]` 2, `[operator]` 1), where mypy
  took the later value for the first one's type. So only an error that says the value doesn't fit
  (`reveal._MISFITS`: `[assignment]`, `[dict-item]`, `[list-item]`), or one printed with no code,
  takes the hint: those 11 come back, the 2 joins don't.
- **A literal hint kept for a name passed nowhere**: the literals' rule took 19, 8 of them on
  type-checked corpora with no error blamed. A name the file only compares, tests, formats or
  reads a member or an item of keeps two or more literals' hint (`reveal._passed`,
  `revealed.hint`'s `passed`); with mypy itself, a name only compared takes its alias's `str`, one
  printed none. The run says how many of the 19 come back, and with what errors, the records
  alone not saying which names are passed.

Nothing proposed for the rest: sphinx's one error blamed on a hint of mypy's, right by typeshed
against the project's own declaration; the standard library (mypy refuses a file named as a
standard module, `abc.py`) and streamlink (an assertion of its own mypy 2.3.1's on a `match` with a
starred subject), where the step warns.

Done when the run has its read. Minutes to read a run; coverage up by
what the run shows.

## On hold

Item 59, set aside 2026-12-25 as GitHub's own; item 6, deferred 2026-12-02 to a later date; item
15's rerun, built, waits on it.

### Set aside

#### 59. A macOS leg no runner took, cancelled at 20 minutes

A macOS leg of CI is cancelled 20 minutes after it's queued, where the other compiled legs take 4
to 7 minutes: no runner takes it. It runs no step, so its 30-minute timeout never counts, and its
check run says "The job was not acquired by Runner of type hosted even after multiple attempts",
beside GitHub's notice of capacity constraints on macOS arm64 runners. Nothing in the workflow
cancels it; `Build` and `Tested` are skipped behind a cancelled leg, so the run fails. Lost so: 12
legs on 6 runs, test and compiled legs alike, others waiting 10 to 12 minutes for a runner. Built
after the first 10: a run has four macOS legs, not six, its test legs on 3.11 and 3.14 alone as the
compiled ones are (Windows the same); the first run so lost two of its four, so fewer legs didn't
spare them. Set aside (Decisions, 2026-12-25): GitHub's runners, lost on other projects' runs too;
each run's lost legs are run again. Done when the legs pass on `main` in the other legs' time; if
legs are still lost when it's taken up again, counted here before anything more is built for it.
Minutes; coverage unchanged.

### Deferred

#### 6. Mutation testing

Line coverage is held at 100% (`fail_under`), so it no longer says which lines run without a test
checking what they do; a mutant the suite survives does. `scripts/mutation.py` runs mutmut 3.8
over `constricter/` on a worktree of HEAD, the unit tests alone; `scripts/mutants.py` names each
survivor's change by kind and settles those a rule covers; `scripts/mutant_tests.py` runs tests
against named mutants. The whole run and its triage are recorded in
[runs/mutation.md](runs/mutation.md): of 42,613 mutants 36,691 were killed (86.1%) and 5,886
survived, and of those 1,626 are settled by a rule (407 of them wording, left: Decisions,
2026-12-25), 44 are killed by the suite in a process of their own, 24 were read one by one (21
killed by 9 tests, 2 left, 1 equivalent) and 4,192 are left to read. Deferred 2026-12-02: at the
24's rate, about 100 an hour with their tests, the 4,192 are about 40 hours, not worth that time
now; the scripts, the 9 tests and the record stay. Left: the modules by their survivors
(`fix.index.modules` 144, `fix.index.stubs.signatures` 131, `cli.lsp.connection` 124, `witness` 114
first), each survivor killed, or recorded in
[mutation-11-29-2026-1154-read.txt](runs/mutation-11-29-2026-1154-read.txt) as equivalent or left
with its reason. Item 15 reruns under mutmut the survivors a test was written for; what mutmut
can't reach is done ([COMPLETED.md](COMPLETED.md#project)). Done when a full run's survivors are
each killed or recorded as equivalent. About 40 hours; coverage unchanged.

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

### Ongoing

#### 12. Revisit the disabled rules

The [disabled rules](CONTRIBUTING.md#disabled-rules), as tools change (last checked 2026-12-27;
basedpyright's allowance of fastjsonschema as untyped was turned off 2026-12-21, 2.22.3's
`validate` annotated; basedpyright 1.40.3, the one release since, fixes its VS Code language
server and announces maintenance mode, touching no rule; none else to turn on: zizmor's
`self-repository` still waits on actionlint, whose newest is still 1.7.12, rejecting `$/`, and on
Scorecard reading `$/` as a third-party action; scorecard-action v2.6.0 and zizmor 1.33.1, the
repo's, are still the newest (`gh release list`);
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
  2026-12-21: the exhausted union built, as the nearest public ancestor its standard-library
  classes share; pint's stands, a checker's limit, and sqlalchemy's two are exposure (9; 50, done).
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
  4,192 survivors now; its wording survivors decided 2026-12-25, below (6).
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
- 2026-12-25: where several classes have what's read of a parameter, `reads` takes the one every
  other is under, across files: a class over the tests' subclasses of it, and a base over the
  library's, which may be wider than the value; none where no one of them is above the rest,
  which no rule parts (65, done).
- 2026-12-25: a guess resting on a parameter typed by its callers, its reads or its name lists that
  kind among its own, so `--likely` writes none of them: the parameter guesses no likely set
  holds. A fixture's isn't carried, nor any other guess a name rests on, the sets having been
  measured so: carrying every one would move 2,249 of pandas's 27,174 likely fixes out, every
  parameter's 896, these three 101 (65).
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
- 2026-12-26: `agreed+checker` is back in the likely sets, having passed the three bars on
  `mega-12-25-2026-2245` with exposure counted apart: 0.07 blamed in each 100 checked (10, done).
- 2026-12-26: by the same run, `method+reads`, `constructor+reads`, `reads+returned` and
  `documented+reads+returned` join the likely sets, each passing the three bars; `reads` alone,
  the parameter's own annotation, stays out. `loop+method` (95.0% held of 20 told) leaves;
  `attribute+unpack` (17 told, all held) stays, short of the count told alone.
- 2026-12-27: an annotation naming a builtin its module imports from another (`str` or `bytes`
  through requests's `compat`) isn't refused: right on Python 3, none blamed for an error, and
  refusing it would withdraw 52 fixes on `super-mypy-12-24-2026-2236`'s 17 corpora (pip's
  vendored requests 39, requests 13), 115 with any builtin class's name
  (`scripts/scratch/imported_builtins.py`) (58g).
- 2026-12-27: no traced fix is refused for an import that closes a cycle: pint's
  `quantity: Quantity`, right by the run, is mypy's limit, and how many right fixes a refusal
  would withdraw isn't counted; 5 of about 3,200 traced fixes bring a type error (9, done).
- 2026-12-27: with basedpyright in maintenance mode, the tables read `typeshed-client`'s stubs and
  a tracked record of typeshed's stub sets (66, done). basedpyright stays at 1.40.x as the
  project's checker, `--verifytypes` and a hint source until Python 3.15 is supported, and leaves
  the hint sources when it breaks.

## Done

In [COMPLETED.md](COMPLETED.md), what was built and measured, and [CHANGELOG.md](CHANGELOG.md), by
release.
