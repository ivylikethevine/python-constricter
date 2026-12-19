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
([basic-corpora.md](runs/basic-corpora.md)); a mega run of all 55 74 to 102 minutes, the longest
with every suite's released tests run again; `mega-fixes` (`tests/corpus/runs/mega-fixes.toml`, the
fix steps and type checks alone against the latest mega run's records,
`scripts/run_fixes_diff.py`) 12 to 14 minutes, measuring none of the bars; an `alt-fresh` run of the
8 alt corpora about 7. A new item takes 35.

## Where it stands

- Verified by CI on each pull request to `main`: the test matrix's Python 3.11 to 3.14, 3.14t and
  PyPy 3.11 on Linux, 3.11 to 3.14 on macOS and Windows, the compiled builds on 3.11 and 3.14 on
  each, and the corpus and profile jobs; CodeQL and Security beside it. What the corpus finds and
  fixes, by the mega runs, read into items 2 and 10 and recorded in [RUNS.md](RUNS.md).
- Not done or not run: the mutation run's triage (6, on hold: of 5,886 survivors 1,626 settled by a
  rule, 44 killed by the suite in fresh processes, 24 read with 21 killed, 4,192 left, about 40
  hours), which the rerun of named mutants waits on (15, built); a corpus run over the runner's use counting since it moved to `tests/corpus/scopes.py` (its tests
  patch the control groups; a real scope starts only outside the sandbox). Locally, the unit suite
  on Python 3.11 fails 8 `distutils` cases of `test_every_table_function_exists` in that venv, and
  the 3.14t and PyPy venvs lack `filelock` from the `test` group, so `tests/corpus` and
  `tests/scripts` don't import there; CI installs it.
- Open questions, not looked into: the 41 a second pass still fixes after the hints on
  `mega-11-27-2026-1715` (the standard library's 4, 6 and 9, celery's 6, dask's 5 after
  basedpyright's where they were after pyrefly's), and twisted's 12 of `mega-11-16-2026-1443`;
  that run's matplotlib hinted steps' 99, 98 and 33 fewer fixes; nibabel's union step failing 2
  tests where it failed 1; whether a step whose hints were read from the store should count as
  measured (pip's `infer-basedpyright` held 4.1 GB given 0.64 on `mega-11-11-2026-1113`, which
  took 95 minutes for 80); item 6's wording survivors (and the guard's and the trace's 16 `--help`
  texts), a snapshot test of `--help` and of the reasons, or left.

## Order of work

- 23, by the next mega run's reading of its sets with 34 built; 31, a decision first.
- 32 and 33: the commonest causes of a `member` call with no fix.
- 16, before the next mutation run.
- 10: agreement read again on each mega run (0.105 blamed for under 0.1 on `mega-12-16-2026-2258`,
  as on the three runs before); with nothing changed that reaches it, a run reads the same 13
  unless one of them is fixed. 2: confirmed by a mega run where sqlalchemy's four fail, which turns
  on their order alone; they passed on the last seven runs (six mega, one super). Both wait on the
  next mega run, a quarter hour each to read.
- 8, by 8a: speed, last by this file's rule; the order holds about 7s of the first round.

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
record them under, which a test holds to `mega-11-16-2026-1443`'s record. Built 2026-12-17, the
half that was missing: the catalog's tests were named from the released runs and the other fixed
steps' (`suite_steps.told`), never the union's, which isn't among them, so four failing after the
union alone were still listed as new; the union's own failures are now named too (a test with a
failure no other run has). Done when a mega run where they fail lists them apart, not as new (they
passed on the seven runs from `mega-11-17-2026-1924`, `super-11-28-2026-1231` among them, so it's
still to see). A quarter hour to read the run that shows it; coverage unchanged.

#### 34. A name read after branches that bind it to different types

`if flag: value = "a"`, `else: value = 1`, then `other = value` was offered `other: int`, a likely
`copy` guess, and a function returning such a name was typed by its last arm the same way: two of
item 23's four sets fell short by it on `mega-12-16-2026-2258` (pandas's `gen_obj`, optuna's
`param`). Built: past an `if`, a `try` or a `match`, a name the arms type anew is untyped where two
arms that reach past it leave it different types (`scoping._visit`), with a test of each statement
and of agreeing arms. pydantic's 1,616 fixes are the same (`scripts/scratch/fix_diff.py`, one
worker on 16CPU/60GB); in the two files behind item 23, pandas's five `gen_obj` bindings and
optuna's `params` have no fix now. Done when a mega run reads item 23's sets again. A quarter hour
to read that run; coverage down by the wrong guesses withdrawn, not counted beyond those.

### Small: under 4 hours

#### 23. The likely sets short of a bar

Read again on `mega-12-16-2026-2258` (`scripts/guess_report.py --from FOLDER --likely`), 16 sets
joined `LIKELY` ([COMPLETED.md](COMPLETED.md#--fix)), and four already in it fall short of a bar
there: `constructor+returned` (358 guesses, 93.2% of 118 told held) and `comprehension+constructor`
(38, 87.1% of 31) of the share, `copy+loop` (368, 0.40 blamed per 100 checked) and `copy+filled`
(285, 0.56) of the blamed one. LIKELY.md lets a set leave by a listing alone, which takes these
1,049 guesses out of `--likely`. Read (`--differ KIND`, `--blamed KIND`), the four fall short by
causes no set's own:

- `constructor+returned`: 7 of its 8 differed are one pandas test helper, `gen_obj(klass, index)`
  (`tests/indexing/test_floats.py`), whose `obj` is a `Series` in an `if` and a `DataFrame` in its
  `else`, then returned: typed by the `else` alone, item 34. Without it, 110 of 111 held.
- `copy+filled`: its one blamed is optuna's `params = {}` (`_transform.py`), filled with a `param`
  bound in an `if` and its `else` to different types and typed by the `else`'s, item 34 again.
- `comprehension+constructor`: its 4 differed are one pandas test's `Timestamp`s that are `NaT`,
  `constructor`'s known miss (LIKELY.md); 31 told in all.
- `copy+loop`: its one blamed is rich's `for renderable in renderables:` (`console.py`), the list
  bound again by each render hook (`renderables = hook.process_renderables(renderables)`). One
  error fails the bar where fewer than 1,000 are checked: it has 248.

To decide: keep the four until a mega run reads them again with item 34 built, or drop them now.
Done when each is kept or dropped and [LIKELY.md](LIKELY.md) says so. About an hour; coverage at
`--likely` down by about 0.2% of the mega run's bindings if all four leave.

#### 31. `--likely` from the pre-commit hook and the config

A plain `--fix` types 35.2% of the mega run's bindings, `--likely` 46.2%, `--fix --unsafe-fixes`
51.2% and `--max-fix` up to 59.4% (`mega-12-16-2026-2258`), but `.pre-commit-hooks.yaml`'s
`constricter-fix` runs `--fix` alone and `[tool.constricter]` has no key for the guesses a fix
applies, so a user who doesn't pass the flag gets the certain fixes alone. To decide first, since it
changes what an existing setup writes: a `fix-guesses = "likely"` key (and a `constricter-fix-likely`
hook beside the one there), or the likely guesses by default. Done when the chosen form is built,
documented in the README's options table and tested. About 2 hours; coverage for users who take it
up 11 points of the mega run's bindings, none on the corpus runs, which pass the flags.

### Medium: 4 to 8 hours

#### 25. An installed generic class written bare, by a hint and by LVA005

`--fix`'s own inference never writes an installed generic class without its arguments (`np.ndarray`,
[FIXES.md](FIXES.md)), but `hinted._way` offers any class outside the standard library written bare,
and LVA005's `vague_parts` counts a bare generic only among `GENERICS`, so neither sees the `Any`
it holds. On `mega-12-16-2026-2258`'s union step the checkers' hints write `np.ndarray` 2,206 times
(and `DataFrame`, `Series`, which pandas-stubs makes generic, more). How: read whether an installed
class is generic from its stub (`stubs/signatures.py` reads the type parameters already), and hold
hints and LVA005 to it; then either refuse a bare one in a hint, or let `--fix` write the class with
`Any` arguments where `vague` allows one (`npt.NDArray[Any]` at 0). To decide first: which. Done
when a hint and an own fix write an installed generic class the same way, and LVA005 reports a bare
one in a user's annotation. About 6 hours; coverage down by up to 2,206 hinted fixes if refused, up
by what item 24 gives if written with `Any`.

#### 28. Corpora of application code

The 55 corpora are libraries and frameworks with their tests. An application's code differs: its
signatures are annotated more often, it calls an ORM or a framework where a library defines one,
and its notebooks and scripts bind most of their names at module level. How: two or three
applications in `tests/corpus/corpora.toml`, open-source and licence-checked, run with the alt set
first (`runs/alt.toml`): a Django one, a FastAPI one on SQLAlchemy 2.0, and one mostly notebooks;
their census then sizes items 29 and 30. Done when an alt run reports them and their census is
recorded in [RUNS.md](RUNS.md). About 6 hours, their suites apart; coverage unchanged, its measure
of users' code new.

#### 30. The stub packages that would type a user's calls, named

typeshed's third-party stubs are read only where basedpyright is installed on the same path
([FIXES.md](FIXES.md)), so a user with constricter alone gets none, and an untyped import
(`yaml.safe_load`, `dateutil.parser.parse`) gives no fix with no word of why. How: `--statistics`
(and `--show-fixes`) names each untyped installed package a typeshed stub set, or a known
`-stubs` package (`pandas-stubs`, `scipy-stubs`), covers, with the calls into it left without a fix:
`types-PyYAML: 14`. The list of distributions is a small table generated with the standard
library's, no runtime dependency. Done when a check of a file importing an untyped package with a
stub set names the package and its count, tested. About 4 hours; coverage unchanged by itself, up
on users' code by what they install.

#### 32. A method on a base in a third file

A class another checked file defines is followed to the bases its own file defines and no further
([FIXES.md](FIXES.md)), so `df.copy()` in a test, `DataFrame` in `frame.py` and `copy` declared
`-> Self` on `NDFrame` in `generic.py`, has no fix, nor has a base's `-> int` there. On pandas 3.0.6
and xarray 2026.09.0, each checked alone, it is the commonest cause of a `member` call with no fix:
2,376 of pandas's 4,898 and 414 of xarray's 976 ([COMPLETED.md](COMPLETED.md#corpus),
`scripts/scratch/member_causes.py`). How: the index carries each class's bases through the checked
files, so a method or attribute is looked up along the whole line, each base's file's own classes
and then its imports', as the method resolution order goes, a class defined twice or out of sight
still ending it. Certain where the return is declared, a `Self` the receiver's class. Done when a
three-file test types both, and pandas's and xarray's counts are taken again with the script. About
6 hours; coverage up to 0.5% of the mega run's bindings, certain fixes, a guess.

#### 33. A typed decorator that passes the function through

A method under a decorator other than `staticmethod`, `classmethod`, `property`, `final` or
`override` has no type for its calls, though pandas's and xarray's commonest are typed to return
the function they're given: `deprecate_nonkeyword_arguments(...) -> Callable[[F], F]`, `Appender`
and `Substitution`, whose `__call__(self, func: F) -> F`. 761 of pandas's 4,898 `member` calls with
no fix and 120 of xarray's 976 ([COMPLETED.md](COMPLETED.md#corpus)). How: a decorator a checked
file or an installed package declares as taking a callable of a type variable and returning that
variable (a function, a factory's return, a class's `__call__`) is read through, as `final` is.
Done when a test types a call through each of the three forms. About 4 hours; coverage up to 0.2%
of the mega run's bindings, a guess.

#### 16. Mutation runs and kills held to the run's own processes

A signal that reaches a process the run did not start can stop any process of the user's, and
mutated code can send one: a mutant may turn a kill's target into -1 or 0, every process of the
user or the caller's group. Found by a search of every tracked file for `kill`, `killpg`,
`start_new_session` and the mutation tools:

- `scripts/mutation.py` runs mutmut, and `scripts/mutant_tests.py` and
  `scripts/scratch/flat_mutants.py` pytest once a mutant, on the machine itself, so each mutant,
  `constricter/cli/lsp/guard.py`'s `kill` among them, runs with every process of the user's in
  reach. Each is to run inside a PID and network namespace of its own (`bwrap --unshare-pid
--unshare-net --die-with-parent`, or `unshare --pid --net --fork --mount-proc`), and before a
  run the mutants of process, deletion and network code are listed and excluded or confirmed
  contained.
- `guard.kill` sends SIGKILL to `server.pid`'s group with no refusal of a target of 1 or below.
- `tests/cli/lsp/test_hints.py`'s `test_a_guard_that_wont_exit_is_killed` sends SIGTERM to a
  number read from the fake server's pid file, unchecked.

`connection.py`'s `process.kill()` and `flat_mutants.py`'s `killpg` of its own new session reach
only the run's own. Done when the three runs above start inside their namespace, `guard.kill`
refuses a target of 1 or below with a test feeding it -1, 0 and 1, and the test checks the pid
file's number is its fake server before the signal.

#### 8. A parallel check, past its longest chain

With every CPU the standard library checks in 18.5s and in 68.7s in one process, 43.2s in two, 28.7s
in four and 19.0s in eight; pandas in 17.5s and 81.8s, 48.1s, 30.3s and 20.0s (2026-12-17,
16CPU/60GB, best of two, `scripts/scratch/parallel_timings.py`): 1.4 to 1.6 times its timings of
2026-10-27, so about 15s of each doesn't shorten with more. Where the standard library's 18.4s go
with every CPU (`scripts/scratch/parallel_timeline.py`): the index 1.4s, the main process between
phases 0.8s, the first round 11.3s, the second 2.2s and the third 1.3s. In the first, the workers
are busy 48% of the time, none more than 6.3s, and none at all for 0.7s: it waits on the order. Its
longest chain is 8.2s, and laid out on 16 workers the round takes 9.7s
(`scripts/scratch/critical_path.py`, each file's time in one process); 4.2s of the chain is one
component of 32 test files (`_test_multiprocessing.py`, `test_bytes.py`) that the edges by a
method's name join. Without those edges the chain is 1.1s and the round 2.9s on 16 workers, 40.0s
in one process where it's 46.4s with them, but the findings differ (11 files' on 2026-10-27). So
the order holds about 7s of the round now, where it held 2s then. What follows predates that,
measured when about 10s didn't shorten (13.5s with every CPU, 47.6s in one process). It isn't the main process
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
the class and method.
About 8 hours; coverage unchanged.

#### 8a. The order without the edges by a method's name, checked again where they mattered

Item 8's way to the 9s bar: the edges by a method's name alone (`loose.needs`) hold about 7s of the
standard library's first round with every CPU, and dropped they change findings. How: a check's
results name, for each call left without a fix, the class and method it waited on (`waited`, built:
`DataFrame.copy` for `member`, the method alone for `receiver`); the order drops those edges; once
it's done, the files with such a binding whose method a later file's check typed are checked again,
and those reading what that changed. Done when the standard library checks in under 9s with every CPU on 16CPU/60GB, its
findings, pydantic's and pandas's the same (`scripts/scratch/equivalence.py`, every CPU). Without
the edges the first round lays out at 2.9s on 16 workers, from 9.7s
(`scripts/scratch/critical_path.py`); the rest of the run, about 6s, stays. About 6 hours;
coverage unchanged.

### Measurement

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

The bars are 20 told, over 95% held and under 0.1 blamed per 100 checked: 12 blamed would pass.
The 13 on `mega-12-06-2026-1527` are on 10 corpora: pandas 3 (`creso_infer: int` in two tests,
`year: int`), litestar 2, and one each on sqlalchemy, hypercorn, urllib3, strawberry-graphql,
sphinx, altair, nibabel (`mode`) and narwhals (`_how`). The last two are a checker's `str` hint where
the value is one of some string `Literal`s; refusing that kind was measured and not built
(2026-11-18: it withdraws 65 to 183 fixes for those 2 errors). How: agreement read again on each
mega run (`mega-fixes.toml` asks no checker, so only a mega run reads it); the other 11 read for a
cause no fix of its own, as narwhals' five were. Done when a mega run passes all three bars, and
`agreed+checker` goes back into `offences.LIKELY`. A quarter hour a run; coverage unchanged.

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

### To measure, some time

#### 24. An overloaded library call with an argument of no known type

On `mega-12-16-2026-2258`'s census, 14,773 calls into numpy, pandas, xarray, dask and scipy have no
fix (9,268 of them `imported`): `np.array` 1,909, `np.arange` 248, `np.asarray` 224, `np.zeros` 218,
and `np.array([4, 6, 5])` among them, since a `list[int]` is no `_ArrayLike` of a numpy scalar and
the overload it falls to returns `NDArray[Any]`. The checkers' hints type about 1,600 of the numpy
calls in the suites, and `pd.concat`, `pd.read_excel` and `xr.concat`'s, by picking an overload.
How: the overloads the known arguments leave, where an unknown one could match several; where they
agree on the returned class, that class, with `Any` for the arguments they differ in, written as
item 25 decides. Measure first, the fixes and the new errors on pandas, xarray and dask, a guess's
tier. Done when measured and built or declined. About 10 hours; coverage up to 0.3% of the mega
run's bindings, a guess.

#### 27. A callee's return by each call's arguments

pyright types a call of a function with unannotated parameters by its `return`s read again with the
call's arguments' types; `--fix` reads them once, unbound, and `echoed` (a method returning a
parameter as given) is the only such case it takes (71 bindings on the mega corpora). Of the
`self.method()` bindings with no fix, 1,779 return a parameter or a local with no fix
([COMPLETED.md](COMPLETED.md#corpus)), and the checker-only hints of reason `member`, `receiver`
and `untyped` on `mega-12-16-2026-2258`'s union step are about 8,700. How: a call whose callee's
`return`s rest on its parameters reads them again with the arguments' types bound, one level deep,
as a guess. Measure first on pydantic and pandas against the checkers' hints: the fixes, the new
errors. Done when measured and built or declined. About 12 hours; coverage unknown until measured.

#### 29. Framework conventions in application code

Waits on item 28. Measured on Django's own test apps, django-stubs types 1,024 bindings through a
checker's hints ([COMPLETED.md](COMPLETED.md#corpus)), none without one. Two conventions to
measure on item 28's applications: Django's managers, on a class whose bases reach
`django.db.models.Model` (`Book.objects.get()` and `create()` a `Book`, `first()` a `Book | None`,
`filter()` a `QuerySet[Book]`), and SQLAlchemy 2.0's `Mapped[T]` attributes read on an instance as
`T` (an installed descriptor's `__get__`; a checked file's alone is read now,
[FIXES.md](FIXES.md)). Done when each is measured on those applications and built or declined.
About 8 hours; coverage unknown until item 28's census.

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

The [disabled rules](CONTRIBUTING.md#disabled-rules), as tools change (last checked 2026-12-16,
none to turn on: zizmor's `self-repository` still waits on actionlint, whose newest is still
1.7.12, rejecting `$/`, and on Scorecard reading `$/` as a third-party action; scorecard-action
v2.6.0 and zizmor 1.33.1, the repo's, are still the newest; harden-runner's block policy is proven
in `build.yml`'s wheels, and the weekly link check stays on `audit`, its links going anywhere;
astroid 4.4.1, the newest, ships no `py.typed` (its wheel's file list), the repo locked to 4.3.4;
fastjsonschema 2.22.3, still the newest, ships one, locked, so mypy reads it, while basedpyright
still allows it as untyped, `validate`'s parameters being unannotated; the ruff pairs, `S101` in
the tests, pylint's three records and the typos exclusions hold by their nature). About an hour a
pass.

## Decisions

- `typeguard` only as an optional extra for `--check`: the package has no dependency (5, done).
- Weighed and left for a check's peak: `msgspec` or `orjson` for the pickled index, more
  `__slots__`, `sys.intern` of the annotations' text (7, done).
- 2026-12-17: the index keeps no tree for the check, which parses each file again (5s of the
  standard library's 69 in one process) for 0.5 GiB of its peak; the resume is kept (7, done).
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
