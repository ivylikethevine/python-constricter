# Completed

What constricter does today and what was measured on the way, by scope. What's next is in
[ROADMAP.md](ROADMAP.md).

## Rules

- **LVA001–LVA004**, with `all-scopes` for module and class bodies (LVA004), and `# type:` comments
  counted automatically in modules importing Python 2 `__future__` features.
- **A type's factory through a re-export**: `_Ts = TypeVarTuple("_Ts")` is a type, not a variable
  to annotate, where `TypeVarTuple` comes through a checked module's re-export too (sqlalchemy's
  `util.typing`, from `typing_extensions`), followed through the index (`across.factories`). On
  sqlalchemy 2.1.4 with `--all-scopes`, LVA004 30 offences fewer (2,471 from 2,501; 17
  `TypeVarTuple`, 13 `TypeVar`), the rest the same.
- **LVA005 and LVA006** (vague past `vague`'s level, deeply nested), with what makes a type
  (`T = TypeVar("T")`, a `NewType`, a functional `NamedTuple`) exempt from LVA001 and LVA004,
  **LVA007** (annotated again the same way, per straight-line block), **LVA011** (a tuple longer
  than `max-length`, 4: measured, annotations list 5 or more types only 3 times on the corpus).
- **LVA005 on an installed generic class written bare**, where a type parameter of its has no
  default (`x: npt.NDArray`, however the file names it; `Outside.installed_generics`). One whose
  every parameter has a default (numpy 2.5's `ndarray`) a type checker reads bare with them, and the
  index writes it bare on purpose (`defaulted_generics`), so it stays allowed, in a hint and in an
  own fix alike. Measured on `mega-12-19-2026-0325` (`scripts/scratch/bare_generics.py`, each bare
  name in a `fix-unsafe` or union fix followed to its class in the suite's own environment,
  sqlalchemy not read): a defaulted generic bare 2,495 times by a hint and 2,698 by an own fix
  (pandas 3,216, xarray 706, nibabel 606, optuna 341, dask 143); an undefaulted one by no hint, and
  6 times by an own fix copying a parameter xarray's tests annotate `npt.NDArray`. So no hint or fix
  is held to it: LVA005 reports it in the user's own annotation, past `vague`.
- **Value flow**: **LVA009** (a value that doesn't fit the annotation; 10 findings on the corpus,
  each real), **LVA008** and **LVA010** (an annotation that could narrow, a union member no value
  uses), claimed only for a function's own names with every value known, and a user-defined type
  hierarchy (`narrower`).
- **LVA012, opt-in** (could be `Final`): selected only by its full code, an error only at
  `suffocate`; it fits 45–70% of every corpus's first bindings, so it stays opt-in.
- **LVA017, opt-in** (a string literal written as an operand, where a name declared once belongs;
  `rules/literals.py`): selected only by its full code (`--extend-select LVA017`, pylint's `C9117`,
  `unnamed-string-literal`), an error only at `suffocate`, with no fix, and not among what `--max`
  selects. It reports a literal compared by `==`, `!=`, `in` or `not in` (an element of the display
  something is sought in too), matched by a `case`, passed to a call, subscripted with, returned,
  or joined by `+` or given to `%`. Not an annotation's string, what makes a type, a dunder name or
  what binds one, a `%` template, or a string of one character or none; nor any in the value of a
  `Final` constant, an enum's member or a module's constant. On the seven corpora
  (`literals-12-02-2026-2028`, `tests/corpus/runs/literals.toml`: a check alone, a process at a
  time, 3.6 minutes on 16CPU/60GB, at `1c1428c` with the code uncommitted) 197,138 offences in
  5,718 files, beside 252,606 of every other code: the standard library 101,247, pandas 57,785,
  twisted 11,738, django 9,051, sqlalchemy 7,697, pip 7,685, pydantic 1,935. On constricter itself
  481 in its package's 159 files, and 3,810 in the 351 its own lint checks, most in its tests.
- **constricter's own strings named, but its tests'**: the 517 LVA017 offences of `constricter/`,
  `stdlib_tables/` and `hatch_build.py` are none; `tests/` keeps its 3,293. A string many modules
  write is `constricter/source/words.py`'s (`EVAL`, `UTF8`, `ASCII`, `DUNDER`, `is_dunder`, and
  `Word`, an enum of the builtins' names for a `case` to match: a bare name in a pattern captures),
  the tables' keys `fix/core/signatures.py`'s, a trace's `recording.py`'s, and the command's flags,
  help texts and metavars three enums in `cli/options.py`; the rest are their module's `Final`
  constants, or a small enum of its own where a pattern matches them
  (`name_literals.py`, since deleted, wrote them from a list of names). Nothing a run prints
  changed: on pydantic 2.14.0, every code selected and `--show-fixes`, the 9,311 lines are the
  same before and after; the generator writes the 21 tables byte for byte
  (`scripts/scratch/tables_unchanged.py`). A check of pydantic in one process took 3.17 to 3.18
  seconds after and 3.00 to 3.17 before, four and three runs on 16CPU/60GB.
- **The tests' and tools' strings named, but test data**: of the 3,713 LVA017 offences in `tests/`,
  `scripts/` and `tests/scripts/` (2026-12-06), 1,507 are left, each test data (the names and
  annotations of the source a test checks, an option a plugin's test is about, a file's name, a
  message matched, the output expected) but 8 kept: 4 `case` patterns' literals (a name there
  captures), `corpus_sources.py`'s `filter="data"` (the security lint reads the literal), and 3
  `parametrize` names whose values are lists, where ruff's PT007 wants tuples for a named one. Named:
  every `"utf-8"` as `UTF8` (`tests/ci_local.py` and the fake language server, which import nothing of
  the package's, name their own); `scripts/` through; the runner's own names for steps, versions and
  tiers; every literal a file repeats that isn't test data; every one whose place says it's a name
  (an attribute `monkeypatch` patches, an environment variable, `getattr`'s, an `encoding`); the
  keys of what a test reads back (SARIF's, Code Climate's, the language server's, a run's report and
  tables); the names pytest takes; and what the package or the runner already declares
  (`recording.FILES`, `words.ASCII`, `archive.RECORDS`, `pipeline.ROWS`, `offences.CONSTRUCTOR`, and
  the like). `scripts/scratch/name_literals.py` names what a table of rules says, from constricter's
  report; `named_by_place.py` writes the rules for the literals a place names; `literal_context.py`
  shows each reported literal beside its lines. Two modules at pylint's 1,000 lines were split
  first ([Project](#project)). The whole suite passed in the sandbox on the first pass (5,721 but
  the 13 `--jobs` cases it fails), and the touched tests on Python 3.11 on the second.
- **Levels**, **per-path levels**, `select` / `ignore` / `extend-select`, per-file ignores, and
  settings from `[tool.constricter]`.

## `--fix`

- **What it infers** (all of it in [FIXES.md](FIXES.md)): literals and containers of them; calls to
  functions that declare their return, or whose `return`s decide it (`returned`), in the same module
  or another checked file, and a classmethod or staticmethod called on its class (`Box.make()`,
  another checked file's `MultiIndex.from_arrays(...)`, or on an instance); fixed-return builtins
  and `str`/`bytes` methods, and builtins their arguments decide (`min`, `max`, `sum`, `abs`,
  `round`, `divmod`, `next`, `dict`); members of any typed value (`self.index.name`,
  `rows[0].strip()`, however deep, through `constricter.fix.values.members`); `cls` in a classmethod
  as `type[C]`, and `type(x)`; computed values (conditionals, arithmetic on builtin scalars and
  lists, a `pathlib` path's `/`, comprehensions, `sorted`/`list`/..., `await`), comparisons by `in`
  and `is`, or of builtin values (a `bool`); a union the author would write (`a if c else None`,
  `a or b` of one type); displays that unpack (`[*names, s]`, `{**d, k: v}`), `d.get(k, 0)` and
  `os.environ["X"]`; a subscript of a standard-library class's instance by its `__getitem__`
  (`proxy["k"]` on a `MappingProxyType[str, int]`); standard-library module variables (`sys.path`);
  chained assignments' names, declared before them (`i = j = 0`), and a `:=`'s, before its
  statement; a quoted annotation read as its text (`xs: "list[Node]"`); the `self` a function
  defined in a method reads; a `# type:` signature comment's return, as a declared one;
  `typing.cast`; `x = None` later rebound to one type as `T | None`; loop targets (`enumerate` and
  `zip` part by part, `map`, a generator expression, any mapping's items, an `Iterable[T]`'s `T`)
  and unpackings, name by name (`a, b = x, 1`, `a, b = s.split(",")`, `first, *rest = names`, and
  the parts that aren't vague of a call declaring a `tuple[Row, dict[str, Any]]`), declared before
  the statement, as a `with` statement's target is, by its context manager's `__enter__`; a method a
  class inherits, from the base that defines it, in the module, another checked file or the standard
  library (`self.id()` in a test case); an unannotated generator function's calls, by its `yield`s;
  a call to a function decorated by what gives it back (`functools.cache`, pandas's
  `@set_module("pandas")`, by its declared `Callable[[F], F]`); a call of a value typed
  `Callable[..., R]`, `type[C]` or a class declaring `__call__` (`handler(source)`, `cls()`,
  `cls.__new__(cls)`); an unpacked named tuple's names, by its fields (a tuple alias's by its
  tuple), and a `with` target that unpacks; a `@contextmanager` method's `with` target; `getattr`
  and the standard library's functions declared to return `Any`, from `vague` 1; a module's type
  alias, declared `TypeAlias` (`alias`: certain where every Python the module runs on has it); fixes
  for LVA003 and LVA007. A tuple longer than `max-length` is `tuple[T, ...]`. A name the module
  binds once, at its top level, as it's typed there, in every function (`n = LIMIT + 1`,
  `for name in NAMES`), and the module's own `__file__` and `__name__`; integers' `**` by a literal,
  shifts and bitwise operators, a tuple's `+` and `*`, a `set`'s operators and a `dict`'s `|`; a
  fixed-length tuple's part by a literal index; `a or []`; `min` and `max` of an `int` and a
  `float`; `await` of a task held in a name. A member of an `X | None`, as `X`'s (`m.start()` on
  what `re.match` gave), and a loop over one; `path.open(mode)`, as `open` is; `enumerate`, `zip`,
  `map` and `reversed` bound to a name; `x.__class__`, and a class's `__name__` read of it or of
  `type(x)`; a loop over a standard-library class's instance, by its `__iter__`
  (`for line in open(path)`, an `itertools.chain[int]`, a `deque[int]`). A function's own imports
  (`import os` in its body); a type named by the module's import for it under `if TYPE_CHECKING:`; a
  call of a module's `NewType`; a `dict`'s `.keys()` under a `set`'s operators. An attribute a class
  takes from a base (`self.limit`, declared in a class above, in the module or another checked
  file); a `TypedDict`'s key read by a literal (`movie["year"]`, `movie.get("year")`), a checked
  file's or an installed package's; and what's read of a name typed too vaguely to write
  (`for name in fields`, `fields` a `dict[str, Any]` by its call's declared return). A call of
  another checked file's unannotated method, by its `return`s (`path = self.mktemp()` under an
  imported base, `tool.name()` on an imported class's instance), as a guess. `await` of a checked
  file's `async def`, a function's in another file or a method's, and of a generic standard-library
  class's (`await queue.get()`), with `asyncio.ensure_future` and an undeclared return left; a
  function or a bound method bound to a name (`Callable[..., R]`); a class-side method a class takes
  from another file's base (`Sub.make()`). What `with mock.patch(...) as m` binds (a
  `MagicMock | AsyncMock`); a lambda bound to a name, by its body; a member behind another file's
  class of several bases, one line reaching a library class; an empty container of `self` filled by
  the module's classes under its own; a checked file's overload picked by the checked files' classes
  (`concat([df, df])`); an attribute read off an installed method's call whose return no file can
  name (`capsys.readouterr().out`), and off a name bound to that call; a class's `parametrize`, and
  a fixture's `params` for its `request.param`. A `with` target of another checked file's manager
  (`@contextmanager`, declared or by its `yield`s; an `__enter__` returning `self`), of `os.fdopen`,
  `tokenize.open`, `shelve.open` and `assertLogs`; `asyncio.ensure_future`, and an `await` of an
  undeclared `async def`; a lambda by what its calls pass it, a module's or a plain class's callable
  alias, and a `Callable`'s parameters where its function's are positional; a base in a package that
  declares no types (django's `TestCase`), behind two library classes, or a generic library one
  given its arguments (`collections.OrderedDict[str, int]`); an empty container by the parameter
  it's passed to, or filled under another file's class; an overload's parameter typed as a checked
  file's alias, protocol or type variable, a method's overloads, and a function called through its
  module. A loop over `os.walk(top)` (a `str` and two lists of them, by its `top`), `iter(xs)` bound
  to a name, `sum` of a class's instances (`T | int`) and `filter(f, xs)` where `f` can't narrow; a
  generic class's operator (`Counter[str] + Counter[str]`), a reflected one (`2 * span`), and a
  checked file's class's under a library base's; `itertools.chain.from_iterable`, and a generic
  class's classmethods (`OrderedDict.fromkeys`). `getattr(obj, "name", default)` as `obj.name` is
  read, joined with the default's type (19 bindings fewer with no fix on the 47 corpora), and
  `pytest.importorskip("mod")` as `import mod` for what's read of it.
- **The standard library, from typeshed**: tables generated from the stubs basedpyright bundles when
  the package is built (`stdlib_tables/`, see [Project](#project)), read as Linux, macOS and Windows
  and Python 3.11 to 3.14 see them, into `constricter/fix/tables/` (one JSON file a table, an entry
  a line; each class's members apart from its public ancestors'). Fixed returns, classes and what
  returns them (`asyncio.Lock()`, `logging.getLogger()`), their attributes and methods; and
  functions and methods whose arguments decide their type, by the signature a call matches as a type
  checker picks among overloads, with type variables bound by the arguments (`re.compile("x")` is a
  `re.Pattern[str]`) and generic classes' by the receiver (`pat.match(s)`). A type variable binds to
  any argument's type where the parameter is nothing but it (`copy.copy(obj)`), and to a builtin
  container's element where it's a generic of one (`Iterable[_T]` given `list[str]`), to a scalar's
  method's return through a generic protocol (`math.floor(x)`), and to a function's declared return
  (`functools.partial(f, x)`); generic classes' own attributes are bound by the receiver's
  (`m.string`), and what one inherits with one type is typed whatever they are (`f.read()` on an
  `io.TextIOWrapper`). A non-generic class's attribute typed with classes' own arguments is held as
  a template too (`sig.parameters`, `tree.body`), as is such a module variable (`sys.modules`), and
  an operator's method with what each signature takes (`when - start` is a `timedelta`).
  `defaultdict(list)` and `Counter()` take their parameters from what's added at their keys, a guess
  (`filled`). Generic
  classes' constructors are read from their `__new__` or `__init__` (`collections.deque(names)` is a
  `collections.deque[str]`, `array.array("i")` an `array.array[int]`), or the instance an `__init__`
  overload's `self` declares (`subprocess.Popen(cmd, text=True)` is a `subprocess.Popen[str]`); at
  module level, one some Python can't subscript at run time is quoted. A generic class returned bare
  is written with its type parameters' defaults (`ET.SubElement(...)` is an `ET.Element[str]`). What
  only some platforms or versions have is kept (`os.getuid()`).
- **The checked files' own overloads**: a call to a function defined with `@overload` is typed by
  the overload its arguments match (`constricter.fix.index.own_overloads`), where builtin,
  standard-library and `Literal` parameters decide it; each return is written as another checked
  file's type is.
- **Installed packages**: calls into an installed package that declares its types (`py.typed`, a
  stub package, a lone stub module) are typed by their declared returns as a checked file's are,
  found as PEP 561 says on `VIRTUAL_ENV`'s path and this Python's (a stub package first); types are
  imported from a public module that re-exports them. Functions whose overloads or type variables
  their arguments decide are matched as the tables' are (`constricter.fix.index.stubs.stubbed`),
  through the package's aliases, type variables and protocols, the standard-library classes it names
  by the `scalars` table, and a class argument binding `type[T]`: 83 more fixes on pandas
  (`np.empty(n, dtype=np.float64)`), no new type error. They're read at run time through the index,
  not by `stdlib_tables/`'s reader, which needs typeshed's standard-library stubs. Their classes'
  methods too, the receiver's type binding the class's type parameters and `Self`, or matched
  against a method's own `self` (`a.sum()`), a receiver typed through a public alias as the class it
  stands for (`npt.NDArray[np.float64]`); a builtin container argument by its elements, binding a
  bounded type variable (numpy's shapes).
- **Fixes that add an import**: `open(p, "rb")` by its literal mode, standard-library classes, and
  `Final`, through an import the module has or one added after its leading imports; another checked
  file's type the module doesn't import, through the module defining it if the file imports that one
  to run (`core_schema.CoreSchema`), else under `if TYPE_CHECKING:` (no import cycle at run time),
  quoted where a module-level annotation is evaluated. A class defined in a class's body is named
  through that class outside it (`names: Group._Names`); a class of a module only some platforms
  have is no fix where a function alone imports it, by a table generated from typeshed (`platform`:
  35 modules).
- **Re-exports, one way**: a name is followed to where it's defined through what a module imports
  for type checking alone too (`project.definition`, as `canonical_origin` does), so a class a
  package's `__init__` imports only when it's asked for (pydantic's `TypeAdapter`) has its members,
  its methods' returns and its aliases; a package's re-exports are spelled from both
  (`modules.exported`). On pydantic's checkout with its tests, 42 fixes more (36 certain, none
  lost), and basedpyright finds no error the fixed copy didn't have; mcp, the standard library and
  pandas are the same.
- **Guesses** apply only with `--unsafe-fixes`: a call taken to construct its class (a capitalised
  name but a standard-library function's, or a variable's bound to one, as `multiprocessing.Value`
  is, which the `functions` table lists, or a class the checked files define whatever its name's
  case), LVA008's and LVA010's narrowing, an empty container typed by what's added to it (`append`,
  `extend`, `update`, ...; an attribute's, `self.items = []`, by what its class's methods add), a
  display whose elements' types differ by their union (`joined`), a method typed by its `return`s,
  an instance attribute by its assignments (`assigned`), a plain class's variable by its literal
  value, what the standard library types it as, or the checked file's class it names (`member`:
  under plain classes, test cases and builtin exception or value classes), an unannotated parameter
  by what every call in the checked files passes it (`callers`, builtin types alone: callers'
  classes too would add 10 fixes on the corpora), a test's by the pytest fixture it names (its
  `conftest.py`s', or pytest's own: `capsys`, `tmp_path`) or its `parametrize` literals (`fixture`),
  and what rests on any of these. **Fix levels**: every mechanism has a stable id (`--show-fixes`,
  JSON), and `fix-select`, `fix-ignore` and `unsafe-fix-select` choose which apply.
- **Likely guesses** (`--likely`, [LIKELY.md](LIKELY.md)): the guesses measured to hold as often as
  a certain fix does, by their whole set of mechanisms (`offences.LIKELY`). Every guess on 42
  packages is held to its package's type checker and to what its traced tests bound: 61 sets pass
  the bars, 36,777 of the 45,922 guesses (80.1%). A file `--fix --likely` wrote a guess in is
  checked again in the same run: what rests on that guess alone is certain once it's declared, so a
  second pass is left nothing. The files a round changed are indexed again
  (`constricter.fix.index.modules.spliced`), and every other file is checked again where what it
  knows from outside changed (`f = defer.fail()` once `defer.py` declares the `Deferred` it
  returns), by the `Outside` each was last checked with: a second pass leaves nothing on the seven
  corpora or the 40 mega corpora, from 605 and 248 lines. Those rounds take `fix-likely` to 1.47 and
  1.84 times `fix-certain`'s seconds there, from 1.05 and 1.13. A fix's tier is decided in one place
  (`Offence.tier`). A checker's hint another checker gives alike (`agreed+checker`, `--infer-with`)
  joined on 2026-11-06, read on `mega-11-06-2026-0441`'s union step (14,445 guesses, 97.9% of 9,149
  told held, 0.08 in each 100 read blamed); one checker's alone stays out (88.4%, 0.91). Read again
  on `mega-12-16-2026-2258` (`scripts/guess_report.py --likely`): 16 more sets pass, 1,170 guesses,
  `literal+rebound` (311), `member` (147), `literal+operand` (129) and `method+rebound` (102) the
  largest; and four sets short of a bar there left it, 1,049 guesses (`constructor+returned`,
  `comprehension+constructor`, `copy+loop`, `copy+filled`), two of them by a name read past
  branches typed by the last, since fixed. So `--likely` applies 41,830 of the run's 57,192
  guesses where it applied 41,709. Read again on `mega-12-19-2026-0325`: those two pass once the
  fix holds them (`constructor+returned` 99.0% of 104 told, `copy+filled` 100% of 216, none
  blamed), six sets with a method call pass too, and `assigned+attribute` left (94.3% of 53);
  70 sets pass there, 45,848 of 61,180 guesses. Without the flag: `fix-guesses` in `[tool.constricter]`
  (`"likely"`, `"all"`), which the flags only widen, and a `constricter-fix-likely` hook running
  `--fix --likely` in one process; an existing setup writes what it did.
- **Type-checker-backed inference** (`--infer-with basedpyright,ty,pyrefly`): the checkers' inlay
  hints type what `--fix` can't, as guesses, widened, checked and imported; with basedpyright it
  about doubles what `--fix --unsafe-fixes` types on the annotated corpora. A hint naming a class
  the file doesn't bind is a fix too, the class imported under `if TYPE_CHECKING:` by the import the
  hint's own edits carry, or one the module has there: only a class the index of checked files and
  installed packages, or the standard-library tables, define, and no generic one shown without its
  arguments: 27% more of basedpyright's hints are fixes on pydantic, sqlalchemy and django, and 19%
  more of ty's. A type alias the index finds (a name annotated `TypeAlias`, or bound to a subscript
  or a union) is taken as a class is (12 more fixes naming `CoreSchema` on pydantic), and a module's
  composite alias `--fix` alone can't vouch for (a union of an unchecked package's classes) is
  declared `TypeAlias` by the checker's hint. ty's spellings are read (`Model@create_model`,
  `str & ~AlwaysFalsy`; an unpacked tuple is kept where the project's oldest Python parses it,
  `min-python` or `requires-python`'s, else written with `Unpack` where the module imports it, else
  dropped), and a hint naming a type variable is a fix only where its function's signature or its
  class names it. A hint is held to what its function does with the name: none for a name bound
  again to another type or to one `--fix` can't type, a union its function never narrows, a union
  inside a container's arguments, a `Literal` in a class's own, a name returned as `Self`, or a
  generic alias ty's edit writes as its class (`np.ndarray[np.bool]` for an `NDArray[bool]`).
  pandas's own type checkers find 84 new errors after the hints' fixes, from 444 (32 without the
  hints).
- **Types observed at run time** (`python -m constricter.trace -m pytest`, then
  `--infer-from FILE`): the run's lines are followed (`sys.monitoring`; `sys.settrace` before Python
  3.12), and the type of each name a statement of a function under the root binds is noted as the
  statement ends (builtin containers by their first elements, a class by its module and name),
  written by each file's SHA-256, each binding by its line; a pytest process the run starts
  (pytest-xdist's workers) records itself. `--fix` takes them as a checker's hints are taken, as
  guesses of kind `traced`, for a local an assignment or a `for` loop binds to a value taken from a
  parameter no checker types, or from an attribute of `self` its class stores only such parameters
  in (what no checker types wider than the run saw), bound again or in a loop too, a class the file
  doesn't name imported under `if TYPE_CHECKING:`. With their suites traced: 1,443 fixes on pandas,
  462 on Django and 179 on SQLAlchemy, none bringing an error where the traced name is bound, and
  Django's tests the same after; pandas's traced tests take 99s on 14 workers, as they do untraced,
  Django's 20 minutes in one process.
- **Item 9's traced errors, read again** (item 50). Of the 5 a traced fix brought on
  `mega-12-21-2026-1347`: nibabel's `value = assign.value`, an `ast.Constant | ast.UnaryOp` its
  function tests against each member, so mypy's last test is redundant, is now the nearest public
  ancestor the run's standard-library classes share where the function tests the name's type
  (`traced._shared`): `ast.expr`. pint's `quantity: Quantity` twice is right; mypy can't resolve
  `Quantity` through the cycle the added type-checking import closes (the class is built through
  its numpy facet), a checker's limit the run can't speak to. sqlalchemy's `fk` and `index` are
  right by the run and expose declarations their bodies checked against `Any`: `skip_fn` declared
  to take a `ForeignKeyConstraint` where its docstring says each `ForeignKey`, and `index.table` a
  `Table | None` passed where a `FromClause` is declared; exposure, item 48's decision. No
  refusal built.
- **Traced types past what a parameter gives, closed** (item 9). Hints for every local brought 32
  new basedpyright errors with 127 fixes on pydantic (a checker types the value wider than the run
  saw), hence the parameter rule above: none there, one fix. Measured and not built: the traced
  parameters' types as `callers`' seeds, 47 more fixes on pandas's `tests/frame/methods` and 125
  more errors (a parametrized `str` passed where pandas declares a `Literal`). For scale, in
  41 sampled directories of the standard library, pandas, django and sqlalchemy, 79% of
  the 28,931 bindings with no fix are in functions with no annotations, and 13,992 are a method
  call, an attribute, a subscript or a copy of such a value. Built: a
  `@classmethod`'s first parameter is its class by any name (`traced._receivers`), which withdrew
  17 traced fixes on nibabel, each in a `@classmethod` whose first parameter is `klass`, and its
  error; read by position, a plain method's first parameter would withdraw 9 of pygments' too,
  but a lexer's `analyse_text(text)` is made static by its metaclass. Left as they are: pint's
  import cycle, mypy's limit, no refusal of an import that closes one built (decided 2026-12-27),
  and sqlalchemy's two, exposure. 5 of about 3,200 traced fixes bring a type error on
  the mega corpora's suites.
- **Certain fixes the trace contradicts, read** (item 69). On `mega-12-25-2026-2245`, 319 of
  the 44,730 certain fixes a traced test saw held a value the annotation doesn't admit
  (`scripts/scratch/contradicted.py` lists them by mechanism, with what was seen). Read by
  mechanism, nearly all restate a declaration the program breaks, which a checker infers too: a
  declared `int`, `bool` or `float` given numpy's scalars (37 seen one; pandas's `nanops`,
  `slice_locs`, `_wrap_reduction_result`), `None` where none is declared (65 seen one; sphinx's
  `name_cls: tuple[str, str]`, SQLAlchemy's `effective_schema`), pandas's pickle round trips
  declared `DataFrame | Series` given an `Index` or a `Timestamp` (31), a protocol the value doesn't
  meet (SQLAlchemy's `DBAPICursor`, which `sqlite3.Cursor` lacks the `__getattr__` of: typeguard
  refuses it, as a checker would; `scripts/scratch/protocol_holds.py`), pandas's `read_sas`
  overloads (the first takes a call omitting `chunksize`, so `SASReader`), and a stand-in class
  (urllib3's `PyOpenSSLContext` for `ssl.SSLContext`, uvloop's `Server`). Left: the contradiction is
  the declaration's, as exposure is (item 48). One shape is the fix's own: nibabel's
  `np.sum([len(e) for e in elements])` fixed `np.float64` (an `int64` seen 41 times), numpy's first
  overload taking `list[float]`, which a checker refuses a `list[int]` (a list is invariant) for the
  `int_` overload after it: item 70. pandas's untraced errors at `indexing.py:2108` and `:2127` come
  from `ilocs`, a `returned` guess copying `_ensure_iterable_column_indexer`'s local's own
  `Sequence[int | np.integer] | np.ndarray | range`, whose loop's `loc` then misfits
  `_setitem_single_column(loc: int)`: pandas's types, exposure, left. `test_win_type.py:112`'s
  `Window | Rolling` is `rolling()`'s declared return, which its `win_type=` decides: a return an
  argument narrows, declined 2026-12-19, left.
- **Annotations held to a run** (`python -m constricter.trace --check`, `constricter/witness.py`):
  each annotated parameter, each local declared `name: T` at every statement that binds it, each
  `return` (a coroutine's where `sys.monitoring` tells it from a suspension), a `*args: T` as a
  `tuple[T, ...]` and a `**kwargs: T` as a `dict[str, T]`, and as the run ends each recorded
  module's and its top-level classes' annotated variables, held to what the run binds by the corpus
  witness's own `holds`; a protocol `isinstance` can't check is held to its members' names,
  `typeguard` an optional extra. A differing binding is listed as LVA016 and the run exits 1; one
  whose line has a `# noqa` covering LVA016 is passed over and counted. This project's suite traced
  (`-m pytest -n 8`, 16CPU/60GB, 2026-11-17) holds 20,528 annotated bindings, none differing: the
  package's four corrected (`workers`' context, `walked._Value`, `recording.named`'s module, a class
  whose `__module__` is `None` now spelled unknown), three narrow casts in the tests and tools
  corrected (`planning._solved`, `sdist`, `tables`), and ten JSON documents read as the part a test
  uses marked `# noqa: LVA016`. 2 of the tracer's own tests fail traced, a trace inside a trace.
- **Wider types, chosen** (`fix-widen`, [FIXES.md](FIXES.md#wider-types-fix-widen)): each a fix kind
  of its own, off unless listed (`all`: every one). A statement one writes ends with
  `# constricter: auto`: LVA005 passes over it, `--coverage` counts it apart (typed, widened), it
  types nothing read of its name (so one pass still leaves a second nothing), and once its value's
  type is known `--fix` writes that over it and drops the mark, as it never does an author's
  annotation. Not `object` at any level: it hides no error, and nearly every use of the value then
  is one. Five kinds: `untyped-parameters` (`Any` for `x = param` and `y = param.method()`, the
  parameter with no annotation and no default, which a checker types by it), `empty-containers`
  (`list[Any]` for an empty one nothing fills) and `mixed-containers` (`list[Any]`,
  `tuple[Any, ...]`, `dict[str, Any]` for a display of mixed or unknown elements), certain; `unions`
  (two or three known types' union, not for a name changed in place nor with a `Self`) and `vague`
  (a known type vaguer than `vague` allows), guesses. On sqlalchemy, with `--unsafe-fixes`: 175,
  196, 98, 9 and 184 bindings, 662 together (4.5%); basedpyright finds no error in a file under a
  rule it hadn't one for, and 22 fewer, which the `Any`s hide (13 by `mixed-containers`). The first
  unions, of guessed values or changed by `+=`, brought 3 errors with 15 fixes. And two for a
  function's name bound to a call of no known type, `Any`, certain, whatever the name is bound to
  later: `untyped-calls` (the module's own function, a method of the class or its bases in the
  module on `self`, or another checked file's function, that declares no return: what mypy takes it
  for) and `unknown-calls` (any other). Both, and `vague`, type what a loop, an unpacking or a
  `with` binds too, declared before the statement. On pydantic, with `--unsafe-fixes` and every
  kind: 773 bindings widened from 187, 81.0% typed or widened from 66.2%, 514 by `unknown-calls`
  (its functions all declare their returns); basedpyright finds two errors fewer and four more (a
  name declared `str | None`, assigned an explicit `Any`, keeps that type; a loop's target declared
  `Any`, which a `TypeIs` narrows otherwise than the `type` it was). On the seven corpora, with
  `--unsafe-fixes` and every kind, a check offers a widening for 79,791 of the 250,958 offences
  (31.8%), the bindings with no fix going from 139,714 to 59,923, and a fix leaves 76.7% of the
  bindings typed or widened (45.6% typed, from 2.2%), no file broken: `unknown-calls` 56,419,
  `untyped-calls` 12,187, `empty-containers` 3,812, `untyped-parameters` 3,173, `mixed-containers`
  2,543, `vague` 1,186, `unions` 471. With `untyped-calls` beside the guesses, sqlalchemy's mypy
  finds nothing new (299 such fixes) and pandas's checkers the one error they find without it (812);
  pydantic has no such call. A union of a guessed value's type is a guess, resting on it; a class a
  package re-exports is the one its module defines (`pd.DataFrame`), and the members of one an
  overloaded method's return imports type what's read of it in the same pass: with every kind, a
  second `--fix --unsafe-fixes` pass leaves nothing on the seven corpora, from 12 bindings (pandas
  9, the standard library 2, pydantic 1), and pandas gets 25 fixes more without widening, pydantic
  none (`scripts/scratch/second_pass.py --widen`, 4 workers on 16CPU/60GB).
- **Each checker's servers, by its own measure**: every checker gets up to four, and a server's
  memory is its checker's (`Server.fitting`). basedpyright's each hold the whole program (0.6 GB and
  130 bytes for each byte of the files); `ty`'s and pyrefly's each hold their share, so the files
  count once among them (0.4 GB a server and 38 bytes a byte; 0.47 GB and 120). A hinted check of
  pandas: `ty` 36s with one server, 25s with two, 21s with four (1.2 GB, 1.7, 2.5); pyrefly 132s,
  58s and 32s (2.8 GB, 3.2, 4.2). Measured, and left out: asking for the hints while the files are
  indexed gained nothing with every CPU (a hinted check of pandas 118s, from 117s: the workers index
  in a second or two), and a worker forked while the servers' threads ran hung on Python 3.11.
- **A hung server is restarted**: one silent for 120s is restarted and each file it hadn't answered
  asked about alone; a file it hangs on again has no hints, named on standard error. The hang is
  remembered by the checker's installed version and, for an hour, by the file's path
  (`remembered._RECENT`), so the second pass over the text it fixed leaves the file out from the
  start: pandas's `infer-basedpyright`, which hangs on `tests/apply/test_series_apply.py`, took
  380s, from 746s, the file's 89 fixes the same and the rest within what two runs differ by.
- **Hints kept between runs**: `--infer-with` keeps every round whole (`cli/lsp/stored.py`), by the
  checker's build, the text of every file asked about, the workspace's settings files, the
  environments' installed distributions and the code that asks; a round kept starts no server,
  `--infer-fresh` asks again, an entry unread for 14 days goes, and a run's report notes a step that
  read one. The 0.4.3-rc.1 mega-fast run, at the mega run's commit, read every round of its 141
  `infer-*` steps from the store, each patch byte for byte the mega run's: 56 minutes on
  16CPU/60GB, the mega run 95.
- **What a hint breaks, under one in a hundred**: on the 0.4.3-rc.1 mega run the hinted steps
  brought 381 new errors in the packages' own checkers (458 on 0.4.0-rc.3, 868 on rc.2): pyrefly's
  128, basedpyright's 110, ty's 107 and the trace's 36. For each hundred hint fixes past
  `--fix --unsafe-fixes`, every hinted step's together: pandas 0.54 (106 for 19,610), sqlalchemy
  0.57 (12 for 2,092), pydantic 0.53 (3 for 564), from 0.9, 1.2 and 0.5 (`hint_errors.py`, since deleted).
  No fix: a hint naming a module bare, a well-known class's name the module binds to its own class,
  a builtin given type arguments, a private part of a dotted name, a function's class, `Never`,
  pyrefly's `Self` where the method's signature doesn't say `Self`, and a standard-library module's
  attribute the module hasn't at run time (`sys.OptExcInfo`); an alias of a union is the union, for
  the narrowing rule and inside a container (pandas's `Scalar`); a name the function compares with
  `None` takes `None`; and a file checked again within a round has its hints moved past the lines
  its earlier checks added (`runs.shifted`), where they sat on the wrong name. Left, by rc.2's
  causes: an annotation narrower than a later value (the hint is the first value's type), a hint
  narrower than the package's own checker reads the value (`message.get("more_body")`, `bool` to
  basedpyright and `bool | None` to mypy), the same name imported from elsewhere (`Image`,
  `ValidationError`), which only the checker's definition link tells apart.
- **No new type errors**: a corpus run's `types` step runs pydantic's, sqlalchemy's and pandas's own
  type checkers after `--fix` (none new but released errors in a new place) and
  `--fix --unsafe-fixes`. Where a checker would see a value otherwise, the fix is changed, made a
  guess, or not offered (see [FIXES.md](FIXES.md#what-a-type-checker-sees)): a name bound again
  takes every value (one type the file spells two ways, `CoreSchema` and `core_schema.CoreSchema`,
  counting once), and one first bound to no known type is a guess by a later binding's; a read of a
  union, or of what the function tests, is a guess, and one of an `X | None` it tests or stores
  isn't offered; an ALL_CAPS constant passed to a call is `Final`; a read a test around it narrows
  isn't offered its declared type; `Self` where the method says so; no generic class written bare,
  the standard library's included; no alias its module assigns in two branches (a variable, to a
  checker) written in another file; a constructor guessed only where its callee is a type; and a
  class's variable held to what a class above it declares (`limit: int | None`, or a builtin base's
  own `errno`). The unsafe runs' new errors went from 20, 76 and 165 (0.2.4) to 1, 12 and 32. No
  guess for a name bound again to a call on itself (`match = match.groupdict()`, behind `or` too),
  to an empty display of another class, or past a loop to a value of no known type, nor for a
  display widened by a value a test narrows where it's added. On the 0.4.0-rc.3 mega run, after
  `--fix --unsafe-fixes`, the packages' own checkers find 22 new errors, 14 of them mypy's over
  `lxml` (an `etree.Element` its environment can't follow), and 20 of the 33,448 guesses a checker
  read are blamed for one: under one in each hundred on every package (`scripts/guess_report.py`).
- **Safe by construction**: touches no class body but a plain class's, and that as a guess (no
  decorator, no metaclass, every base plain, a test case or a builtin exception or value class),
  keeps line endings and encodings, edits notebooks' cells in place, nothing broken on any corpus,
  and the corpus packages' own test suites pass identically before and after. One pass converges on
  every corpus, the standard library's tests included: a library type a callee's module doesn't
  import yet is named for its callers by the import its own fixes add, and a file checked again
  after its text is fixed keeps what its first check wrote.
- **Fast enough**: the standard library checks in about 8s with `--jobs=1` and 1.5s with `--jobs=0`
  on 16 cores (from 227s profiled at 0.2.4): one shared walk of each module, kept with its tree from
  the cross-file index to the check, and a node's children listed without `ast`'s generators;
  whether a fix is a guess worked out only where there is a fix; each function's body indexed once
  for its empty containers; functions checked callees first; files in `order.plan`'s order, each as
  soon as the modules it calls into are done. Profiled again at 0.3.1, with the cross-file fixes
  since: the standard library with its tests (1,867 files) checks in 108s with `--jobs=1` and 35s
  with `--jobs=0` on 8 cores (from 185s and 62s), each function walked only for what the module has
  in it (a `yield`, a shadowed import, a call to another file's function), and another file's
  functions and members written for a file only where it uses them. A build from a checkout
  generates the standard-library tables in about 12s on 4 cores (from 70s): each configuration read
  in a worker process, and what a class takes, a name's definition and a class's members worked out
  once.
- **Workers that start loaded, told once**: a fork server imports `constricter.cli.command`, its
  tables read, before it forks a worker (`workers._preload`; 38 MB): one worker starts in 9 ms, 8 in
  14 ms, the server itself in 74 ms once a run (`worker_start.py --alone`, since deleted). The index is
  pickled once and written once, to a file in a directory the `Workers` own, which each worker maps
  (`Workers.tell`): a pool pickled it again down each worker's pipe. Telling 16 workers the standard
  library's 8.3 MB index takes 0.28s, from 0.33s (0.18s for one), and the parent holds nothing more
  as it tells, from up to 37 MB on pandas (`index_sent.py`, since deleted); what's left is each worker's
  own `pickle.loads`, 0.06s alone and 0.17s with 16 at once on 16 CPUs.
- **A file checked again, by what's new**: a file whose functions' parameters every call types is
  checked again from where its first check ended (`checker._resumed`), and only the scopes that
  round checks anew are finished again (their late fixes), not those its first check finished. The
  second round costs, of the first, 5% on the standard library in one process, 3% on django, 7% on
  pip and about none on pandas (`second_round.py`, since deleted), from 6%, 4%, 11% and none; the findings
  and fixes are the same with one worker and with four.
- **Only the classes a file uses**: a class spelled through a module a file imports
  (`test.test_x.C`, any of a package's) has its line of bases worked out when the check asks for it,
  and kept (`own_types.Lineages`); one whose members the file takes none of is known as a class only
  where the file writes it. What a check knows of a file from outside it is 8 MiB over the standard
  library's 1,869 files, from 54 MiB: a test file importing `test.support`, 77 KiB from 1,164
  (`outside_size.py`, since deleted), with the same fixes there and on pandas and pydantic, widened or not.

- **A compiled wheel**: mypyc compiles the `rules` and `fix` packages, all 93 of their modules, as
  they're annotated, into a wheel for each 64-bit platform and CPython 3.11 to 3.14 beside the pure
  one (`[tool.hatch.build.targets.wheel.hooks.mypyc]`, off by default; `build.yml`, by
  cibuildwheel), with no runtime dependency. On pydantic it gives the same findings and the same
  `--fix` as the pure build, 1.27 times as fast in one process (5.0s from 6.4s) and 1.15 times with
  every CPU on 8. Compiled code runs as its annotations say, so where Python and typeshed differ the
  code is written another way (CONTRIBUTING lists the kinds), and the two frozen dataclasses the
  workers are sent pickle by their fields. The whole suite runs on it in CI (Compiled), but for the
  six tests that patch a compiled module's globals (`interpreted`). On every corpus
  (`tests/corpus/runs/compiled.toml`, the pure and the compiled wheel each beside the same packages,
  `scripts/compiled_venv.py`) the findings and the fixes are the same, the check 1.37 times as fast
  in one process and 1.26 times with 4 workers (the medians of 47 corpora, on 16CPU/60GB). A wheel
  beside other packages fixes by their types too: against `dev`'s venv, which has the dev group's,
  five corpora differed (docutils's types for sphinx, click's for uvicorn).
- **Installed stubs, as PEP 561 orders them.** Built in `44c05d5`: `installed.search_path()` reads
  the checked code's environment (`VIRTUAL_ENV`) before constricter's own, `locate()` takes a
  `-stubs` package first in any directory, a partial one leaving a module it lacks to the package,
  and a namespace package's typed subpackage (`google/auth/py.typed`). On the corpus runs
  `local/.venv`'s untyped `docutils`, `pandas`, `pygments`, `yaml`, `dateutil` and `six` shadowed
  the corpus environments' `docutils-stubs`, `pygments-stubs` (sphinx), `pandas-stubs` (altair,
  narwhals, seaborn), `yaml-stubs` and `dateutil-stubs`: sphinx's 102 `docutils.nodes.*` calls with
  no fix were `imported`. About 145 direct calls and the chains they start (sphinx 491, seaborn 383
  `receiver`/`member` calls; a few hundred, estimated: [type sources](research/type-sources.md)). On
  the 0.4.3-rc.5 mega run (`9892f71`, 16CPU/60GB, 82 minutes), against rc.1's (`264d149`): certain
  fixes sphinx 3,228 from 3,128, seaborn 650 from 639, altair 378 and narwhals 980 from 982, no new
  type error (narwhals's certain tier 19 from 23): the chains estimated didn't come. Done when a
  super run gives sphinx, seaborn, altair and narwhals the stubs' fixes, no new type error. Coverage
  up to 0.2%. The 0.4.3-rc.2 super run already ran on `44c05d5`: sphinx's certain fixes 3,128 to
  3,230 (+102) against the 0.4.3-rc.1 mega run (`264d149`), unsafe 3,949 to 4,130, rc.3 the same
  again; seaborn, altair and narwhals are mega corpora, so not yet measured. One new type error in
  every tier: `sub_node_copy = node.copy()` (`sphinx/environment/adapters/toctree.py:552`) is fixed
  `Node`, the parameter's declared type, where the stubs' `copy() -> Self` meets a receiver an
  `isinstance` narrowed to `nodes.reference | nodes.title`, and mypy then rejects `[sub_node_copy]`
  as a `list[Element]`. A method returning its receiver's type on a receiver an `isinstance` narrows
  is no fix since (`Scope._takes_narrowed`, `narrowed.checked_to`): on the 0.4.3-rc.4 super run
  (`46bdc27`) no patch types `sub_node_copy`, and sphinx has one type error fewer in every tier than
  rc.3 (certain 4 from 5, basedpyright 8 from 9), its certain fixes 3,228.
- **Returns the trace records** (`traced`, a guess): the tracer records what each function returned
  at the line it returned from (`<return>`, `sys.monitoring`'s `PY_RETURN`; a function binding no
  name too, its lines not followed; not a generator's), and `--infer-from` gives LVA014 a function's
  return where its own `return`s decide nothing (`traced.hints`, `Hints.returns`): only where the
  run took every way out of the function (each `return` with a value, and its end where it can fall
  off it), up to three types' union, not a typing form (`Union` from an `__or__`). A value a
  function returns was the largest pool of the 0.4.3-rc.1 mega run's 103,514 calls with no fix
  (`member` 20,975, `untyped` 7,919, `local` 6,324). On pydantic, which annotates its returns, 2
  returns and 1 binding; on django, 10 of its test labels (4,994 of its 17,578 tests, one process on
  16CPU/60GB), `--fix --unsafe-fixes --extend-select LVA014` typed 5,912 bindings from 5,445 (+8.6%)
  and wrote 625 signatures from the trace. On the mega run of 2026-10-27 (`mega-10-27-2026-0131`, 91
  minutes on 16CPU/60GB, django's whole suite traced) the `infer-trace` step typed 134,844 bindings
  of 292,568 (+979 on rc.8), its new type errors 29 outside sqlalchemy's `typing_extensions` cascade
  (rc.8's 32), 2 of them blamed on `traced`: clean.
- **Declared types of installed packages with no `py.typed`, as guesses** (`declared`,
  `installed.as_untyped`): such a package's modules join the index with their functions' and
  methods' declared returns as `returned` guesses resting on `declared`, followed through its
  re-exports (`pd.date_range`), as pyright reads one with `useLibraryCodeForTypes`; its classes'
  attributes, classmethods and overloads aren't offered. pandas/core declares 73% of its functions'
  returns, wheel 86%, setuptools 54%. On dask (its pandas 3.0.6 untyped; one process on
  16CPU/60GB), `--fix --unsafe-fixes` 5,788 fixes from 5,700 (+0.36% of its offences). The modules
  whose classes are typing forms, typed by typeshed (`typing_extensions`, `_typeshed`), are never
  read so (`installed._FORMS`): on the mega run of 2026-10-27, sqlalchemy's `typing_extensions`
  4.16.0, installed as source, made `_T: TypeVar = TypeVar("_T")` guesses and 5,516 new type
  errors. `mypy_extensions` is read for its classes alone (`u8`, `i64`; `_CLASSES_ALONE`), its
  typing forms being no class: listed on mypy's checkout (`--unsafe-fixes --show-fixes`, one
  process), 6,337 fixes from 6,314, the 23 `tag: u8` the guard had cost. On the mega runs of
  2026-10-27 and 10-28 (`mega-10-27-2026-0131`, `mega-10-28-2026-0057`, 16CPU/60GB) the whole sets
  `declared+returned` (350 guesses, 179 told, 100% held, none of 211 checked blamed),
  `declared+returned+unpack` (128, 121, 98.3%, none of 121) and `constructor+declared+returned`
  (57, 44, 100%, none of 47) passed [LIKELY.md](LIKELY.md)'s bars and are in `offences.LIKELY`
  since. `reads`, which passed as a mechanism (57 guesses, 26 told, 96.2%, none of 19 blamed),
  passes as no whole set: its 12 sets have 14 guesses at most. On the mega run of 2026-10-28 on
  `6b0ab18` (`mega-10-28-2026-0826`, 69 minutes on 16CPU/60GB), with both: new type errors 428, as
  on `b6ac32b`, none blamed on the three sets; `--likely` 211,064 bindings typed from 210,500, and
  mypy's 23 `tag: u8` back in every tier.
- **A class under a base that binds its parameters**: a subscripted base makes a checked file's
  class generic only where its subscript may pass a type variable (`concrete.binds_all`,
  [FIXES.md](FIXES.md)); one naming another module's names is settled through the index, bare where
  each is a class, a type alias or a type variable with a default (`modules.concrete_in`,
  `project.defaulted`). xarray's 1,244 `Dataset()` calls were `declined` before. On the mega run of
  2026-10-29 (`mega-10-29-2026-1139` on `f7d53b2`, 89 minutes on 16CPU/60GB) xarray's bindings with
  no fix 11,247 from 14,326 and sqlalchemy's 9,662 from 10,140, as measured alone.
- **A `dict`'s `get` and `pop` given a default**: `d.get(k, [])` on a `dict[str, list[int]]` is a
  `list[int]` and `d.pop(k, None)` a `V | None`, as a checker picks typeshed's overload
  (`returns._defaulted`); 199 such calls on the 47 corpora. No new type error on the mega run of
  2026-10-29.
- **Names a chain of star imports re-exports**, followed `HOPS` deep for a call's return and a
  class's members (`project.starred_origin`, `starred_names`), a class spelt two ways one class
  where `reads` asks (`reads._merge_spellings`); a module's `__all__` isn't read. On the mega run of
  2026-10-29 networkx's bindings with no fix 16,022 from 16,046, dask's 18,248 from 18,356.
- **A text's operator with a value of no known type** (`operand`, a guess): `"pre-" + x`,
  `x + ".pyc"` and `" " * n` take the text's type (`inference._with_text`), a guess only where the
  value's type rests on it (`guesses._rests_on_operands`). On the mega run of 2026-10-29: 324
  guesses, 193 told, 100% held, none of 163 read blamed, and its set `literal+operand` 127 with 64
  told: it passes [LIKELY.md](LIKELY.md)'s bars.
- **A standard-library base's single-underscore members**: the tables hold a class's `_private`
  methods too, not a dunder but `__enter__`, `__aenter__` and `__getitem__`, nor a mangled `__x`
  (`stdlib_tables/reading._read`), so `self._expand_help(action)` in a `HelpFormatter` subclass is a
  `str`: 129 more methods in `methods.json`. Measured alone (one process on 16CPU/60GB): pdm +6
  fixes, pip +3, the standard library +15, none lost.
- **Overloads that agree on their return**: a checked file's overloads all declaring one return,
  and the implementation that one or none, are read as its declared return (`usable.agreed`), so
  `DataTree.from_dict(groups)` is typed with `groups` of no known type (276 such calls on xarray).
  None of the mega run of 2026-10-29's new type errors is from it.
- **The members of a class imported for type checking alone**: a file's own `if TYPE_CHECKING:`
  imports are taken as its run-time ones are (`crossed.imported`), so `info.size()` on an
  `info: Info` imported that way is typed. pydantic 1,131 fixes to 1,141 and xarray 9,067 to 9,122,
  measured alone (one process on 16CPU/60GB); the mega runs of 2026-10-29 covered its census.
  Through it guesses copy sqlalchemy's own bare `_InternalEntityType`, a generic alias, into other
  files ([ROADMAP.md](ROADMAP.md), Small).
- **A generic class whose every parameter has a default**, written bare as a type checker reads it
  with them: each module records its type variables with a default and what its generic classes'
  bases name, and the index drops from `generics` those whose every such name resolves to one
  (`modules.settled`, `defaulted_in`), installed modules' too; a `Generic[...]` or `Protocol[...]`
  listing another module's type variable gives the class its parameters (`declarations._params`).
  sqlalchemy 2,091 fixes to 2,263, measured alone. No `constructor` guess writes one bare where its
  call passes `self` of a class binding type variables, or a parameter annotated with one
  (`doubts.binds_defaults`, `Module.defaulted_generics`): mcp's 60 and strawberry-graphql's 18 new
  type errors on the mega run of 2026-10-29 at 11:39 (`f7d53b2`) were those, none at 19:20
  (`e793bc6`).
- **`return`s of one type and of `None`** give `T | None`, a guess, as a type checker infers the
  return: each recorded `return` matched to the function's own in source order, `return None` and a
  bare `return` typed `None` (`returned._returned_types`, `_or_none`). django's bindings with no fix
  11,709 from 11,712, measured alone; the mega runs check no types for django or pip.
- **A class variable across its line, and classes under inert marks**: a plain class's variable is
  joined across its line (`classvars.joined`, `plain._joined`: the widest number, `| None`,
  `tuple[T, ...]`), values fitting no one type keeping each class's own; a decorator or metaclass
  reading no annotations leaves a class plain (`source/inert.py`, `project.INERT`), none of its
  variables typed where a class in its line defines the name or the join fails
  (`classvars.unshadowed`). All `member` guesses, `--unsafe-fixes` only. On the mega runs of
  2026-10-29, bindings with no fix: pygments 2,313 from 6,695, the standard library 62,138 from
  63,071, django 11,609 from 11,747. Its type errors as measured alone (pygments 10 new and 6 gone,
  django 17 new and 43 gone, one process on 16CPU/60GB): the runs check no types for either.
- **A generic alias whose type variable is quoted**: sqlalchemy's
  `_InternalEntityType = Union["Mapper[_T]", "AliasedInsp[_T]"]` is generic by the names in its
  forward references (`modules._alias_names_any`), and a module's generic aliases are among its
  `generics`, so neither a hint's edit nor a fix writes one bare: the mega run of 2026-10-29 at
  22:41 (`d160aa8`) has no `_InternalEntityType` error, from 3.
- **The text overload** (`text`, a guess): a standard-library function overloaded on `str`
  against `bytes` alone, with no argument's type known, takes its `str` signature's return
  (`os.path.join(root, name)` a `str`, `os.listdir(path)` a `list[str]`;
  `fix/libraries/overloads.py`). It reaches `os.path`'s 687 calls with no fix on the 47 corpora
  and `os`'s 246, about 0.3%; kept where the witness finds `bytes` under one in a hundred.
- **An assignment's `# type:` comment as its fix** (`comment`, certain): with `type-comments`
  off, `x = v  # type: T` becomes `x: T = v`, and an unpacking's or a `with`'s names are declared
  before it, where `T` names only builtins and what the module binds (`rules/binding.py`). The
  census doesn't see comments; held to pip's modules without `__future__` imports keeping their
  comments' types.
- **`defaultdict` and `Counter` through `filled`** (a guess): a local `Counter()`, or a
  `defaultdict` of `list`, `set`, `int`, `float` or `str`, typed by what its function adds at its
  keys (`fix/values/fills.py`). It reaches the 230 `collections.defaultdict(...)` calls with no
  fix, under 0.1%.
- **An empty `deque()` through `filled`** (roadmap item 56, a guess): a local
  `collections.deque()` with no argument is a `deque[T]` by what its function adds (`append`,
  `appendleft` and `insert`; `extend` and `extendleft`, by their argument's elements), under a
  list's rules, written as the module names the class (`deque`, `collections.deque`). 10 bindings
  with no fix on the 55 corpora were one (networkx 5). Measured with `scripts/scratch/fix_diff.py`,
  the signature code too: no fix gained or lost on networkx (6,596) or pandas; networkx's five add
  values of no known type (`stack.append(nx.MultiGraph(G))`, then an unannotated `G`) or are
  filled by a nested function, which `filled` leaves alone. The other corpora's five, not measured.
- **Name consistency** (`named`, a guess): a parameter left unannotated with no default takes the
  one type the checked files annotate its name with, at least three times (`AGREED`), read
  through re-exports and never `Any` or `object` (`fix/index/consistent.py`). The names are
  concentrated (`result` 9,213, `expected` 3,609, `df` 663, `parser` 580 in the 2026-10-02 rows);
  kept if its sets pass [LIKELY.md](LIKELY.md)'s bars.
- **A receiver by what's read of it** (`reads`, a guess): an unannotated parameter whose members
  read, two or more and no dunder, are all one class's, the module's own at its top level (a base
  where the classes under it have them too) or another checked file's, and not all of any builtin
  type's or standard-library class's; never one the function probes (`isinstance`, `hasattr`,
  `getattr`, `type`; `fix/values/reads.py`). 13,077 of the seven corpora's bindings with no fix
  copy, read a member of or call a method of an unannotated parameter: up to 5%. Kept where the
  witness agrees. Built on 2026-10-26: every class the file names is a candidate (another checked
  file's with its members typed or not, from the index's `bound`; an installed package's; a
  subclass's with its imported base's), and the standard library's where one class the tables
  hold is what every other with those members is under (`datetime.date` for `year` and
  `strftime`; not `pathlib.PurePath` for `stem` and `suffix`, which `zipfile.Path` has too),
  through an import added. On django
  (`signatures_measure.py django --modes unsafe --select LVA015`, since deleted, one process on
  16CPU/60GB): `--fix --unsafe-fixes` 5,428 from 5,408 with the tables' classes (+20 bindings),
  and with `--extend-select LVA015` 537 parameters typed from 525 with the index's members (+12);
  pydantic not measured. `reads.members` keeps every module's attributes since, and each file's
  `Outside` the members of the classes it names: the check was last timed whole on 2026-10-27 ("A
  parallel check, past its longest chain"). On the mega run of 2026-10-26
  (`mega-10-26-2026-2120`, 98 minutes on 16CPU/60GB, the signature codes in every fix step):
  `reads` 725 guesses, 21 told, 95.2% held, 44 of 450 read blamed (9.78 in each 100); `named`
  1,794, 6 told, 78 of 750 blamed (10.4): neither passes, both lose more than the index's members
  gained. On the mega run of 2026-10-27 (`mega-10-27-2026-0131`, 91 minutes on 16CPU/60GB, the
  signature codes out of the run files): `reads` 57 guesses, 26 told, 96.2% held, none of 19 read
  blamed, so it passes the bars as a mechanism, but no set of it has 20 guesses (`LIKELY` takes
  whole sets); `named` 2, none told. Decided on 2026-11-04: both stay `--unsafe-fixes` guesses, out
  of `--likely` until a mega run reads a set of 20 told against the bars, and no run waits on them;
  on `mega-10-30-2026-0857` `reads` 68 guesses, 37 told, 94.6% held, none of 30 read blamed, and
  `named` 2, none told, as on the three mega runs before it.
- **Instance attributes, LVA013**: an attribute a plain class's method first stores unannotated,
  declared nowhere in the class (`rules/attributes.py`); opt-in as LVA012 is
  (`--extend-select LVA013`, pylint's `C9113`), an error from `strict` and counted by
  `--coverage` once selected. Its fix, a guess (`--likely` for a value of no guess of its own),
  writes the `assigned` type a read already takes (`self.count: int = 0`), or `T | None` for one
  stored `None` and else only a known `T`. 5,999 of the 47 corpora's bindings with no fix read a
  `self.x`, 1,660 of them in annotated functions; the stores themselves are offences of their
  own, outside the 252,637.
- **Narrowed reads** (`tested`, certain): a name or attribute read where a test around it narrows
  its union is what the test leaves (`if self.conn is None: return`, then `conn = self.conn` a
  `Connection`; `isinstance`, truth tests, `not`, `and`, `or`), not past a store between the test
  and the read (`narrowed.narrowed_to`). Of the 13,972 bindings with no fix that copy a name or
  an attribute in a function, 424 follow a test of what they copy: `is None` (159), `isinstance`
  (148) or its truth (117), about 0.2%; held to the packages' checkers bringing no new error.
- **The project's own generic classes** (`method` and `attribute`, certain; no kind of its own):
  a member of a checked file's generic class, its type parameters bound by the receiver's
  arguments (`rows.first()` on a `Result[Row]` a `Row | None`; `class C[T]`, `Generic[...]`, a
  subscripted base), through its generic bases and under a plain class given its arguments
  (`class Rows(Result[Row])`; `declarations.generic_members`, `members._own_generic`); another
  file's too, its bases not followed. sqlalchemy defines 101 generic classes (their subclasses
  included), pandas 30, pydantic 11: 75 bindings with no fix are a member of a name annotated
  with one, parameterised (74 of them sqlalchemy's), and 246 a member of `self` in one's own
  method (sqlalchemy 136, the standard library 77, pandas 30), about 0.1%.
- **The mechanisms above, counted.** Counted on the 0.4.3-rc.1 mega run (`tables/mechanisms.csv`, 47 corpora; held by
  `scripts/guess_report.py --from` on 42 packages): `text` 785 guesses, 136 a test told of, 99.3%
  held and none blamed for an error, so it passes; `comment` 31 certain; `tested` 66 certain;
  `filled` 575 likely and 580 guesses (`defaultdict` and `Counter` not told apart from the older
  fills); `named` 11 guesses, none told of; `reads` 10, 5 told of, 2 held. LVA013, in a run of its
  own beside it (`tests/corpus/runs/mega-lva013.toml`: mega's corpora with
  `--extend-select LVA013`, no hints, census, timing or traced tests; 36 minutes on 16CPU/60GB):
  4,521 more `fix-likely` fixes and 5,093 more `fix-unsafe`, none certain; every suite's tests the
  same but nibabel's randomised ones; 6 new type errors (0.12 for each hundred fixes), pandas's 5
  from `self.index` stored after a test narrowed it (typed as the tests leave it since) and
  sqlalchemy's `self._dict: util.PopulateDict`, a generic class written bare. Its `fix-unsafe` left
  a second pass something on 22 corpora (mypy 228 lines): a guess one file declared reached the
  other files' reads only on the next run, and is checked again in the same run since. A generic
  class without its arguments is no LVA013 fix since, as it's none for a binding
  (`attributes.unannotated`). Traced on 2026-10-23 (`tests/corpus/runs/mega-lva013.toml`: the
  uncommitted tree past `15167da`, 51 minutes on 16CPU/60GB), held by
  `scripts/guess_report.py --from` on 42 packages: `assigned`, LVA013's kind, 4,703 guesses, 867 a
  test told of, 99.0% held and 2 blamed for an error (0.06 for each hundred), its set alone 3,147,
  134 told, 98.5% held and 1 blamed, so it passes [LIKELY.md](LIKELY.md)'s bars; `reads` 13, 5
  told, 2 held; `named` 6, none told. The two blamed: pydantic's
  `self.from_type: TypeForm[_FromTypeT]`, the method's own type variable, unbound where the
  attribute is declared; and werkzeug's `self.observer: Observer`, watchdog's `Observer` bound in
  its platform branches, which a checker reads as a variable (a local's constructor guess writes it
  too, `likely`). Its `fix-unsafe` left litestar 3 lines for a second pass, reads above the class
  whose attribute the file declared, which the run now checks again. sphinx's `test_html5_rubric`
  failed after `fix-likely`, both times, with a patch all but the earlier run's, which passed: it
  shares `markup-rubric`'s source directory with the man, LaTeX and texinfo tests on a pytest-xdist
  worker, and finds their pickled environment when one ran first there, so the directive's warning
  it asserts never comes (the suite's own order, a `differs` entry's to name). The two blamed
  fixes' causes are Small proposals of their own (an attribute typed with its method's type
  variable; a constructor guess of a class bound in branches). `named` and `reads` stay for now,
  though too few to read against the bars: on the 0.4.3-rc.5 mega run (`9892f71`) 49 and 45
  fixes over every fix step, as on rc.1, rc.7 and rc.8. They need more data before they're kept
  or dropped: more guesses a test tells of, from more corpora or a wider reach. On the mega run of 2026-10-29 (`f7d53b2`): `reads` 68 guesses, 37
  told, 94.6% held, none of 30 read blamed; `named` 2.
- **An attribute typed with its method's type variable is no LVA013 fix.** LVA013 wrote an
  attribute's type where a method first stores it, a type variable of that method's signature
  included, which the class doesn't bind: pydantic's `self.from_type: TypeForm[_FromTypeT]` was a
  type error on the traced LVA013 run of 2026-10-23. An attribute's type naming a type variable its
  class doesn't bind is no fix since (`attributes._unbound`). On `mega-lva013-11-06-2026-1718`
  (`2843438`, 56 minutes on 16CPU/60GB), of the 31 `assigned` guesses gone since that run, 4 name a
  type variable: pydantic's `self.from_type` and `self.raw_function: AnyCallableT`, starlette's
  `self.cls: _MiddlewareFactory[P]` and litestar's `self.func: Callable[P, T]`; pydantic's error is
  gone. `assigned` has 4,902 guesses, 977 told, 99.0% held and none blamed (2 on 2026-10-23); its set
  alone 3,163, 135 told, 97.8% held, none blamed. No fixed run's tests fail anew, and none of the
  run's 112 new type errors is an LVA013 fix's.
- **A call's type variable bound by a class passed as `type[T]`.** `query_one("#x", Static)`,
  declared `def query_one(self, selector: str, kind: type[T]) -> T`, had no fix: a checked file's
  function whose return names a type variable was never read, overloaded or not. An undecorated
  function or method returning a name alone that a parameter's `type[...]` takes is read as its one
  signature (`declared._class_typed`), and a return that is a type variable a parameter binds to a
  class stays a template (`own_overloads._class_bound`), so the matcher writes the class as the call
  does, as for an installed package's: `query_one("#x", Static)` is a `Static` (certain), and an
  overload set with such a member, refused whole before, is matched (`query("#x")` a `Widget`). 98
  such definitions on the mega corpora's sources (textual 18, cattrs 14, zarr 10, litestar 9). On
  `mega-10-30-2026-0857` it has the fixes (`--unsafe-fixes` 2 more on each of mkdocs, tox and
  werkzeug), with no error.
- **`type[T]`, across files and bases**: a type variable another checked file defines binds the class
  passed as the module's own does (`atoms.class_binds`, `Reader.names_variable`), textual's
  `QueryType` under `TYPE_CHECKING` too; overloads under `if TYPE_CHECKING:` are read
  (`declared._checker_sees`); and a method a subclass inherits from a checked base is matched, past a
  class's keywords and decorators, up to a class binding the name or a base it can't follow
  (`own_methods._line`). A function with one signature binding no class
  (`get_backend(engine: str | type[BackendEntrypoint]) -> BackendEntrypoint`) is no overload
  (`own_overloads.spelled`), so a guessed argument leaves its declared return: xarray's 6 fixes in
  `backends/api.py`, `--likely` since the first `type[T]`, are certain again, its 9,598 otherwise the
  same (`scripts/scratch/fix_diff.py`, one process on 16CPU/60GB).
- **`self` in a generic class's own methods**: a member of `self` is written with the parameters the
  method binds (`members.own_instance`), only where `self` is the method's own (`OWN_SELF`), not a
  function's parameter of that name. `self.first()`, returning `T | None`, is a `T | None`, as a guess
  as any `self`'s method is; one returning `Self` is left as it was. sqlalchemy 2,375 fixes from 2,336
  with the `type[T]` changes, none lost, and basedpyright's errors 2,288 from 2,287.
- **A `__new__`'s `cls`, typed as its class**: Python binds `__new__`, `__init_subclass__` and
  `__class_getitem__` to the class undecorated, so their first parameter is `type[C]`, as a
  classmethod's (`scoping._IMPLICIT_CLASSMETHODS`). pandas's `subarr = cls._simple_new(...)` in
  `DatetimeIndex.__new__` had been read on the base, `subarr: Index`, then mypy's error under
  `-> Self`. pandas (`scripts/scratch/fix_diff.py --source`, `--all-scopes`, one process on 16CPU/60GB):
  42,715 fixes from 42,712, `subarr`'s withdrawn and 4 gained, `object.__new__(cls)` typed as the
  class (`PeriodDtype`, `MultiIndex`, `HolidayCalendarMetaClass`) and one fix resting on it. On
  `mega-11-06-2026-0441` `method` is at 1 of 1,110 read blamed (0.09 in each 100), nibabel's; but a
  `__new__` declared `-> Self` that returns its `object.__new__(cls)` or `super().__new__(cls)` now
  has that value written as the class, which mypy refuses to return: pandas's certain
  `result: MultiIndex`, and sphinx's `sentinel: _Sentinel` and sqlalchemy's `self: quoted_name`
  (`call` guesses). Since, a `__new__` declared `-> Self` finds its owner as a classmethod does
  (`Scope._owner`, `syntax.class_side`), so what it constructs through `cls` is `Self`, written where
  the module imports it: `mega-fixes-11-06-2026-0924` has those 6 fixes `Self` and pandas's
  `new_codes`, resting on `result`, withdrawn, no other fix changed; `mega-11-06-2026-0949`
  (`0818b15`, 67 minutes on 16CPU/60GB) has new type errors 659 from 681, the 22 gone the change's on
  every step, none new, and `call` back over the bars (none of 544 read blamed; 64 sets, 41,256 of
  56,021 guesses, 73.6%).
- **A file checked again for what it reads of a class a fix imported** (`rounds._imports_read`,
  `crossed.reads_imported`): `f: TextIO`, from the tables, then `f.encoding`, on a tree that checks
  `typing.py`, was typed only by a second pass, since a file takes none of a class's members until it
  spells it. The standard library without its tests (`--level=suffocate --all-scopes`, one process on
  16CPU/60GB): a second pass 0 lines from 1, 21.1s from 20.2s, once each.
- **An override exclusion for every plain class** (decided 2026-11-04, kept): a class plain only by its
  inert marks, or a variable bound to `None`, has no variable typed where a class in its line defines
  the name (`classvars.unshadowed`, over every plain class: `classvars.variables`, `plain._joined`),
  so a subclass's `@memoized_attribute` of the name no longer makes `_render_label_in_columns_clause:
bool` an override error. Measured (`scripts/scratch/fix_diff.py`, `scripts/scratch/fix_errors.py --mode unsafe`,
  one process on 16CPU/60GB): sqlalchemy 11 `member` guesses withdrawn of 3,147, django 62 of 5,567,
  none added; the errors basedpyright finds after `--fix --unsafe-fixes` that the plain tree lacks,
  sqlalchemy 59 from 64 (`reportIncompatibleVariableOverride` 2 from 7), django 96 from 168 (5 from
  76); of those that stay, 9 on sqlalchemy and 23 on django are the plain tree's own (`Literal[True]`
  assigned where a base declares a `cached_property`). On the 47 corpora (`mega-fixes-11-04-2026-0756`,
  10 minutes on 16CPU/60GB, against `mega-10-30-2026-0857`'s records): 75 `member` guesses withdrawn
  (django 57, sqlalchemy 9, dask 3, pandas 2, pip 2, celery 1, optuna 1), the corpora's own type
  checks unchanged.
- **A constructor guess of a class bound in branches** (decided 2026-11-04, kept): watchdog binds
  `Observer = _get_observer_cls()`, which a checker reads as a variable, so werkzeug's
  `self.observer: Observer` (LVA013's) was an error on the traced LVA013 run of 2026-10-23. A
  top-level name an installed module binds to a call or in more than one arm of an `if` or a `try`
  (`Module.variables`), imported at the file's top level or inside a function (`Module.inner`, which
  the installed index reads for), gets no constructor guess, as `linked.values` takes a checked
  module's assigned names; a call that makes a type (`NewType`, `namedtuple`, `Enum`; `_MAKERS`)
  leaves its name a class. On werkzeug in its own environment (`scripts/scratch/fix_diff.py --python`, one
  process on 16CPU/60GB) it withdraws `self.observer: Observer` alone with LVA013 selected, and
  nothing without it. On the 47 corpora (`mega-fixes-11-04-2026-0756`, 10 minutes on 16CPU/60GB,
  against `mega-10-30-2026-0857`'s records) one `likely` guess withdrawn, pdm's
  `backend: DEFAULT_BACKEND`, a variable of pdm's own `models.backends` imported inside the function,
  and no type check changed.
- **No type naming a builtin the module shadows** (decided 2026-11-04, built): `from .compat
import str` (requests' Python 2 shim, vendored in pip; `compat` assigns `str = str`) makes
  `pat: re.Pattern[str]` name a variable to basedpyright ("Variable not allowed in type
  expression"), and `locale`'s `def str` the same. A type written with a builtin the module binds
  at its top level to a function or an assignment of its own, or imports from a module that binds it
  as a value (`linked.values`), is no fix (`ImportPlan.shadowed`, judged in `doubts.corrected`); a
  class of the name, defined or imported (django's `Warning`, `enum`'s `property`, pytest's
  backported `BaseExceptionGroup`), is named as any class is. First built over every top-level
  binding, which `mega-fixes-11-04-2026-1801` read against `mega-fixes-11-04-2026-0756` as 23
  `Warning` guesses lost on django, enum's `property` and pytest's `exc_info`; refined the same
  evening, each back (`scripts/scratch/fix_diff.py --venv`, one process on 16CPU/60GB: django 5,505 fixes
  from 5,482, pytest 1,688 from 1,687, enum's 1). pip (`scripts/scratch/fix_diff.py`,
  `scripts/scratch/fix_errors.py --mode unsafe`, `--all-scopes`): 3,584 fixes from 3,615, the 31 withdrawn
  in requests' `auth.py`, `models.py` and `utils.py` (`str`, `bytes`, `re.Pattern[str]`, `str |
None`, `frozenset[str]`; the shim binds `bytes` too), one `member` guess re-listed as `rebound`
  too; basedpyright's errors after `--fix --unsafe-fixes` that the plain copy lacks 131 from 163
  (`reportInvalidTypeForm` 50 from 82), 32 gone and 2 new on `utils.py:958`'s `pat.match(value)`,
  which the withdrawn annotations had left unchecked (`pat` of no known type). On the 47 corpora
  (`mega-fixes-11-04-2026-1801`) the standard library loses `locale.py`'s 5 certain fixes (`k`,
  `v`, three `dict[str, str]`), right by its `def str`.
- **A checker's short name for a class the module defines another of** (decided 2026-11-04,
  built): basedpyright's hint `MappingProxyType[str, Enum]` means `enum.Enum`, but written in
  sqlalchemy's `sqltypes.py`, which defines `class Enum(..., TypeEngine[...])`, it names that class,
  12 new type errors over the `infer-*` steps on every run since `e793bc6`. A hint's edit writing such
  a name was already no edit (`offers._ambiguous`), but `hinted.hinted` takes the shown type first;
  now a hint showing a name the file binds, where a module it imports whole has a class of that name
  too, is dropped whole (`offers.vetted`). sqlalchemy with basedpyright's hints
  (`scripts/scratch/fix_diff.py`, `scripts/scratch/fix_errors.py --mode unsafe`, `--all-scopes
--infer-with=basedpyright`, one process on 16CPU/60GB): 4,103 fixes from 4,107, the two `Enum`
  guesses and two `Pattern[str]` in `compiler.py`, which binds `typing.Pattern` and imports `re`
  whole, an alias of one class the rule can't tell from two; basedpyright's errors after
  `--fix --unsafe-fixes` that the plain copy lacks 68 from 73, 5 gone (the `Enum` lines) and none
  new. Read on all 47 by the next `mega-fixes` run.
- **A copy of a name each branch binds to another type** (decided 2026-11-04, left as it is: a
  join would narrow fixes). `if flag: x = 1` / `else: x = "a"`, then `y = x`, gives `y: str` as a `--likely` guess
  (`copy`), the last branch's type; `d = date(...)` / `d = datetime(...)` then `return d` a
  `datetime` where a checker takes `date`. As at HEAD. A join of the branches' types (their union,
  or the one every value fits as `rebound` takes it) would type them as a checker does, and
  withdraw or change the fixes that rest on the last branch alone. The mega runs of 2026-10-29
  have one such fix, an error in each of six steps: optuna's `params: dict[str, int | float]`,
  filled from `param`, a `str` in its other branch. Measured on 2026-11-04
  (`branch_copies.py`, since deleted, on `mega-10-30-2026-0857`): of 10,058 `copy` guesses on the 47
  corpora, 9 copy a name a statement before them binds in two or more of its arms (3 of them
  `rebound` too); 7 a test told of, 6 held, 1 differed once in 191 observations (zarr's
  `shard_dict: ShardMapping`), none blamed for an error. The optuna fix is a `dict` filled in
  branches, not a copy. Too few to build a join for; left as it is unless a run shows more.
- **A name read after branches that bind it to different types** (built 2026-12-18, replacing the
  decision above once two likely sets fell short by it on `mega-12-16-2026-2258`: pandas's
  `gen_obj`, a `constructor+returned` guess, and optuna's `params`, `copy+filled`). Past an `if`, a
  `try` or a `match`, a name the arms type anew is untyped where two arms that reach past it leave
  it different types (`scoping._visit`); arms that agree still type it. No join: the name has no
  fix, nor what copies or returns it. pydantic's 1,616 fixes unchanged. On `mega-12-19-2026-0325`
  both sets pass again (`constructor+returned` 99.0% of 104 told held, `copy+filled` 100% of 216,
  none blamed) and rejoined `LIKELY`; coverage across the mega corpora is level or up at every tier
  (certain 35.3% from 35.2, likely 47.2% from 46.2, unsafe 52.1% from 51.2), with the base and
  decorator items of the same run.
- **A `str` literal's `split()`.** `macros = """a b""".split()` was fixed `list[str]` (certain,
  `literal+method`), but typeshed's `LiteralString` overload gives a literal's `split()`
  `list[LiteralString]`, which basedpyright holds invariant against `list[str]` (5 of pygments'
  errors with the class variables). Measured on `mega-11-06-2026-0949` (`literal_split.py`, since deleted):
  33 of its 110,349 certain fixes are a one-line literal's `split()` with literal arguments, 31 in
  tests (django's `MONTHS`, `imaplib.Months`), and about 3 a literal spanning lines (textual's
  `DIGITS3X3`). Decided 2026-11-06, of writing `list[LiteralString]` or no fix: the former, though
  a later `append` of a `str` then fails under pyright. Built: `split`, `rsplit` and `splitlines`
  on a `str` literal with every argument a literal are `list[LiteralString]`
  (`members._literal_list`), from `typing` where every Python the code runs on has it (3.11),
  else from `typing_extensions` under `if TYPE_CHECKING:`; mypy reads it as `str`. A `str`
  argument keeps the `str` overload's `list[str]`.
- **A package's submodule bound by `from pkg import sub`, called through.** An installed package's
  name bound by `from pkg import sub` is the submodule where the package's `__init__` binds `sub`
  so too (`from pkg import sub`, `from . import sub`, as typeshed's `dateutil` does), not only
  where it leaves it unbound (`classnames.as_module`, which the overloads' and installed classes'
  lookups take): `from dateutil import parser`, then `parser.parse(text)`, is a `datetime`. A plain
  function's call was already typed so (`spelling.resolved`). On `mega-11-06-2026-2039`
  (`imported_reach.py`, since deleted), 1,156 "imported" bindings with no fix call `sub.f()` after
  `from pkg import sub`, 96 of them where the package binds `sub` itself: 87 the corpora's own
  functions (networkx's `algorithms.bipartite`, optuna's `logging`), which this leaves as they
  were, and 9 third-party (numpy's `ma` and `linalg`, psycopg2's `extensions`), none an overload.
  `mega-fixes-11-08-2026-0815` (`77fe292` with it, 11 minutes on 16CPU/60GB), against
  `mega-11-06-2026-2039` (`scripts/run_fixes_diff.py`): no fix withdrawn or added on the 47
  corpora, no new type error; the tier moves it shows are `77fe292`'s `documented+returned`
  (guesses now likely), and `multiprocessing/spawn.py`'s `opts`, a `returned` guess now certain,
  not this change's: the standard library is checked, not installed.
- **A callable instance's call.** A module's top-level name bound once, declared (`gettz: _GetTZ`)
  or bound (`add = Adder()`) as an instance of a top-level class of that module defined once, not
  generic, with a `__call__` declaring a return (its own or one it inherits in the module), is
  typed as a function declaring that return (`tables._called_instances`, among the module's
  `returns`): typeshed's `tz.gettz(name)` is a `tzinfo | None`, an installed or a checked module's
  alike. Before it, the same module's `add(1)` was a guess and another's no fix. On
  `mega-11-06-2026-2039` (`imported_reach.py`, since deleted) 10 "imported" bindings with no fix call a
  module-level instance whose class defines `__call__`: 9 declare no return (xarray's ufuncs,
  dask's `ufunc.sqrt`), 1 does (`dateutil.tz.gettz`). Not reached: an instance whose class is
  another module's, and a generic class's. `mega-fixes-11-08-2026-1051` (`686b2df`, 10 minutes on
  16CPU/60GB), against `mega-fixes-11-08-2026-0815` (`scripts/run_fixes_diff.py`): one guess now
  certain, textual's `value_tokens: dict[str, list[Token]]` (`css/tokenize.py`, by
  `tokenize_value = ValueTokenizerState()`, whose `__call__` it inherits), no other fix withdrawn
  or added on the 47 corpora, and the type errors the same.
- **A new `if TYPE_CHECKING:` block reads `typing` only where it's imported by then.** The block
  goes after the imports the module starts with (`imports._after`); it was spelled through any
  `import typing` the module has (`Known.type_checking`), so in urllib3's `contrib/socks.py`
  (`from __future__ import annotations`, a `try: import socks` block, then `import typing`) the
  new `if typing.TYPE_CHECKING:` ran before `typing` was bound, and the fixed module raised
  `NameError` on import (`alt-11-08-2026-1157`, every tier). Now an import bound after that line
  isn't used, and the block comes with `from typing import TYPE_CHECKING` (or `import typing`
  where that name is taken). On `alt-11-08-2026-1213` (`e095160`, 6 minutes on 16CPU/60GB)
  urllib3's tests pass after every fix as released (2,418), and the other `alt` corpora's differ
  only in the tests their `differs` lists. `mega-fixes-11-08-2026-1251` (`92ce706`, 10 minutes):
  against `mega-fixes-11-08-2026-1051`, no fix withdrawn or added on the 47 corpora and no new type
  error; against `alt-11-08-2026-1213`, the seven's fixes the same, and of their 16 type errors one
  differs: langchain-core's `openai.py:586` (a `TypedDict` key that isn't a literal), found on
  either run, traced to `url_citation: types.Citation` where `alt` traced it to `field: str`.

- **A receiver typed in the same pass.** The members of the classes an awaited call's, an item's or
  a union's type imports for type checking are taken after those types are found (`across.outside`,
  its `classes` read last), and so are a class's spelled through a module the file imports that
  re-exports it (`trio.SocketListener`; `crossed.guarded_classes`), which the file reads no
  attribute of until a fix writes the type: trio's `listener.accept()` and rich's
  `style.get_html_style(theme)` are typed in the first pass. `mega-fixes-11-08-2026-1354`
  (`9fc15b6`, 12 minutes on 16CPU/60GB): no "a second pass would still fix" on any corpus, trio's 4
  certain fixes now in the first pass, no new type error.
- **A checked package's own stubs.** A checked module's `mod.pyi` beside its `mod.py` is read before
  the source (`own_stubs`, in `modules._own`): its importers' calls are typed by the stub's declared
  returns and its classes' members, the names it imports read as imported for type checking, and
  the module's own calls where it can write the type as it is. In matplotlib 3.11.2's sdist
  (`stub_pairs.py`, since deleted) 78 of its 179 modules (tests aside) have one, their 4,325 functions
  declaring 2 returns; of its 12,875 bindings with no fix, 3,553 call a function its stubs declare
  by name (`stub_reach.py`, since deleted). Its fixes went from 7,593 to 8,934 (5,379 to 6,528 certain),
  and matplotlib's own mypy settings find no issue in its 108 checked files fixed either way (one
  process on 16CPU/60GB). matplotlib is a corpus, its sdist alone (its build needs meson and a C++
  toolchain), in `alt`; on `mega-fixes-11-08-2026-1354`, its first run, 6,252 certain fixes,
  none by a stub: a fix's copy held no `.pyi` then (`launch.copied`).
- **A checked tree's stub alone, for a compiled module.** A `.pyi` with no `.py` beside it
  (matplotlib's `_path.pyi`, `ft2font.pyi` and seven more) is read as its module for the calls the
  checked files make into it, as an installed package's stub is, before any installed copy, and
  never checked or fixed (`stubs.lone`, in `installed.with_installed`): under the nearest checked
  package above it, a stub-only subpackage's `__init__.pyi` too, or beside the checked files'
  top-level packages and modules. Measured first on matplotlib 3.11.2's sdist, matplotlib not
  installed (`lone_stub_reach.py`, since deleted): of its 11,567 bindings with no fix, 10 call straight
  into one of its 9 lone stubs' modules, and 26 more had a fix already.
  With it (`scripts/scratch/fix_diff.py --source`, guesses included, 1 worker on 16CPU/60GB), its fixes
  went from 9,613 to 9,685: what `FT2Font`'s methods and attributes give (`glyph: Glyph`,
  `sfnt: dict[tuple[int, int, int, int], bytes]`), `FT2Font` spelled `ft2font.FT2Font` where it
  was `mpl.ft2font.FT2Font`, and `foreground: int | None` where a call taken to construct a class
  guessed `_c_internal_utils.Win32_GetForegroundWindow`. matplotlib's own mypy settings find no
  issue in its 108 checked files as released, with the certain fixes or with every fix.
- **A type's import, for a class found late or named by a stub alone.** Two fixes wrote a name no
  import bound, which a corpus run, compiling a fix's files, never saw: 52 on matplotlib 3.11.2
  (`ruff check --select F821` on a copy fixed at `bcdc702`; none as released), and 6 of its fixes
  left for a second pass. A class the file names only once a later step imports it for type
  checking (an overload's return: `fig, ax = plt.subplots()`) had its members taken with the
  imports their types need thrown away, so `line1, = ax.plot(...)` was `line1: Line2D` with no
  import of `Line2D`, and `line.get_xdata()` waited for a second pass: those imports are kept, and
  each class they name is a receiver's in turn (`crossed.guarded_classes`). And a module with its
  own stub took the stub's imports for its source's (`trans: Transform` in `axes/_axes.py`,
  `v: Version` in `__init__.py`): a name only the stub imports (`Module.stub_names`) is imported
  under `if TYPE_CHECKING:` where a fix writes it (`spelling._import_for`), and the file is checked
  again in the same run once one is, the stub's types naming it writable from then
  (`crossed.binds_stubbed`, in `rounds._imports_read`). A copy of matplotlib fixed in one process
  on 16CPU/60GB has no unbound name and nothing for a second pass.
- **A module's own class named as a typing generic.** A bare `Generator`, `Type` or any other
  generic's name the module binds itself (a class, or an import from outside `typing`,
  `typing_extensions`, `collections` and `re`), or one written through a module it imports
  (`np.random.Generator`), is that, not the generic missing its arguments: for its functions'
  declared returns (`syntax.own_classes`, `declarations._Reading`), and for a fix and LVA005
  (`ImportPlan.own_names`); a class of a generic's name derived from a generic (`collections`' own
  `OrderedDict(dict)`, a test's `Deque(deque)`) still is one (`syntax.generic_named`). numpy's
  `default_rng() -> Generator` types its calls (189 on the mega corpora), mypy's `Type` over 1,000,
  pydantic 5. A generic whose short name the module has taken by an import a fix adds is written
  through its dotted module instead (`import collections.abc`, `collections.abc.Generator`;
  `ImportPlan.spell`), never beside a name the module itself binds by an import or a `class`
  statement, the one meant or the same: pandas' generator fixture `sqlite_buildin`, whose
  `Generator` numpy's took, types its 14 uses. `mega-fixes-11-08-2026-1820` (12 minutes on
  16CPU/60GB), against `mega-fixes-11-08-2026-1354`: no new type error; pandas 14 added; celery's
  bare `re.Pattern` and the standard library's `OrderedDict`, `Counter`, `ChainMap`, `Deque` and
  bare `List` withdrawn; 5 written through `collections.abc`. On the way, `1741` showed the dotted
  import beside the module's own name (streamlink's lxml `Element` guessed the standard library's, a
  new type error; twisted's `from distutils.core import Distribution` written
  `distutils.dist.Distribution`) and `1805` beside a class it defines (`_collections_abc`'s
  `Iterator`) or a function's import, each refused since.
- **Framework conventions in application code.** A call on a Django model's manager
  (`Book.objects.get()` a `Book`, `first()` a `Book | None`, `filter()` a `QuerySet[Book]` where the
  module imports Django's `QuerySet`), on a class whose bases reach `django.db.models.Model` or
  `django.contrib`, and on a Flask-SQLAlchemy model's `query` (`User.query.filter_by(...).first()` a
  `User | None`, under a `db.Model` whose `db` is a `SQLAlchemy()`), across files
  (`index.frameworks`, `values.queries`): the `framework` kind, a guess, as a custom manager or query
  may give something else, unless what's installed types the call itself (django-stubs, on a
  parameter `QuerySet[Profile]`). Measured first on the application corpora, each checked alone
  without its environment (`scripts/scratch/framework_chains.py`): 3,024 Django chains with no fix
  on four applications (5.7% to 20.2% of their bindings with none), 241 Flask-SQLAlchemy ones on
  CTFd, 62 reads of SQLAlchemy 2.0's `Mapped` (declined: too few). Built, 2,164 framework fixes on
  the same clones (healthchecks 335, readthedocs 118, Baby Buddy 132, InvenTree 1,377, CTFd 202);
  left 1,102 Django chains (most a `filter` in a module that doesn't import `QuerySet`, or a custom
  manager's method) and 44 Flask-SQLAlchemy ones. On `alt-12-19-2026-1414` and
  `alt-apps-extended-12-19-2026-1420` and `-1436` (16CPU/60GB), no suite changed by a fix and no
  type checker's new error traced to one.
- **An installed function's call by the class its signatures return** (`classed`, a guess):
  `np.array(rows)`, its arguments of no known type, an `np.ndarray`, where every signature they may
  match returns that class bare; a type variable's bound counts only beside a signature naming the
  class itself (`ReadSignature.bounded`: Django's `get_object_or_404(Check, ...)` isn't a `Model`).
  Measured first on `mega-12-19-2026-0325` (`scripts/scratch/overload_agreement.py`): 2,986 of
  numpy's 4,031 unfixed calls go to a function whose every overload returns an `ndarray`. On
  `mega-12-21-2026-1347`'s union step: 3,497 guesses, 2,576 checked, 1 blamed (0.04 per 100),
  2,077 of 2,084 told held (99.7%), the likely bars met; `call+classed` and its sets among the
  likely ones.
- **An installed typed base, reached through a base in another checked file.** A class's order
  through other checked files ended at an installed package's class, so a test class under the
  project's own `BaseTestCase(django.test.TestCase)` saw none of `TestCase`'s members; such a class
  that declares its types ends the order as its last line (`crossed.resolution`). On
  `mega-12-21-2026-1347`, healthchecks' unfixed calls on `self.client` 924 to none on a receiver of
  no type (with the `public` guesses), inventree's 60 to 32, no error blamed on either.
- **An installed private class, as its public base** (`public`, a guess). django-stubs' `Client.get`
  returns `_MonkeyPatchedWSGIResponse`, a class for type checking alone no file can import: it's
  written as its nearest public base (`HttpResponseBase`), through single bases, only where the
  function reads nothing of the name a private class on the way binds (`r.json()`); decided over
  importing the private class, which strict pyright reports (`fix/index/publics.py`). healthchecks'
  tests are traced since its suite names its `script` (`manage.py test`, no pytest run). On
  `alt-12-21-2026-1812`'s union step: 911 guesses, all checked, none blamed, 911 told, all held.
- **A Django model's custom manager or query set** (`framework`, a guess). `Book.objects.public()`,
  where `objects` is made of a checked class (`as_manager()`, a manager, `from_queryset(...)()`, or
  an abstract base model's), by the method's declared return as the calling file writes it, else by
  its body where every `return` is a query of `self`'s or what one gives (`values.query_methods`,
  `index.custom_queries`). Measured first: of 1,471 bindings with no fix calling
  `Model.objects.<method>(...)` on the Django corpora, 197 called such a method (readthedocs 131,
  inventree 52, healthchecks 10); of the query set's own methods, inventree's were refused for a
  `QuerySet` the module didn't import, so where django-stubs make `QuerySet` generic, a file naming a
  Django model is offered it from `django.db.models` for type checking (`across._query_set`):
  healthchecks' `QuerySet[...]` fixes 11 to 40, inventree's 0 to 116. Against HEAD in one process:
  healthchecks 11 more (`Profile.objects.for_user(...)` a `Profile`, `Project.objects.for_api_key`
  a `Project | None`), none lost; readthedocs none, its environment having no django-stubs, so no
  `QuerySet[Model]` it can write, and its `create_key` and `invite` returning other things;
  inventree none, its 52 being Django's own managers' (`ContentType.objects.get_for_model`).
- **A generic function matched by its arguments** (item 52). A
  function of one signature returning a type variable a parameter binds is read as its overloads
  are (`declared._generic`): alone (`def unwrap(self, value: T) -> T`, pydantic's
  `smart_deepcopy(obj: Obj) -> Obj`), inside a parameter's generic class (`first(xs: list[T])`,
  `pick(d: dict[K, T])`, django-stubs' `QuerySet[_T]`), bound by the argument's type arguments by
  their places as a receiver's `self` is matched (`Accepts`' `g`, `receivers.argument_matches`),
  installed packages' signatures and checked files' alike, none where the variable is a union's
  member (`T | None`, which a checker binds to part of the type); and a return of it inside a class
  (`def wrap(value: T) -> list[T]`, `own_overloads._templated`). Against HEAD in one process: the
  standard library the same; pydantic 1 more certain fix (`json_schema =
smart_deepcopy(list_schema)`); pandas 152, each `pd.read_excel(...)` a `DataFrame`, its other
  overload's `dict[IntStrT, DataFrame]` now read (4 `view(dtype)` fixes through a union member,
  right but refused); healthchecks' two `get_object_or_404(...)` a `Check` and a `Channel` (item
  45), with 44 more `QuerySet[...]` fixes from the type-checking import of `QuerySet`. On
  `mega-12-22-2026-1225`'s union step the sets hold their bars: `call` 644 checked, none blamed,
  97.9% of 435 told held; `call+classed` 705, none, all 571 held (`builtin+call+classed`, 62
  checked, none blamed, holds 48 of 51, 94.1%). Measured before it (`scripts/scratch/fixes_gaps.py`,
  by the callee's last name, an upper bound that `items` and `get` of other classes fill): 4,050
  bindings with no fix calling such a function on the corpora with a checkout, 1,434 of them typed
  by a checker's hint on the union step; on that run 4,032 and 1,433.
- **`echoed`'s overridden hooks** (item 47). A method a class under its own
  in any checked file binds again isn't echoed (`fix/index/overridden.py`, `Known.overridden`):
  pandas's `npvalue` (`_validate_setitem_value`, overridden in other files) and `op: ast.cmpop`,
  both blamed on `mega-12-21-2026-1347`. Against HEAD in one process: pandas's 3 `echoed` guesses
  withdrawn, the standard library and pydantic the same. On `mega-12-22-2026-1225` none of the
  union step's 9 `echoed` guesses is blamed, and `npvalue`'s error is gone from every step.
- **An untyped package's alias of a function** (item 51). `G(Project)` after
  `from django_dynamic_fixture import G`: the package's `G = get` takes `get`'s signature as it is
  where it's assigned (`declared._function_alias`), so the call is `get`'s, a `Project`
  (`declared`); a name bound to anything else later has none. No corpus calls such an alias; the
  stand-in package's test holds it. Against HEAD in one process, with item 55's and the traced
  reading below: the standard library, pydantic and pandas the same (pandas's 152 more fixes in
  the same run are item 52's `read_excel`).
- **A class imported for type checking, its members read in the same run** (item 60).
  `mega-12-22-2026-1225` ended on one problem: textual's certain step left a second pass one fix,
  `await_remove = self.query("ListView > ListItem").remove()` in `widgets/_list_view.py`. The
  file's `items = self.query("ListItem")` is typed `DOMQuery[Widget]` first, importing `DOMQuery`
  under `if TYPE_CHECKING:`, and a file takes a class's members only once it spells the class
  (`crossed._take`). A round checks such a file again (`rounds._imports_read`), but asked
  `crossed.reads_imported` about a fix's plain imports alone, and that counted a class's members by
  the plain tables, which hold none of a decorated generic class's methods (`generic_members`). Now
  the guarded imports are asked about too, and a generic class's own members counted. A second pass
  over a fixed copy of textual leaves nothing (`scripts/scratch/probe_rounds.py` prints the rounds a
  file is checked in); fixed as a run's step fixes them, one worker on 16CPU/60GB
  (`second_pass_copy.py`), the standard library (37,451 certain fixes), pydantic (1,204, and 1,618
  with guesses) and pandas (18,373) are as that run had them, a second pass leaving none.
- **mypy as a hint source, with a project's own plugins** (roadmap items 58g and 58l).
  `--infer-with mypy`: mypy has no server, and `dmypy inspect` answers one location at a time over
  a socket, so the project's own mypy is run once a round over the round's files, each read
  through a shadow (`--shadow-file`) with `reveal_type(name)` after each plain assignment to a
  name; what it reveals is the name's hint, its classes' full names the imports it offers
  (`constricter.cli.lsp.reveal`, `revealed`). The measure it rests on (`mypy_reveals.py`, since
  deleted; one process on 16CPU/60GB): one whole run with the reveals takes 3 seconds on
  healthchecks and 2 on mealie; of the 822 plain assignments `--fix --unsafe-fixes` leaves on
  healthchecks after basedpyright's, ty's and pyrefly's hints, mypy types 344 with no `Any`, 113 of
  them only with django-stubs's plugin (a model's fields and managers), where Django's own test
  apps had shown the plugin adding nothing (2026-11-11); pydantic's plugin types none more on
  mealie (283 of 989 with it and without); inventree's environment has no mypy. Built, on a whole
  copy of healthchecks with its own `mypy.ini` (`scripts/scratch/mypy_hints.py`, one process on
  16CPU/60GB): 4,201 fixes from 4,088 with the three servers' hints alone, in 33 seconds from 30,
  none lost; 98 rest on mypy's hint (`dict[str, Collection[str]]` 36, `dict[str, str]` 9, the
  plugin's `QuerySet[Flip, Flip]`, `QuerySet[Member, tuple[int]]`, `list[Check]`), and the
  project's own mypy finds the same 10 errors in the copy fixed with them as without. The
  corpus runner's copy holds a package without its project's settings, so mypy runs there with no
  plugin: 4,133 fixes from 4,089 (`second_pass_copy.py`), a second pass leaving none.

  Its first corpus run, `super-mypy-12-24-2026-0833` (`tests/corpus/runs/super-mypy.toml`: the
  `super` corpora, mypy 2.4.0 asked after the three servers, a fix's copy taking its project's
  mypy settings; 77 minutes on 16CPU/60GB, 4 jobs, 7 steps at once):
  - mypy's step finished on 44 of the 49 corpora: 150,972 fixes from `--unsafe-fixes`'s 138,767,
    where basedpyright's has 154,913, ty's 154,083 and pyrefly's 159,444, in 2,024 seconds of
    steps against 2,635, 1,406 and 1,341 (some rounds' hints read from the store). pandas is the
    longest, 767 seconds holding 6.81 GB.
  - It stopped on 5, each a mypy run that couldn't finish: the standard library (`A user-defined
top-level module with name "abc" is not supported`), twisted (Python 2 source: one file's
    syntax error ends mypy's run), strawberry-graphql (its `mypy.ini` sets `install_types`, which
    mypy refuses beside `--no-incremental`), and an internal error of mypy's on streamlink
    (`session/http.py:112`, a `match` on a starred subject) and on healthchecks (no line; the
    command reports mypy's last line alone, which there names no cause). The union step asks mypy
    too, so it stopped on the three of them that have one.
  - The union's fixes on the 35 corpora where it ran in both runs: 120,497, from
    `mega-12-23-2026-1948`'s 119,996 without mypy. Its sets on 33 packages: `agreed+checker` 5,556
    checked, 7 blamed (0.13 per 100), 98.4% of 5,477 held; `checker` 2,588 checked, 31 blamed
    (1.20), 95.4% held; `agreed+checker+unseen` 115 checked, 10 blamed, 80.5% held.
  - New type errors in the union step against that mega run's: sqlalchemy 34 from 11, beets 8 from
    4, requests 18 from 17, pydantic 1 from 0, the other corpora's unchanged. Two of mypy's
    reveals are behind most of them: a name bound to a module, revealed `types.ModuleType` and so
    annotated (sqlalchemy's `elements = util.preloaded.sql_elements`, 9 errors, the module's
    members then `Any`), and a union alias, revealed `types.UnionType[...]` (beets's `SQLiteType`,
    mealie's `IPAddress` and `IPNetwork`, langchain-core's `PathLike`: 21 errors in mypy's own
    step, the alias no longer a type). The rest of mypy's step's blamed 43: langchain-core's
    `Output | None` on a name later raised (4), mealie's and beets's 2 each, requests's 3,
    pydantic's and sphinx's 1 each.

  Built from that run, each checked on a copy of its corpus fixed as the run's step fixes it
  (`scripts/scratch/second_pass_copy.py CORPUS --unsafe-fixes --infer-with=mypy`, one process on
  16CPU/60GB):
  - A reveal of `types.ModuleType` or of `types.UnionType[...]` is no hint: beets's `SQLiteType`
    stays an alias, 155 of its fixes resting on mypy's hints.
  - A file that doesn't parse is read by mypy as an empty one, in every round after the one that
    had it (a round read from the hint store too): a later round asks about fewer files, and
    twisted's stopped on `conch/ssh/session.py` while only its own round hid it. Twisted's step
    finishes, 358 fixes resting on mypy's hints, a second pass leaving none.
  - A run mypy can't finish costs its hints alone: the command warns with what mypy said, doesn't
    run it again, and keeps none of that round in the hint store. A mypy that can't be started
    still stops the command.
  - A project's `install_types` is turned off for the run (`--no-install-types --interactive`),
    in place of the cache folder proposed: with a cache mypy takes the setting, then installs the
    stub packages it misses into the project's environment and checks again. strawberry-graphql's
    step finishes, 124 fixes resting on mypy's hints.
  - The error keeps all mypy wrote to standard error and the last 100 lines it printed that
    reveal no type, its traceback among them (`--show-traceback`). Read with it, neither of the
    two internal errors is constricter's: streamlink's is an assertion of mypy 2.3.1's (its
    environment's own; the 2.4.0 in the run's `facts.toml` is the runner's) in
    `_get_recursive_sub_patterns_map`, on `match sock.family, *option:`; healthchecks's is
    django-stubs's plugin importing `hc/settings.py`, which opens `CHANGELOG.md` beside the
    package, a file the runner's copy doesn't take. Both steps now warn and go on, 1,495 and 3,762
    fixes without mypy's hints. The standard library's wasn't run again.
  - `hinted_memory.HINTED_SIZES`'s mypy is fitted to the run's 40 steps that finished, asked
    afresh, the two corpora of notebooks left out (`scripts/scratch/fit_hinted.py`, least squares
    in bytes): 0.11 GB, 284 bytes for each byte of the corpus's Python and 34 for each of its
    imports, from the guess's 1.57 GB, 225 and 47. The steps held a median 1.14 of the fit, at
    most 2.45 (ctfd's 0.73 GB, 0.50 of them its check's); matplotlib 1.13, readthedocs 1.10,
    polar 0.91.

  The run again with them, `super-mypy-12-24-2026-1225` (`c36f923`, no changes; 126 minutes on
  16CPU/60GB, 4 jobs, 7 steps at once, the 49 minutes more inventree's tests: its released tests
  failed 11 where the union's failed 10, so each step's fixes were tested, 8 minutes to 19 each,
  where the first run implied them from the union's):
  - mypy's step finished on all 49 corpora: 216,572 fixes from `--unsafe-fixes`'s 203,938, where
    basedpyright's has 229,633, ty's 226,004 and pyrefly's 234,526, in 2,534 seconds of steps
    against 3,901, 1,733 and 1,647. On the first run's 44, 150,856 from its 150,972, the two
    reveals no longer hints. Twisted's has 7,673 fixes and strawberry-graphql's 1,041.
  - It warned on three, as built, each step going on without mypy's hints: the standard library
    (51,745 fixes), streamlink (1,495) and healthchecks (3,762). The union step finished on all 38
    corpora that have one, those three's with the warning.
  - The union's fixes on the 35 corpora of the comparison: 120,392, from the first run's 120,497
    and the mega run's 119,996. Its sets on 36 packages: `agreed+checker` 6,083 checked, 8 blamed
    (0.13 per 100), 98.4% of 5,830 held; `checker` 2,785 checked, 24 blamed (0.86, from 1.20),
    95.4% held; `agreed+checker+unseen` 115 checked, 10 blamed, 80.7% held.
  - No type error is blamed on a `ModuleType` or `UnionType[...]` annotation. The union step's new
    errors are back at the mega run's on sqlalchemy (11) and beets (4), requests's 18 and
    pydantic's 1 as in the first run. mypy's own step: 13 errors blamed on its hints, from 43, the
    13 the reveals didn't explain; its new errors are `--unsafe-fixes`'s on sqlalchemy (1), mealie
    (9) and beets (14). No step's tests differ from the released ones.
  - Memory: every mypy step was sized from the first run's record, none from the new estimate,
    and 37 of the 49 held more than given: by up to 1.3 GB (polar's 2.21 of 0.91, readthedocs's
    3.43 of 2.14), and 4.6 on the standard library, sized from the step that had stopped. A step
    that wants two CPUs and starts with one is given half its memory (`Slots.share`), a server's
    share where each CPU has one, and half of what mypy's one process holds. This run's own fit
    (`fit_hinted.py`, 44 steps): 0.09 GB, 271 and 34, the steps a median 1.15 of it.

  Built from that run:
  - A step asking only a checker with no server starts with all it wants (`Plan._hinted`): mypy's
    one run holds its memory on any CPUs, so there's no server's share to start short on.
  - A corpus's suite names the files of its checkout a fix's copy takes with its settings
    (`copied`, `launch.copied`): healthchecks's `CHANGELOG.md`. With it mypy's run finishes there:
    4,117 fixes from the 3,762 without its hints, no warning (`second_pass_copy.py`, 27 seconds in
    one process on 16CPU/60GB).
  - `--max-fix` asks mypy too, where one is found and runs: a run it can't finish no longer stops
    the command.

  The 13 errors blamed on mypy's hints, read in each corpus's source, with mypy on the shapes:
  - requests's 3 and pydantic's 1: mypy types a name by its first assignment and reports the
    others as errors of its own, where pyright, both projects' checker, joins them
    (`charset_normalizer_info = {"version": None}`, then a `str`'s; `chunks`, bytes then decoded;
    `netrc_locations`, a tuple or a generator; `rebuilt_extra_info`, optional in its other branch).
  - langchain-core's 4: `Runnable.batch` declares `list[Output]` whatever `return_exceptions`, and
    mypy reveals a type variable narrowed by `isinstance(r, Exception)` as the variable, so the
    name later raised is `Output | None`.
  - mealie's 2: `prefs` and `group` rest on `repos`, a local an earlier round typed by a guess
    (`get_repositories` declares no return), which mypy then reads through: code mealie's own mypy
    never checked.
  - beets's 2: `dist_color = match.distance.color`, a property declaring `ColorName`, an alias of
    14 string literals; mypy reveals the literals, the hint widens them to `str`, and `colorize`
    takes the alias.
  - sphinx's 1: `ast.parse(..., mode='func_type')` is an `ast.FunctionType`, as typeshed has it;
    sphinx's `signature_from_ast` declares that parameter an `ast.FunctionDef`.

  Built from them, each cause but sphinx's, and checked on a copy of its corpus
  (`second_pass_copy.py CORPUS --unsafe-fixes --infer-with=mypy`, one process on 16CPU/60GB,
  against the run's step; of the five corpora's 8,140 fixes 14 are gone, 9 of them the names
  read):
  - A name mypy reports an error on, on a line where its scope assigns it again, has no hint from
    it (`reveal.Shadow.again`). requests's three names and pydantic's one are left unfixed: 218
    fixes from 222, and 1,764 from 1,769.
  - A hint naming a type variable is no fix for a name its function raises, or raises from
    (`rules.hints`, any checker's). langchain-core's four are left unfixed: 2,247 from 2,251.
  - A hint read through a name an earlier round of the run annotated by a guess is `unseen`, the
    names told to the next round with its hints (`Hints.guessed`, `runs.guessed`): the annotation
    is followed to the call it's bound to, as the plain assignment was. mealie's `prefs` and both
    its `group`s are `checker+unseen`, its 2,651 fixes the same.
  - Two or more literals alone, as mypy reveals an alias of them, are no hint (`revealed.hint`).
    beets's `dist_color` is left unfixed: 1,246 from 1,247.

  The run with all of it, `super-mypy-12-24-2026-2236` (`4762304`, no changes; 82 minutes on
  16CPU/60GB, 4 jobs, 7 steps at once), against the one before:
  - mypy's step finished on all 49 corpora, 216,832 fixes from 216,572, in 3,355 seconds of steps
    against basedpyright's 4,300, ty's 2,331 and pyrefly's 2,117. healthchecks's has 4,117 from
    3,762 and no warning; the standard library and streamlink warn, alone.
  - Of the 13 errors blamed on mypy's hints sphinx's is left, and mealie's 2 are under
    `checker+unseen`: 73 errors in the step's changed code from 83, healthchecks's 6 the ones it
    has without the hints. No step's tests differ from the released ones.
  - The step has 95 fewer fixes on 21 corpora: the five corpora's 14 as on their copies, and
    81 on 17 more (matplotlib 21; django and pip 9 each; twisted and textual 8; pandas, inventree
    and yt-dlp 5; polar 3; attrs, click, fastapi, pytest, botocore, pygments, sphinx and ctfd 1).
    Those 17 by fix (`scripts/scratch/step_fixes_diff.py`; each lost one read in its source, and
    mypy's own output on 30 of them, `scripts/scratch/reveal_probe.py`): 86 lost, 5 gained, 2 with
    another annotation.
    - 67 by the error where a name is assigned again:
      - 55 wrong. 39 had an annotation a later value of the name doesn't fit (ctfd's
        `challenge_id_filter: tuple[()]`, then a one-tuple; django's `rhs: OrderedSet`, then a
        list; pip's `reason: str`, then an `Any | None`), and 16 followed from such a name: 11
        unpackings of matplotlib's `get_xdata`, which returns arrays or lists, a loop over its
        `mappings`, twisted's loop over `b` and its `label`, and botocore's `create_serializer`.
        One of the 39 only in the second round (`reveal_rounds.py`): django's `form_template:
str`, whose first arm mypy takes for unreachable till the first round has written
        `add_form_template: str | None`, and whose other arm then assigns `None`.
      - 10 right, taken by an error on the line that isn't about the name, mypy revealing the
        annotation: `[arg-type]` 7 (matplotlib's `targetbb` twice, `total_frames` and `colls`,
        inventree's `datamatrix` and `token`, pip's `p`), `[attr-defined]` 2 (pip's
        `all_candidates`, twisted's `epage`) and `[operator]` 1 (django's `n_prec`).
      - 2 right, by an `[assignment]` error all the same: attrs's `converter: Converter | None` and
        matplotlib's `name: str | None`, each a join of what mypy reveals with the value it then
        refuses.
      - The error's code doesn't part them: of the 17 wrong ones probed 16 are `[assignment]`, and
        django's `kwargs: dict[str, bool]`, then a dict of other values, is a `[dict-item]`.
    - 19 by the literals: a name of one binding, or sphinx's of two, typed `str` or `int` where
      its value is an alias of literals (click's `rv = shell_complete(...)`, a `Literal[0, 1]`;
      pandas's `kind = dtype.kind`).
    - None by a raised name's type variable, and `unseen` takes no fix.
    - The 5 gained are guesses of the fixes' own where the hint went (`rebound`).
    - Of the 2 with another annotation, pip's `pat` is `re.Pattern[str]` where it's first bound to
      a pattern of bytes, `re.Pattern[bytes]` before. By rounds, on a copy of pip
      (`scripts/scratch/reveal_rounds.py`): in the first, mypy reports the second assignment, the
      rule leaves no hint, and `_CLEAN_HEADER_REGEX_BYTE: re.Pattern[bytes]` is written. The module
      imports `bytes` and `str` from requests's `compat`, which binds `bytes = str` first, in its
      Python 2 arm, so to mypy the constant is then a `Pattern[str]`: in the second round it
      reveals `re.Pattern[str]` at both assignments with no error, and that hint is written.
      Before the rule the first round's `re.Pattern[bytes]` was written at once, the second
      assignment not fitting it.
    - Of the 17 only click, pandas and sphinx are type-checked after the step, and their 8 lost
      fixes, all the literals', had no error blamed on them in the run before. No error could be
      blamed on the other 78.
  - The union on its 36 packages (`guess_report.py`): 120,206 fixes from 120,103. `agreed+checker`
    6,094 checked, 7 blamed (0.11 per 100), 98.4% of 5,844 held; `checker` 2,868 checked, 24
    blamed (0.84), 95.5% held; `agreed+checker+unseen` 115 checked, 10 blamed, 81.0% held. Its new
    errors are the run before's but requests's 17 from 18 and pydantic's none from 1.
  - Memory: one mypy step of the 49 held more than it was given, from 37, healthchecks's 1.28 GB
    of 1.19, sized from its step without hints. The standard library's was given 6.46 GB and held
    5.18, polar's 2.76 and 2.22, readthedocs's 4.29 and 3.42.

  Found probing those fixes (`reveal_probe.py` on matplotlib's `tests/test_typing.py`, checked from
  its `lib` folder): mypy reveals `runtime_rc_keys` as a `set` of its `rcParams` keys' 330
  literals, and `revealed.hint` ran out of frames unparsing the union, a `RecursionError` nothing
  caught, where a corpus run's copy reveals `set[Any]` there. A union's members are now read and
  written one after another (`revealed._members`, `_shown`), `ast.unparse` writing the rest: the
  hint is `set[str]`, its literals widened as any hint's are.

- **Checkers agreeing on a type the project's own checker doesn't see** (roadmap item 49).
  `agreed+checker` failed the blamed bar on the same 24 errors two mega runs running, of three
  causes, each read from the union step's new errors and the checkers' own hints
  (`scripts/scratch/raw_hints.py`):
  - A hint naming a class by another's name (hypercorn's `list[Event]`, h2's where the file's
    `Event` is its own; urllib3's `HTTPResponse`; marshmallow's `URL`, bound in the file by
    `URL = Url`; langchain's `type[BaseModel] | type[BaseModel]`, pydantic's and pydantic.v1's).
    `offers` now reads which class a checker means from its edit's dotted text and its label's
    locations (`_dotted`, `_meant`), takes a name the file binds itself for the file's
    (`_own_named`), and drops a union showing one member twice (`_repeats`).
  - A numpy value hinted `bool` (optuna's `maybe_prune`, nibabel's `mask_arr`, pandas's `clean`):
    pyrefly labels numpy's `bool` as `bool`, so a builtin's name the edit places in another
    module is that module's class (`offers._misbound`), written `np.bool` where the edit has it.
  - A right type mypy never checked (mealie's 10: each value through `get_repositories(session)`,
    a checked function declaring no return, which mypy reads as `Any`): not refused, but marked
    `unseen`, a set of its own (`rules.hints._unseen`), where the value rests on such a call, on a
    property declaring no return read on `self`, or on an attribute stored from such a call, the
    class's own or a base's in the module or another checked file
    (`rules.widened.unseen_members`, `index.beyond.unseen`).

  On `mega-12-23-2026-1948`'s union step, against `mega-12-22-2026-1225`: the run's new type errors
  are 945 from 968 (marshmallow 0 from 4, langchain 14 from 21, optuna 12 from 16, nibabel 11 from
  15); mealie's 7 left in `agreed+checker` are in `agreed+checker+unseen` (155 checked, 10 blamed,
  6.45 per 100, 82.7% held), and `checker+unseen` has none blamed of 102 checked. `agreed+checker`
  itself has 12 blamed of 9,703 checked (0.12 per 100, from 19 of 9,788), each an exposure the
  roadmap's items 10 and 48 hold: pandas 4, litestar 2, and one each on sqlalchemy, strawberry,
  sphinx, altair, nibabel (`mode`) and narwhals (`_how`).

- **A name bound again to a value of no known type, its later uses unchecked** (roadmap item 46).
  A first binding's fix is a guess (`rebound`) where a later binding's type isn't known, and a
  checker holds every later use to the annotation. `late.rebinds` refuses it by pattern: a call on
  the name itself, an operator, an empty display, another arm, a loop's target past the loop, and
  a subscript the fix's class can't take (`rebound.misread`: readthedocs' 21 errors); an attribute
  the class lacks (`build = resp.data`, then `build.items()`), a call or an iteration still pass.
  The subscript check refuses only where the class's members are known and lack `__getitem__` (a
  first one, by a list of builtin names, withdrew 156 right guesses on pandas, `DataFrame` 66
  among them): readthedocs' `declared` errors 28 to 7, 4 fixes withdrawn. A subscript in the
  binding's own value reads the value before (`obj = obj["A"]`), and isn't counted. The two right
  guesses it still withdrew (`test_enum.py`'s `enumdict = EnumDict()`, pandas's
  `tests/indexes/datetimes/test_indexing.py`'s `index = date_range(...)`), a `__getitem__` from
  `dict` or from `Index` in another file not being among a class's known members, came back with
  a class's members through every base (roadmap item 57).

  Of `mega-12-21-2026-1347`'s 197 blamed errors 38 are `[assignment]`, and 17 on the union step
  were counted as a later binding of another type the hints alone could have said
  (`types-infer-union.json`, an `[assignment]` error after the fix's line: httpx's `item`, rich's
  `renderable`, `end_section`, `streams` and `compiled`, healthchecks' `v` twice, sqlalchemy's
  `token` and `dialect_options`, websockets' `valid_credentials`, litestar 2, pandas's
  `concatenated` and `key`, strawberry's `field_type`, mypy's `else_type`, urllib3's
  `left_chunk`); the rest of the 38 are the `text` guesses, numpy's `bool` and the name clash
  (roadmap items 48 and 49). basedpyright hints each binding apart (`scripts/scratch/raw_hints.py`
  on a name bound to an `int` and then a `str`: `: int`, then `: str`), and a later binding of no
  known type already took its checker's hint as its guess where the hint is a fix `--fix` would
  write (`assign`'s `_unvalued`, a loop's or an unpacking's target); a hint it takes as no fix
  (vague, too deep: httpx's tuple) left the binding unknown, and the first fix a `rebound` guess.
  Built: such a later hint, whatever `--fix` makes of it, takes the first fix where it's another
  type (`late._hinted_misfit`; `Unknown` and `Any` say nothing).

  On `mega-12-22-2026-1225`, the first run with it, 16 of the 17 are still there (mypy's
  `else_type` alone gone; the union step's `[assignment]` errors 41 to 37), and read from the
  sources they were never later bindings: the count set a fix's line in the file before the fixes
  against an error's line after them, which the imports and declarations written above move down.
  Each of the 16 is one binding whose value mypy types wider than the fix: a checker's hint
  (rich's `end_section = row and row.end_section`, hinted `bool | None`, a `Row | bool | None` to
  mypy; its `streams`, one platform's arm of a conditional; websockets'
  `check_credentials(...)`, an `Awaitable[bool] | bool`; urllib3's `left_chunk`, sqlalchemy's
  `token` and its `dialect_options`, a `dict[str, str]` filled with more, rich's `compiled`,
  pandas's `concatenated`, litestar's 2, strawberry's `field_type`) or `--fix`'s own guess for a
  loop's target (httpx's `item`, rich's `renderable`, healthchecks' `v` twice, pandas's `key`).
  That is the guess kinds' exposure and the checkers' disagreement (roadmap items 48 and 10):
  closed, the hinted check kept.

- **The guess kinds far over the blamed bar, each one's cause** (roadmap item 48). On
  `mega-12-21-2026-1347`'s union step, per 100 checked: `reads` 3.45, `text` 2.50, `returned` 1.45,
  `optional` 1.38, `comprehension` 0.71, `unpack` 0.62, `loop` 0.55, `joined` 0.56, `checker` 0.45,
  the bar under 0.1. Its 197 blamed errors read one by one (`[arg-type]` 47, `[assignment]` 38,
  `[attr-defined]` 14, `[index]` 11, `[return-value]` 10), most are exposure: a right annotation
  whose value now meets a signature the code broke under `Any` (healthchecks'
  `delete_objs: list[DeleteObject]` passing a `str | None` where `str` is declared, mealie's
  `UUID | None` as a dict's key, pandas's `frozenset[str]` for a `set[str]`). Built for the causes
  that weren't:
  - no `text` guess where another argument is typed by a type variable (beets' `path: AnyStr`,
    its paths `bytes`; `overloads._variable`, `Known.type_vars`);
  - no hint naming what the module's top level binds to a plain value (urllib3's
    `SSLContext = None`), nor for a module-level name a `class` or `def` declares in another arm
    (pydantic's `IPvAnyAddress`; `hints._misbinds`, `doubts.top_level`);
  - `TypeAlias` only for a value with no call, number or `bytes` outside a `Literal` (nibabel's
    `MAX_FLOAT`; `hints._type_expression`);
  - no hint naming a type through a stub that imports it without re-exporting it (pandas's
    `lib.ArrayLike`; `offers._unexported`);
  - no hint for a display naming, as a type, a name the display holds, with no `type[...]` in it
    (`hints._holds_its_type`): basedpyright prints a class object read through a name the module
    binds to the class as that name, so pandas's `_py_parsers_only = [_pythonParser]` was hinted
    `list[_pythonParser]` and requests' `basestring = (str, bytes)`, under `str = str`, a
    `tuple[str, bytes]`; another checker's hint is then taken (pyrefly's
    `list[type[PythonParser]]`).

  On `mega-12-22-2026-1225` the first four's errors are gone (beets' 24, pydantic's, urllib3's,
  nibabel's, pandas's): the run's new type errors 1,033 to 968, the union step's 238 to 218. Not
  built: `returned`'s `session.http.get(..., schema=...)` on streamlink, a declared return its
  arguments override (declined). Built after it (roadmap item 63), the other shape of
  basedpyright's printing: no hint for a call's result naming, whole or as its union's member, an
  alias of a class's type (`hints._aliased_class`). uvicorn's `instance = self.app(scope)`, `app`
  an `ASGI2Application` (`type[ASGI2Protocol]`, an alias another file defines), was hinted
  `ASGI2Application`, the alias its class was read through, where it's an `ASGI2Protocol`: 4
  errors on `mega-12-23-2026-1948`'s union step, every traced value differing. A module's own
  such aliases are read from its top level (`doubts.class_aliases`: `Application = type[Runs]`,
  annotated or not, under an `if` or a `try` too), those it imports from where the index finds
  them defined (`Module.class_aliases`, `project.class_aliases`, through re-exports and imports
  for type checking alone). With every checker's hints (`scripts/scratch/fix_diff.py
--option=--infer-with=basedpyright,pyrefly,ty`, one worker on 16CPU/60GB): uvicorn 376 fixes to
  375, `instance` alone withdrawn; pydantic 1,916, unchanged. Exposure is counted apart (the roadmap's Decisions, 2026-12-25):
  `scripts/guess_report.py` has an `Exposed` column, a guess with an error whose every traced
  value held to the annotation, left out of the blamed errors, the guesses blamed and the bar;
  `--exposed KIND` lists them, and a guess no test told of stays blamed. On
  `mega-12-23-2026-1948`'s union step, blamed per 100 checked and exposed: `checker` 0.20 and
  26, `loop` 0.40 and 3, `returned` 1.12 and 3, `unpack` 0.50 and 1, `rebound` 0.11 and 2,
  `joined` 0.14 and 3, `comprehension` 0.73 and 0, `optional` 0.35 and 3, `text` 1.27 and 0,
  `reads` 0 and 0; the likely tier 0.05 and 12, the others 0.19 and 33, the certain fixes 0.03
  and 6.

- **An untyped package's function returning the class it's passed** (roadmap item 44).
  `django_dynamic_fixture.get(Model, ...)` was the top unfixed imported call on
  `mega-12-19-2026-1958` (readthedocs' 973, and `new` 9): the package has no `py.typed`, and
  declares `get(model: Type[INSTANCE_TYPE], ...) -> INSTANCE_TYPE`, which a typed package's call
  binds (`get(Project)` a `Project`). A function of one signature returning the class a `type[T]`
  parameter takes keeps its signature and its module's type variables
  (`installed.as_untyped`, `ReadSignature.guessed`), and a call matched by it is a guess
  (`declared`). readthedocs' sdist `requires` its pinned test requirements (`corpora.toml`), so
  the package is installed where it's checked: on `alt-12-21-2026-1812` 891 of its
  `get(Model, ...)` calls are fixed, one left, and on `mega-12-22-2026-1225` its unsafe step makes
  1,032 `declared` fixes (3,475 fixes to 4,606). It has no suite (its tests run past a run's 900
  seconds on 2 workers), so no run type-checks or traces it and no guess of its is held to a bar;
  the other 198 `declared` guesses on `mega-12-21-2026-1347`'s union step (xarray 119, dask 70)
  had no error blamed, 7 checked, 15 told, all held. Checked once instead
  (`scripts/scratch/declared_errors.py`: basedpyright, standard mode, in its environment, a copy
  fixed with `--unsafe-fixes` without `declared` against one with it): 28 new errors, none gone.
  21 were one pattern in `rtd_tests/tests/test_api.py`, `build = get(Build, ...)`, then
  `build = resp.data` and `build["state"]`: `rebound.misread` asked only a class whose every base
  was in sight, and a model's ends at Django's `Model`. `classmembers.whole` now reads an untyped
  installed class's body and each body above it (`plain.untyped_bodies`, by the bases its module
  declares, a metaclass passed over), as a type checker reading the package's code does, so
  `Build` has no `__getitem__`: 28 new errors to 7 for the 4 `build` fixes withdrawn (4,605 fixes
  to 4,601, `scripts/scratch/fix_diff.py`); pydantic (1,151) and pandas (48,067) unchanged, one
  worker on 16CPU/60GB. Tried for the 7 left, and reverted: a `declared` guess of a name bound
  once refused where the function takes an attribute the bodies above its class don't bind. It
  withdrew 216 of the 1,032 and none of the 7: a model's reverse relation and `id`
  (`project.versions`, 103 of them) are bound by no body yet bring no new error, and a class under
  an installed one has few bodies in the index (`User`: one name). The 7 are left as they are (the
  roadmap's Decisions, 2026-12-25): a reverse relation read through an attribute
  (`self.socialaccount.remote_repository_relations`, 2), a `ForeignKey`'s attribute
  (`organization.slug`, 1), and a form made by its class's `__new__` (`TranslationForm`, 4); refusing
  every `declared` guess of a class under an untyped package's would have withdrawn about all of
  the 1,032 for them.

- **A class's members through every base** (roadmap item 57). Member lookups stopped past a base
  out of sight, and a class's known members were what its body and its own module's bases bind:
  the two right guesses the subscript check withdrew (`EnumDict` under `dict`, `DatetimeIndex`
  under `Index` in another file) were this. Built, each consumer measured apart, one worker on
  16CPU/60GB (`scripts/scratch/fix_diff.py`):
  - for `rebound.misread`, `classmembers.whole` (the checked files' line, a typed installed
    class's tables, `dir` of a builtin base, an untyped installed class's bodies, `None` past any
    other) and `Read.whole` for the module's own classes: on `enum.py` with `test_enum.py`,
    `enumdict` is a guess again, and on pandas `test_indexing.py`'s `index` is, 48,066 fixes to
    48,067, none lost; pydantic unchanged;
  - for the inherited lookups of a module's own classes, a builtin base (`dict`, `list`,
    `Exception`, `dict[str, int]`), which ended every search, is passed for a name no builtin base
    of the module has (`inherited.Lineage.builtin`, by `dir`; `self.helper()` under
    `class Table(dict, Mixin)`), what the builtin has itself left untyped; and another file's
    class above a builtin base alike (`crossed.resolution` passes one the module doesn't bind
    itself, what comes after it taking none of the builtin's names: `wide.far()` under
    `class Wide(Table)`, another file's `class Table(dict, Far)`). No fix gained or lost on
    pydantic (1,151) or pandas (48,067): a base written after a builtin one is rare;
  - a builtin base given type variables (`class LimitedDict(dict[KT, VT])`) is passed, its own
    members untyped, `KT` meaning nothing outside the class; inside it pydantic's `to_remove` is a
    `list[KT]`, 2 fixes.

  Not built, for `reads`: a class another file defines given its members through every base in
  sight and its ancestors among the classes the file names, the base taken of a base and its
  subclass that both have what's read; a class with a base out of sight keeping its known members
  (the roadmap's Decisions, 2026-12-25). Tried, with the signature code too
  (`--option=--extend-select=LVA015 --option=--all-scopes`): pydantic 1,617 fixes, unchanged;
  pandas 48,724 to 48,743, 26 gained and 7 lost, 4 others the same under other kinds. The 7 lost
  were right: a parameter only one class could be while the tables were short (`actual.index`,
  `.drop` and `.T`, a `DataFrame`) fits `Series` too once each has its bases' members, and
  nothing parts them. Of the 26 gained, 4 are written as a base the value is a subclass of
  (`df3 = df.copy()`, a `pd.core.generic.NDFrame` where `df` is a `DataFrame`, then passed to
  `assert_frame_equal`; a `DatetimeLikeArrayMixin`): a base taken over its subclasses suits a
  module's own classes, and across a library's files picks its abstract ones. Left as it was;
  roadmap item 65 looks at it again. The functions it reads moved to
  `constricter/fix/index/classmembers.py`, out of `crossed.py`.

  Built after it, the part that loses none (`reads._through_bases`): a parameter no class matches
  by the tables as they were is typed by the one class alone that has what's read through every
  base (`Read.whole`), and by none where two have. One worker on 16CPU/60GB, the signature code
  too: pydantic 1,617 fixes, unchanged; pandas 48,724 to 48,726, `test_insert`'s `data` an
  `IntervalIndex` (what `interval_range` gives it), so `result` and `res` are `Index` by
  `IntervalIndex.insert`'s declared return, and `expected`, bound again from `data.append`, takes
  `reads` among its kinds: a `--likely` guess before, an `--unsafe-fixes` one now.

- **A parameter several classes fit: the one the others are under** (roadmap item 65). What would
  part two classes that both have what a function reads of a parameter, counted on pandas
  (`scripts/scratch/reads_census.py`, one worker on 16CPU/60GB; pydantic has no such parameter).
  Of the 953 parameters `reads` is asked about, 381 are typed first by a fixture or a
  parametrization, 122 by the tables as they were and 9 by the second look; 121 fit no class, 49
  rest on the standard library's, and 271 fit two classes or more (248 by the tables, 23 through
  their bases), 240 of them in the tests:

  | How the classes that fit are related          | Parameters |
  | --------------------------------------------- | ---------: |
  | No one of them is above the others            |        188 |
  | A base, and subclasses of it in the library   |         50 |
  | A class, and only the tests' subclasses of it |         32 |
  | One class, spelled two ways                   |          1 |

  The class a caller passes parts none (20 of the 271 are called by a checked file with no
  argument's type known, 1 with several); a test's fixture or parametrization none it doesn't type
  already (what's left is a test parametrized over several classes, 17 over exactly a `Series` and
  a `DataFrame`, or a fixture each test module makes its own, where no one class is right); a base
  taken only where the file defines or subclasses it, 5. Their own inheritance parts 83, and is
  what was built: `classmembers.under` names, of the classes a file can spell, those each is under
  by its method resolution order across files, and `reads` takes the one every other with what's
  read is under (`reads._root`), by the tables and in the second look alike. A class over the
  tests' subclasses of it (`Styler` over a test's `CustomStyler`), and a base over the library's
  (`Index` over `RangeIndex` and `IntervalIndex`), right by its type and at times wider than the
  value. Measured with the signature code too (`scripts/scratch/fix_diff.py`): pydantic 1,617
  fixes, no line changed; pandas 48,726 to 48,784, 58 gained and none lost, 11 of them written as
  an abstract base (`NDFrame` 10, `DatetimeLikeArrayMixin` 1: `test_set_axis.py`'s 7 right, its
  `obj` a `Series` or a `DataFrame` by the subclass's fixture; `test_categorical.py`'s `df3` and
  `df4` wider than the `DataFrame` they hold). The 188 are left: no rule picks one class where
  the value is several.

- **A parameter's guess, among the kinds of what rests on it.** A fix's kinds were its own value's
  mechanisms, and what a guessed name in it rests on joined them only for a name typed once its
  scope is read whole (`late.py`): `kept = shape.copy()`, on a `shape` typed by its reads, was
  `[method]`, a likely set, and `--likely` wrote it with `shape` left bare. A guess resting on a
  parameter typed by its callers, its reads or its name lists that kind now
  (`scope._CARRIED`, in `Scope.offer`): no likely set holds one. Measured on pandas, of
  the 27,174 fixes `--likely` wrote: carrying every origin moves 2,249 out and 36 in
  (`[classed, constructor]` 601, `[copy, fixture]` 223), every parameter's guess 896 (804 resting
  on a fixture, which three likely sets hold), these three 101 (81 `reads`, 13 `named`, 7
  `callers`); pydantic none. The 58 fixes the rule above gains are all `--unsafe-fixes` so.

  Both read on `mega-12-25-2026-2245` (`9290d6658526`, 130 minutes on 16CPU/60GB, no step failed
  and no suite's tests differing from its released run), by `scripts/guess_report.py` on the
  unsafe step. `reads` is in 516 guesses on 15 corpora, where the run before had 70 on 9: 355
  told, 96.3% held, 1 blamed of 345 checked, the base rule's `values: ArrayLike` in pandas's
  `reshape.py` (`obj` an `NDFrame`, its `_values` then subscripted as an array). `named` 134 (34
  told, 97.1% held) and `callers` 71 (54 told, all held), none blamed. The likely tier is 47,778
  guesses from 48,073, 0.04 blamed in each 100 and 99.5% held on both runs. By whole sets,
  `method+reads` (98 guesses; 83 told, 97.6% held, none blamed of 86), `constructor+reads` (52; 34
  told, all held), `reads+returned` (50; 48 told, 95.8%) and `documented+reads+returned` (25; 20
  told, all held) pass the three bars for the first time, and `loop+method` (38; 19 of 20 told
  held, 95.0%) and `attribute+unpack` (23; 17 told) fall short of one by the guesses that left
  them. Decided 2026-12-26: the four join `LIKELY`, `loop+method` leaves, and `attribute+unpack`
  stays, short of the count told alone ([LIKELY.md](LIKELY.md)).

- **An argument of a class under an installed typed class, in overload matching** (roadmap item
  53): counted, and not built. An argument whose class is under "a base that can't be followed
  (another package's) decides nothing" in a checked file's overloads (`FIXES.md`), so a project's
  `MyFrame(pd.DataFrame)` passed where an overload takes `DataFrame` could match by that line.
  6,140 checked classes have a base imported from an installed package, typed or not (Django's
  models and forms, pydantic's `BaseModel` among them; inventree 1,282, mcp 374, healthchecks 349,
  botocore 347). But the checked overloads' parameters naming another package's class
  (`overload_installed_params.py`, since deleted; the 11 corpora with the most overloaded files,
  each indexed alone) are 290, nearly all numpy's arrays and dtypes (pandas 55, xarray 36, zarr
  40), pydantic-core's schema `TypedDict`s (pydantic 77) and framework requests and responses
  (strawberry 28), none a class a project subclasses and passes. The ones that could: langchain's
  `get_fields` and its siblings (`BaseModel` against pydantic.v1's, about 27 calls, their
  arguments mostly `type[BaseModel]` values typed already) and mcp's `parse_*` (9 calls, taking
  mappings of model classes).
- **A file's own class's members, in Python's order across files** (item 67). pandas's
  `StringArray(BaseStringArray, NumpyExtensionArray)` fixed `mask = self.isna()` as
  `np.ndarray | ExtensionArraySupportsAnyAll`, from `ExtensionArray.isna`, where Python resolves
  `NumpyExtensionArray.isna -> np.ndarray`: a certain fix, and 2 of pandas's new type errors since
  0.4.6 (`string_.py:924`). Two causes. The module's own order ended at another file's class known
  whole (`inherited.Lineage`), so in `Both(Left, Right)`, each under `Shared`, `Left`'s inherited
  `Shared.isna` answered before `Right`'s own: the index now gives, for each of a file's classes
  with another file's class in its order, the base that gives each member in Python's order across
  the checked files (`beyond.owners`), which `Lineage.definer` takes where its own answer is another
  file's class or none. And that order (`crossed.resolution`) took an ancestor from one line before
  another line that a base out of sight ends, which may hold it: `ExtensionArray`, under
  `BaseStringArray`, came before `NumpyExtensionArray`, whose line a compiled `NDArrayBacked` ends;
  an ancestor that isn't a base itself now waits there (`crossed._fits`), a base not, as Python
  refuses an order contradicting its bases. In one process on 16CPU/60GB: pandas's
  `pandas/core/arrays`, with `arraylike.py` and `strings/object_array.py` checked beside it, changes
  that one fix and no other; pydantic's `--fix --unsafe-fixes` diff is
  unchanged. `scripts/scratch/order_probe.py` prints a class's order and its members' givers.
- **An installed base's declared return, refused past its signature's keywords** (item 68).
  streamlink's `HTTPSession(requests.Session)` overrides `request()` to return the validated data
  where given `schema=`, while `get()` and `post()`, inherited, declare `-> Response`; since
  installed typed bases are followed across files, each `data = self.session.http.get(url,
schema=...)` was fixed `Response`, 209 such fixes on streamlink (5 before), 24 new type errors on
  `mega-12-25-2026-2245`. Now the index keeps, for each method an installed class gives a checked
  file's subclass that takes `**kwargs`, the keywords its signature names: its parameters, and the
  keys of the `TypedDict` it unpacks (requests's `Unpack[_t.GetKwargs]`, read through the module
  it imports for type checking, its bases' keys too) (`index.keywords`, `Classes.keywords`);
  a call passing another keyword takes no declared return (`members._past_signature`). One a
  `TypedDict` the index can't read the keys of names its parameters alone. In one process on
  16CPU/60GB: streamlink 1,496 fixes to 1,336, 164 withdrawn (the `Response`s of `schema=`
  calls, and of functions returning them) and 4 gained (names no longer bound to a `Response`
  elsewhere); of the 213 `Response` fixes before, the 18 calls passing only keywords requests's
  signatures declare keep theirs, and 6 passing streamlink's own `acceptable_status=` or
  `raise_for_status=`, `Response`s at run time, lose theirs. pydantic unchanged at 1,151.
  `scripts/scratch/call_keywords.py` counts a listing's fixes of one type by the keywords their
  calls pass.

## Command and output

- **Formats**: text, `full` (with the source line), JSON, GitHub annotations, SARIF (help text,
  `helpUri`, certain fixes as SARIF fixes, validated against the 2.1.0 schema in the tests), GitLab
  Code Quality, JUnit and rdjson (fixes as suggestions).
- `--diff`, `--show-fixes`, `--statistics`, `--explain`, `--coverage` / `--fail-under`, baselines,
  `--jobs`, standard input, `--exit-zero`, `--output-file`, and `--exclude` globs that also skip
  directory names in a walk.
- **A fix that says what it fixed**: `--fix --show-fixes` lists each fix it made after what it left,
  as text (`fixed 'x'`) or in `--format=json` (`fixed` on every entry), a later round's too, each on
  the line it had before any fix. `corpus_suite.compared` so runs constricter once for each fixed
  run it type-checks, where it ran it twice: on pydantic the one run lists the 1,084 certain fixes
  and the 1,569 with guesses that a check listed before it.
- **Notebooks** (`.ipynb`), checked and fixed per cell; every JSON file read allows comments and
  trailing commas; every public entry point takes `str` or `bytes`.
- **A check's peak under 1.5 GB** (7): the standard library's check in one process peaks at
  1.34 GiB in 68.8s, from 2.10 GiB in 63.2s (2.65 GiB before a check was kept only for a module
  with an open function a checked file calls), on 16CPU/60GB (`scripts/scratch/peak_rss.py`, by
  phase `peak_phases.py`). The 38 caches keyed by a tree or its nodes are emptied after each file
  (`memos.per_file`), where they held 300 trees past their check; the index keeps no tree, where it
  held every file's at once as it ended (1.59 GiB), the check parsing each again (5s); and a check
  kept for a resume is forgotten once every file calling its module is checked and none of their
  calls types a parameter (`schedule.forget_kept`, a worker told with its next files), unhooked
  from its tree, which its table holds (`checker.forget`): 255 kept at once at most, of 556, 245
  resuming. The outputs on the standard library, pydantic and pandas, and pydantic's unsafe fixes,
  the same with every CPU and in one process (`scripts/scratch/equivalence.py`). Measured and not
  built: the kept checks slimmed, their trees kept alone, 1.47 GiB (`--trees-only`). With workers,
  the whole process tree's peak is 2.08 GiB with 2, 2.72 with 4, 4.16 with 8 and 7.05 with 16
  (`scripts/scratch/parallel_timings.py`).
- **A parallel check, past its longest chain** (8), closed short of its bar, the standard library
  in under 9s with every CPU, its findings the same. With every CPU on 16CPU/60GB, the best of
  three runs outside a sandbox (`scripts/scratch/parallel_timings.py --against`), the standard
  library checks in 17.3s and pandas in 21.1s, the whole process tree peaking at 8.38 and 8.14 GiB;
  in one process they take 68.7s and 81.8s. Built for it, each with outputs the same byte for byte
  on the standard library, pydantic (with `--unsafe-fixes` too) and pandas
  (`scripts/scratch/equivalence.py --fork`):
  - a cycle's file checked again resumes its last check (`checker._resumed`) where only what other
    files' functions return is new (`scripts/scratch/resumes.py`);
  - a file's first check goes to whichever worker is free, alone, those the longest chain of
    components waits on first (`schedule._Pooled.urgency`), and is that worker's from then on
    (`Workers.owners`): the first round's workers busy 75% of it from 47%, the standard library
    22.6s to 18.2s with 16 workers forked in a sandbox (`scripts/scratch/parallel_timeline.py
--fork`);
  - the workers take the index, work out of it what every file's check reads whole
    (`across.whole`) and freeze it while the order is planned, and are told what the order adds
    after (`schedule.know`, `recheck`): each worker's first batch 0.41 to 0.50s shorter, the
    standard library 18.4s to 17.3s and pandas 21.7s to 21.1s outside a sandbox.

  Tried and dropped (the roadmap's Decisions have each): a worker checking files ahead of their
  turn (16.0s from 14.4s, most checked twice); the edges by a method's name alone dropped from the
  order, with the files calling such a method checked again after, whole or resumed (the standard
  library 21.4s against 18.7s and 18.5s against 19.0s, pandas 38.1s against 19.8s and 30.2s
  against 19.9s); an edge kept only where the receiver's class is known, which can't keep the
  output the same. Why the bar isn't an order's to meet on this machine: the first round's workers
  are busy 73 to 75% of it, 112 to 114 of their seconds, so 7.1s on 16 workers however the files
  are ordered, and no fewer on its 8 cores (eight workers take 19.0s to sixteen's 18.5); before it
  come 3.2 to 3.4s (the workers' index 1.8 to 2.0, the main process 1.4) and after it two rounds,
  3.7s. Of the first round's 9.5s, 2.9 are the 32 test files the method-name edges join
  (`_test_multiprocessing.py` 1.46), which start once nearly all else has ended; without those
  edges the round lays out at 2.9s on 16 workers from 9.7s, but 11 files' findings differ
  (`critical_path.py`, `order_edges.py` and `first_check_profile.py`, since deleted).

- **A walk that asks git**: a directory is walked once, entering no directory it skips (a project's
  `.venv` and `node_modules` aren't listed). In a git checkout only what git tracks there or would
  is checked (`git ls-files`), so nothing a `.gitignore` names; a path named on the command line is
  checked regardless, a directory git ignores included, and `--no-gitignore` (`gitignore = false`)
  walks whole.

## Integrations

- **Plugins** for flake8 and pylint (`C9101`–`C9112`); ruff through `lint.external`.
- **pre-commit** hooks (`constricter-fix` runs as one process, so its cross-module `--fix` sees
  every file) and pre-commit.ci; **tox**, **nox**, **Bazel** and **Pants** notes; **editor**
  settings for VS Code, Zed and Neovim.
- **A GitHub Action**: PR annotations, a per-code summary table, a `sarif-file` output, and a
  `version` input to install a PyPI release with uv; CI runs it on this project.
- **On PyPI** as `python-constricter`.

## Corpus

- **One corpus runner**: `python -m tests.corpus RUN.toml` reads a run file (the corpora, the
  constricter versions, the steps, the formats) and writes a folder of that execution's own
  (`<output>/<label>-<month>-<day>-<year>-<time>/`): a record for each corpus, version and step, and
  `report.json`, `report.md` and `tables/*.csv`, each made from the records alone. The corpora,
  their sdists and their suites are `corpora.toml`'s. Every step starts constricter one way
  (`launch.run`), on one tree a corpus (`trees.Tree`): a suite's checkout at its pinned tag, with
  its settings and environment, where a corpus has one. No other script starts constricter on a
  corpus: CI's Corpus and Profile jobs are run files, and so are a release's file under
  [RUNS.md](RUNS.md) (`runs/release.toml`, with `--label` for a pseudo-version, `0.2.4-rc.N`).
- **Its steps**: a check at every level, each fix on a copy (no crash, nothing broken, one pass),
  `--infer-with` each type checker's hints, coverage, the census of what has no fix, a timed and a
  profiled check; and on a suite's checkout with each fix's patch applied, `tests` (as released and
  after each fix), `types` (the package's own checkers, each new error traced to its fix mechanism:
  of a file's alike errors, the one on a line a fix wrote) and `traced` (each fix held to what the
  traced tests bind, then a fix by the trace). Each checker reads the checkout's own settings:
  basedpyright's server and pyrefly read pandas's, pydantic's and sqlalchemy's, but this project's,
  above it, for a checkout with none (django's), which is given empty ones (`pyrightconfig.json`,
  `pyrefly.toml`); ty reads nothing above its workspace. pytest reads them too: a checkout with no
  pytest settings of its own is given an empty `pytest.ini`: nibabel's and pygments' tests ran under
  this project's `testpaths`, `--strict-config` and warnings as errors, and CTFd's failed on them.
  On `mega-12-19-2026-1958`, nibabel's as released are 5,279 passed and 6 xpassed, where under
  this project's they were 110 failed and 19 errors besides; pygments' 5,330 the same.
- **Sized by the machine** (`tests/corpus/sizing.py`): each step is a process of its own, started
  once the CPUs it's expected to keep busy and the memory it's expected to hold are free: what its
  process tree took in the last run under the same output, which its record keeps (`used`: its
  seconds, CPU seconds and the most memory held at once), a quarter over. Where a user's systemd
  runs, a step starts in a scope of its own (`systemd-run --user --scope`) and the kernel counts
  every process in it (`memory.peak`, `cpu.stat`; `by: scope`): on pydantic, with every worker on
  16CPU/60GB, a fix step's 11 to 13 CPU seconds and 0.8 to 0.9 GB, where `psutil`'s readings, which
  count the rest, saw 1 and 0.1 to 0.2. An unmeasured traced step is sized by its suite's `tests`
  step; a step that wants all the memory runs alone, and one that held over 8 GB beside others is
  noted. The timed checks hold every CPU, and run last, one at a time, or beside the other steps
  (`timing-beside`, below). A suite's tests of one port
  run one suite at a time, and its tests are stopped after `suite-seconds`. A stopped run resumes
  under its own label, keeping its start and adding each execution's minutes, and a run exits
  non-zero on anything a fix broke or a step that failed, whose traceback its log keeps. Every
  corpus's steps wait for the machine alone (`at-once` bounds the corpora cloned and
  installed side by side): the step with the most seconds still behind it first, its own and its
  suite's steps' after it, and what's free kept for one that waited five minutes. A running step's
  hold follows what it's using: an unmeasured one gives back what it isn't a minute in, and any one
  takes what it uses over its share from the next to start; a step too short to be read is counted
  by the system's own total, its CPU seconds and its largest process's most memory. A step is sized
  by a run of its own label before any other's (a probe's steps size only what no run of the label
  measured), and `check` and `census`, which read one check that the first to start runs, by the
  most either took.
- **Class bodies' fixes, held to the suites**: a plain class's variable typed past a literal (a test
  case's own, a value the standard library types, a checked file's class it names) brings no new
  type error and no test that differs on any corpus package's suite after `--fix --unsafe-fixes`.
  One fix lost: a class's members reserve the names their types need imported (`multiprocessing`'s
  `Process`), so asyncio's `proc: Process` has none.
- **The standard library, pinned**: the standard-library corpus is CPython 3.14.7's source release's
  `Lib` (`corpora.toml`, fetched and hash-checked as Twisted's sdist is), not the running Python's
  own, which a prebuilt Python ships without its `test` package (1,205 of the 1,867 files): CI's
  check of it on uv's prebuilt 3.14.7, which has none, counts all 1,867. Any Python 3.14 runs the
  corpora: uv's prebuilt 3.14.7 checks pandas in 55.3s in one process and 9.3s with every CPU, a
  source build with profile-guided and link-time optimization and no shared library 57.9s and 9.5s,
  and pyenv's `python-build` (`-O3 --enable-shared` alone) 68.5s and 11.7s.
- **The witness, past a container's class**: a builtin container is held to its annotation's
  arguments, not its class alone: a list's, a deque's or a tuple's first 100 elements, a set's every
  one, a dict's keys and values, a tuple's parts one by one. Only a value of the builtin class
  itself (a subclass may run its own code as it's read), and what can't be told of an element can't
  be told of its container. Five more of sqlalchemy's certain fixes differ so (20 of 1,026, from
  15), each a declaration of its own its tests contradict (`tables: set[TableClause]`, holding a
  `Subquery`); none more of pydantic's 482. `typeguard` and `beartype` were weighed for it
  (`witness_checkers.py`, since deleted): of the 50,957 fixes pydantic's, pandas's, sqlalchemy's and
  django's suites judge, 3,333 are containers their tests bind, and 315 of those hold an element the
  annotation doesn't name outright. `beartype` checks one element, chosen at random, and calls a
  container's own `__len__`; `typeguard` checks them all, and is kept for annotations held to a run
  (below).
- **Fewer runs for the same counts**: a suite's traced tests start once `fix-unsafe` has ended and
  the other steps have their copies, and its type checks run beside its tests, on a checkout of
  their own. Its tests run after every guess first: the same as released, they stand for the tiers
  under it (`implied`), and a run file's `tests-hinted = false` leaves out the runs after each
  checker's hints and the trace's fix. One check at `suffocate` gives every level's counts (a level
  chooses the codes it reports and which are errors, no more) and the census; CI's run file checks
  at each (`every-level`). A traced run has `constricter` alone on its path, not this checkout's
  `tests`. A run's `mechanisms` table counts each fix's fixes by their whole set of mechanisms,
  which a guess is likely by, and by tier.
- **A suite's own differences, told apart**: a fixed run whose tests differ is run again, with the
  released tests, the trace's fix as any other: a failure is the fix's only if both fixed runs have
  it and no released run does (nibabel's and litestar's come and go: litestar's
  `test_request_body_logging_middleware` failed one of two runs after `--fix --unsafe-fixes`, and
  `test_websocket_stream_applies_guards` the other). `corpora.toml` names the tests a fix may
  change, each with why (`differs`: black's `test_piping`, which asserts its own source is as black
  formats it); a run reports them apart, and one whose only differences are named exits 0.
- **celery's suite, part by part** (`parts`): in one process its tests held 25 GB (28 GB traced),
  whatever pytest captures or logs; a directory of `t/unit` at a time, each a process, 4.6 GB at
  most (`t/unit/concurrency`; 5.8 GB traced), the same 3,521 passed and 3 failed, in 107s from 131s.
  The parts' traces are joined (`recording.merged`).
- **A traced suite's time, by its parts**: a run's `traced` table has each suite's traced tests'
  seconds beside its released tests' untraced, and `traced_share.py`, since deleted times them under the
  tracer alone. pygments's 5,346 tests take 9s untraced, 12s under `constricter.trace` and 17s under
  the witness told its 960 fixes, from 121s and 184s: its lexers are generators, whose returns
  weren't counted, so none was ever followed no more. A function is now, whatever it is, once 20
  returns or 50,000 lines add nothing, and a line costs less (its number as given, its function
  looked up once, a class's name kept). The trace then has a little less: 87 fixes rest on
  pygments's for 89, and 567 of pydantic's fixes are told of for 572.
- **Workers for the suites that take them**: tox's tests (82s in one process, 18s on 8 workers) and
  narwhals's (74s, 19s), the same three times over. Not anyio's (8 tests of a main module fail in a
  worker), joblib's (the workers collect different tests) or websockets's (`unittest`), as
  `corpora.toml` says.
- **A suite's fixed runs, side by side**: each is a part of its own on one of the suite's `at-once`
  checkouts, started once its fix is made. In the mega run anyio's took 103s to 127s each and pint's
  28s to 41s, beside released runs of 111s and 32s; their whole tests took 586s and 219s, one after
  another, in the mega run before.
- **`tests/corpus/runs/super.toml`** asks every step of the `super` corpora (the seven and every
  fast one) and writes [its file](runs/super-corpora.md) from the run's folder, with the
  machine it ran on; **`mega.toml`** the same of every corpus, the seven and 40 more packages
  `corpora.toml` pins (38 with a suite read from their own CI): typed applications, `asyncio` code,
  pytest-heavy test trees, scientific packages on numpy's types, `TypedDict`s and overloads of their
  own, and untyped ones. The scripts they replace took 23 and 54 minutes on 16 CPUs (74 with every
  traceable suite's tests traced): their first runs found a crash, four packages a second pass still
  changed and 17 type errors after `--fix`, each fixed since: after `--fix` no corpus's or package's
  own checker finds a new error but one of werkzeug's (`winreg`, another platform's: pydantic's 9
  were Pyright reading this project's settings, not its own); django's suite is the same after
  `fix-plain-bases`' guesses, and one `--fix --unsafe-fixes` pass leaves a second nothing on any of
  the seven. Measured, with no gain: the fixed copies on a `tmpfs`.
- **The timed checks beside the other steps** (`timing-beside`, a run file's `[steps]` key, set in
  `super.toml` and `mega.toml`): the timed checks once ran last, alone and one at a time, since
  three corpora at once on disjoint 5-CPU sets ran 4 to 5% slower in one process and 10 to 17% with
  jobs (`timed_tail_trial.py`, since deleted); that tail took 5.3 to 6.2 minutes of a mega run. But their
  instructions didn't move side by side (0.04 to 0.15%, 0.00% with jobs across runs at one commit,
  `scripts/scratch/timing_noise.py`), so the timing table compares instructions across runs (its
  `beside other steps` column, RUNS.md's intro) and the checks run sized as measured, not held to
  the end (`sizing.held_last`). Replayed on the super run of 2026-10-26
  (`scripts/schedule_sim.py --timing-beside`): 42.0 minutes from 43.5. On the mega runs of
  2026-10-26 and 2026-10-27 (16CPU/60GB) the 47 timed steps ran beside the suites and ended an hour
  before the run. The profile on the way (`py-spy`, `scripts/scratch/profile_diff.py`, 2026-10-23) took the
  standard library's check from 50.9s to 40.6s and pandas's from 57.5s to 46.9s in one process:
  `reads.members` walked every method each check, a function's body was walked again for each
  parameter, and `overloads._agreed` was hot.
- **RightTyper, measured and declined** (`righttyper_measure.py`, since deleted): a sampled run's
  signatures as a corpus step. On pydantic (2026-10-24, `--ignore-annotations`, its tests in
  25.9s) the 23 parameters and 22 returns it added brought 3 more certain fixes and 45 pyright
  errors, the sampled types narrower than the functions take (`**kwargs: None`, `Self` in a
  metaclass). On django (2026-10-26, its whole suite in 336s, RightTyper 0.1.0 patched three
  ways in the script's copy: a test-local class's name, a nonzero exit before its post-processing,
  a lazy object's class read through `__getattribute__`; `--all-files`): 10,149 parameters and
  6,842 returns in 405 files, `--fix` then 4,293 certain fixes from 2,622, but basedpyright 12,879
  errors from 4,007 (`bool | dict[Never, Never]` for a setting, `type[AppConfig] | None` for a
  class). Not a corpus step: the project's own tracer's returns are held to every way out of a
  function and bring none of this.
- **Profiles and timings that can be trusted**: **`tests/corpus/corpus_profile.py`** runs the check
  under `py-spy`, which samples it from outside, its workers too (`--jobs N`), and prints each
  module's and function's own and whole time; the runner's **`timing`** step checks each version of
  a corpus at `--jobs` 1 and the run's `jobs`, under `hyperfine` where it's installed (one run to
  warm up, the exit status ignored) and in a loop of its own otherwise, keeping each run's seconds
  and, by `hyperfine`, the instructions it took, its workers' included. Their relative deviation, 10
  runs each way in one process and with every worker (`timing_trial.py`, since deleted): on pandas, 12
  workers on 16CPU/60GB, the seconds' 3.52% and 3.58% by the loop, 3.66% and 1.10% by `hyperfine`
  and 2.58% and 1.02% by `pyperf command`, the instructions' 0.08% and 0.04%; on the standard
  library, 8 workers on 8CPU/60GB, 0.53% and 0.89%, 0.27% and 0.60%, 0.50% and 0.51%, and 0.06% and
  0.02%. Both on CPUs `pyperf system tune` had set. `pyperf` counts no instructions, warms up in
  every process, and stops at a nonzero exit. And the Corpus coverage workflow's comment on a pull
  request says how long a check of pydantic takes with it and with its base, the median of 5 runs
  each on the same runner: kept with the run, not per commit (`pytest-benchmark` and `asv` keep a
  history a runner's noise would fill).
- **Python 3**: the standard library, `django` (the 5.2 LTS, for 3.11), `sqlalchemy`, `pydantic` and
  `pandas` 3.0.6 (1,421 files with its tests: overloads, generics, `TYPE_CHECKING` imports).
- **Python 2**: Twisted 12.3.0 (pure Python 2, 147 of 819 files unparsable) and pip 20.3.4 (the most
  type comments in `__future__` modules), hash-pinned sdists `tests/corpus/corpus_sources.py`
  fetches.
- **What `--fix` still can't type**, counted by **`tests/corpus/corpus_untyped.py`**
  (`python -m tests.corpus.corpus_untyped`; `--rows` writes every binding as JSON lines): each
  untyped binding, classified by the statement that binds it, the shape of its value, its scope,
  whether its function is annotated, and what a call through an import resolves to and where from.
  On the seven corpora at 0.4.0: 251,517 untyped bindings, 140,562 with no fix at all, 79.0% of
  those in functions with no annotations. The items under [the roadmap](ROADMAP.md#now) are sized
  by it: each count is the bindings with no fix an item could reach, not what it would fix. Measured
  and too small to build: an unannotated parameter typed by its literal default (76 bindings) or its
  docstring (325); and signatures first, by `pyrefly infer` before `--fix`: 2,254 more certain fixes
  on the six Python 3 corpora (19.8% of their untyped bindings fixed, then 20.8%), since it
  annotates 8% of the unannotated parameters, most of the returns it adds are `-> None`, and it left
  one of pydantic's files unparsable; and the same from mypy's daemon (`dmypy suggest`,
  `dmypy_suggest.py`, since deleted, 500 functions of each corpus but the standard library, which mypy
  won't check as a project's own): it stops on every one of sqlalchemy's and pandas's, takes 30s to
  90s a function on 16CPU/60GB with 14 daemons, and on django, the one with no type comments, brings
  19 certain fixes for 415 new basedpyright errors, most an `X | None` read without a check; and an
  unannotated function's `return`s of two types, or of one and `None`, joined into a union: 275 more
  fixes, and 38 new basedpyright errors (a union one of whose types is wrong, or that the caller
  never narrows); and a class variable or an attribute first `None`, set in another method
  (`timeout = None` in a class body, `self.conn = None` in `__init__`): of the 894 class-body
  `name = None`s on the Python 3 corpora, 402 aren't in a plain class, 275 are never stored by their
  module (a subclass's to set), 131 are stored another way or from outside the class, and 82 are
  assigned no literal, only values that are mostly parameters; an attribute's `T | None` types no
  read its function tests or stores, since that isn't offered; and a name a plain class's body binds
  more than once: of 594 on Django, pandas, SQLAlchemy and the standard library, 425 are a method or
  a class too, 122 are bound in an `if`'s or a `try`'s branches, and 14 by two plain assignments.
- **Why a call has no fix, counted**: `--format=json` gives a call bound with no fix the reason it
  has none (`unfixed`, `fix/values/refused.py`), and the census keeps it on each row and counts the
  calls by it (`census.md`'s "Calls with no fix, by why", the record's `reasons`). On the 0.4.3-rc.1
  mega run, 103,514 calls on the 47 corpora: `receiver` 28,934, `member` 20,975, `imported` 18,601,
  `library` 11,562, `untyped` 7,919, `local` 6,324, `declined` 5,597, `vague` 2,392, `other` 1,210.
- **Why `name = self.method()` has no fix** (8,195 bindings, before the inherited methods): the
  method is the class's own (46%), a base's in the file (12%) or in another (10%), a class attribute
  a subclass sets (`self.type2test()`, `self.dumps()`: 28%, left alone), or a library base's (5%).
  Of the 5,479 found, 4,078 have a `return` whose value has no type: a name (1,779: an unannotated
  parameter, or a local with no fix), a call on another value (823), another `self.method()` (408).
- **Why a known class's method gives no fix, counted.** A `member` or `receiver` call with no fix
  names the method it waited on (`--format=json`'s `waited`: `DataFrame.copy`, or `load`), which
  the census's rows keep and its reasons table counts by. On pandas 3.0.6 and xarray 2026.09.0, each
  checked alone in one process (`scripts/scratch/member_causes.py`, a minute or two each on
  16CPU/60GB), every `member` call with no fix by the first cause that holds, pandas's 4,898 and
  xarray's 976: a return declared on a base in a third file, the receiver's class in a second
  (`df.copy()` in a test, `DataFrame` in `frame.py`, `copy` in `generic.py`, `-> Self`), 2,376 and
  414, of which `Self` 2,019 and 408; a typed decorator passing the function through, 761 and 120
  (`deprecate_nonkeyword_arguments` 531, `Appender` 270, `Substitution` 120, `doc` 47; xarray's
  `deprecate_dims` 44, `_deprecate_positional_args` 41, `partial` 35); no return declared, 818 and
  41; no `def` found in the class or its bases in the tree, 747 and 199 (an accessor, `df.plot` 102;
  a numpy class's method, `Generator.integers`, `ndarray.astype`; a class-body alias,
  `agg = aggregate`); an overload, 135 and 95; a return declared in the class's own file, 61 and 107.
  The first two are items 32 and 33 of the roadmap; no return declared is item 27's, the numpy
  methods and the overloads item 24's; the rest are left. On `mega-12-16-2026-2258`'s union step
  the checkers' hints type 5,207 `member` calls, over 3,000 of them pandas's.
- **The witness's check beside typeguard's and beartype's, and typeguard behind the `check`
  extra.** On 36 cases the witness's docstring and tests name (`scripts/scratch/holds_compare.py`,
  run by `compare_tools.sh` with both installed for the one run), typeguard 4.7.0's `check_type`
  (every element) agrees with `witness.holds` on 30, each of its 6 differences one the witness
  can't tell of by design (a mock, which typeguard takes for any type; a `SimpleNamespace`, an
  in-memory file as a real one's class, a class made again; a type variable with no bound); and
  beartype's `is_bearable` on 22, reading one element of a container, refusing `1` as a `float`
  and raising on a protocol `isinstance` can't check. Built: a `check` extra (`typeguard>=4`, in
  the `test` group too, locked with `uv lock --no-config`, the global `exclude-newer` left out of
  `uv.lock`), with which `_checked` hands a value's class to `check_type`, a protocol checked by
  its members' signatures (a `str` isn't a protocol's whose `join` takes nothing), anything it
  can't read and every install without it held as before; unions, containers, literals and what
  can't be told stay the witness's, so a mock in a `list[Path]` says nothing either way. Removes
  no code: the built-in path stays for installs without the extra.
- **LVA015's fix by a parameter's literal default.** Where no guess types a bare parameter, a
  `bool`, `int`, `float`, `str` or `bytes` literal default does, signed or not, certain (fix kind
  `default`, `rules.calls.seed_defaults`): seeded into its function's check where LVA015 is
  selected and the kind allowed, so its return and its locals follow, and written where the check
  ends with it so (not a parameter bound again). On networkx 3.7's package, with
  `--extend-select LVA014,LVA015 --unsafe-fixes` (one process on 16CPU/60GB) beside
  `--fix-ignore=default`: 66 more fixes, 21 parameters, 12 returns, 32 locals and a loop target,
  a signature being written whole (autotyping's 1,425 parameters by a default are partial
  signatures); networkx's own `mypy` reports 1,608 errors after the fixes against 1,594, the 14
  each in a function whose signature is now written, so checked: `to_undirected`'s
  `reciprocal: bool` and `as_view: bool` exposing its body's use of the cached-property
  resetters (10) and an override already incompatible (3), and `configs.py`'s class-side
  `_strict` (1); none a default's type wrong for its callers. The 1,594 are the existing
  signature fixes' alike. pydantic 2.14.0: no change, its signatures declared.
- **The signature fixes beside autotyping's and infer-types'.** Each run on its own copy of
  networkx 3.7's package (`scripts/scratch/compare_tools.sh`, which installs both for the one run,
  autotyping `--aggressive`; then `signature_compare.py`), beside `--fix --unsafe-fixes` of LVA014
  and LVA015 alone, of its 7,505 functions: returns added 4,307 (`None` 4,151), 5,320 (5,100) and
  6,189 (5,092), parameters 163, 1,425 and none. Where two add a return, they agree but for 2 or 3
  (`__iter__` as its class or `Iterator`, infer-types' bare `list` and `dict`). Of the returns only
  autotyping adds, 1,089 of 1,113 are on a function with a parameter left bare, as are 1,932 of
  infer-types' 1,961: a signature written whole leaves those. autotyping's parameters are by a
  literal default, mostly (`str` 460, `bool` 342, `int` 251, `float` 134, `Optional[int]` 130),
  the fixes' by callers and classes (`nx.Graph` 81, `Path` 49): item 38. Not pydantic, which
  declares nearly every signature (29 returns of its 1,891 functions left for the fixes).
- **A method on a base in a third file.** Another checked file's class is followed up its bases
  through every checked file, in Python's method resolution order (`crossed.above`, kept once
  for the index), up to a base out of sight, where its own file's bases ended it: a member no class
  before binds, its type written from where it's declared, a bare `Self` the receiver's class
  (`df.copy()` a `DataFrame`). Taken again as above, the `member` calls with no fix are pandas's
  2,954 and xarray's 592, from 4,898 and 976; those declared on a base in a third file 58 and 24,
  from 2,376 and 414. By `scripts/scratch/fix_diff.py` (one worker on 16CPU/60GB, against the
  commit before this and the `--likely` and branch changes of the same pass): pandas 45,795 fixes
  from 43,089 (296 more certain, 2,239 more likely), xarray 10,932 from 10,178 (158 and 418);
  pydantic's 1,616 the same. Not yet held to the suites' type checkers: a mega run does.
- **A typed decorator that passes the function through, on a method.** A plain method's declared
  return under decorators its own module can't vouch for is held (`declarations.held_methods`), as
  a function's and a classmethod's were, and the index vouches for it where each decorator gives
  the function back (`decorated.passed`), the module's classes under its class taking it where they
  don't bind the name; and a class whose `__call__` takes `F` and returns `F` is such a decorator,
  called (`decorators._called`: `Appender`, `Substitution`). Taken again as above: the decorated
  `member` calls with no fix are pandas's 58 and xarray's 82, from 779 and 121; fixes pandas 46,596
  and xarray 10,990, from 45,795 and 10,932 (certain 18,212 and 4,815, from 18,163 and 4,809), and
  pydantic's 1,616 the same. Left: xarray's `deprecate_dims` (45), whose first parameter is the
  function but which takes a second with a default, and `partial` (35); and, now typed, pandas's
  `DataFrameGroupBy` (241 calls) and xarray's `DataArrayGroupBy` and `DatasetGroupBy` (109), whose
  methods are on a generic base (`GroupBy[DataFrame]`), which ends item 32's walk.
- **A method on a generic base in another file.** The walk goes on past a generic base whose
  parameters it can bind: each class's subscripted bases as written (`Module.subscripts`) give the
  first generic class in the order they subscript its arguments, written as the checking file can
  from where they're written, and a generic class passes its own on to its bases
  (`crossed._arguments`); a member naming a parameter none binds is left out. A generic class whose
  type variables are imported (pandas's `GroupBy(BaseGroupBy[NDFrameT])`, `NDFrameT` from
  `pandas._typing`) has a record of its own (`declarations.imported_generic_members`), followed
  where the index finds each is a type variable (`is_type_var`). Taken again as above (one
  process each on 16CPU/60GB): pandas's `DataFrameGroupBy` and `SeriesGroupBy` calls of `apply`,
  `count` and `nth` with no fix 0, from 128 of the 241; xarray's `DataArrayGroupBy` and
  `DatasetGroupBy` calls with no fix 19, from 109 (`quantile` 11 and `assign_coords` 3, which declare
  no return, and `first` 2). Left on pandas: 468 groupby calls of other causes, `agg` 157 (an
  alias, `agg = aggregate`, which the walk doesn't read) and `sum`, `transform` and `mean` 209
  (declaring no return). The fixes' count wasn't taken again (`scripts/scratch/fix_diff.py`); a
  mega run does.
- **A method a class body binds to another method's name.** `agg = aggregate`, bound once in the
  body after the `def`, takes the method's entry in each table (`returned.aliases`, through
  `declarations._class_returns`, the generic records and `self_returns`), in its own file and
  through another checked file's class. Measured first (`member_causes.py` now counts an alias apart,
  by its method's cause): pandas's 237 `member` calls of an alias with no fix are 212 of a method
  declaring no return (`DataFrameGroupBy.agg` 128, `SeriesGroupBy.agg` 29), 20 of one not found, 3
  of one declaring its return and 2 of a decorated one; xarray has none. Built at the ask anyway:
  the 3 have a fix now (pandas's `member` calls with no fix 2,764, from 2,767). The 212 are item
  27's, the same method's own calls having none either (`DataFrameGroupBy.aggregate` 10).
- **The stub packages that would type a user's calls, named.** `--statistics` and `--show-fixes`
  count the calls left without a fix whose reason is `imported`, by the stub distribution covering
  the callee's module (`stdlib.stub_set`, the longest covered prefix): typeshed's third-party stub
  sets as basedpyright bundles them, one obsolete since its package typed itself left out
  (`requests`), each namespace package's packages keyed apart (`google.protobuf`), and five known
  `-stubs` packages, generated with the standard library's tables (`stub_sets`, 281 modules). The
  callee's module is `waited`'s for `imported` now (`yaml.safe_load`, by what the import binds).
- **Other type checkers' servers**, driven through `constricter.cli.lsp.hints` on pydantic,
  sqlalchemy and django (26,716 bindings with no fix): the share of them each one's hints type, as
  `--fix` judges hints now, is 8.2% for ty, 10.7% for basedpyright and 13.7% for pyrefly. Plain
  Pyright's server has no inlay hints (they're Pylance's and basedpyright's), mypy has no server
  (`dmypy inspect` answers one location at a time), and pytype is discontinued.

- **Fewer of a suite's test runs for the same answer**: a part after a fix whose patch another
  fix's part ran is that part's (`implied`, `patch: same`), and one whose patch a clean run's holds
  is that run's (`within`): `infer-trace`'s patch was `fix-unsafe`'s on 22 of the 0.3.9-rc.1 mega
  run's 42 suites, and held it on 41. The `tests` step runs one fixed run again for each outcome
  with a failure new or gone, weighed against every released run (this run's, the traced tests',
  earlier runs' on the same checkout), and the released tests only where no other run of theirs is
  there; a fixed run whose failures are the released tests' doesn't run again, whatever its other
  counts (`calm` says whether they're some released run's). A `mega` run takes the tests as
  released from the latest earlier run on the same checkout where the traced tests' outcome equals
  them (`from`, `confirmed`), running them where it doesn't; a record is taken only with the same
  tag, checkout environment (`environment`: a hash of its Python and packages) and parser
  (`parser`: a hash of what reads a run's output), which `facts.toml` names with each checker's
  version.
- **One test run on the union of the fixes**: `infer-union` is a fix step of its own
  (`--fix --unsafe-fixes --infer-with` every checker `--infer-from` the trace, so where fixes
  conflict constricter's own come first, then the guesses, the checkers in the run's order and the
  trace), and its tests' part runs before every fix's, which stand on it where it was the released
  tests' (`patch: union`) and run as before where it wasn't. It assumes what the tiers' implication
  does: fewer annotations don't fail where more passed. The 0.4.0-rc.2 mega run, the first with it,
  took 91 minutes on 16CPU/60GB (rc.1's 134) and 1,098 CPU-minutes (1,655), with the same fixes and
  tests table and no test a fix broke: the union's run was the released tests' on 38 of 42 suites,
  and 266 fixed parts stood on it. On django, nibabel, black and sphinx it wasn't, by a timing test
  (django's `test_crafted_xml_performance`) and tests no fix's own run failed, flaky under load.
- **A run for a change's direction** (`tests/corpus/runs/direction.toml`): every fast corpus,
  pydantic and sqlalchemy, each fix tier and coverage, no suite steps. On the 44 corpora whose tag
  held between two mega runs the fix counts moved on 31 to 36 by a median -0.14% (certain), -0.13%
  (likely) and -0.32% (unsafe), and the fast sets gave each the right sign at about twice the size
  (`infer-ty` noisier: -1.74% against -0.38%); offences didn't move. CONTRIBUTING says when each run
  file is the one: the suites at full breadth, and every size, in a release's super and mega runs.
- **What the records hold, tabled**: `unshared`, the likely fixes the unsafe fixes leave out or
  write otherwise (the fixes interact: on the 0.4.0-rc.3 mega run pandas's 216, networkx's 52 and
  dask's 2 are absent from unsafe); `uncounted`, a fix step whose bindings typed after aren't those
  typed before and those fixed (mypy's and sphinx's one each); and `resampled`, a suite's traced
  tests beside its released tests, a flakiness sample for free (the same failures on all but 6).
  The first two are listed only where they differ, from the fix steps' `.fixes.jsonl` and records.
- **A traced run under twice its untraced time, unsampled**: on the 0.4.3-rc.2 super run
  (`44c05d5`, 16CPU/60GB) pydantic's and django's traced tests took 1.04 and 1.10 times their
  untraced (55.6s against 53.7s, 52.8s against 48.2s), pandas's, the slowest, 1.37 (135.1s against
  98.5s). Sampling in short windows (`sys.monitoring`'s events off between them) is left for a
  corpus whose traced tests grow past twice.
- **A suite's traced tests, in more than one process.** django's are traced on its workers: a
  process the traced run forks records on and writes its trace as it ends (`trace.forked`), and a
  suite run by `python -c` is traced by its own command (`corpus_suite._traceable`). On the
  0.4.3-rc.2 super run (`44c05d5`, 16CPU/60GB) django's `traced` step took 65.1s, from 643s on the
  0.4.0-rc.3 mega run, its tests 52.8s against 48.2s untraced, 482 fixes resting on the trace.
  celery's 13 parts are now traced side by side too, as its tests run (`corpus_suite.traced`), each
  writing a trace of its own, merged in the parts' order. On the 0.4.3-rc.5 mega run (`9892f71`,
  16CPU/60GB, 82 minutes) celery's `traced` took 85s, from 163s and 182s on rc.1's two, its released
  tests 59s there. Done when a mega run's celery `traced` step takes about its `tests` step's time,
  the fixes resting on the trace the same. Coverage unchanged.
- **sqlalchemy's tests in a fixed order.** A part stands for another only where its counts equal the
  released tests' exactly (`_tests_part`, `standing`). On the 0.4.3-rc.4 super run (`46bdc27`)
  sqlalchemy's traced tests skipped 971, so rc.3's released record (975) wasn't confirmed and the
  released tests ran again (973), and `infer-union`'s skipped 975, two of `ReturningTest`'s
  `test_imv_returning_datatypes[...LargeBinary1/2]` skipped where they passed: so it stood for none,
  and six fixed trees ran the suite apart, 83 to 111s on 7 to 15 CPUs each, 6,229 CPU seconds more
  than rc.3, on one checkout one after another, while 22 steps wanting 8 CPUs waited up to 15
  minutes: the `tests` stage 20.5 minutes from 12 (`scripts/scratch/stage_compare.py`). The flake is
  sqlalchemy's test harness: a `testing.combinations` case's own requirement (`uuid_data_type`) is
  added at call time to the compound exclusion the test function already carries
  (`exclusions.compound.__call__` extends `fn._sa_exclusion_extend` in place), so once a UUID case
  of `test_imv_returning_datatypes` runs, every later case in that process skips (alone, its
  LargeBinary cases pass 8 of 8; after the UUID ones, 2 pass and 26 skip), and xdist's `load`
  distribution changes, run to run and by worker count, which cases follow one on a worker.
  `--dist loadscope` isn't enough: the three drivers' classes share the suite's functions, and
  `ReturningTest` alone gave 91 passed with 2 workers and 93 with 8. sqlalchemy's tests run
  `--dist loadfile` since (`corpora.toml`), a file's tests on one worker in order:
  `test/dialect/test_suite.py`, the one file running the shared suite on SQLite, gave the same
  outcome for each of its 3,259 tests with 2 workers and with 8, 2,971 passed and 288 skipped, in
  6.3s and 6.9s; the whole suite (`test/`, 30,448 tests on 16CPU/60GB) the same outcome for each
  test with 13 workers and with 4, 29,457 passed and 991 skipped, in 88s and 112s (the released
  tests' 90s on 13 under `load`). On the 0.4.3-rc.5 mega run (`9892f71`, 16CPU/60GB, 82 minutes) the
  released tests ran again (114s) and the union's part (112s) stood for every fixed tree
  (`tests-fix-likely` 0s, implied). Done when a run's `infer-union` part stands for sqlalchemy's
  fixed trees again and its `tests` stage takes about rc.3's 12 minutes. Coverage unchanged.
- **One type at run time, no fix**: the `traced` step keeps the types the trace saw each of the
  package's bindings hold (`traced.seen.jsonl`), and the report holds the census's bindings with
  neither a fix nor a guess to them, by shape (`one-type.csv`, its commonest source of each; the
  Markdown leaves the sources out). On the 0.4.3-rc.7 mega run (`5674049`, 16CPU/60GB, 68
  minutes), of 162,001 such bindings the traced tests reached 79,623 and saw 60,259 hold one type:
  the upper bound of any inference there, and where a binding bound otherwise is worth a look.
- **The hinted steps' servers, sized by the memory free**: memory, not CPUs, kept the 0.4.3-rc.2
  super run's steps waiting (pandas's `infer-union`, all three checkers' servers at once, held
  28.5 GB for 10.5 minutes). The runner's `infer-union` asks its checkers in turn
  (`--infer-in-turn`, each one's servers shut down before the next's start), sized by its largest
  checker's step until measured. A hinted step starts with as few CPUs as hold one server of each
  of its checkers for the corpus (`Plan._hinted`) and takes more as they free, its servers given
  that share of the 8 GB default rounded up to whole servers (`Wanted.hinted`, `Wanted.server`);
  only one whose last run took 300s at most starts short (`sizing._BRIEF`), as a short start keeps
  its CPUs for the whole step. On the 0.4.3-rc.6 mega run (`c7f4db0`, 16CPU/60GB, 65 minutes)
  pandas's `infer-union` held 14.3 GB, and the run used 77% of its CPU seconds (rc.7 75%).
- **A hinted step read wholly from the store, no measure of one** (roadmap item 64): a step
  whose every round's hints were read from the store starts no server, so its peak is its check's
  alone; taken as what the step holds, a later run whose servers do start was given too little. A
  run's earlier measures leave it out (`sizing._unserved`, by the record's `stored`: every round
  of the step's checker, or of each checker its corpus's steps ask for the union's), as they do
  a suite's part that read another's outcome; a step that asked for one round still measures.
- **basedpyright's heap, capped**: Node 24's own cap was 4.2 GB whatever a server's share, and
  basedpyright empties its caches near it. Each server's heap is capped at nine tenths of its share
  of the memory (`NODE_OPTIONS=--max-old-space-size`, `Checker.share`), and a capped server that
  exits is restarted and asked about its files alone, as a hung one is (`ExitedError`), a file it
  exits on again left without hints and not remembered. A file a server hung on in an earlier run
  gets no hints rather than none of its answers (`Session.hints`), and a fix or census step whose
  constricter ends at an exception fails (`pipeline._crashed`). On the 0.4.3-rc.4 super run
  (`46bdc27`, 16CPU/60GB) every stage exited 0 and no hinted process crashed; its
  `infer-basedpyright` checker fixes are rc.2's (`44c05d5`) on all five corpora, 8,630 in both,
  pandas's 6 more and sqlalchemy's 1 fewer (`type_: TypeEngine[_T]`).
- **Read on `mega-11-16-2026-1443`** (`39de5e3`, 97 minutes on 16CPU/60GB, no step failed, no server
  hung), against `mega-11-11-2026-1113`: the first with a hint dropped where it names another thing
  than the file binds the name to (`offers._misbound`), an alias `TypeAliasType` makes with
  `type_params` read as generic, and an environment of its own for each corpus with no checkout. The
  suites' own checks find 710 new errors from 802, every one gone a hinted step's: 123 from 146
  after basedpyright's hints, 111 from 133 after ty's, 144 from 161 after pyrefly's, 203 from 233
  after the union. sphinx's are 13 from 37 (`img: Image` gone), httpx's 4 from 16
  (`resp: Response`), mcp's 6 from 26 (`outcome: ElicitationResult`), and those blamed on a hint two
  checkers agree on 20 from 35; none is new (langchain-core's one `literal-required` error is blamed
  on another of its line's fixes). The hinted steps' fixes are 239,086 with basedpyright's hints
  (239,252), 234,001 with ty's (234,121) and 247,682 with pyrefly's (247,731); a second pass would
  still fix 138, 108 and 197 after them (142, 116 and 227). Of the six corpora with an environment
  of their own, matplotlib's guesses are 10,287 from 10,266 and its hinted steps' 99, 98 and 33
  fewer; textual's 6, 10 and 7 fewer; twisted's after basedpyright's hints 8,598 from 8,627, leaving
  12 for a second pass where it left none; the standard library's, pip's and stripe's within 5.
  Tests: sqlalchemy's four `test_compare` tests fail after `infer-union` again, and nibabel's union
  step fails 2 anew from 1. Not looked into: twisted's 12, matplotlib's fewer hinted fixes,
  nibabel's second test.
- **A copy's checkers, held to the copy's own settings and environment.** A fix step's copy lies
  under this checkout, and a checker with no settings of its own there read this project's: its
  source as the import root, the dev venv's packages, Python 3.11 (pyrefly on 41 of the 55 corpora's
  copies, ty on 49; basedpyright asked the dev venv's `python`, first on a run's path, on all).
  Found by pandas's `arr: Period`, pyrefly's hint on `mega-11-10-2026-2235` for
  `self._data.asfreq(freq, how)`, a `PeriodArray`'s: pyrefly read the `pandas-stubs` it bundles, not
  the copy (`[tool.pyrefly]` is in this project since `e633731`, 2026-10-15, and `[tool.ty]` since
  `4a20971`, 2026-10-16). Measured before the change, a single check in one process
  (`hint_config_trial.py`, since deleted): with an empty settings file of its own, pyrefly's 50,390 fixes
  on pandas lose 1,291, gain 1,628 and type 350 otherwise, ty's 48,238 lose 12 and gain 30, and
  basedpyright's 11,235 on matplotlib lose 32, gain 493 and type 5 otherwise. A checkout and a copy
  are given an empty `pyrightconfig.json`, `pyrefly.toml` and `ty.toml` where they have none of that
  checker's own (`tests/corpus/checker_settings.py`), a run's path starts with the corpus's
  environment's Python alone (`launch.environment`), and a round's stored hints rest on the `python`
  first on the path (`stored.key`). The environment's own directory isn't put there: six corpora
  install a `ty` or a `pyrefly` in it (sphinx, streamlink, fastapi, altair, narwhals, sqlmodel). By
  `checker_roots.py` (since deleted) pyrefly's root is the copy on all 55 corpora and ty's on 54, tox's own
  `[tool.ty]` naming a `typestubs` directory the copy lacks; each checker is tested under a project
  whose settings name another environment (`tests/corpus/test_launch.py`). The six corpora with no
  checkout (the standard library, twisted, pip, textual, stripe, matplotlib) had no environment
  then, so their checkers still read the dev venv's packages (one of its own each since,
  `corpus_suite.own_environment`: the entry above). Read on `mega-11-11-2026-1113` (`855c719`, 95 minutes on 16CPU/60GB, no
  step failed, every checker asked afresh but for 5 later rounds; basedpyright hung on one of
  pandas's test files), against `mega-11-10-2026-2235`: the hinted steps' fixes are 239,252 with
  basedpyright's hints (238,371), 234,121 with ty's (231,918), 247,731 with pyrefly's (235,977) and
  162,299 with every source (161,736); by fix (`scripts/run_fixes_diff.py`) basedpyright's lose 193
  and gain 1,074 on 38 corpora, ty's 686 and 2,889 on 42, pyrefly's 2,511 and 14,265 on 42: xarray
  2,724 more, matplotlib 1,687, textual 1,036, twisted 811, stripe 706, pandas 1,976 fewer and 1,702
  more. The suites' own checks find 802 new errors from 870 (`scripts/scratch/type_errors_diff.py`), the
  certain, likely and guessed fixes' the same 9, 29 and 40: 146 from 147 after basedpyright's hints,
  133 from 144 after ty's, 161 from 166 after pyrefly's, 233 from 284 after the union. pandas's are
  158 from 230, pyrefly's `arr: Period` now `PeriodArray`, and streamlink's 0 from 49, each by ty's
  `data: Response`, another package's class. What rose is by types the corpus's own environment now
  gives: mcp 26 from 10 (`outcome: ElicitationResult`, a generic alias with no arguments), httpx 16
  from 4 (`resp: Response`, httpcore's where the file's is its own), sphinx 37 from 25
  (`img: Image`, the class where the file's `Image` is the module `PIL.Image`), hypercorn 8 from 0;
  and 35 from 14 are blamed on a hint two checkers agree on (`agreed`, likely), since they now read
  the same packages. No test fails anew but one of nibabel's randomised ones after the union;
  sqlalchemy's four `test_compare` tests pass. A second pass would still fix 142, 116, 227 and 180
  after the four steps (123, 90, 109 and 153): matplotlib's 8, 11 and 9 from 15, 16 and 21, and
  pyrefly's 46 on pint, 32 on pip and 25 on django, none before. What it left is on the roadmap: a
  hint's name held to what the file binds it to, a generic alias hinted without its arguments, and
  two checkers' agreement read again.
- **Read on `mega-11-10-2026-2235`** (`565ac6c`, 80 minutes on 16CPU/60GB, no step failed, no
  server dumped), against `mega-11-10-2026-1742`: the first mega run with a corpus's stubs in a
  fix's copy, the imports for a class found late or named by a stub alone, and `echoed`. Certain
  fixes 123,576 from 121,843; with guesses 205,441 from 203,767; `infer-basedpyright` 238,371 from
  236,087, `infer-ty` 231,918 from 230,057, `infer-pyrefly` 235,977 from 234,152. New type errors
  by the suites' own checks 870 from 856, the 14 all pandas's and none after the certain or the
  likely fixes (9 and 29, as before): 2 in each step with guesses by `echoed`
  (`npvalue = self._validate_setitem_value(value)`, and `binop` after `op: ast.cmpop`), and 2 more
  after pyrefly's hints, by its `arr: Period` in `core/indexes/period.py`. The hinted steps leave
  more for a second pass (`infer-basedpyright` 123 from 102, `infer-ty` 90 from 76, `infer-pyrefly`
  109 from 84), and matplotlib's guesses their 6. Tests: sqlalchemy's four `test/sql/test_compare.py`
  tests fail after `infer-union`, as they have come and gone before; nibabel's moved by two tests
  each way after it, its randomised `test_mult` among them, and one of litestar's is gone. None is
  looked into.
- **A method's `return` of an untyped value: `echoed` built, the rest measured and closed.** Of the
  11,959 `self.method()` bindings with no fix, 5,617 call a method the class doesn't define itself,
  and 5,436 one whose `return` gives a value `--fix` can't type: a tuple (1,858), a call (1,455), a
  local or another name (1,396), a subscript or attribute (272). Only 137 return an unannotated
  parameter (26 nothing else), and in none of those classes does every `self.method(...)` call pass
  it a literal: typing a method's parameters by its callers, as `callers` types a plain top-level
  function's (3 fixes on pandas), reaches almost none of them. What's left is the values themselves:
  the tuple's parts, the call, the local. Estimated at about 0.3% (some 800 guesses). Built: a call
  of a method whose every `return` gives one parameter as it's given is what the call passes for it,
  a guess of its own kind (`echoed`: `returned._echo`, `fix/values/echoed.py`), not a method a class
  under its own defines again in the module, most often a hook (`Field.to_python`). Its reach is
  small: by syntax alone (`echoed_reach.py`, since deleted), the 55 corpora of `mega-11-10-2026-1742` have
  365 such methods, 44 with a `self` call bound to a name, 71 bindings in all, and pydantic's fixes
  are the same 1,150 with it (`scripts/scratch/fix_diff.py`). The bar is met; the 0.3% isn't this
  mechanism's. On `mega-fixes-11-10-2026-2205` it made 20 fixes on the 55 corpora (matplotlib 5,
  joblib, networkx and the standard library 4 each, pandas 3), and pandas's own checks blame 2 new
  errors on them: `npvalue = self._validate_setitem_value(value)`, a hook classes in other files
  define again, and `op: ast.cmpop` in `core/computation/expr.py`. Decided 2026-11-10: kept for now,
  at 2 errors in 20 fixes. On `mega-11-10-2026-2235` the suites' tests told of 3 of its guesses: 2
  held (`op`, 68 values, and pandas's `expected: pd.Series`, 26), and `npvalue` differed in all 251.
  The values themselves, measured 2026-11-11 on that run's census by syntax
  (`method_returns.py`, since deleted): its 55 corpora have 14,525 `self.method()` bindings with no fix
  (9,758 plain, 3,255 unpacked, 737 a `with`'s, 637 a loop's). The method is the class's own or a
  base's in the file for 9,107, somewhere else for 4,560 and a class attribute for 822. Of the
  9,107, 1,115 call a method that declares its return (`Self` 107, a vague one, a class the file
  can't spell), 381 a decorated one (a context manager 257, a cache 60), 235 one that returns
  nothing and 233 a generator: none a `return`'s value. Of the rest no kind of value is alone in the
  way of more than 476 bindings (3%): a call of another method of `self` (476), of a module's or a
  class's member (291), of an imported name or a builtin (281), of a method of an attribute of
  `self` (270), of a local's method (185), a local bound to an empty list (176), a call of a
  parameter (174); 1,539 wait on more than one kind. Each is a reason any call has none (`receiver`,
  `member`, `imported`), not one a method's `return` adds. 236 have every `return` typed by its
  shape or its local's fix and still no fix (92 unpacked, 49 a static or class method's). Of four
  sampled, two are a name bound again later to a value of no type (the census's row is its first
  binding's), one a method a class under its own defines again, refused on purpose, and one a method
  whose `return`s are all inside a `while True:`, taken to end without one: 5 bindings in all.
  Nothing here is worth a mechanism of its own: what types these is what types the same values
  anywhere. Closed 2026-11-11, `echoed` kept as decided.
- **Framework plugins' types: measured, nothing to build.** django-stubs' and pydantic's mypy
  plugins type what the frameworks make at run time (a model's fields, a manager's querysets), but
  only inside a mypy run. About 0 calls in the corpora reach them. Measured 2026-11-11
  (`plugin_types.py`, since deleted, a minute in one process on 16CPU/60GB) on a dozen of django 5.2.18's
  own test apps (`basic`, `queries`, `aggregation` and nine more), where `--fix --unsafe-fixes`
  leaves 1,545 bindings with no fix, 1,473 of them plain assignments, with `reveal_type` written
  after each. mypy 2.4.1, checking unannotated bodies, reveals a type with no `Any` for 1,117 of
  them with django-stubs 6.1.2 and its plugin, for 1,114 with the stubs alone, and for 7 with
  neither. The plugin's own are 113 it alone types (a `values()` row as a `TypedDict`, an
  `annotate()` as `Book@AnnotatedWith[...]`: nothing a fix could write), against 110 only the stubs
  do, the plugin's holding an `Any`. So the plugin adds nothing here: the stubs do it, under any
  checker that reads unannotated bodies, which `--infer-with` already asks. With django-stubs in the
  environment and the checker reading it, basedpyright's hints type 1,024 of the bindings left and
  ty's 1,039 (`QuerySet[Number, Number]`, `Article`), pyrefly's 15, why so few not looked into. As a
  run starts basedpyright it typed 5: it read the dev venv, which has django and not its stubs (a
  copy's checkers are held to the copy's own settings since, above). pydantic's plugin isn't
  measured: what it documents is a model's `__init__` and `model_construct`, no binding's value.
  Closed 2026-11-11 with nothing to build: [FIXES.md](FIXES.md#a-type-checkers-types---infer-with)
  says a framework's stubs, installed, reach `--fix` through `--infer-with`.
- **A module's own stub, in every check of the file.** With guesses, `--fix` left matplotlib 3.11.2
  six fixes a second pass would still make (`mega-fixes-11-10-2026-2205`, `d5881ce`; in one process
  too), where its certain fixes leave none. Each rests on a parameter no annotation types:
  `ny, nx = shape`, `xlast` and `ylast` in `streamplot._gen_starting_points`, and `wnew` and `hnew`
  in `animation.adjusted_figsize`. The first pass doesn't know those parameters' types and the
  second does. Found 2026-11-11 (`scripts/scratch/second_pass_copy.py`: the 6 again, one process): a
  module's own stub reaches its check only through the tables the index keeps for the text it read
  (`modules._own`, `parsed.keep`), and a check of any other text reads the module alone
  (`checker._parse`). A file in a cycle is checked again within a round of `--fix`, its first fixes
  written, so that check knows none of its stub's types: `self.dpi`, a `float` by `animation.pyi`,
  and `StreamMask.shape`. Its calls are the ones `callers` then reads (`runs.merged` keeps the later
  check's), so `adjusted_figsize`'s `dpi` and `_gen_starting_points`'s `shape` have no type; they
  have one again once the file is indexed again, but `callers` is asked once a run
  (`rounds._called_again`). Tried (`stub_kept_trial.py`, since deleted: `checker._parse` patched to read
  the stub again for such a text, as `_own` does): no second pass left, 74 checks of 62 files
  reading their stub again, and 5 of the hinted steps' fixes beside the 6 (on the roadmap). Since
  2026-11-11 a check of a text the index kept nothing for reads the module's stub again
  (`modules.checkable`, in `checker.checked_source`), as the index does for the text it read: a file
  `--fix` wrote to since, one checked again as it was, one past the kept trees' budget, and, new to
  them, standard input under the file's name and the pylint plugin's check. A copy of matplotlib
  fixed with guesses in one process leaves a second pass none (`scripts/scratch/second_pass_copy.py`: 10,266
  fixes, 61 seconds with 1 worker on 16CPU/60GB), and a stubbed file in a cycle is tested
  (`tests/fix/index/test_own_stubs.py`). On `mega-fixes-11-11-2026-1033` (`565ac6c` with this change
  uncommitted, 14 minutes on 16CPU/60GB, no step failed), against `mega-11-10-2026-2235`
  (`scripts/run_fixes_diff.py`, `scripts/scratch/type_errors_diff.py`): no fix step leaves a second pass a
  fix on any of the 55 corpora, where matplotlib's likely fixes left 5 and its guesses 6. The
  certain fixes are the same 123,576, the likely ones 179,941 from 179,936 and those with guesses
  205,446 from 205,441, each change matplotlib's: `nx`, `ny`, `xlast` and `ylast` in
  `streamplot.py`, `x: str` in `tests/test_ticker.py`, `wnew` and `hnew` in `animation.py`, and one
  guess withdrawn, `box_aspect: str` for `aspect * self.get_data_ratio()` in `axes/_base.py`, whose
  `aspect` the stub declares `float | Literal["auto"]`. The standard library's `opts`
  (`multiprocessing/spawn.py`) is certain where the mega run has it a guess, as on each `mega-fixes`
  run before. The suites' own checks find the same 9, 29 and 40 new errors after the three steps.
- **A corpus's stubs in the copy a fix checks.** A fix step checked a copy of a corpus's `.py` files
  alone, so no corpus run read a checked package's stubs, beside a source or alone: matplotlib's
  8,751 fixes with guesses on `mega-11-10-2026-1742` were `mega-fixes-11-08-2026-1820`'s, none by a
  stub's declared type. The copy takes the stubs in the directories a check walks (`launch.copied`;
  all 87 of matplotlib's), so a fix reads them as a check of the tree does, and so do the checkers a
  hinted step starts under the copy. On `mega-fixes-11-10-2026-2038` (`bcdc702`, 11 minutes on
  16CPU/60GB, no step failed), against `mega-11-10-2026-1742` (`scripts/run_fixes_diff.py`):
  matplotlib's certain fixes went from 6,252 to 7,472, and from 8,751 to 10,245 with guesses;
  pandas's from 17,361 to 17,867 and from 43,213 to 43,348, 545 of its fixes a tier up, its own
  checks' new errors the same 3, 3 and 8 after each fix; no other corpus's fixes moved but one guess
  of the standard library's. That run left matplotlib 6 fixes for a second pass and 52 names no
  import bound, fixed since (under [`--fix`](#--fix)): on `mega-fixes-11-10-2026-2205` (`d5881ce`,
  12 minutes, no step failed) its certain fixes leave no second pass, and no suite's own checks
  gained an error by them. basedpyright, in standard mode on a copy with its certain fixes, finds 92
  errors the released copy hasn't, 141 before: the 52 unbound names gone, the same 89 others (35 an
  argument's type, 25 an assignment's), and 3 by `aspect: float | Literal['auto']`, which its stub
  declares and its body contradicts, and by `cycler`, not installed there. The 6 fixes its guesses
  still left a second pass are gone with a module's own stub read in every check of the file
  (above).
- **A hinted step's servers given what they held.** basedpyright's servers abort past their heap
  cap, and each abort is a core dump the desktop reports as a crash: four in 90 seconds on the mega
  run of 2026-10-29 (`f7d53b2`, 16CPU/60GB), all inside dask's `infer-union`, given 2.47 GB (a heap
  cap of about 2.1 GiB) where the step held 4.5 GB. The cause: a share comes from the per-byte
  estimate of one server (`Plan._hinted`: 600 MB and 130 bytes for each byte of source, 1.3 GiB for
  dask's 5.9 MB), which holds for sqlalchemy (1.2 GB for 8 MB) and undershoots dask's by about three
  times. A measured step that starts with fewer CPUs than it wants gives its servers at least what
  it held in its last run, within the 8 GB default (`Wanted.before`, in `Wanted.hinted`), and
  basedpyright's heap floor is one server's estimate for the files asked about, where it was the
  bare 600 MB (`Checker.share`). The step's own hold is still its share by the CPUs it holds, until
  it's seen to use more (`Plan.fitted`). On `mega-11-10-2026-1742` (`d072990`, 82 minutes on
  16CPU/60GB, no step failed) none of basedpyright's servers dumped, on any corpus, where the three
  mega runs before it had 3, 2 and 1 (`mega-11-05-2026-0219`, `mega-11-06-2026-0949`,
  `mega-11-06-2026-2039`), each inside an `infer-union` or `infer-basedpyright` started on one CPU
  with 0.2 to 1.9 GB for a step that held 2.2 to 4.9 (xarray's, networkx's, twisted's, textual's,
  stripe's). dask's `infer-union` took 246s, 251s on `mega-11-06-2026-2039`, holding 8.2 GB on 3
  CPUs; xarray's held 7.3 GB and networkx's 5.4. That each abort was the heap cap is still
  unconfirmed: the servers' standard error isn't kept.

- **The witness, past a test's own classes**: a value of a class a test module defines, a mock or
  a `mock.sentinel` object, or a `SimpleNamespace` tells nothing of the annotation, nor does an
  annotation naming a test's class outside the tests; a class a function defines again at each
  call is the annotation's by its module and qualified name; a descriptor class an attribute is
  annotated with is read through an instance as its `__get__` declares (`declarations.descriptors`).
  A verdict tells of its first 3 differing values, each the value's class and the annotation
  evaluated (`differed`), so a misjudgment can be read from the run. Read through on the
  0.4.3-rc.8 mega run (`7a075e4`) and the super run of 2026-10-25 (`722e868`): of rc.8's 10 new
  differing certain fixes, 7 are declarations the tests contradict (pandas's numpy scalars,
  types-docutils' stubs, sqlalchemy's untold value); pdm's `dep: str` was given tomlkit
  `InlineTable`s (pdm's own `deps: list[str]` contradicted), and its `url` and strawberry's `node`
  didn't differ again; strawberry's other differing fixes are its own `cast("Edge[NodeType]", ...)`
  of a class and declarations of instances given classes. The one misjudgment, pdm's
  `mock.sentinel` values, is fixed.
- **The runner's schedule, held to the solver's shortest**: every corpus's steps wait for the
  machine alone, the one with the most seconds behind it first, and a running step's hold follows
  what it uses (`tests/corpus/sizing.py`): a step that can't start holds back none after it, a
  suite's measured tests hold the CPUs they kept busy with a margin over, an unmeasured part takes
  its kind's largest measured part, and an unmeasured `infer-union`, its checkers asked in turn, the
  largest checker's step's memory. Where OR-Tools is installed (the `corpus` and `dev` groups, and
  CI's corpus setup), the runner plans its steps with CP-SAT before it starts
  (`tests/corpus/planning.py`: each step held to what the runner will hold for it,
  `sizing.Plan.wanted`, ports, each step after those it reads) and, of the steps that could start,
  starts the one planned first; a step no run measured on its corpus is planned for what its like
  corpora took (`planning.like`), one no corpus ran keeps the rules (the longest chain first,
  `_PATIENCE`, backfilling), and a stage plans its own steps alone (`planning.ranks`'s `chosen`).
  `scripts/scratch/run_timeline.py` lays a run out from its records, `scripts/schedule_sim.py` replays it,
  and `scripts/schedule_solve.py` plans a finished run's steps the same way and proves how short any
  schedule of them can be. Read against the solver with 16 CPUs and 36 GB: the 0.4.3-rc.1 mega run
  95.2 minutes against a shortest 85.2 (11.7% over), rc.5 81.3 against 66.0 (23%), rc.6 64.3 against
  55.6 (16%), rc.7 67.7 against 57.9 (17%), rc.8 69.6 against 58.9 (18%), and the 0.4.3-rc.1
  mega-fast run 56.2 against 45.6 (23%); the 0.4.3-rc.2 super run, in one sitting, 47.6 against a
  shortest 47.7, its pandas `infer-union` of 630s the floor; the super run of 2026-10-26 (`b5f720c`,
  42.1 minutes on 16CPU/60GB, in one sitting) at the shortest the solver finds (43.2 in 60 seconds,
  42.6 in 300, proved at least 19.7), its waits memory's (3,791 minutes in all, the hinted steps
  holding 11 to 15 GB each); and the mega run of 2026-10-26 (`mega-10-26-2026-2120`, 98 minutes on
  16CPU/60GB, with `timing-beside`) 96.0 against 93.5 in 300 seconds (proved at least 56.0), within
  a tenth. In stages, the barriers cost most, not the order: replayed on 2026-10-24 with 16 CPUs and
  29 GB, the runner's order replays the 0.4.3-rc.4 super run in 38.5 minutes against its 51.8 in
  stages, and rc.3 and rc.4 took 47.7 and 51.8 against a shortest 30.5 and 35.7 with no stages. A
  run's share of its CPU seconds isn't the measure (85% was the target before): memory and the timed
  tail bound it whatever the order, and the 0.4.0-rc.1 mega run, within a tenth of its floor, used
  77.5%; the timed tail, a super run's last 2.5 minutes at under one CPU, went with `timing-beside`.
  Weighed and left: ordering by most CPU seconds with `_PATIENCE` 600s and `_BESIDE` 60s replays
  three super runs in 87.6 minutes summed against the rules' (300s, 300s) 102, but the rules order
  only the steps no run has measured; and no library runs subprocess steps in a graph under CPUs and
  memory as the runner does (Snakemake's scheduler comes nearest, a workflow engine whole; Dask's
  and Ray's resources are their workers' Python tasks').
- **Test results as data**: a suite's tests were read from pytest's and unittest's text alone, which
  misread sphinx's captured log lines as failures and spelled 4 suites' failure ids two ways between
  runs. Each part pytest runs writes a JUnit report (`--junitxml`, the `xunit1` family), read into
  `records/<corpus>/<version>/tests-<run>.tests.jsonl`, a line a test with its id (from the class
  name: pytest's cached rewritten modules keep the `file` of where a checkout was before), outcome,
  seconds and skip reason; the failed tests are the reports' where every part wrote one, the counts
  stay the summary's (the reports don't tell an unexpected pass from a pass), and a suite unittest
  runs (django, mkdocs, twisted) is read as text still. Each fixed run's record names the tests it
  skipped where the tests as released ran them, and the reverse (`skipped anew`, `skipped no more`;
  `suite_steps._skips`), and the tests table counts them (`report_tables._tests`): the union's own
  run is a row of its own (`infer-union`), an implied part shows the skips of the run that stands
  for it, and the released tests are read from the earlier run's folder they were taken from
  (`from`) where this one's doesn't hold them. On the 0.4.3-rc.7 and rc.8 mega runs no test's skip
  moved. The released tests are found in the earlier run's folder under whichever version label it
  kept them (`report_tables._released`): the mega run of 2026-10-27 took sqlalchemy's from a super
  run's `super+dev`, and its columns were blank until then; written again from its records, none of
  sqlalchemy's skips moved.
- **What stub packages add to the corpora, measured** (`stubs_measure.py`, since deleted, 2026-10-28, one
  process on 16CPU/60GB): pandas-stubs 3.0.5.260914, scipy-stubs 1.18.1.1, pyarrow-stubs
  20.0.0.20260819 and types-PyYAML 6.0.12.20260906, each put on `PYTHONPATH` alone, then together,
  against each environment as installed and against pyrefly's `stubgen` stubs of the same package.
  Fixes listed by `--unsafe-fixes --show-fixes`; bindings no checker's error was read for.
  pandas-stubs moves fixes to certain but adds none: on dask 5,811 from 5,815 (certain 3,216 from
  3,120, likely 1,736 from 1,769, guesses 859 from 926), on xarray 6,937 from 7,018 (certain 3,662
  from 3,557, guesses 259 from 384). What it loses is chiefly dask's 133 `pd.Series(...)`
  constructor guesses: its `Series` is generic, and a generic class written without its arguments is
  no fix. pyrefly's stubs of pandas give dask 5,848 and xarray 6,999, fewer certain gains (3,134,
  3,641) and fewer losses. pyarrow-stubs: dask 3 more (its pyarrow is 26, the stubs 20), pandas,
  where pyarrow isn't installed, 5 fewer (`pa.Scalar` generic there too); types-PyYAML nothing on
  dask or xarray; networkx nothing under any set, pandas-stubs or scipy-stubs, its scipy calls
  inside functions and their returns arrays `vague` refuses.
- **typeshed's third-party stubs, for an installed package with none** (decided 2026-11-04, built):
  basedpyright bundles typeshed's 201 third-party stub sets (`typeshed-fallback/stubs`; 18 of the
  top 100 PyPI packages are typed only there: PyYAML, python-dateutil, six, protobuf, tqdm, pytz,
  regex, ...). A module `locate` finds no types for, but which is installed, is read from the first
  set on the search path stubbing it (`installed.bundled`, its sets mapped once by their top-level
  packages and modules, `_sets`): as a stub package where the installed distribution's version is
  one the set's `METADATA.toml` names (`installed.fits`: `6.0.*` any 6.0 release, `~=7.34.1` a
  compatible release, a bare version that one; the distributions read by `importlib.metadata` from
  the same directories), else, or where no distribution is found, as `declared` guesses
  (`as_untyped`); a module the set lacks (a partial set's) is the package's own. `mypy_extensions`
  keeps its classes-alone read. The corpus runs find the bundle through the interpreter running
  constricter (`local/.venv`), behind the corpus's `VIRTUAL_ENV`; a constricter installed without
  basedpyright reads no set. dateutil's `isoparse` and overloaded `parse` and six's `ensure_str`
  are typed in a probe; on dask in its own environment (`scripts/scratch/fix_diff.py --venv`, one process
  on 16CPU/60GB) 5,921 fixes both ways, its yaml calls `Any`. Reach measured on
  `mega-10-30-2026-0857` (`typeshed_reach.py`, since deleted): 135 of 7,381 third-party bindings with no
  fix, 69 of them "imported", mostly a submodule called through `from pkg import sub` (a roadmap
  finding). On the 47 corpora (`mega-fixes-11-04-2026-1801` against `mega-fixes-11-04-2026-0756`,
  10 minutes on 16CPU/60GB): certain fixes gained, botocore 5 (`datetime.datetime`, jmespath's
  `ParsedResult`), optuna 2 (`grpc.Channel`, `grpc.GenericRpcHandler`), aiohttp 2 (`socket.socket`,
  `logging.Logger | None`), pandas 1 (yaml's `dump`, a `str`); guesses gained, botocore 5 and
  textual 2 (Pygments' `Lexer`); and optuna's `_sym_db` retyped protobuf's `SymbolDatabase`. Lost:
  pytest's `pygments_formatter: TerminalFormatter` (certain) and pygments' `vl: ViewList` (likely),
  classes typeshed's Pygments and docutils stubs declare generic, so written bare no more. About 4
  hours; coverage under 0.1% on the corpora, its reach users' code.
- **pyrefly's `stubgen` for untyped packages, measured and set aside** (decided 2026-11-04): stubs
  pyrefly writes from what it infers for an installed package with no types (experimental;
  `Incomplete` where it can't tell), read as an installed package's stubs are. Measured on
  2026-10-28 (`stubgen_measure.py`, since deleted, pyrefly 1.3.2, one process on 16CPU/60GB): each untyped
  package stubbed as a `-stubs` package (pandas 23,928 returns concrete and 1,176 `Incomplete`,
  pyarrow 2,881 and 441, fsspec 596 and 266, toolz, tlz, yaml), and `--unsafe-fixes --show-fixes`
  listed with and without them. dask 5,864 fixes from 5,815 (certain 3,152 from 3,120, likely 1,867
  from 1,769, guesses 845 from 926; 104 gained, 55 lost, 38 changed), most `DataFrame` and fsspec's
  `OpenFiles`, the lost the `declared` guesses the stubs stand in for (`DatetimeIndex` 13); xarray
  with pandas and yaml stubbed 6,999 from 7,018 (certain 3,641 from 3,557, 67 of them
  `pd.MultiIndex`; guesses 261 from 384, 84 `DatetimeIndex`). Under 1% either way, the certain ones
  rest on pyrefly's inference and would need a guess kind of their own, and the tool is
  experimental: not built. About 3 hours spent.
- **`typing_extensions` in the standard-library tables, measured and set aside**: the tables
  (generated from typeshed by `stdlib_tables/generate.py`) hold no `typing_extensions` entries, so
  a call through it (`typing_extensions.get_type_hints`, a `TypedDict`'s or a `Protocol`'s class)
  gets no fix, and a module read as untyped was never meant to stand in (the mega run of
  2026-10-27). The mega run of 2026-10-28's census has 37 calls with no fix into it on the 47
  corpora (`get_origin` 13, `get_args` 8), whose returns are vague anyway: not worth the
  generator's change. If wanted: alias each name typeshed's stub re-exports to its `typing` entry,
  and read the rest from the stub as the tables are generated.
- **Stubs generated for compiled code, set aside**: `stubgen --inspect-mode`, pybind11-stubgen,
  nanobind's and Cython's `embedsignature` signatures, mypy-protobuf and `__text_signature__` give
  a compiled module's signatures, but few returns, and each needs the module imported. Next to no
  reach in the corpora: lxml 8 calls, grpc 3, greenlet 3. Worth weighing again once a corpus calls
  compiled code more.
- **A new error blamed on the fix it names**: `corpus_suite._blamed` takes, of the fixes in an
  error's line, one whose annotation holds a type the message quotes before the nearest one before
  it: optuna's `params: dict[str, int | float]` error is the `copy+filled` guess's, not `name: str`'s
  in the same line. A second pass's `left` counts its added lines alone (`corpus_table.added`), no
  `+++` header among them: the standard library's one line left 1, from 2. Both on the mega run of
  2026-10-29 at 22:41 (`d160aa8`).
- **Signatures from the project's own inference.** `returned` decides a function's return where its
  `return`s agree, `callers` an unannotated parameter every call passes one type and `fixture` a
  test's, but each types only the locals bound to them: no edit writes `-> T` on the def or `: T`
  on the parameter (`Edit` has `annotate`, `replace` and `declare`). `pyrefly infer` and
  `dmypy suggest` were measured for signatures ([done](COMPLETED.md#corpus)), never constricter's
  own certain returns written back, which turn every caller's `returned` guess in other files into
  a certain fix and give ruff's ANN201 a fix it lacks. An edit kind for the signature: `-> T` where
  the function's `return`s decide one type (a method's a guess: a subclass may return another),
  `-> None` where none returns a value, a parameter's by `callers` and `fixture` as the guesses
  they are; opt-in codes, as LVA012 is, since ruff's ANN reports the offences already. Done when
  the corpora's own type checkers find no new error after the returns alone, and `--fix` on pandas
  gains the callers' fixes the written returns make certain. Built in part, not yet run: LVA014
  (opt-in), a plain function's or method's missing return type, its fix `-> T` before the header's
  `:` (`Edit.SIGNATURE`, `rules/returning.py`) from `returned`'s types or `None`; the parameters
  (`callers`, `fixture`) came after. On
  pydantic (2026-10-24, `--fix --unsafe-fixes --extend-select LVA014`): 34 functions reported, 31
  fixed (29 `-> None`, 2 `-> str`; 29 of them methods' guesses), the other 1,596 fixes the same,
  `pyright pydantic` 0 errors as without, and its 12,311 tests passing. Built on 2026-10-26: LVA015
  (opt-in), a parameter's `: T` from what typed it for the function's own check (`callers`,
  `reads`, `fixture`, `named`; `rules/parameters.py`), a guess resting on that mechanism; LVA014's
  fix a guess where the `return`s' values are guessed (`return Box()`), resting on their kinds,
  which `--likely` and `unsafe-fix-select` weigh (before, a module function's was written certain:
  `_lazy_re_compile`'s `-> SimpleLazyObject`, a `constructor`); and a signature written reaches the
  other files in the same run (`rounds._reaching`: the file indexed again, its callers checked
  again), so what a declared return makes certain needs no second pass. Measured on django
  (`signatures_measure.py django --select LVA014,LVA015 --modes certain,likely,unsafe,signed`, since deleted:
  a copy fixed pass after pass until a pass fixes nothing, one process on 16CPU/60GB, 6 to 21s a
  pass; `--coverage`'s first bindings, of 17,181):

  | Mode                                                        | Plain | With the codes | Signatures written |
  | ----------------------------------------------------------- | ----: | -------------: | -----------------: |
  | `--fix`                                                     | 2,627 |          2,637 |                247 |
  | `--fix --likely`                                            | 3,273 |          3,414 |                557 |
  | `--fix --unsafe-fixes`                                      | 5,413 |          5,460 |        3,476 + 605 |
  | `--fix --unsafe-fixes --select LVA014,LVA015`, then `--fix` |     — |          2,956 |        3,467 + 467 |

  The last row is the workflow the codes are for: the signatures written first (every guess among
  them, 3,467 returns and 467 parameters, in one pass of 21s), plain `--fix` then types 2,956, 329
  more than without them (12.5% of its fixes), and a second pass finds nothing. `--likely` gains
  141 since LVA014's guesses carry their `return`s' kinds (`constructor+returned`, a likely set).
  Before the guess fix, `--fix` with LVA014 gave 2,737: 100 of them from a guessed return written
  as certain. Left: under `--unsafe-fixes` 138 of the parameter fixes come only on a second pass (a
  guess written on a caller's argument is a known type for `callers` on the next pass: the second
  row's pass 2 to 4, 150 fixes), which a recheck after writing guesses would bring in
  (`rounds._unsettled` does it with `--likely` alone). Read again on 2026-10-30 from that
  measurement's own listings (`--show-fixes`, each pass's, the tree of 2026-10-26): of
  the 135 LVA015 fixes its second `--unsafe-fixes` pass made, 128 are `named`, a name the first
  pass's own parameter fixes brought to `AGREED` annotations, and 7 `callers`. A recheck would
  have `named` count its own guesses as the project's annotations, so it isn't built, and 7
  `callers` fixes are too few to build one for. And LVA015's reach is the seeds', 1 of
  `--unsafe-fixes`' 5,408 binding fixes on django resting on one before the codes. The roadmap's 10
  hours spent; coverage: `--fix` +12.5% on django after a signatures pass, the `--unsafe-fixes` row
  under 1%. On the mega run of 2026-10-26 (`mega-10-26-2026-2120`, 98 minutes on 16CPU/60GB, the
  signature codes in every fix step): bindings typed, of 474,291, `--fix` 161,191 from 161,134,
  `--likely` 211,563 from 210,156, `--unsafe-fixes` 229,556 from 227,933; but the new type errors
  54,366 from the 0.4.3-rc.8 mega run's 403 (`--fix` 1,145 from 1, pandas 1,002; 25,063 untraced to
  a line with a fix, a signature written in another file), and the witness blames 893 certain fixes
  of 49,840 checked (1.79 in each 100; 1 of 42,073 before): a return written on the def constrains
  every caller and every override where a local's annotation constrained one binding, and mypy's
  incomplete-def check fires on sqlalchemy where a return is written on a function whose parameters
  stay bare. The signatures-first workflow stands for a project that reviews them; as a step of the
  fix runs they fail the bars, so the run files select them no more (the same day). Built the same
  day: a signature written whole or not at all (`rules/signatures.py`), a function's fixes held
  back until every parameter but its receiver and its return are annotated or fixed, which was most
  of the errors blamed on `reads` and `named` (mypy's incomplete-def check, overrides); what a
  return alone exposes in a body mypy didn't check (pandas's tests, `check_untyped_defs = false`
  there) no rule here avoids. Under it, django's signatures-first workflow writes 931 returns and
  81 parameters (from 3,467 and 467), and `--fix` then types 2,749 bindings from 2,627 (+122, from
  +329). Read again on `basic-signatures-11-03-2026-2231` (`tests/corpus/runs/basic-signatures.toml`:
  the seven corpora with both codes in every fix step, no hints, census or timing; 22 minutes on
  16CPU/60GB) against `basic-11-03-2026-2103` on the same commit: the signature rule holds, the
  witness blaming no more certain fixes than without (pandas 105 differed of 13,071 against 105 of
  13,044; sqlalchemy 22 of 1,182 against 20 of 1,184, the two `wce: ColumnElement[_T]`, `attribute`
  fixes in `sql/elements.py` that differ once in some 180 observations), and no suite's tests fail
  anew. The certain step writes 3,622 returns on pandas, 36 on django and 15 on sqlalchemy, and the
  locals gain almost nothing from them in the same run: first bindings typed after `--fix` pandas
  18,400 from 18,399, django 2,627 both, sqlalchemy 4,479 both; after `--unsafe-fixes` pandas 44,162
  from 44,151, django 5,595 from 5,572. The type checks: new errors over the four fix steps 8,845
  from 35, pandas's 804 after `--fix` (from 3) 801 in `pandas/tests`, where its mypy sets
  `check_untyped_defs = false` and a `def` given `-> None` has its body checked for the first time
  (631 of them on a line with no fix); sqlalchemy's after `--fix` the same 1, after `--likely` 2
  (`_memoized_attr__all_column_expressions: WriteableColumnCollection`, a `constructor+returned`
  guess), after `--unsafe-fixes` 7; pydantic's 0 throughout. Decided on 2026-11-04: the codes stay
  opt-in and out of the run files, for a project that reviews the signatures they write; what a return
  exposes in a body the checker skipped is no rule's to avoid. On
  the mega run of 2026-10-27 (`mega-10-27-2026-0131`, 91 minutes on 16CPU/60GB, the signature codes
  out of the run files): bindings typed, of 474,291, `--fix` 161,111, `--likely` 210,548,
  `--unsafe-fixes` 229,024 (rc.8's 161,134, 210,156 and 227,933); new type errors 5,927, 5,516
  sqlalchemy's from `typing_extensions` read as an untyped package ([COMPLETED.md](COMPLETED.md)),
  411 elsewhere (rc.8's 403). The witness there: `constructor` fails the bars only through the
  cascade (183 of its 199 blamed errors sqlalchemy's); `method` 2 blamed of 1,047 (0.19 in each
  100, the bar 0.1), nibabel's as on rc.8 and pandas's new since.

- **Read on the mega runs of 2026-10-29** (`mega-10-29-2026-1139` on `f7d53b2`, 89 minutes,
  `mega-10-29-2026-1920` on `e793bc6`, 65 minutes, and `mega-10-29-2026-2241` on `d160aa8`, 76
  minutes, all on 16CPU/60GB), against `mega-10-28-2026-0826` and each other by
  `scripts/scratch/type_errors_diff.py` and `scripts/guess_report.py --from`:
  - Bindings typed of 474,291 on `d160aa8`: `--fix` 164,036, `--likely` 217,161, `--unsafe-fixes`
    241,719 (161,113, 211,064 and 228,999 on 2026-10-28's `6b0ab18`); `infer-trace` 146,385 of
    292,568 (134,815). Bindings with no fix 232,959 from 245,708 on `f7d53b2`: pygments 2,313 from
    6,695, xarray 11,247 from 14,326, the standard library 62,138 from 63,071, sqlalchemy 9,662 from
    10,140, django 11,609 from 11,747, each item's own measure or within 30. The standard library's
    hinted steps move between runs with nothing changed in them: `infer-pyrefly` 60,720 on `f7d53b2`
    and `d160aa8`, 60,876 on `e793bc6`.
  - New type errors 462 on `d160aa8`, 470 on `e793bc6`, 562 on `f7d53b2`, 428 on `6b0ab18`. Of
    `f7d53b2`'s 134 more, mcp's 60 and strawberry-graphql's 19 were a defaulted generic written bare
    by a `constructor` guess whose call passes the enclosing class's type variable, and pandas's 4
    certain fixes in each step numpy's `view` taking its first overload, a parameter declared alike in
    every overload read as taking anything; both mended on `e793bc6` (`doubts.binds_defaults`,
    `signatures._placed`). On `d160aa8` sqlalchemy's `_InternalEntityType` errors are gone (3 to 0)
    and nibabel's `documented` ones (5 to 0). Left, each on the roadmap: sqlalchemy's 12 `Enum` errors, optuna's 6
    (one fix's, in six steps: a copy of a name each branch binds) and pint's 3 (`Quantity`
    depending on itself).
  - Against [LIKELY.md](LIKELY.md)'s bars on `d160aa8`: `text` (241 guesses, 135 told, 99.3% held,
    none blamed) and `operand` (324, 192, 100%, none; its set `literal+operand` 127 with 64 told)
    pass; `constructor` 15 of 26,457 read blamed (0.06 in each 100), `method`'s set alone 2 of
    1,083 (0.18, the bar 0.1), as on 2026-10-27, when they were nibabel's `magic_number: bytes` and
    pandas's `subarr: Index` in a method returning `Self` (`core/indexes/datetimes.py`): to read
    before `method` is counted out; `reads` 68 guesses, 37 told, 94.6% held, short of
    the held bar; `named` 2.
  - One problem on each of `e793bc6` and `d160aa8`: the standard library's second pass, `trace.py`'s
    `encoding`, 1 line left. nibabel's randomised quaternion tests, `f7d53b2`'s other problem,
    are a `differs` entry since.
  - basedpyright's servers aborted four times in dask's `infer-union` on `f7d53b2`, none on
    `e793bc6`.
- **Read on `mega-10-30-2026-0857`** (`a8de20a`, 70 minutes, 16CPU/60GB), against the 22:41 run by
  `scripts/scratch/type_errors_diff.py` and `scripts/run_fixes_diff.py`: new type errors 461 from 462, none
  gained (nibabel's `file_map`). `type[T]` and a `@classmethod`'s
  receiver hold. New failures: sphinx's `test_html5_rubric` in 4 steps of 8 with its fixes
  the same as the 22:41 run's, and nibabel's randomised `test_mult` and `test_euler_mat_2`, none blamed
  on a fix; sqlalchemy's 4 `test_compare` and joblib's 1 are gone. Every corpus has records, so the run
  leaves the planning of an unmeasured step ("A run with no earlier run, held to the solver's shortest")
  ungated.
- **A step no run measured, planned by its like corpora.** Replayed on 2026-10-30
  (`scripts/schedule_sim.py --timing-beside --unmeasured`, 16 CPUs and 36 GB, each step's true seconds
  and use), the runner's rules with nothing measured, the waiting steps taken as they came, against its
  order on measured seconds (the longest chain first): the mega runs of 2026-10-29 at 22:41, 19:20 and
  11:39 in 75.3, 68.6 and 89.1 minutes against 65.0, 56.5 and 73.7 (16% to 21% over), and 67.3, 57.7
  and 75.2 with nothing kept waiting (`_PATIENCE` off): with no step's seconds known, a step kept
  waiting holds back every other, none ending soon enough to go beside it. The replay holds each step
  to what it used; the runner sizes an unmeasured one by its kind's defaults and then by what it's seen
  to use (`Plan.fitted`). Since, a step no run measured on its corpus is planned for the median seconds
  of the corpora that ran it in its corpus's set by size and time (`corpora.toml`'s `fast-small` to
  `slow-large`), or else of every one that did (`planning.like`); one no corpus ran keeps the rules, as
  does a run under a new `output`. Replayed with each of six large corpora new to the output (`--new
CORPUS`, the order the longest chain first, the new corpus's steps after every ranked one or by its
  group's seconds), on the same three runs: 1,187 minutes over the 18 replays against 1,213 unranked,
  pandas on the 22:41 run 67.5 against 72.5, the standard library and mypy on the 11:39 run 73.4 and
  74.0 against 78.7 and 79.6, the most lost 0.8 (the standard library on the 19:20 run).
- **The solver, held to the waits the runner keeps.** `scripts/schedule_solve.py` takes each step's
  waits from `suite_steps.needs` of the run's own file, read against the runs before it alone, its
  locks from `suite_checkouts.checkouts` and its suite's port, and the timed steps as the run file's
  `timing-beside` says; the released tests an earlier run's record stood for are a step of no
  seconds, so what waits for them still waits for the traced tests that confirmed it. It checks the
  run as recorded against that model (`broken`): with what the runner gave each step (`--given`),
  `alt-11-08-2026-1157` and `alt-11-08-2026-1213` break none of it, so the model is the runner's.
  Before, its waits were `schedule_sim.read`'s, kept by hand, without `infer-union`'s for the traced
  tests, and its shortest was under what a run could do. Read again (16 CPUs and 36 GB, 60 seconds
  each, 2 workers on 16CPU/60GB): `alt-11-08-2026-1157` took 5.2 minutes to a proved shortest of
  5.2 and `alt-11-08-2026-1213` 5.5 to 5.5, trio's chain the bound in both; `alt-11-08-2026-1133`,
  with none of its steps measured, 7.2 to 6.0, 20% over, by measured use or by what it was given.
  Its 72 seconds went at the head of trio's chain: `infer-basedpyright` waited 65 seconds for
  memory (it wanted 6.6 GB with 3.2 free), each unmeasured hinted step holding a third of the run's
  memory between its CPUs (`sizing._UNSIZED_SHARE`). `mega-11-06-2026-2039` breaks none of the
  model's waits or locks either, and took 85.9 minutes to the 74.3 the solver finds in 45 seconds
  (proved at least 36.8), 16% over.
- **`method`'s two blamed guesses, read** (`scripts/guess_report.py --blamed method`, on
  `mega-10-30-2026-0857`): nibabel's `magic_number: bytes` (`streamlines/tck.py`) is right, all 51 of
  its values `bytes`, and mypy's `str-bytes-safe` is on the package's own f-string, which only a true
  type shows. pandas's `subarr: Index` is the fix's: every one of its 650 values an `Index`, but a
  `DatetimeIndex`, and `return subarr` is under `-> Self`. Without nibabel's, the set is at 0.09 in
  each 100 against the bar's 0.1; pandas's is withdrawn since (a `__new__`'s `cls`, under
  [`--fix`](#--fix)).
- **Tests that fail with no fix to blame, named**: sphinx's `test_html5_rubric` and nibabel's
  `test_euler.py` under their suites' `differs`. `test_euler_mat_2`'s cases aren't drawn at random:
  three fail as released, in every run since 2026-10-26, and a fourth comes and goes
  (`-4.71, -4.71, -1.57` on 2026-10-30, `-4.71, -6.28, -1.57` on 2026-10-28).
- **Read on `mega-11-04-2026-1810` and `mega-11-05-2026-0219`** (`45d8268` and `866d2e2`, 85 minutes
  each on 16CPU/60GB, beside measurements), the changes since `mega-10-30-2026-0857`: `type[T]`
  through a type variable another checked file defines, overloads under `if TYPE_CHECKING:`, a method
  a subclass inherits from a checked base, a concrete class's `type[Base]` left to its declared return,
  a member of `self` in a generic class's own method written with its parameters, a file checked again
  where a fix imported a class it reads the members of, the override exclusion, the constructor guess
  of a class bound in branches, the shadowed builtins refined to functions, assignments and imported
  values, a hint's ambiguous name judged by where its class is defined, and a shared overload
  parameter's type variable read only where a signature returns it (each under
  [`--fix`](#--fix)). Before them, `basic-11-03-2026-2103` (`8c3a756`, 35 minutes on 16CPU/60GB,
  from 0.3.8's 58) read the seven corpora: sqlalchemy's certain fixes 2,144 from
  `mega-10-30-2026-0857`'s 2,117, with `--unsafe-fixes` 3,308 from 3,269; its one new type error on
  every fix step `manager`, a `ClassManager[_O]` then `manager.original_init(...)`, which the class
  declares `Optional`; the other three corpora with a type check at the mega run's errors exactly, and
  none of django's, sqlalchemy's, pydantic's or pandas's tests failing anew after any step. The
  2026-11-04 run against `mega-10-30-2026-0857` (`scripts/run_fixes_diff.py`,
  `scripts/scratch/type_errors_diff.py`): new type errors over every step 440 from 461 (sqlalchemy's after each
  fix step 1 from 0, `manager`'s; pandas's and strawberry's hinted steps fewer), certain fixes gained
  on 19 corpora (textual 55, sqlalchemy 27, xarray 17, anyio 13), and two losses: pandas's 55 certain
  `read_csv(...)` fixes (`DataFrame`, from its overloads), lost in `10ee8ab` (`scripts/scratch/file_bisect.py`:
  `stubs/signatures.py` alone), where a parameter every overload shares stopped taking any argument
  once it named a type variable a checked file imports (`**kwds: Unpack[_read_shared[HashableT]]`),
  and the hinted steps' 2,654 basedpyright and 3,622 pyrefly fixes on pandas, withdrawn by the
  ambiguous-name rule where `pandas` imported whole re-exports the class the file binds. Both mended in
  `866d2e2`: a shared parameter's type variable is read only where a signature returns it
  (`signatures.read_all`; `scripts/scratch/fix_diff.py` from `92a0983`, one process on 16CPU/60GB: 42,712
  fixes from 42,556, 6 withdrawn, all the override exclusion's `member` guesses), and the ambiguous
  name is judged by where its class is defined (`--infer-with=basedpyright`, one process: 48,264 fixes
  from 45,762). `mega-fixes-11-05-2026-0204` (10 minutes) read the three changes against
  `mega-fixes-11-04-2026-1801`: no fix withdrawn at any tier, pandas's 55 certain `read_csv` fixes back
  (74 with `--unsafe-fixes`), django's 23 `Warning` guesses, enum's `property` and pytest's `exc_info`
  back, every type check's errors the same. The 2026-11-05 run against the 2026-11-04 run: no fix step
  withdraws a fix, the `read_csv`, `Warning`, `property` and `exc_info` fixes are back, pandas's hinted
  steps add 2,535 basedpyright and 3,525 pyrefly fixes, and against `mega-10-30-2026-0857` its
  basedpyright step loses 6 guesses and raises 34 a tier. New type errors over every step 450, the 10
  more all pandas's hinted steps, each at or under `mega-10-30-2026-0857`'s. Tests: django's traced
  tests 6 failures from 5 on the 2026-11-04 run, the sixth `test_crafted_xml_performance` (a timing
  test, under the tracer), passing again on 2026-11-05, 5 as on `mega-10-30-2026-0857`; failing anew
  on 2026-11-05, none from a changed fix: sphinx's 7 pygments and stemmer tests after `fix-likely` and
  the hinted steps, the same 7 its traced tests fail on both earlier runs, with a `fix-likely` patch
  byte-identical to the 2026-11-04 run's; sqlalchemy's 4 `test_compare.py` after `infer-union`
  (`sqlite_foo` not a registered dialect argument, an order-dependent fixture, as on
  `mega-10-29-2026-2241`); zarr's `test_encode_and_write_as_completed_cancels_stray_writes_on_failure`;
  nibabel's randomized `test_quaternions.py` and `test_image_api.py` `mmap` cases, matched by as many
  passing anew. The bars are met.
- **Read on `mega-11-06-2026-0441`** (`fa5cbd5`, 85 minutes on 16CPU/60GB, as the run before it,
  though it asked the checkers afresh on 138 of its 141 hinted steps where that run took stored hints
  on all 141), the changes since `mega-11-05-2026-0219`: the witness's verdict by annotation, the
  union's own verdicts and type check (`types-infer-union`), and a `__new__`'s `cls` (under
  [`--fix`](#--fix)). **Two checkers agreeing** (`scripts/guess_report.py --step infer-union`):
  `agreed+checker` passes [LIKELY.md](LIKELY.md)'s bars, 14,445 guesses, 97.9% of 9,149 told held, 8
  of 10,081 read blamed (0.08 in each 100); `checker` alone misses two, 88.4% of 6,434 held and 75 of
  8,207 blamed (0.91). By name the two had held 86.2% and 73.7% (`agreed_seen.py`, since deleted), the rest a
  subclass or a protocol. The union's fixes, read against the verdicts as it's made: certain 99.3% of
  36,794 told held, likely 99.5% of 25,700, other guesses 95.0% of 21,388; 3,751 fixes, all but one
  guesses, have an annotation no step's tests were told (`unasked`). Its type check: 227 new errors,
  blamed on 23 certain fixes (0.05 in each 100 read), 26 likely guesses and 99 others. `fix-unsafe`'s
  sets passing the bars: 62, 40,602 of 56,021 guesses (72.5%), `method` among them again and `call`
  not (2 of 544 read blamed, 0.37), both its blamed the `__new__` change's. Against
  `mega-11-05-2026-0219` (`scripts/run_fixes_diff.py`, `scripts/scratch/type_errors_diff.py`): no certain fix
  withdrawn and 90 gained (the standard library's 69, `test/test_enum.py`'s enum members the most); the hinted steps' guesses down by up to 24 a corpus, asked afresh; new type
  errors outside the union's step 454 from 450, each of the 19 new the `__new__` change's (pandas's
  certain `result: MultiIndex` on all 7 steps, sphinx's `sentinel` and sqlalchemy's `self` on 6). Tests:
  sphinx's 7 pygments and stemmer tests and sqlalchemy's 4 `test_compare.py` pass again; failing anew,
  nibabel's 18 randomized cases (`test_quaternions.py`, `test_image_api.py` and five others, one step
  each), matched by 16 passing anew. The bars are met but for the `__new__` change's errors, open in
  [ROADMAP.md](ROADMAP.md).
- **Two checkers agreeing, out of the likely fixes, and what was blamed on it narrowed.** On
  `mega-11-11-2026-1113`, each checker reading the corpus's own settings and environment, the
  suites' own checks blame 35 new errors on `agreed+checker`, 14 on the run before (sphinx 7,
  narwhals 5, httpx 4): the checkers agree more often, and on the same wrong name; on
  `mega-11-16-2026-1443`, with a hint dropped where it names another thing than the file binds the
  name to, 20. Read 2026-11-17 (`scripts/guess_report.py --from FOLDER --step infer-union`), it
  fails the blamed bar on both, 0.18 and 0.13 per 100 checked. Of the 436 a traced value differed
  from on the latter, 318 are pandas's, about 230 of them a comparison's result hinted
  `NotImplementedType` (`result = cat == cat`, a `Series` at run time): the corpus's own
  environment gives both checkers the dunder's declared arm. Built 2026-11-17: `agreed+checker` out
  of `offences.LIKELY`, and `hinted._unimplemented` refusing a hint that's `NotImplementedType`
  alone (266 of the checkers' differing hints named it). On `mega-11-17-2026-1924` (`20d9297`, 79
  minutes on 16CPU/60GB): 98.4% of 10,968 told held (177 differing), 17 of 12,390 blamed, 0.14; the
  likely tier 99.5% held with 0.08 blamed.
  - **An enum sentinel declared `Final`.** Four of narwhals' five (`default_col` in `_duckdb`,
    `_ibis` and `_spark_like`, `extra_kwargs` in `_polars/expr.py`) are ty's hint
    `NO_DEFAULT: _NoDefault = _NoDefault.no_default` (`_utils.py:2232`): typed as its enum, the
    sentinel loses its literal, so pyright no longer narrows `default is NO_DEFAULT`; mypy narrows
    either way. An error is blamed on the fix at its line, not the one whose type it names. Measured
    2026-11-18 (`scripts/scratch/enum_sentinels.py`): 34 checker hints type `NAME = E.member` as an
    enum on 14 corpora, each a single checker's; 14 a function's locals (black's
    `changed: Changed = Changed.NO`, rebound), the enum the right type; 20 module constants bound
    once on 8 corpora (websockets' 10, attrs' `NOTHING`, dask's and xarray's `no_default`, pytest's
    `HIDDEN_PARAM`, aiohttp's `sentinel` and two `WSMsgType`s), of which only narwhals' bring errors
    (8 in each of ty's and the union's steps). Built 2026-11-18 (`doubts.sentinel`): a module's
    constant its own scope binds once (`doubts.bound_once`: a class's member of the same name, as
    websockets' `OPEN = State.OPEN`, isn't the module's), bound to a member of an enum the module
    defines (`doubts.enums`: a class with a base named `...Enum` or `...Flag`, or such a factory's
    call), hinted the enum, is declared `Final`, which pyright and mypy both keep
    the member's `Literal` for; an enum another module defines keeps its hint. On
    `mega-11-20-2026-1208` (`9ffc314`, 78 minutes): narwhals' new type errors 7 in ty's step and 12
    in the union's, from 15 and 20, its fixes the same; the suites' 694 from 710; agreement 13 of
    12,389 blamed, 0.105.
  - **A checker's `str` shown as string `Literal`s, measured and not built.** narwhals' fifth,
    `result: DataFrame | LazyFrame` (`_polars/namespace.py:172`), is mypy's on the next statement's
    `pl.concat(..., how=_how)`, after `_how: str` widened a conditional of `Literal`s. Such hints
    (`scripts/scratch/literal_hints.py --store`, about two minutes on 16CPU/60GB) are 183 of the
    run's 3,218 checker `str` hints on 27 corpora (131 `agreed`), 65 passed to a call in their scope,
    97 told by a traced run and none differing; errors come from 2, nibabel's `mode` and narwhals'
    `_how`, both `agreed`. Refusing them withdraws 183 fixes, or 65 if only those passed to a call,
    for those 2. narwhals' `_time_unit`, `tu` and `unit` are another kind, ty's `str` where the
    project's checker sees `Any`.
  - **An error blamed on the argument it names.** Built 2026-11-20 (`tests/corpus/blame.py`): an
    error naming its argument (mypy's `Argument "how" to "concat"`, Pyright's
    `parameter "time_unit"`) is blamed, where a call on its line passes that argument as a bare
    name, on that name's fix before it in its scope or the module's, before the fix on its line; an
    argument that's an expression, follows an unpacking, or isn't passed is blamed as before. On
    `mega-11-27-2026-1715` (`54d2435`, 93 minutes): narwhals' error falls on `_how`; agreement 16 of
    12,387 blamed, 0.13, the three more websockets' `proxy: str | bool | None` (`asyncio`, `sync`
    and `trio` clients), mypy's `Argument 1 to "parse_proxy"`: the hint widened a parameter's
    `Literal[True]` to `bool`, so after `if proxy is True` mypy still sees `False`.
  - **A flag's `Literal` not widened.** Built 2026-11-28 (`hinted.flagged`): where any checker's hint
    is a union holding one of `Literal[True]` and `Literal[False]` beside a member that isn't `None`,
    none `bool` or naming `Any` or `Unknown`, no checker's hint types the name (a traced run's still
    does); an optional flag's `Literal[True] | None` is `bool | None` as before. Measured on
    `mega-11-27-2026-1715`'s union step (`scripts/scratch/bool_literal_hints.py`): it withdraws 21
    of the 1,034 checker fixes naming `bool` (10 `agreed`; a traced run held 16, differed from 1), 6
    of them blamed for 11 errors (urllib3's `redirect_location` 6, sphinx's `versioning_condition`
    2, websockets' `proxy` 3). On `mega-11-28-2026-1105` (`22f7a6f`, 74 minutes, no step failed),
    against 11-27 (`scripts/scratch/type_errors_diff.py`): the suites' new type errors 663 from 694
    (urllib3 18 fewer, websockets 9, sphinx 4), the union step's 184 from 195; the hinted steps
    withdraw the flagged fixes on 12 corpora; the union step's fixes 52 withdrawn and 43 added, most
    on corpora no flag reaches (networkx, seaborn, pygments, sqlalchemy), not looked into; in its
    tests urllib3's one new error (its dummy server's `EADDRINUSE` retry) and nibabel's two;
    agreement 13 of 12,382 blamed, 0.105, one over the bar.

- **Two checkers' agreement, back among the likely fixes** (roadmap item 10). `agreed+checker`
  left `LIKELY` on 2026-11-17, to come back once a mega run passed [LIKELY.md](LIKELY.md)'s three
  bars (20 told, over 95% held, under 0.1 blamed in each 100 checked). Read on each run's union
  step (`scripts/guess_report.py --from FOLDER --step infer-union`):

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
  | `mega-12-25-2026-2245` |   9,702 |              7 |           0.07 |  8,793 |     98.4 |

  The step checked about 2,800 fewer from `mega-12-19-2026-0325` on: hints are asked only for what
  `--fix` leaves untyped, and the mechanisms built in between typed about 3,000 of pandas's and
  600 of xarray's first. On `mega-12-23-2026-1948`, the name clashes and numpy's `bool` gone and
  mealie's unchecked ones marked `unseen`, the 12 left were on 9 corpora: pandas 4 (`creso_infer`
  twice, `year`, a test's `expected: DataFrame`), litestar 2, and one each on sqlalchemy,
  strawberry-graphql, sphinx, altair, nibabel (`mode`) and narwhals (`_how`), the last two a
  checker's `str` hint where the value is one of some string `Literal`s (refusing that kind,
  measured 2026-11-18, withdraws 65 to 183 fixes for those 2 errors: not built). With exposure
  counted apart (`scripts/guess_report.py`'s `Exposed`), 5 of them are the code's own errors
  (sqlalchemy's `token`, litestar's 2, the two `str` hints, whose values are `str`s) and 7 are
  blamed: pandas's `year` and strawberry's `field_type`, whose values differed, and 5 no test
  told of. `mega-12-25-2026-2245`, the first run made with the count, has 7 blamed of 9,702
  checked, 0.07 in each 100, 5 exposed, 8,793 told and 98.4% held. All three bars, and
  `agreed+checker` is in `offences.LIKELY` again; `agreed+checker+unseen` isn't (348 guesses, 4
  blamed of 155 checked, 82.8% held).

- **A docstring's named return (`documented`) held to the bars.** Built for builtin scalars, it
  missed every bar on 2026-10-29 (`f7d53b2`: 27 guesses, 16 told, 62.5% held, numpy's `int32` and
  `int64`), then sat at 8 told over four runs once a module importing numpy had no `documented`
  number. Widened on 2026-11-06 to a class the module binds (its own or imported, not generic), a
  builtin container of those, one `or None`, and several numpydoc entries a tuple display gives,
  refusing a union naming a class among other types (pandas's `Series or DataFrame`, the receiver's
  own kind: 118 fixes mypy would hold against `assert_frame_equal`). One process each on
  16CPU/60GB, networkx's `documented` fixes went from 5 to 44 and pandas's from 1 to 62. On
  `mega-11-06-2026-2039` (`edcaba3`, 87 minutes): 148 `documented` guesses, 67 told, 65 held
  (97.0%), none blamed; `documented+returned` passes LIKELY.md's three bars (102 guesses, 72 in a
  checked package, none blamed, 41 told, 39 held, 95.1%) and joins `LIKELY`. The same run's certain fixes have 41
  `list[LiteralString]` splits; no type error names `LiteralString`.
- **What `vague = 0` buys the scientific corpora.** `vague-11-06-2026-2206` (`edcaba3`,
  `tests/corpus/runs/vague.toml`) ran the census of xarray, dask, networkx and pandas at `--vague 0`,
  read against `mega-11-06-2026-2039`'s at the default (no `Any` anywhere). Bindings with no fix:
  pandas 35,014 to 34,849, xarray 11,196 to 11,037, dask 18,238 to 18,110, networkx 15,982 to
  16,009: 425 fewer of 80,430 (0.5%) on the four together; networkx's 27 more not looked into. The
  default costs them little.
- **A first run held to the solver's shortest.** A run with no earlier run in its output takes
  within a tenth of the shortest the solver proves on the runner's holds
  (`scripts/schedule_solve.py --given`): `alt-fresh-11-22-2026-1703` (`28c1bb6`,
  `tests/corpus/runs/alt-fresh.toml`, the 8 alt corpora, 218 steps, 16CPU/60GB, no step failed)
  took 8.0 minutes to a proved 7.7, 4% over, where `alt-11-08-2026-1133` took 7.2 to 6.0 and
  `alt-fresh-11-20-2026-1845` 6.8 to 4.9. Four changes, each read on an `alt-fresh` run: an
  unmeasured fix or check holds 0.3 GB and 450 bytes for each byte of the corpus's Python (250 for a
  check), from 1.25 GB for each of the run's jobs; a suite's unmeasured tests start once
  `_STEP_CPUS` (2) are free, not half the machine's; an unmeasured hinted step holds its largest
  checker's fit (`tests/corpus/hinted_memory.py`, fitted by `scripts/hinted_sizes.py` to 121
  hinted steps asked afresh, counting what the corpus imports), `_MARGIN` over; and of the steps no
  run measured, the one with the most of its corpus's steps behind it starts first
  (`planning.behind`), where they were taken as their threads woke and trio's fixed tests started
  two minutes late. `[steps]`'s `infer-fresh = true` gives `--infer-fresh` to every hinted step, so
  none reads from the hint store and a run measures the servers: on that run every hinted step's
  rounds `[0, 0]`, its 24 peaks a median 0.92 of the fit, at most 1.90 (matplotlib's basedpyright),
  within the 121's range.
- **The hinted steps' second pass, down to what a stale server left.** After a checker's hints, as
  without, the files a round changed are indexed again (`rounds.settled`'s `onward`), so the next
  round asks the checkers about every file; and a stale checker's servers (`Server.stale`,
  pyrefly's) start anew for each round after their first. A pyrefly server kept from round to round
  never typed matplotlib's `fill_frames` (`animation.py`), which waits on `_animation_data.py`'s
  `INCLUDED_FRAMES: str`, though its texts were the finished tree's byte for byte; one started on
  that tree did. In one process on 16CPU/60GB, pip after pyrefly's hints then left 0 of 32 (4,200
  fixes from 4,168) and matplotlib 0 (12,989 fixes), its hinted fix 96s from 86s. What a second pass
  still fixes after basedpyright's, ty's and pyrefly's hints, by run: `mega-11-11-2026-1113` 142, 116
  and 227; `mega-11-17-2026-1641` 17, 20 and 27; `mega-11-20-2026-1208` 12, 20 and 26 (matplotlib's
  one after pyrefly's); `mega-11-27-2026-1715` (`54d2435`, 93 minutes, no step failed) 17, 13 and 11,
  none on matplotlib, the suites' new type errors 694 as on 11-20 and no test failing anew but
  nibabel's one in the union step, as on the two runs before.
- **trio's fixed test runs side by side.** Its catalog entry takes `at-once = 7`, as anyio's and
  pint's do, so its 7 fixed test runs go on 7 checkouts, not one after another on one; its sockets
  bind port 0 alone. `alt-fresh-11-28-2026-1023` (`d848774`, 16CPU/60GB, no step failed, every
  hinted step asked afresh) took 5.6 minutes to a proved 4.7 (`scripts/schedule_solve.py
--given`), from `alt-fresh-11-22-2026-1703`'s 8.0 to 7.7, with no new trio failure. It's 19% over:
  trio is still the last line, its `fix-unsafe`, first in the schedule, waiting 65 seconds for 2
  CPUs the hinted steps started at 0 held, and its chain 55 seconds behind the schedule to the end.
  Holding CPUs for the longest line's head was left unbuilt.
- **Runs in stages, hours apart.** `--stage NAME` runs one of a run's stages (`fixes`, `traced`,
  `tests`, `timed`; `tests/corpus/stages.py`) into the folder `--resume` names, refusing a stage on
  another commit, other uncommitted changes or another run file. `super-11-28-2026-1231` (`9ac9f68`,
  a clean tree, 16CPU/60GB) ran its four 3 hours 5 minutes, 2 hours 14 minutes and 25 minutes apart:
  `fixes` 15 minutes, `traced` 17, `tests` 14, `timed` 4, 50 in all where the one-sitting super runs
  took 32 to 42. Each joined on the one commit, no step's record holds an error, and the report,
  published to [super-corpora.md](runs/super-corpora.md) once the last was in, has the headings of
  `super-10-26-2026-0545`'s, made in one sitting, naming the four stages' commit in its first line.
  The 0.4.3-rc.3 and rc.4 super runs had run the stages back to back and 90 seconds apart. Its 8
  minutes over `super-10-26-2026-0545`'s 42 (`b5f720c`, 16CPU/60GB) are the cost of stages, none of
  it steps that took longer (`scripts/scratch/run_timeline.py`, `scripts/scratch/stage_compare.py`).
  About 4.5 are between the steps, since each stage starts and writes the report: about 2 minutes
  before `traced`'s first step and as many before `tests`'s, not looked into. The other 3.4 are the
  stages' tails, where few steps run and none starts beside the last of the stage before: 62% of the
  CPUs busy over the stages' 45.5 minutes of steps, 72% over the one sitting's 42.1. At 72% the
  staged run's 27,234 CPU seconds would take 39.0 minutes, 6.5 under its 45.5, its work being less
  than the one sitting's 29,366 with 8 more corpora: many hinted steps' hints came from the store.
  The 29 corpora both ran spent 34% more CPU in their check and `fix` steps (4,947 seconds from
  3,697), not looked into.
- **No AWS settings in a suite's environment.** Each suite's commands are given neither an `AWS_`
  variable of the developer's nor their `~/.aws` files (`corpus_suite._environment` names
  `/dev/null` for both), so no suite reads their profiles and none's result turns on them.
  botocore's `test_args.py` and `test_client.py` take botocore's defaults from that file: on the
  released checkout, no fix applied, 0 of 356 fail with none, 7 with `retry_mode` and
  `max_attempts` set, 13 with `s3`'s `preferred_transfer_client` too. The 7 were in every botocore
  result from `super-10-26-2026-0545`'s on, and the other 6 read as new after each fix on
  `super-11-28-2026-1231`, whose settings changed between its stages. On `botocore-11-29-2026-1704`
  (`01fbccc` with this change uncommitted, 16CPU/60GB) the whole suite passes as released and after
  `fix-unsafe`, 4,600 passed and 96 skipped each, which stands for `fix-certain` and `fix-likely`.
- **Corpora of application code.** The libraries and frameworks don't stand for users' code, which
  calls an ORM or a framework where a library defines one, and binds most of a notebook's names at
  module level. Twelve applications, open-source and licence-checked, each read from its repository
  at its pin (licence file, CI, settings), in two sets of their own, both in the mega sets:
  - `alt` (`runs/alt.toml`, [alt-corpora.md](runs/alt-corpora.md)): healthchecks (Django, its
    `manage.py test` and `mypy --strict`), mealie (FastAPI on SQLAlchemy 2.0's `Mapped`, pytest and
    mypy), readthedocs.org (Django; checked alone, its tests mostly waiting past 900 seconds), polar
    (FastAPI on `Mapped`; checked alone, its tests needing PostgreSQL), LLMs-from-scratch and
    handson-ml3 (notebooks; checked alone).
  - `alt-apps-extended` (`runs/alt-apps-extended.toml`,
    [extended-application-corpora.md](runs/extended-application-corpora.md)): beets (its pytest and
    mypy), Baby Buddy and InvenTree (Django, `manage.py test`), yt-dlp (its core tests), CTFd (Flask
    on SQLAlchemy; checked alone, its pinned Werkzeug 2.2.3 not running on Python 3.14) and
    machine-learning-book (notebooks; checked alone).

  On `alt-12-19-2026-1414` and `alt-apps-extended-12-19-2026-1436` (`9e8cf79` with the framework
  conventions uncommitted, 16CPU/60GB, 6 and 22 minutes), every suite unchanged by every fix:
  healthchecks' 1,796 tests, mealie's 3,974, beets' 3,006, Baby Buddy's 450, InvenTree's 2,094 (its
  10 failures as released), yt-dlp's 913; the type checkers' errors after the union's hints
  healthchecks' 10 from 1, mealie's 17 from 0, beets' 8 from 0. Typed as released and after `--fix`:
  1.6% and 13.4% on the extended set, from 0.0% (the notebooks) to 36.9% (mealie) as released; after
  `--fix --likely` 17.2%. In functions that declare something, 45.2% of what had no fix on the first
  three was a chained method call (`Check.objects.filter(...).order_by(...)`), which the framework
  conventions (under `--fix`, above) now guess. Not added: paperless-ngx (OCR packages to install), prefect (a
  framework more than an application), PythonDataScienceHandbook (its notebooks' licence
  CC-BY-NC-ND). Each checkout with no pytest settings of its own is given empty ones (above).

- **Open questions answered from `mega-12-21-2026-1347`'s records.** The union step's checked
  hints fell by about 2,500 between `mega-12-16-2026-2258` and `mega-12-19-2026-0325` because hints
  are asked only for what `--fix` leaves untyped, and the mechanisms built between them typed more
  first: pandas's agreed hints 5,037 to 2,012 while its union-step fixes rose 52,845 to 53,807,
  xarray's 2,465 to 1,852. urllib3's 2 union-step errors (`test_assert_hostname_invalid_san` and a
  proxy test) were its dummy server's EADDRINUSE on the busy machine, the retry leaving a socket
  open that pytest's unraisable-exception check fails at setup: no fix's. nibabel's union step
  fails no test there. matplotlib's 99, 98 and 33 fewer hinted fixes were `mega-11-16-2026-1443`
  against `-11-11`; its hinted steps now fix 12,702, 12,707 and 13,411 against `fix-unsafe`'s
  11,207, so not read further. What a second pass still fixes after one checker's hints
  (`report.json`'s `left`): the standard library 4, 1 and 9 after basedpyright's, ty's and
  pyrefly's, pip 2 and 5, celery 6 and yt-dlp 1 after basedpyright's, the union step none (twisted's
  12 and dask's 5 of earlier runs gone). pip's hinted steps read all 5 rounds from the store and
  held 0.88 to 0.91 GB given 0.55 to 0.57, 26 to 44 seconds.

## CI, security and releases

- **CI** (`ci.yml`): every check in [CONTRIBUTING](CONTRIBUTING.md#development), the pre-commit
  hook, Markdown, tests on Linux, macOS and Windows × Python 3.11–3.14 plus PyPy 3.11 and
  free-threaded 3.14 (100% branch coverage), the build and a wheel smoke test, the Action, and the
  corpus. The project's own code passes `--level=suffocate --all-scopes` at 100% annotation
  coverage. A tree CI already passed (the merge to `main` after its pull request, the release tag on
  it) isn't tested again: a `tested-tree` artifact records each passing tree, and the next run on it
  skips every job.
- **The layers, checked**: `import-linter` holds `constricter.fix`'s four layers to importing only
  those before them, the rules and the fixes to importing neither the command nor the plugins, and
  `source.walked` to nothing of constricter's (`[tool.importlinter]`; `lint-imports` in the Lint
  job).
- **ty, a fourth type checker**, beside basedpyright, mypy and pyrefly on the project's own code
  (`ty check`, `[tool.ty]`): it found a quoted alias it couldn't join with `| None`, a method read
  off a `Callable`, and a comment it took for a `type: ignore`; a warning fails it, but for
  `redundant-cast`, the casts being the other checkers'.
- **The public API, wholly typed**: `basedpyright --verifytypes constricter`, in the Lint job with
  the other checks (a release's build is no place to learn of a symbol), fails under a 100%
  completeness score (it exits 0 whatever the score) and names each symbol that isn't. It reads the
  package as the `python` first on PATH has it installed, ignoring `--pythonpath` and a venv
  config: the dev venv's editable install. It found three: a
  discarded `signal` handler; the pylint plugin's `msgs`, inferred from the base class; and its
  `process_module`'s parameter, astroid's `Module`, which astroid (no `py.typed`) leaves unknown
  under Python 3.11's semantics where `--ignoreexternal` excuses it under 3.14's: now a Protocol of
  the two members the checker reads.
- **Dependencies and docstrings, checked**: deptry holds the package's imports to its dependencies
  and extras, and the rest's to what some group declares (`[tool.deptry]`, two runs in the Lint job:
  deptry takes every group for a dev one). pydoclint, as a flake8 plugin, holds a docstring's
  `Returns:`, `Yields:` and `Raises:` to its function; no docstring lists its arguments, and the
  annotations give the types (`.flake8`).
- **Licenses, checked**: `reuse lint` holds every file to `REUSE.toml`, in the Lint job after typos
  (`reuse` in the dev group), first green on pull request #77 at `c15e4bf`. It was off while no
  release shipped a wheel for Python 3.11+, which CI's `uv sync --no-build` needs; 6.3.0 ships
  `py3-none-any`.
- **The tests, in parallel**: `pytest -n auto --dist loadgroup` (pytest-xdist, as
  `tests/ci_local.py` runs them) takes 16s with coverage on 16 CPUs, from 50s in one process; the
  eight that start `--jobs` workers of their own share a worker. The floor is the fuzz test, 11s in
  one process: its 150 examples split over workers were each smaller, so they aren't.
- **Security** (`security.yml`, weekly too): CodeQL, zizmor (pedantic), actionlint, pip-audit,
  dependency review, and gitleaks over the whole history; OpenSSF Scorecard; lychee on links.
- **Pinning**: actions by SHA, Python dependencies by hash (`uv.lock`, checked in CI), npm by
  lockfile, uv and actionlint by version. `tool-versions.yml` keeps one issue open while any of them
  is behind a release at least a week old; Dependabot opens no version-update pull request.
- **harden-runner** blocks egress to all but the observed hosts in every Linux job, the release jobs
  included. The rulesets hold `main` to pull requests and signed commits, with no required status
  check, and protect `v*` tags.
- **Releases** (`release.yml` on `v*` tags): CI, a reusable build workflow that checks the tag
  matches the version and attests the dists (SLSA Build Level 3), PyPI trusted publishing, and a
  GitHub release: the README's badges, each merged pull request's `## Release note` section (which
  `release-note.yml` makes every one write) under "What changed", then GitHub's generated list.
  Verify a download with
  `gh attestation verify FILE --repo ivylikethevine/python-constricter --signer-workflow ivylikethevine/python-constricter/.github/workflows/build.yml`.
- **The compiled wheels, a job each**: a `python` matrix of cp311 to cp314 beside `os` in
  `build.yml` (`CIBW_BUILD` set from it) builds the 20 wheels at once, each job's artifacts and
  attestation named by both (`compiled-<os>-<python>`, which `release.yml`'s `compiled-*` patterns
  take): 2 to 5 minutes a job, from 0.4.2's 10 to 20 a platform. 0.4.3's 20 are on PyPI and the
  GitHub release (2026-10-25). A job can lose its start to a transient refusal as harden-runner
  engages (an artifact download's `ECONNREFUSED`, an image pull's `unexpected EOF`), which a rerun
  of the failed jobs clears.
- **Ubuntu 26.04 runners, named**: every Linux job runs on `ubuntu-26.04` rather than
  `ubuntu-latest`, so an image change is a commit, not the label moving under a release
  (`.github/actionlint.yaml` names the label, which actionlint 1.7.12 doesn't know); the ARM wheels
  stay on `ubuntu-24.04-arm`, there being no 26.04 ARM image. CI, Security, CodeQL and the 0.4.3
  release passed on it, harden-runner's allowlists unchanged.
- **CI's tools and security workflows, the shared way**: every CI tool installs from
  `.github/actions/setup-tool/tools.txt`; `codeql.yml` and `link-check.yml` run what `security.yml`'s
  own jobs did; the Dependency audit runs `osv-scanner scan source --recursive .` after pip-audit, as
  `tests/ci_local.py` does where it's on `PATH`. osv-scanner's first local pass found virtualenv
  21.14.12 (GHSA-cx6f-vjhg-g3cc), which pip-audit had passed, so `uv.lock` moved to 21.14.13; the
  shared `osv-scanner.toml` dropped its braces entry, withdrawn upstream. Every workflow is green on
  pull request #70 and on `main` at `be2b279`. Each job's `allowed-endpoints` read against the hosts
  harden-runner's log says it called (`egress_read.py`, since deleted, on #70): `api.github.com` is gone from
  the Dependency audit's, Secrets' and Docs', none of whose steps call it (the three green on pull
  request #74, merged 2026-11-01). `release-assets.githubusercontent.com` stays, a cold tool cache's download, and
  `api.securityscorecards.dev`, the Dependency review's when a dependency changes.
- **The SARIF schema, cached**: `test_sarif_links_rules_and_offers_certain_fixes` validates the
  SARIF log against SchemaStore's schema, pinned by SHA-256, whose host refused three pull request
  runs' test legs (`HTTP Error 503: Backend.max_conn reached`). The fetch is tried three times, 2
  and 4 seconds apart, the last refusal raised in CI and skipping the test elsewhere
  (`tests/cli/test_output.py`'s `_fetched`); the test and compiled legs keep the schema in the
  Actions cache under its hash (`.github/actions/sarif-schema`), a fetch moved into place only once
  its hash holds, so a leg asks the host only where no run before it on its branch or on `main`
  did. Not committed: the schema is OASIS's, under no SPDX licence. The six pull request runs from
  the cache's commit lost no leg to it.

## Project

- **Python 3.11+**, the oldest still maintained after 3.10's end of life (October 2026): 3.10 would
  add a runtime dependency (`tomli`) for a month, and 3.6–3.9 would mean dropping `match` from the
  checker. Code for any Python 3 version can still be checked.
- **Layout**: `constricter/` in `rules/`, `fix/`, `source/` (what a module's source says: its walks,
  annotations and declarations, which the rules and the fixes both read and which reads neither),
  `cli/` and `plugins/`; `fix/` in four layers, each importing only those before it: `core/` (what
  every part shares), `libraries/` (the standard library's and installed packages' types), `values/`
  (what a value makes its type) and `index/` (the cross-file index), its tests laid out the same.
  Modules are split along what each grouped as they near pylint's 1,000 lines (a reader of stubs'
  signatures out of `stubbed.py`, and its names' resolution out of `stubs/signatures.py`; what a
  file takes of another's classes out of `project.py`, and how a file spells another's types and
  calls (`spelling.py`); loops out of `inference.py`; what a module declares out of
  `source/annotations.py`; where a module's names come from and its open functions out of
  `fix/index/modules.py`; the hint rounds out of `cli/command.py`; the language server's connection
  out of `cli/lsp/hints.py`; building the scopes out of `rules/checker.py`; how a function binds a
  name again out of `rules/late.py` (`rebound.py`); operators out of `fix/libraries/overloads.py`
  (`operators.py`); the annotation forms out of `stdlib_tables/reading.py`; a run report's tables
  out of `tests/corpus/render.py`; a run's facts and resuming out of the corpus runner's
  `__main__.py` (`resume.py`); a suite's checkouts and type checks out of
  `tests/corpus/suite_steps.py` (`suite_checkouts.py`); the trace's hooks' tests out of
  `tests/test_trace.py` (`test_trace_hooks.py`, what both use in `tests/traces.py`: 593, 393 and 78
  lines from 1,000, the same 32 tests); the hint store's and remembered hangs' tests out of
  `tests/cli/lsp/test_hints.py` (`test_stored.py`); what a run's steps used, counted by a control
  group of their own or sampled, out of `tests/corpus/sizing.py` (`scopes.py`: 813 and 205 lines
  from 1,000)); the Lint job warns past 800 lines, where
  `fix/values/hinted.py`, `rules/scope.py`, `source/declarations.py`, `fix/libraries/overloads.py`
  and `cli/options.py` are; the standard-library tables in `constricter/fix/tables/`, their
  generator in `stdlib_tables/`; the language servers' modules under `cli/lsp/`, the installed
  packages' stub readers under `fix/index/stubs/`; docs in `docs/` (changelog, contributing,
  security, integrations, fixes, likely, runs), release notes grouped by `.github/release.yml`,
  issue and PR templates, CODEOWNERS.
- **The mutation script, for a laptop and a readable log**: `scripts/mutation.py` takes as
  many workers as the CPUs less two or the memory free beyond a tenth of the machine's holds,
  whichever is fewer, at 1 GiB each. The heaviest worker held 0.66 GiB over 90 of `cli/lsp`'s and
  `fix/index`'s survivors, the whole run 7.3 GiB, and the machine had 76% free at the least (14
  workers, the default, on 16CPU/60GB); 4 workers on an 8 GiB machine with 5 free. Its log leaves
  out mutmut's progress redraws but one a minute, and shows a traceback once, counted after: the
  whole run's 5.6 MB is 4 KB, its 9,397 `TypeError`s from `trace.py`'s callback one entry.
- **Mutation runs and kills held to the run's own processes.** A mutant may turn a kill's target
  into -1 or 0, every process of the user's or the caller's group, and the three runners ran each
  on the machine itself. `scripts/contained.py` wraps a command in `bwrap` (its own PID, network
  and IPC namespace, dying with its parent, a root built up from `/usr`, `/etc` and the system's
  links, what it reads read-only, its copy and a fresh `/tmp` the only writable folders, the
  environment cleared) inside a `systemd-run --user --scope` capping its memory with no swap, its
  tasks and its CPU share; `python -m scripts.contained` checks it from inside on the machine
  (process id 2, no network, a read-only folder not written: passed 2026-12-19 on 16CPU/60GB).
  mutmut's whole run (`scripts/mutation.py`), each of `scripts/mutant_tests.py`'s mutants and
  each of `scripts/scratch/flat_mutants.py`'s run in it, on mutmut's `uv run --with` environment
  made first, outside: the mutants of process, deletion and network code (`guard.kill`,
  `connection`'s kill, the installed packages' cache sweep, the language servers' sockets) are
  contained, not excluded, and a timeout kills the sandbox's own process, not a group.
  `guard.kill` signals a group only through `guard.killable` (none of 1 or below, its own process,
  or a group its leader doesn't lead) and only while the server is its unreaped child, tested with
  -1, 0 and 1; `test_hints.py` signals its fake server's pid only where `ps` says it still is one.
- **Mutation testing where mutmut can't reach** (16): the language servers' guard and `trace.py`,
  which `scripts/mutation.py` leaves unmutated, by `scripts/scratch/flat_mutants.py`: mutmut 3.8's
  own mutations, named as mutmut names them, each written whole into a copy of the package and its
  tests with no trampoline, the copy first on `PYTHONPATH` so the guard run by its path and the
  trace's subprocesses run it too. Of 625 mutants (the guard's 121, the trace's 504; 35 minutes, 2
  at once on 16CPU/60GB) 455 were killed and 48 timed out, all the guard's, whose tests hang on a
  relay or a read that never ends
  ([mutation-flat-12-16-2026-2121.txt](runs/mutation-flat-12-16-2026-2121.txt)). Of the 122 that
  survived, 63 are settled as item 6's are (42 a `cast`'s type, 3 `zip`'s `strict`, 2 an
  `encoding`, and 16 `--help` wording, with item 6's open decision on it); 7 are equivalent:
  `pytest_unconfigure`'s `or` as `and` (a recorder and a follower are set and cleared together),
  `_split`'s `valued` starting `None`, `main`'s `left` starting `None` and `_forking(None, None)`
  (no part is written with no recorder), `_asked`'s `sys.argv[0]` always `-c` (`runpy` sets it
  afresh for a module or a script), and `exec` given globals with no `__builtins__` (it adds them).
  The other 52 ([mutation-flat-12-16-2026-2121-tested.txt](runs/mutation-flat-12-16-2026-2121-tested.txt))
  are killed by 17 tests: Windows' `taskkill` command, the relay a daemon thread, a closed input
  and output for a constricter gone; a monitor with no id free and the line it's told, a tracer's
  predecessors restored, the follower chosen by Python's version, a fork hook taken once, an
  unchecked run's plain recorder, `--check` told to the pytest processes, a module's `argv[0]`,
  code's `__name__`, a script's folder first on the path, `SystemExit(0)` passed on, the parts'
  folder gone, and one differing binding failing a checked run. 51 on their first rerun; the
  script's folder at `sys.path[1]`, still found by the import, once the test read what's first.
- **`Module` and `Outside`, by name**: frozen dataclasses with slots, every field given by keyword
  (they were tuples of 25 to 40 fields built by position). A check is no slower: the standard
  library's 48.3s in one process and 13.0s on 16 CPUs (48.5s and 13.0s before), pandas's 51.6s and
  10.8s (51.0s and 11.0s).
- **Faults a review of the package found**, each with a test: `fix-widen`'s method lookup through
  bases that cycle (`class A(B)`, `class B(A)`) no longer hangs; a relative import climbing past
  the top package names no module, as Python refuses it (`origins.absolute`); a guarded name's
  clash no longer drops the generic classes other files declare (`Outside.usable`); an import in
  a top-level `try`'s `finally:` counts as the module's; `infer-with` in `pyproject.toml` names each
  checker once; the hint store's key covers the code that writes what it keeps (`edits.py`);
  workers start only inside `kept()`, which stops them; the pylint plugin reads a module by its
  PEP 263 declaration or BOM, as the CLI does (a latin-1 module crashed it).
- **Simplified**, behavior kept and the compiled build's tests passing: helpers shared where a
  shape was written several times (a checked module's lookup, `syntax.own_returns`, the
  `Outside()` defaults for a module no other file informs, one framing of a language server's
  messages, one probe per checker), `Counter` for hand counts, dead names removed and names used
  in one module made private; the corpus runner's facts and resuming in `tests/corpus/resume.py`
  (its `__main__.py` was at pylint's 1,000 lines), its step names, paths and constants named once.
- **Structure**: what a module's source says (its walks, annotations and declarations) in
  `constricter/source/`, which import-linter holds below the rules and the fixes, so the two no
  longer import each other; one table per code in `offences.CODES` (its message and the levels it's
  reported and an error from), and one table of the plugins' options (`plugins/options.py`). The
  corpus runner reads its flags with argparse (`run_config.read_command`): an argument it doesn't
  take is an error, with its usage. It writes `facts.toml` with tomli-w and holds a corpus's shared
  check with filelock, both declared in the `test` group. What reads a suite's tests' output
  changed (`corpus_suite.parser`: `3aeda7010fee`), so a run after it doesn't reuse an earlier run's
  released-tests records.
- **Packages weighed and left out.** constricter has no runtime dependency, and installs where only
  pure Python does (PyPy, free-threaded builds). `pygls` or `lsprotocol` for the checkers' servers
  (`cli/lsp/hints.py`): the protocol's types are the small part, and the rest (servers sized by
  memory, a hung one found, restarted and asked again) no library has. `LibCST` for the edits: a
  native parser, for edits already proven on 59 packages. `platformdirs` for one function of ten
  lines. `networkx` or `graphlib` for the files' order: `graphlib` refuses the cycles it's there to
  find. `msgspec` or `orjson` for the index sent to workers: native, and the index is sent more
  often than it needs to be first. `nox` for `tests/ci_local.py`, which reads its steps from CI's
  own workflow.
- **Pyright and basedpyright in editors**: `pyrightconfig.json`, which both read first, holds the
  shared settings (`local/.venv`, and the code checked alone) and extends `pyproject.toml`, where
  only basedpyright finds a section (`typeCheckingMode = "all"`). Plain Pyright resolves the dev
  dependencies with no config warning, and `basedpyright` checks the same files in about the same
  time (9.6s, from 9.0s).
- **Tables generated at build time**: built with hatchling, whose hook (`hatch_build.py`) generates
  `constricter/fix/tables/` wherever they're missing or stale, from the typeshed stubs of the
  basedpyright `uv.lock` pins, a build dependency only then. They're stale when `source.json`'s
  stamp differs: that version, and a digest of the generator's code (`stdlib_tables/`) and the
  modules of `constricter` it imports. An sdist carries them, so a wheel built from it needs
  nothing; a wheel, an sdist and a build from a checkout carry the same tables, byte for byte the
  ones git tracked before. Not compressed: a wheel is a zip already (the tables are 1 MB, the whole
  wheel 395 KB). A build from a checkout downloads 75 MB (60 MB of it Node, which basedpyright
  depends on and the generator doesn't use) and generates them, about 12s on 4 cores. The Action
  pays it on every run, and a pre-commit hook once, on install.
- **The stubs, read by `typeshed-client`** (`stdlib_tables/shed.py`), a build dependency `uv.lock`
  pins beside basedpyright, both in the tables' stamp: it decides each stub's `sys.platform` and
  `sys.version_info` blocks, lists what a body binds and resolves its imports, and
  `stdlib_tables/stubs.py` binds what it lists in the stub's own order. The tables came out byte for
  byte the same. Two things stay the generator's: whether a submodule exists in a Python version
  (`typeshed-client` reads `VERSIONS` for the top-level module alone), and an `__all__` assigned
  twice, where the last assignment stands.
- **The tables off basedpyright** (item 66): basedpyright 1.40.3 is in maintenance mode, no pyright
  release merged again, so the typeshed it bundles is frozen. The tables read the standard
  library's stubs `typeshed-client` bundles (`generate.typeshed`), the one build dependency left
  for them, and the third-party stub sets from a tracked record of one typeshed commit's
  (`stdlib_tables/stub_sets.json`, written by `python -m stdlib_tables.distributions`, first from
  basedpyright's own copy at `289e5d3568961c8bcd33d01eef5b7ec5e1ad33ad`: the 276 modules the table
  had). A build from a checkout no longer downloads basedpyright and its Node. With
  `typeshed-client` 2.13.0, 4 of the 22 tables changed, each by typeshed's newer stubs:
  `collections.deque.__rmul__`, `types.GenericAlias.__or__` and `__ror__` returning
  `types.UnionType | types.GenericAlias`, `lib2to3.pytree.Node.future_features`, and in `scalars`
  `builtins.Reversible` renamed `_SupportsReversed` with 5 newer aliases. basedpyright stays a dev
  dependency, the project's checker and `--verifytypes`, a hint source, and the corpus group's;
  `installed.bundled` still reads the stub sets of a basedpyright installed beside the checked
  code.
- **The installed modules' cache, swept** (`installed.swept`): each version and reading code has its
  own part of the cache, and a run that writes to it sweeps, a day apart at most: entries of no
  build's part go, another build's part unswept for a month, and its own entries unread for a month
  or, the longest unread first, over 256 MB.

- **No per-file license headers.** `REUSE.toml` licenses every file (`path = "**"`, MIT; the code
  of conduct CC-BY-4.0, as the Contributor Covenant's text), and Scorecard's License check reads
  only `LICENSE.md`, so no file carries a header of its own; ruff's `missing-copyright-notice` is
  off, and `git grep` finds the identifier in `REUSE.toml` alone. The synced CI files lose theirs
  in their source, which the sync carries.
- **`docs/RUNS.md` split**: it's the index now, with the test suites' prose; each run's record is a
  file under `docs/runs/`, a version's (`0.4.3.md`) or a run's own (`mega-corpora.md`), which a run
  file's `[publish]` writes and links (`corpus_table.written`).
- **`COMPLETED.md`, `CHANGELOG.md` and `FIXES.md` read against each other** (`doc_overlap.py`, since deleted):
  each measurement told twice now lives here alone, the changelog keeping what a release changed;
  docs/README.md says which doc holds what. What's left in common, 4,541 words of the three's 59,556
  in runs of 8 or more, is rules in a release's words beside the reference's, which that split allows.
- **`scripts/scratch/` tidied**: `README.md` is its rule alone, the docstrings the index; `widen_pass` went into
  `second_pass --widen`, `widen_one` into `widen_suites --keep`, and `run_tick` into `watch_run`, which
  takes an `HH:MM` mark and a cap and stops on a `Traceback` or a new `problem:` line. Read and kept
  apart: `fix_diff` (two trees, live), `fixes_diff` (two saved listings), `run_fixes_diff` (two runs'
  records), `second_round` (a check's timing, despite its name), `hinted_second_pass` (a checkout's
  layout) and `widen_census`. Since deleted: `watch_run`, `fixes_diff`, `widen_suites`, and
  `hinted_second_pass`, whose layout `second_pass_copy` gives a copy for any option.
- **The scratch scripts in standing use moved to `scripts/`** (2026-12-06): the fifteen named as
  tools to run again (`guess_report`, `retire_runs`, `compiled_compare`, `corpus_quadrants`,
  `mypyc_trial`, `mutation`, `mutants`, `mutant_tests`, `check_sizes`, `hinted_sizes`,
  `start_order`, `compiled_venv`, `schedule_solve`, `version_diff`, `run_fixes_diff`) and
  `schedule_sim`, which two of them import, each run from the root as `python -m scripts.NAME`,
  typed through and held to every check CI runs, with 44 tests in `tests/scripts/`.
  `schedule_solve` imports OR-Tools as it solves, as `tests/corpus/planning.py` does, and the run
  file's holds (`Kept`) moved to `schedule_sim`, so the rest import where the `corpus` group isn't
  installed. Deleted: `lint_changed.py` (`scripts/check.sh` and `tests/ci_local.py` cover it),
  `pythons_suite.sh`, `relocate_venvs.py`, `pack_run.py`, and the module moves `split_module.py`,
  `move_modules.py`, `retarget_imports.py` and `module_outline.py`. The other scratch scripts the
  docs name are where a measurement came from, kept as one-offs. Each tool prints what it did, run
  against its original from `45ff6aa` (`moved_compare.sh`, since deleted) on
  `mega-11-28-2026-1105`: `run_fixes_diff` (against `mega-11-27-2026-1715`), `guess_report` three
  ways, `corpus_quadrants`, `check_sizes` and `hinted_sizes` byte for byte. `schedule_sim` and
  `start_order` break a tie between steps ending at once by `id(step)`, so before and after alike
  they print other minutes from run to run (up to 3 outputs in 3 runs); with ties broken by a
  step's place in the run instead (`scripts/scratch/stable_ids.py`) both print the same.
- **`corpus-runs/` down to what's read**: HEAD tracks each release's folder and the latest mega and
  super, 41.5 MB in 7 files from 434 MB in 41; `scripts/retire_runs.py` takes out what a new run
  replaces, and the older folders stay on disk and in git's history. Later runs read every folder on
  disk (`suite_steps.earlier`, the released tests' samples), so a fresh clone has fewer samples of a
  suite's flaky tests than a machine that kept them, until its own runs add some.

- **Typing tools declined or never evaluated, looked at again** (roadmap item 58). Each was set
  aside on what the tool and the project were then, and both had moved since (the index reads
  installed packages, hints pass a filter, the witness and `--check` hold a type to a run). Read
  2026-12-22, each tool's newest release from PyPI and its repository; those the development
  environment has measured there, the others by `scripts/scratch/measure_tools.sh`, each installed
  for its run. What each proposes below was taken (the roadmap's Decisions, 2026-12-25): every one
  stays as it was, nothing built. mypy as a hint source (58g) is apart, built as
  `--infer-with mypy`.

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
