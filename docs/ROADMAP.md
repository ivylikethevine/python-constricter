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
run of the 6 applications about 6, `alt-apps-extended` of the other 6 about 22. A new item takes 61.

## Where it stands

- Verified by CI on each pull request to `main`: the test matrix's Python 3.11 to 3.14, 3.14t and
  PyPy 3.11 on Linux, 3.11 to 3.14 on macOS and Windows, the compiled builds on 3.11 and 3.14 on
  each, and the corpus and profile jobs; CodeQL and Security beside it. What the corpus finds and
  fixes, by the mega runs, read into items 2 and 10 and recorded in [RUNS.md](RUNS.md).
- Not done or not run: the mutation run's triage (6, on hold: of 5,886 survivors 1,626 settled by a
  rule, 44 killed by the suite in fresh processes, 24 read with 21 killed, 4,192 left, about 40
  hours), which the rerun of named mutants waits on (15, built). Locally, the unit suite on Python
  3.11 fails 8 `distutils` cases of `test_every_table_function_exists` in that venv, and the 3.14t
  and PyPy venvs lack `filelock` from the `test` group, so `tests/corpus` and `tests/scripts` don't
  import there; CI installs it.
- Open questions: which bindings a second pass still fixes after one checker's hints (a few on the
  standard library, pip, celery and yt-dlp; none after the union's), which needs a hinted step and
  a second pass run again; whether a step whose hints were all read from the store counts as
  measured, such a step starting no server, so that its peak is the check's alone (proposed: kept
  out of the fit); item 6's wording survivors (and the guard's and the trace's 16 `--help` texts),
  a snapshot test of `--help` and of the reasons, or left (with item 6, deferred). The questions
  answered since are in [COMPLETED.md](COMPLETED.md#corpus).

## Order of work

- 59 first: `main`'s CI run again, its macOS 3.14 compiled leg lost to runner capacity.
- The next mega run reads 2 and 10 again, a quarter hour each, and what's built since
  `mega-12-22-2026-1225`: 49's hints naming a class by another's name (numpy's `bool`, a name the
  file binds itself, a union's member shown twice), 49b's properties, a base's in another checked
  file among them, and 57's lookups past another file's builtin base.
- To decide: 44's two refusals, 48's exposure question, which 46's 16 errors turn out to be,
  closing 46 and 53, 57's `reads`, and whether a step whose hints were all read from the store
  counts as measured (Where it stands).
- 58: to decide, what each subitem proposes (none of them anything to build), and what 58g's
  `--infer-with mypy` leaves: the other bindings, `--max-fix`, a corpus step.
- 56 waits on `filled` being worked on; 8, speed, last by this file's rule.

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
new; they passed on the eleven mega and super runs since the catalog entry (`mega-12-22-2026-1225`:
29,521 passed after the union's step, none failed). A quarter hour to read
the run that shows it; coverage unchanged.

#### 44. An untyped package's function returning the class it's passed

`django_dynamic_fixture.get(Model, ...)` was the top unfixed imported call on
`mega-12-19-2026-1958` (readthedocs' 973, and `new` 9). The package has no `py.typed`, and declares
`get(model: Type[INSTANCE_TYPE], ...) -> INSTANCE_TYPE`, which a typed package's call binds
(`get(Project)` a `Project`); an untyped package's signatures weren't read. Built
(`installed.as_untyped`, `ReadSignature.guessed`): a function of one signature returning the class
a `type[T]` parameter takes keeps its signature and its module's type variables, and a call
matched by it is a guess (`declared`, as its other annotations are). readthedocs checked alone in
one process with `--unsafe-fixes`: 980 such fixes (`get` 758, `fixture.get` 214, `new` 8), none
calling for several instances (`n=`, where the package returns a list). On `mega-12-21-2026-1347`
none of them: readthedocs has no suite there (`alone`), so it's checked without its environment and
django-dynamic-fixture isn't installed; the other 198 `declared` guesses on the union step (xarray
119, dask 70) had no error blamed, 7 checked, 15 told, all held. Its sdist now `requires` its pinned
test requirements (`corpora.toml`): on `alt-12-21-2026-1812` 891 of its `get(Model, ...)` calls are
fixed, one left. But readthedocs has no suite, so no run type-checks or traces it, and no guess of
its is held to a bar; the bars need its checks and tests, which its suite gave (its tests past a
run's 900 seconds on 2 workers). Checked once instead (`scripts/scratch/declared_errors.py`):
basedpyright, standard mode, in its environment, on a copy fixed with `--unsafe-fixes` without
`declared` and on one with it (1,032 `declared` fixes): 28 new errors, none gone. 21 are one
pattern in `rtd_tests/tests/test_api.py`: `build = get(Build, ...)`, then `build = resp.data` and
`build["state"]`, a name bound again to a value of no known type and read as another; every kind
annotates so (a certain `call` fix too, probed), `declared` met it first. 7 are Django read without
django-stubs: a model's reverse relation (`remote_repository_relations`), a `ForeignKey`'s
attribute (`organization.slug`), a form's members, once the model or its argument is typed. Short
of the bars (under 0.1 blamed per 100). On `mega-12-22-2026-1225`, the first mega run with its
requirements installed, its unsafe step makes 1,032 `declared` fixes (3,475 fixes to 4,606), still
held to no bar. Left, each a proposal: refuse a name the function binds
again to a value of no known type and reads after (every kind; measured first: item 46's cause, its
hinted check designed there), or a Django model's class from an untyped Django. A quarter hour to
read once decided; coverage up by the 891.

### Small: under 4 hours

#### 59. A macOS leg no runner took, cancelled at 20 minutes

On `main`, CI's macOS 3.14 compiled leg was cancelled 20 minutes after it was queued, where the
other compiled legs take 4 to 7 minutes: no runner took it. It ran no step, so its 30-minute timeout
never counted, and its check run says "The job was not acquired by Runner of type hosted even after
multiple attempts", beside GitHub's notice of capacity constraints on macOS arm64 runners. Three of
that run's four macOS test legs waited 10 to 12 minutes for a runner, and the pull request's run
before it lost its macOS 3.12 test leg the same way. Nothing in the workflow cancels it (the run's
concurrency group had no newer run); `Build` and `Tested` are skipped behind a cancelled leg, so
the run fails. Left: the run's failed jobs run again. Done when the leg passes on `main` in the
other legs' time; if legs are lost again, counted here before anything is built for it. Minutes;
coverage unchanged.

### Medium: 4 to 8 hours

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
edges.

The late order, tried twice more and dropped (8a): those edges dropped, each file calling a method
by its name alone checked again once the order was done, where what it imports returns anew, then
the files reading what that changed, up to three rounds. Rechecking only the files whose `member`
call waited on a method now typed (`waited`) missed what such a method types without a call of its
own (asyncio's `polling`, idlelib's `bracketing`). The first round laid out at 2.9s on 16 workers,
from 9.7s, the late rounds not in it (`critical_path.py`); the outputs the standard library's and
pydantic's the same, pandas's more fixes (376 at first, 144 with resumes), all guesses, where the
order's cycles of its files stop after three rounds before they settle. With every CPU, best of two
on 16CPU/60GB (`parallel_timings.py`): rechecking whole files, the standard library 21.4s against
18.7s and pandas 38.1s against 19.8s (2026-12-19); resuming the rechecks, 18.5s against 19.0s and
30.2s against 19.9s, peaks 0.8 to 1 GiB higher (2026-12-21). Kept from it: a cycle's file checked
again resumes its last check (`checker._resumed`) where only what other files' functions return is
new, its outputs the same as starting over, byte for byte, on the standard library and pandas
(`scripts/scratch/resumes.py`), and with every CPU (`equivalence.py`).

Built: a file's first check by whichever worker is free. Each file was shared out to a worker
before the round, and a worker answered for a whole batch at once, so a file that could start
waited for its own worker while others had nothing, and what waited on it for the batch's last
file: in the first round no worker was busy more than 7.5s of 12.9. Now a file no worker has
checked goes to the first free one, alone, those the longest chain of components waits on first (by
bytes, `schedule._Pooled.urgency`); it's that worker's from then on (`Workers.owners`), which keeps
its check for a resume. The standard library, 16 workers forked in a sandbox on 16CPU/60GB
(`parallel_timeline.py --fork`, which reads slower than a fork server outside one): 22.6s to 18.2s
and 18.3s, the first round 12.9s to 9.6s, its workers busy 75% of it from 47%; the outputs the
same, byte for byte, on the standard library, pydantic (with `--unsafe-fixes` too) and pandas
(`equivalence.py --fork`). Not timed outside a sandbox, nor on pandas: time both again first.
Where the 18.2s go: the index 1.8s, the main process 1.2s before the index settles and 0.5s
planning the order, the first round 9.1s, the two rounds after it 2.5s and 1.5s with the workers
busy under 40% (every file asked again of its own worker, in the order), and 1.6s between and
after them. Left: another way under the bar, which the first round alone is over. About 8 hours;
coverage unchanged.

### Measurement

Root causes left behind a refusal or a guess kept out of `--likely`: each item finds the cause from
the blamed errors and the code, then fixes it, or records why it can't be.

#### 46. A name bound again to a value of no known type, its later uses unchecked

A first binding's fix is a guess (`rebound`) where a later binding's type isn't known, and a checker
holds every later use to the annotation. `late.rebinds` refuses it by pattern: a call on the name
itself, an operator, an empty display, another arm, a loop's target past the loop, and (2026-12-21)
a subscript the fix's class can't take (`rebound.misread`: readthedocs' 21 errors). An attribute the
class lacks (`build = resp.data`, then `build.items()`), a call or an iteration still pass. How:
check each use after such a binding against the fix's members where the index knows them
(`crossed.member_names`, the tables' classes), and refuse where one isn't; measure what that
withdraws, and what `rebound`'s blamed guesses (4 on `mega-12-21-2026-1347`) were. The subscript
check refuses only where the class's members are known and lack `__getitem__` (a first one, by a
list of builtin names, withdrew 156 right guesses on pandas, `DataFrame` 66 among them); readthedocs'
`declared` errors 28 to 7, 4 fixes withdrawn. A subscript in the binding's own value reads the
value before (`obj = obj["A"]`), and isn't counted. Two right guesses withdrawn still, one each on
the standard library and pandas against HEAD: `test_enum.py`'s `enumdict = EnumDict()` and
`tests/indexes/datetimes/test_indexing.py`'s `index = date_range(...)`. A class's known members are
what its body and its own module's bases bind (`crossed.member_names`), so a `__getitem__` from
`dict` or from `Index` in another file isn't among them; the full check needs each class's members
through every base it has, out of sight ones counted as having anything: built under item 57. Found since, on `mega-12-21-2026-1347`'s 197 blamed
errors: 38 are `[assignment]`, most a later binding mypy types and `--fix` doesn't (beets' `cur:
str` later a `bytes`, httpx's `item: str` later a tuple, rich's `Table` later a `ConsoleRenderable`):
the cause is a later value's type `--fix` misses, of which a use after it is one symptom. Counted
since (`types-infer-union.json`, an `[assignment]` error after the fix's line): 17 on the union step
are a later binding of another type the hints alone could have said (httpx's `item`, rich's
`renderable`, `end_section`, `streams` and `compiled`, healthchecks' `v` twice, sqlalchemy's
`token` and `dialect_options`, websockets' `valid_credentials`, litestar 2, pandas's `concatenated`
and `key`, strawberry's `field_type`, mypy's `else_type`, urllib3's `left_chunk`); the rest of the
38 are item 48's `text`, numpy's `bool` and 49a's name clash. Probed (`scripts/scratch/raw_hints.py`
on a name bound to an `int` and then a `str`): basedpyright hints each binding apart (`: int`, then
`: str`), so where hints are asked, every later binding has its checker's type. Found reading the
code: a later binding of no known type already takes its checker's hint as its guess, where the
hint is a fix `--fix` would write (`assign`'s `_unvalued`, a loop's or an unpacking's target); a
hint it takes as no fix (vague, too deep: httpx's tuple) left the binding unknown, and the first
fix a `rebound` guess. Built: such a later hint, whatever `--fix` makes of it, takes the first
fix where it's another type (`late._hinted_misfit`; `Unknown` and `Any` say nothing). On
`mega-12-22-2026-1225`, the first run with it, 16 of the 17 are still there (mypy's `else_type`
alone gone; the union step's `[assignment]` errors 41 to 37), and read from the sources they were
never later bindings: the count set a fix's line in the file before the fixes against an error's
line after them, which the imports and declarations written above move down. Each of the 16 is
one binding whose value mypy types wider than the fix: a checker's hint (rich's `end_section =
row and row.end_section`, hinted `bool | None`, a `Row | bool | None` to mypy; its `streams`, one
platform's arm of a conditional; websockets' `check_credentials(...)`, an `Awaitable[bool] | bool`;
urllib3's `left_chunk`, sqlalchemy's `token` and its `dialect_options`, a `dict[str, str]` filled
with more, rich's `compiled`, pandas's `concatenated`, litestar's 2, strawberry's
`field_type`) or `--fix`'s own guess for a loop's target (httpx's `item`, rich's `renderable`,
healthchecks' `v` twice, pandas's `key`). That is item 48's exposure and item 10's disagreement
between checkers, not this item's: nothing more to build here. Proposed to close, the hinted check
kept: to decide.

#### 48. The guess kinds far over the blamed bar

On `mega-12-21-2026-1347`'s union step, per 100 checked: `reads` 3.45, `text` 2.50, `returned`
1.45, `optional` 1.38, `comprehension` 0.71, `unpack` 0.62, `loop` 0.55, `joined` 0.56, `checker`
0.45; the bar is under 0.1. Each stays out of `--likely`, and no item reads why. Found since, of
the 197 blamed errors (by rule: `[arg-type]` 47, `[assignment]` 38, `[attr-defined]` 14, `[index]`
11, `[return-value]` 10): most are exposure, a right annotation whose value now meets a signature
the code broke under `Any` (healthchecks' `delete_objs: list[DeleteObject]` passing a `str | None`
where `str` is declared, mealie's `UUID | None` as a dict's key, pandas's `frozenset[str]` for a
`set[str]`). Each kind's own: `returned` 5 of its 13 streamlink's `session.http.get(url, schema=...)`
typed `Response`, which returns the schema's value with `schema=` (a return its arguments decide,
the declined 27); `text` beets' `str` for a function taking `bytes` too; `reads` the one `echoed`
has (47). Causes, each kind's union-step errors read one by one (`types-infer-union.json`'s `new`):

- `text` (beets 5, and 1 in a `comprehension`): `cur = path` taken for a `str`, where beets' paths
  are `bytes` (`bytestring_path`, `syspath`): the guess's premise fails in such a project. Fixable:
  refuse `text` where the module calls the same function with an argument known to be `bytes`, or
  the value comes from a function declared to return `bytes`.
- `returned` (streamlink 7 of its 9, and 3 single hints on the same values): `session.http.get(...,
schema=...)` declared `Response`, returning the schema's value: a declared return its arguments
  override (the declined 27); the other 2 exposure (mealie's `str | None`, pandas's `NDFrameT`).
- A later binding of another type (`loop` and `joined`, 8; item 46's cause): httpx's `item: str`
  then a tuple, rich's `renderable: Table` then a `ConsoleRenderable`, healthchecks' `v` twice then
  an `object`, strawberry's `list[str]` then an `Iterable`, websockets' `bool` then an `Awaitable`.
- `optional`, `unpack`, `comprehension`'s other 2: exposure (pandas's `NDFrameT | Any` passed where
  `DataFrame` is declared, urllib3's `str | Literal[False] | None`, websockets' `bytes | None` as a
  key, healthchecks' `str | None` to `DeleteObject`).
- `checker` alone (58 errors), past the numpy comparisons (5, built in 49), a later binding of
  another type (about 8: rich 3, litestar 2, sqlalchemy, websockets, urllib3's `memoryview`) and
  exposure (about 20):
  a hint's bare class name the file binds to another class (marshmallow's `URL`, which the file
  aliases to its own `Url` field; strawberry's `ExecutionResult`, graphql's; langchain's
  `type[BaseModel] | type[BaseModel]`, pydantic's and pydantic.v1's, joined to one: 7, item 49a's
  cause); a hint naming what the module binds as a variable (urllib3's `SSLContext = None` before
  its `try:` import); a hint for a name another arm of `if TYPE_CHECKING:` binds by `class`
  (pydantic's `IPvAnyAddress: str`, 3); a class value hinted as an instance or an alias
  (`basestring = (str, bytes)` hinted `tuple[str, bytes]` in a module that rebinds `str`;
  uvicorn's `self.app(scope)` hinted the class's alias, 4; pandas's list of parser classes hinted
  a list of instances; nibabel's `MAX_FLOAT = sctypes[...][-1]`
  declared `TypeAlias`, not a type expression); a dotted name through a module that doesn't export
  it (pandas's `lib.ArrayLike`); streamlink's schema values (3, above).

Built: no `text` guess where another argument is typed by a type variable (beets' `path: AnyStr`,
which the guess ignored while it took the untyped `base` for a `str`; `overloads._variable`,
`Known.type_vars`); the name clash (49a); no hint naming what the module's top level binds to a
plain value, nor for a module-level name a `class` or `def` declares in another arm
(`hints._misbinds`, `doubts.top_level`); `TypeAlias` only for a value with no call, number or
`bytes` outside a `Literal` (`hints._type_expression`); no hint naming a type through a stub that
imports it without re-exporting it (`offers._unexported`, by `Declarations.unexported`: pyrefly's
`list[lib.ArrayLike]`, where pandas's `lib.pyi` has `from pandas._typing import ArrayLike`, 1
error), a stub's imports re-exported only `as` themselves or in its `__all__`; a typed package's
source modules are left, their imports re-exported to mypy unless it's told otherwise. On
`mega-12-22-2026-1225` the built ones' errors are gone: beets' 24 `text` errors, pydantic's
`IPvAnyAddress`, urllib3's `SSLContext`, nibabel's `MAX_FLOAT` and pandas's `lib.ArrayLike`; the
run's new type errors 1,033 to 968, the union step's 238 to 218. Per 100 checked there: `reads` 0
(28 checked), `text` 1.27 (1 of 79: beets' `new_paths: list[str]` from a comprehension, a
`list[bytes]` by the run), `returned` 1.45, `optional` 1.38, `comprehension` 0.73, `unpack` 0.63,
`loop` 0.55, `joined` 0.56, `checker` 0.41. Not built, and still there: a class value hinted as an
instance or an alias (uvicorn's `instance`, requests' `basestring`, pandas's `_py_parsers_only`).
Left: exposure, item 48's decision (the blamed bar counts both now). Done when the decision is
taken. Coverage of `--likely` up by what passes.

#### 49. Checkers agreeing on a type the project's own checker doesn't see

Item 10's `agreed+checker` fails the blamed bar on the same 24 errors two runs running; mealie's 10
are three patterns: a checker's `X | None` mypy then reports at each use, a generic pinned narrower
than a declared return (`PaginationBase[HouseholdOut]` for `PaginationBase[HouseholdSummary]`), a
model passed where a sibling is declared (`RecipeOut` for `RecipeDraft`). basedpyright, ty and
pyrefly agree on a precise type where mypy, mealie's checker, has `Any` (pydantic and FastAPI
generics). Found since, a second pattern: a numpy comparison hinted `bool`, which mypy sees as
`numpy.bool` (optuna's `maybe_prune = np.nanmin(a) + d < np.nanmin(b)` 2 errors, nibabel's
`mask_arr`, pandas's `clean`); `--fix`'s own `compare` kind takes only builtin operands, and a hint
isn't held to that. Built: a `bool` hint for a comparison of a value known to be no builtin's is
dropped (`inference.foreign_compared`, `hints._foreign_bool`), measured only on a mega run, whose
union step asks the checkers. Causes, read from the union step's new errors: mealie's 10 are one,
each value coming through `get_repositories(session)`, a checked function declaring no return,
which mypy reads as `Any` and basedpyright, ty and pyrefly infer from its body (`AllRepositories`):
the agreed type is one mealie's mypy never checked, and each error a mismatch it hid (a
`GroupPreferencesOut | None` read unguarded; `page_all(..., override=...)`, whose declared
`PaginationBase[Schema]` the override changes, as its docstring warns). hypercorn's 2 and
urllib3's 3 are one wrong type: the checker's hint names a class bare (`list[Event]`, h2's;
`HTTPResponse`, `http.client`'s) that the file binds to another class of that name
(`from ..events import Event`), and the fix writes the file's. The other 9: the numpy comparisons
(built) and exposure (litestar 2, pandas 4, sphinx, sqlalchemy, strawberry). The two fixes:

- **49a. A hint's class, as the checker's own edits say which it is** (hypercorn's and urllib3's 5,
  and 3 of the single hints item 48 found: marshmallow's `URL`, strawberry's `ExecutionResult`; a
  wrong type, so no decision needed). Probed (`scripts/scratch/raw_hints.py`, each server on the
  binding in its corpus's environment): every checker says which class it means, and `--fix` reads
  past it. basedpyright labels `: list[Event]` bare and edits in `from h2.events import Event`
  (urllib3's: `from http.client import HTTPResponse`); ty and pyrefly label `list[Event]` with
  each part's `location` (h2's `events.py`) and edit in `: list[h2.events.Event]`, through the
  module the file imports. `offers._misbound` (built for sphinx's `img: Image` and httpx's
  `resp: Response`) already drops a hint whose edits import another class than the file's name
  is, and takes the edit's text where only the label is wrong; it misses these two ways.
  `_meant` reads which class a name is from the edits' imports alone, so ty's and pyrefly's,
  which write the class dotted (`h2.events.Event`) and import nothing, say nothing to it; and
  `_differs` tells an imported class from the file's only where the index has it (h2's isn't
  indexed) or it's the standard library's, so basedpyright's `from h2.events import Event` isn't
  another class to it. The fix, in `offers`: `_meant` also reads a bare name of the label that the
  edit's text writes dotted (`Event` as `h2.events.Event`), and a label part's location
  (`edits._defined_in`, kept on `Offered` for hints with edits too); `_differs` counts a class from
  a module no checked file is (an installed package's, indexed or not) as another class than a
  checked file's own, which no installed module defines. Then `_kept` takes the edit's text
  (`list[h2.events.Event]`, which the file can write through `import h2.events`) or drops the
  hint, as it does now. Tests in `tests/fix/index/test_offers.py`: a file binding `Event` from its
  own package, hinted in each checker's shape, h2 not indexed.
  Measured on a mega run's union step: the 8 gone, and what's rewritten or withdrawn elsewhere,
  read one by one. About 2 hours.
- **49b. An agreed hint resting on a call mypy reads as `Any`, as a set of its own** (mealie's 10:
  right types exposing mismatches mypy never checked). Not a refusal, which would withdraw right
  annotations: the hint is still offered under `--unsafe-fixes`, but marked with a kind of its own
  (`untyped`, the reason naming the call) where its value is rooted, through the function's
  locals bound once (`repos = get_repositories(session)`, then `repos.groups.get_by_slug_or_id(...)`),
  at a call of a checked file's function declaring no return, the test `rules.widened.called` makes
  for `untyped-calls` (a top-level function by its name, a method on `self` or `cls`, another
  checked file's). `guess_report.py` then reads `agreed+checker` and `agreed+checker+untyped`
  apart: the first may pass the bars and go back into `offences.LIKELY` (item 10), the second stays
  a guess, as item 48's exposure question would have it either way. Tests: a module calling its
  own unannotated `make()` and reading a member of what it gives, hinted alike by two fake
  checkers, marked; one calling a declared function, not. Measured on the next mega run's union
  step. About 3 hours; coverage of `--likely` up by `agreed+checker`'s 15,000 if the unmarked set
  passes.

Both built: 49a in `offers` (`_dotted` reads an edit's dotted class, `_checked` tells a class of a
module no checked file is from a checked file's own), 49b in `rules.hints` (`_unseen`, the kind
`unseen`; `rules.widened.undeclared` names the module's own such functions). On
`mega-12-22-2026-1225`'s union step:

- 49a: hypercorn's 2 and urllib3's 3 are gone. Still blamed, 7 errors: marshmallow's `URL` for
  `validator` (2; the file binds `URL` by an assignment, `URL = Url`, not an import), strawberry's
  `ExecutionResult` (1) and langchain's `BaseModel` (4: pydantic's and pydantic.v1's joined to one).
- 49b: `agreed+checker+unseen` holds 3 of mealie's 10 (74 checked, 4.05 blamed per 100); the other 7
  stay in `agreed+checker` (9,788 checked, 19 blamed, 0.19), which passes at 9 or fewer. Which call
  each of the 7 rests on isn't read (`household`, `item`, two `response`, `prefs`, `recipe`,
  `new_user`).
- The numpy `bool` hints: none of the 5 errors gone. optuna's 2 are comparisons whose operands
  (`np.nanmin(...)`) `--fix` has no type for, where `foreign_compared` wants one known; nibabel's
  `mask_arr = np.bool_(...)` and pandas's `clean`, unpacked from `mask.all()`, are no comparison.

Built since, each from what the checkers' own hints say (`scripts/scratch/raw_hints.py`), none
measured but on a copy fixed as a run's step fixes it (`second_pass_copy.py`, one worker on
16CPU/60GB):

- 49a, in `offers`. A name the file binds itself, by a `class` or an assignment, is its own
  whatever the edit imports for it (`_own_named`: basedpyright's `from marshmallow.validate import
URL`; marshmallow's `validator` has no fix now). A union showing one member twice is two classes
  by one name (`_repeats`: pyrefly's `type[BaseModel] | type[BaseModel]`; langchain's 3 such have no
  fix now, strawberry's `result` none by basedpyright and both classes named apart by pyrefly,
  `ExecutionResult | StrawberryExecutionResult | ...`). langchain's fourth, `pydantic_objects:
list[BaseModel]`, is no name clash: a list one class's by its first value, appended the other's.
- The numpy `bool` hints, in `offers._misbound`: pyrefly labels numpy's `bool` as `bool`, placing
  it in numpy's stub or writing `np.bool` in its edit, so a builtin's name the file doesn't bind is
  another module's class where the edit says so. optuna's `maybe_prune` is `np.bool` now, as the
  edit writes it; one placed with no such edit (pandas's `clean`) is dropped. `foreign_compared`
  stays for a comparison of a value `--fix` knows.
- 49b, in `rules.widened.unseen_members`: what a method reads on `self` of a property (or a
  `cached_property`) declaring no return, or of an attribute a method stores such a call in, is
  unseen as the call is, the class's own and its bases' in the module. Of mealie's 7: 5 rest on
  such a member in the file (`self.repos`, `self.repo`, `self.households`, `self.labels`, and
  `self.db = get_repositories(...)`), 2 on a base's in another file (`self.repos` under
  `BaseUserController`, `self.mixins`). Those are read too now: the index keeps each class's such
  members (`Module.unseen`), and a class takes those of its bases in other checked files, in its
  order, that no class before binds (`index.beyond.unseen`). On mealie with the three checkers'
  hints (`scripts/scratch/fix_diff.py`, one worker on 16CPU/60GB): 2,952 fixes either way, 18 of
  them marked `unseen` that weren't, each a controller's read of `self.repos` and its like.

Left: a mega run's union step to measure all of it. Done when one reads
`agreed+checker` and `agreed+checker+unseen` apart again and 11 of the 12 errors above gone.

Gaps `FIXES.md` states, against what the tool does elsewhere:

#### 53. An argument of a class under an installed typed class, in overload matching

An argument whose class is under "a base that can't be followed (another package's) decides
nothing" in a checked file's overloads (`FIXES.md`); item 40 follows a class through checked files
to an installed typed base for its members alone. A project's `MyFrame(pd.DataFrame)` passed where
an overload takes `DataFrame` could match by that line. Measured: 6,140 checked classes have a base
imported from an installed package (Django's models and forms, pydantic's `BaseModel` among them;
inventree 1,282, mcp 374, healthchecks 349, botocore 347), typed or not; how many reach a checked
file's overload isn't counted, and is likely few (a checked file's overloads are pandas's, xarray's
and the like, whose own classes they take). How: count the calls passing one to such an overload
first; build on `crossed._order` if they're more than a handful. Counted
(`scripts/scratch/overload_installed_params.py`, the 11 corpora with the most overloaded files, each
indexed alone): the checked overloads' parameters naming another package's class are 290, nearly
all numpy's arrays and dtypes (pandas 55, xarray 36, zarr 40), pydantic-core's schema `TypedDict`s
(pydantic 77) and framework requests and responses (strawberry 28), none a class a project
subclasses and passes. The ones that could: langchain's `get_fields` and its siblings (`BaseModel`
against pydantic.v1's, about 27 calls, their arguments mostly `type[BaseModel]` values typed
already) and mcp's `parse_*` (9 calls, taking mappings of model classes). Under a handful:
proposed to close, to decide. Small.

#### 54. An untyped package's class attributes and classmethods, as guesses

`declared` reads an untyped package's function and method returns (and item 44 one `type[T]`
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
the 20 the bars ask. Left: a
descriptor's `__get__` return, overloaded in pandas's `AxisProperty`, so out of
reach until untyped packages' overloads are read.

#### 56. An empty `deque()` filled later

`filled` types `[]`, `{}`, `set()`, `list()`, `dict()`, `Counter()` and `defaultdict(...)` by what
the function adds; `collections.deque()` isn't (`FIXES.md`: "`collections.deque()` isn't typed").
Measured: 10 bindings with no fix to an empty `deque()` on the 55 corpora (networkx 5). Too few to
build for now: kept for when `filled` is next worked on. Small.

#### 57. A class's members through every base

Member lookups stop past a base out of sight ("Nothing for a name ... past a base out of sight",
`FIXES.md`), and a class's known members are what its body and its own module's bases bind
(`crossed.member_names`): item 46's two lost guesses (`EnumDict` under `dict`, `DatetimeIndex`
under `Index` in another file) are this. How: gather members through every base, the checked files'
lines, installed typed classes and builtins (`dir`), an out of sight base taken for having
anything; then use it in `rebound.misread`, `reads` and the inherited lookups. Its consumers:
`rebound.misread` (2 right guesses lost on the standard library and pandas), `reads` (which would
then match fewer classes where a base adds members, and more where an unseen base may), and the
inherited lookups' "nothing past a base out of sight". Each consumer's change is measured apart.
About 6 hours; coverage up by the 2, more as the lookups reach past bases. Built for
`rebound.misread`: `crossed.whole` (the checked files' line, a typed installed class's tables,
`dir` of a builtin base, `None` past any other) and `Read.whole` for the module's own classes. On
`enum.py` with `test_enum.py`, `enumdict` is a guess again; on pandas (16CPU/60GB, one worker)
`test_indexing.py`'s `index` is too, 48,066 fixes to 48,067, none lost; pydantic unchanged. Built
for the inherited lookups of a module's own classes: a builtin base (`dict`, `list`, `Exception`,
`dict[str, int]`) ended every search, and is passed now for a name no builtin base of the module
has (`inherited.Lineage.builtin`, by `dir`; `self.helper()` under `class Table(dict, Mixin)`), what
the builtin has itself left untyped. No fix gained or lost on pydantic (1,151) or pandas (48,067),
one worker on 16CPU/60GB (`scripts/scratch/fix_diff.py`): a base written after a builtin one is
rare. On `mega-12-22-2026-1225`'s union step `rebound` has 3 guesses blamed of 876 checked (0.34 per
100; 4 on the run before): mcp's `name`, healthchecks' `cls` and `payload`. Left, each measured
apart:

- `reads`, left for now. It needs each class's members through every base and other files'
  classes' ancestors too, or a base and its subclass in another file both match and neither is the
  root; and a decision on a class with a base out of sight: its known members as now, or a rival for
  every read, which withdraws the guess wherever a module has such a class.
- Another file's class above a builtin base: built. `crossed._order` passes a builtin base of a
  checked file's class (`classvars.BUILTIN_BASES`, one the module doesn't bind itself), and what
  comes after it takes none of the names the builtin has (`crossed._lines`): `wide.far()` and
  `self.far()` under `class Wide(Table)`, where another file has `class Table(dict, Far)` and a
  third `Far`. `whole` reads the bases after a builtin too. No fix gained or lost on pydantic
  (1,151) or pandas (48,067), one worker on 16CPU/60GB (`fix_diff.py`).
- A builtin base given type variables (`class LimitedDict(dict[KT, VT])`): passed, its own members
  untyped, since `KT` means nothing outside the class; inside it pydantic's `to_remove` is a
  `list[KT]`, 2 fixes.

#### 58. Typing tools declined or never evaluated, looked at again

Each was set aside on what the tool and the project were then; both have moved since (the index
reads installed packages, hints pass a filter, the witness and `--check` hold a type to a run).
Each subitem reads the tool's current release first, then measures it on the corpora it was
declined on, against `--fix` as it is now, and ends in a decision recorded under Decisions or a
build item. A tool is a corpus step, a hint source, a `scripts/scratch/` comparison, or an optional
extra: no runtime dependency the package needs (Decisions, 2026-12-21).

Read 2026-12-22, each tool's newest release from PyPI and its repository. Those the development
environment has are measured there; the others by `scripts/scratch/measure_tools.sh`, each
installed for its run.

- **58a. RightTyper**: declined 2026-10-26 on Django (basedpyright 12,879 errors from 4,007, its
  sampled signatures narrower than the functions take). Again on pydantic and Django, its
  signatures taken as `--infer-from` takes the trace (the hint filter, the witness), not written
  whole. Read: 0.2.0 is out (2026-11-21, Python 3.12 to 3.14), the 0.1.0 measured patched three
  ways by a script since deleted, whose patches name 0.1.0's own lines. Run as it comes
  (`scripts/scratch/measure_tools.sh`, one process on 16CPU/60GB), it measures nothing: pydantic's
  tests, 17s plain, were cut at 20 minutes at 19%, with its annotations ignored and without, nothing
  written and its log 6,016 exceptions in its instrumentation (an assertion on an `Annotated`
  argument among them); Django's suite stopped after 5 minutes and outlived TERM and INT, its
  recorder of variables, new in 0.2.0, reading every attribute of `self` and so running lazy
  properties (`OutputFieldIsNoneError` raised inside it, 14,634 of its log's lines). With
  `--no-variables` pydantic's tests crawl the same, cut at 10 minutes at 19% and 20%, and Django's
  suite stops at the same test, 5 minutes in, so the recorder of variables isn't what stops it.
  Proposed: stays declined, 0.2.0 finishing neither suite where 0.1.0, patched, finished both.
- **58b. MonkeyType and PyAnnotate**: weighed in `docs/research/type-sources.md`, never measured
  (MonkeyType slow, `sys.setprofile`, and needing libcst). Measure their returns on one suite beside
  the project's tracer's: what either types that the tracer doesn't, and at what run time. Read:
  neither has a release since it was weighed (MonkeyType 23.3.0 of 2023-03, PyAnnotate 1.2.0 of
  2019-09). MonkeyType on pydantic, Python 3.14 (`measure_tools.sh`): `tests/test_main.py` in 7s
  against 1s, many traces not stored (`TypeError: 'member_descriptor' object is not iterable`), its
  stubs 96 functions in 46 modules, none a function pydantic leaves without a return
  (`scripts/scratch/stub_returns.py`); over the whole suite, 17s plain, it stopped at 31% after 5
  minutes and was cut at 30, storing nothing. PyAnnotate, its import's `mypy_extensions` warning
  ignored: the whole suite in 29s against 17s, one docs example failing under it, 730 of the
  package's functions seen, each kept as at most eight signatures seen whole, in names no
  annotation can hold (`function`, `method_descriptor`, `ellipsis`, `Tuple[]`). Neither held
  against the tracer's returns: pydantic leaves too few functions without one. Proposed: both
  stay out, MonkeyType not finishing the suite and PyAnnotate's types needing a translation the
  tracer's don't.
- **58c. beartype**: set aside 2026-12-19 for `--check` (one random element of a container, `1`
  refused as a `float`, raising on a protocol). Read: 0.23.1 (2026-10-11) is the newest, and its
  source still calls the strategy that checks every element of a container (`BeartypeStrategy.On`)
  "currently unimplemented"; `is_pep484_tower` takes an `int` as a `float`, the one of the three it
  has a setting for. With both settings (`holds_compare.py`) it agrees with the witness on 23 of
  36 cases, 22 as it comes, typeguard on 30. Proposed: stays set aside, typeguard behind the
  `check` extra as now.
- **58d. autotyping and infer-types**: only a parameter typed by its literal default taken
  (2026-12-19). Read: neither has a release since (autotyping 24.9.0, infer-types 1.0.0), so their
  rules are the ones compared then. On seaborn too (`compare_tools.sh`), 831 functions: the
  signature fixes add 49 returns and 15 parameters, autotyping 181 and 459, infer-types 394 and
  none; no return two of them add is written differently by the fixes, and 143 of the 143 only
  autotyping adds, 349 of the 354 only infer-types adds, are on a function with a parameter left
  bare. Proposed: the decision stands on a second corpus.
- **58e. Type4Py, TypeT5 and other model-based predictors**: declined 2026-12-19 as not
  deterministic and needing an outside resource. Read: neither is on PyPI, and neither repository
  has a commit since 2023 (Type4Py 2023-09, TypeT5 2023-07); each needs its model's weights or a
  service. Not measured: nothing to install. Proposed: the decision stands, with no number.
- **58f. pytype**: confirmed discontinued. Its repository is archived (last commit 2026-03-16), its
  last release is 2024.10.11. Closed.
- **58g. mypy as a hint source**: built, `--infer-with mypy`
  ([COMPLETED.md](COMPLETED.md#--fix)): 113 more fixes on healthchecks with its own settings, 98
  resting on mypy's hint. Left, each to decide:
  - the bindings it reveals: plain assignments alone, where the servers hint a loop's, a `with`'s
    and an unpacking's names too;
  - `--max-fix`, which asks mypy only by name, a run it can't finish stopping the command;
  - a corpus step: the runner's copy has no project's mypy settings, so a run there measures mypy
    without its plugins, and none has measured its hints against the blamed bar.
- **58h. Plain Pyright**: 1.1.414 (2026-09-09) is the newest, and its source has inlay hints only
  in its test harness: still none in its server. Its hover, measured through basedpyright's, the
  same engine's (`scripts/scratch/hover_probe.py`, Pyright itself not installed): of pydantic's 888
  bindings with no fix after basedpyright's hints, hover gives 255 a type with no `Unknown` or
  `Any`, 201 where an inlay hint was shown and refused and 54 where none was (`float` 8, `None` 7,
  `CoreSchema | None` 6). Proposed: nothing to build, 54 of 888 and each a request of its own.
- **58i. LibCST**: left out of the edits as a native parser. Read: 1.10.0 (2026-12-18) ships wheels
  for CPython 3.14 and its free-threaded build and none for PyPy, where it builds from source with
  a Rust toolchain. On `mega-12-22-2026-1225` no fix step of its 455 left a file that doesn't
  parse. Proposed: stays out, there being no edit it would make that the text edits get wrong.
- **58j. pyrefly's `stubgen`**: measured and set aside 2026-11-04 on pyrefly 1.3.2
  ([COMPLETED.md](COMPLETED.md#corpus)), which the development environment still has; 1.5.3
  (2026-12-08) is the newest. Again on it, on dask's and xarray's environments (item 54's 660),
  against the `declared` guesses built since. 1.5.3 matches no file of a package under
  `site-packages`, where 1.3.2 stubs it, so both stubbed a copy of each package of dask's
  environment under one empty `pyrefly.toml` (`measure_tools.sh`, pandas in 12 seconds; counted by
  `stub_returns.py`). The stubs are the same but for a handful: of the functions with no return
  annotation, a return not vague for 19,868 of pandas's 21,924 by 1.5.3 and 19,867 by 1.3.2
  (`None` 19,048 and 19,049), 2,871 and 2,868 of pyarrow's 3,546, 487 and 488 of fsspec's 1,074.
  The fixes aren't compared again. Proposed: the decision of 2026-11-04 stands.
- **58k. numpydoc Returns sections** (docstub, docs2stubs): under 1,000 usable by the research's
  count, as guesses; measure on networkx, pandas, dask and xarray what types and what errs. Read:
  docstub 0.7.0 (2026-11-08, Python 3.12 and later) writes stubs from docstrings; docs2stubs isn't
  on PyPI, its repository's last commit 2024-03. docstub over the four (`measure_tools.sh`, 26 to
  111 seconds each; counted by `stub_returns.py`) writes `-> None` wherever a docstring has no
  Returns section (6,090 of networkx's 7,052 functions), so its `None` says nothing; of the
  functions with no return annotation it gives another, not vague, to 602 on networkx, 269 on
  pandas, 63 on dask and 43 on xarray, 977 in all, many no type at all (`dictionary` 59,
  `iterator` 32, `graph` 17 on networkx), and reports 3,261, 1,932, 773 and 710 docstrings it
  can't read. Proposed: nothing to build, the research's count holding.
- **58l. The django-stubs and pydantic mypy plugins**: closed with 58g, a project's plugins coming
  with its own mypy settings ([COMPLETED.md](COMPLETED.md#--fix)); nothing for pydantic's, which
  types none more on mealie.

Left: the decisions proposed above; every subitem is read or measured. Done when each subitem has
its decision or its build item. About 2 to 4 hours a subitem; coverage up by what any of them
types.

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

The bars are 20 told, over 95% held and under 0.1 blamed per 100 checked: 12 blamed would pass at
about 12,400 checked, 9 at the 9,580 of `mega-12-19-2026-0325`, whose step checked about 2,800
fewer than the runs before (read since: hints are asked only for what `--fix` leaves untyped, and
the mechanisms built in between typed about 3,000 of pandas's and 600 of xarray's first). The 13
on `mega-12-06-2026-1527` are on 10 corpora: pandas 3 (`creso_infer: int` in two tests,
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

### Ongoing

#### 12. Revisit the disabled rules

The [disabled rules](CONTRIBUTING.md#disabled-rules), as tools change (last checked 2026-12-21,
when basedpyright's allowance of fastjsonschema as untyped was turned off, 2.22.3's `validate`
annotated; none else to turn on: zizmor's `self-repository` still waits on actionlint, whose newest is still
1.7.12, rejecting `$/`, and on Scorecard reading `$/` as a third-party action; scorecard-action
v2.6.0 and zizmor 1.33.1, the repo's, are still the newest (`gh release list`); harden-runner's
block policy is proven in `build.yml`'s wheels, and the weekly link check stays on `audit`, its
links going anywhere; astroid 4.4.2, the newest, ships no `py.typed` (none at its tag's
`astroid/`, its notes naming no typing change), the repo locked to 4.3.4; the ruff pairs, `S101` in the tests, pylint's
three records and the typos exclusions hold by their nature). About an hour a pass.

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
  the measures kept in item 8 (8a).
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

## Done

In [COMPLETED.md](COMPLETED.md), what was built and measured, and [CHANGELOG.md](CHANGELOG.md), by
release.
