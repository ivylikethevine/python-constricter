# Contributing

Bug reports and rule ideas go in an issue; vulnerabilities go through [SECURITY.md](SECURITY.md).

For a pull request, set up the environment and run the checks under [Development](#development):
every one must pass, coverage stays at 100%, and the project's own code passes
`constricter --level=suffocate --all-scopes`. Keep changes small and docs short, add tests for new
behaviour, and note user-facing changes in [CHANGELOG.md](CHANGELOG.md).

The version is the git tag's: nothing in the tree names it. Before tagging a release, record it in
`docs/runs/`: run `local/.venv/bin/python -m tests.corpus tests/corpus/runs/release.toml
--label 0.5.0`, which writes this checkout's results under that version, and commit it. Between
releases, `--label 0.5.0-rc.1` records a checkpoint under a pseudo-version. After a change to the
release's build, run it on the branch first (`gh workflow run build.yml --ref dev`): it builds and
attests every wheel, and publishes nothing.

## Development

With [uv](https://docs.astral.sh/uv/) installed (CI pins 0.13.0):

```bash
export UV_PROJECT_ENVIRONMENT=local/.venv
uv venv --prompt constricter local/.venv # the prompt name; uv sync reuses this venv
uv sync --locked --no-install-project --no-build # the dev group: hash-checked wheels from uv.lock
uv pip install --python local/.venv --no-deps --no-build-isolation -e .
```

Checks (as CI runs them), on `constricter stdlib_tables tests scripts/*.py hatch_build.py` where they
take paths:
`ruff check .` (every rule, preview included), `ruff format --check .`, `basedpyright` (all), `mypy`
(strict), `pyrefly check`, `ty check`, `pylint` (every extension, and again for a warning on each
module past 800 lines, 200 short of the limit it fails one at), `flake8` (with pydoclint's `DOC`
checks of a docstring's `Returns:`, `Yields:` and `Raises:`), `typos`,
`validate-pyproject pyproject.toml`, `lint-imports` (the layers `pyproject.toml` states), `deptry`
(the package's imports held to its dependencies, then the rest's to the groups'), `uv lock --check`,
`constricter --level=suffocate --all-scopes`,
`constricter --coverage --all-scopes --fail-under=100`, `basedpyright --verifytypes` (every
exported symbol typed), `pytest --cov` (100% branch coverage; with
`-n auto --dist loadgroup`, on every CPU). Everything generated goes in `local/`, but the
standard-library tables `--fix` reads (`constricter/fix/tables/`) and the tests'
`stdlib_tables/partial.json`, which git ignores: a build (`hatch_build.py`), the editable install
included, generates them from the standard library's typeshed stubs the `typeshed-client`
`uv.lock` pins bundles, in about 12 seconds on 4 cores (30 on one), wherever they're missing or
stale; the third-party stub sets `--statistics` names are a tracked record of one typeshed commit's
(`stdlib_tables/stub_sets.json`), read again from a typeshed checkout with
`local/.venv/bin/python -m stdlib_tables.distributions TYPESHED --commit SHA`. After changing the
generator (`stdlib_tables/`), the record or the pin, run
`local/.venv/bin/python -m stdlib_tables --if-stale`; `tests/fix/libraries/test_stdlib_tables.py`
fails until then. Python is indented with 4 spaces. An editor running Pyright or basedpyright
(Pylance, Neovim's Mason) needs no setting of its own: `pyrightconfig.json` points both at
`local/.venv` and the code checked, and basedpyright alone reads the stricter `[tool.basedpyright]`
it extends.

`local/.venv/bin/python tests/ci_local.py` runs them all at once, as CI does: it reads the Lint,
Docs and Test jobs' steps from `.github/workflows/ci.yml` and the Dependency audit (`dependencies`:
`pip-audit` over `uv.lock`'s export, osv-scanner over every lockfile), Workflow audit (`workflows`:
zizmor, actionlint, `lint_workflows.sh`) and Secrets (`secrets`: gitleaks over the history) jobs'
from `.github/workflows/security.yml` (so it can't fall behind either), fails a step by its exit
status alone (pylint still rates a run with one finding 10.00/10), and prints each failing step's
output in full. A tool CI installs from `.config/mise/conf.d/ci-tools.toml` (zizmor, actionlint,
gitleaks, lychee, osv-scanner, rg) is the one on `PATH`, its step skipped without one; zizmor runs
`--offline` without a `GH_TOKEN`. The Docs job's last step, `.claude/plan-scan`, reads the committed
plans and agent rules for a developer's paths, addresses and names, and for secrets where gitleaks
is installed; it needs `rg` built with PCRE2, and `jq`. It also runs the tests on each other
Python in the Test job's matrix (PyPy and free-threaded builds included), each in its own
`local/.venv-<python>` that uv creates, so what only one interpreter breaks fails before CI. Name
jobs to run only those (`tests/ci_local.py lint docs interpreters`), and add `--install-hook` once to
run it before every `git push`. Run it before every push: a draft pull request runs no CI, so what
it misses surfaces on the next pull request into the branch, such as a sync of the shared CI files.

`scripts/check.sh --fast` is the quick lint between two such runs: `ruff check`, `ruff format --check`,
`validate-pyproject`, typos, the Markdown checks, the workflow audit (zizmor offline) and the plan
scan, each over the files it reads among those changed since the last push, in under a second. With
no argument it reads every file.

`scripts/` holds the tools kept for runs and measurements, each run from the root as
`local/.venv/bin/python -m scripts.NAME` (its docstring says what it does), held to every check
above and tested in `tests/scripts/`. `scripts/scratch/` holds one-offs, held to none of them.

Three things pass on Python 3.14 and fail on 3.11, CI's oldest, and no linter says so. A quoted
alias (`Record: TypeAlias = "dict[str, object]"`) in a signature's `Record | None` is `str | None`
there, a `TypeError` at import, since only 3.14 leaves annotations unevaluated when a function is
defined. A dataclass field defaulting to `MappingProxyType({})` raises at import, since 3.11's
`dataclasses` takes any unhashable default for a mutable one. And 3.11 forks its worker processes,
so a `ProcessPoolExecutor` first used while another thread runs can hang.

After editing a dependency group, run `uv lock` (CI fails until you do). Nothing bumps a pin for
you: `tool-versions.yml` lists `uv.lock`'s direct dependencies, the npm pins, the actions and the
tools pinned by URL that are behind upstream in one tracking issue, and each bump is a hand edit
(`.github/scripts/check_tool_versions.sh` prints the same report locally).

Fuzzing (`tests/test_fuzz.py`) runs with the tests: hypothesmith generates valid Python, which must
never crash the checker and must stay valid after `--fix`. For a large real codebase, the corpus
runner measures it as a run file says: `local/.venv/bin/python -m tests.corpus RUN.toml`
(`tests/corpus/run_config.py` lists a run file's keys, `tests/corpus/runs/` has some). A run names
its corpora ([`corpora.toml`](../tests/corpus/corpora.toml)'s, or any directory), the constricter
versions (releases, this checkout, or another checkout's by its Python), and its steps: a check at
every level, each fix on a copy (every file still compiling, and nothing left for a second pass),
`--infer-with` each type checker, the census, coverage, a check timed in one process and with every
CPU (by [`hyperfine`](https://github.com/sharkdp/hyperfine) where it's installed, which also counts
each run's instructions, a far steadier measure than its seconds), and one that `py-spy` samples
from outside, with constricter's slowest modules and functions. CI runs the check and the fix on
each pull request (a job each for the standard library and pandas, one job for both on a smaller
corpus) and the profile on each push to `main` (it never fails the run), against the standard
library (the `Lib` of CPython's pinned source release, its tests included, whatever Python runs it)
and the clones, at their pinned tags, of `django`, `sqlalchemy`, `pydantic` and `pandas` (a web framework,
an ORM, a runtime-validation library and a data library; their dependencies' types come from the
pinned `corpus` dependency group), and against pure Python 2 (Twisted 12.3.0) and pip 20.3.4
(2/3-era code whose `# type:` comments sit in modules with Python 2 `__future__` imports),
hash-pinned sdists `tests/corpus/corpus_sources.py` fetches, since neither installs as a dependency.

For a corpus with a suite (cloned at its pinned tag, with its test dependencies as its CI installs
them, in `local/corpus-suites/`), three more steps run on its checkout with each fix's patch
applied: `tests`, the package's own tests as released and after each fix; `types`, its own type
checker as its CI runs it, each new error traced to the fix behind it, a certain one, a likely guess
or another guess; and `traced`, its tests under a witness that holds each fixed binding's value to
each annotation the guesses' fix and the checkers' hinted fixes give it, then a fix by their trace
(`python -m constricter.trace`, where pytest runs them, or a script the suite names does in one
process: Django's `runtests.py`). A part after a fix whose patch another fix's part ran, or whose
patch a clean run's holds, is that part's (`implied`). The tests run first after every source's
fixes at once (`infer-union`: the guesses, each checker's hints in the run's order, then the
trace's; its own fixes read the witness's verdicts by annotation, and its own type check runs
after it), and where that run is the released tests', each fix's
part is its (`patch: union`; `tests-union = false` turns it off); else each runs as before. A
fixed run with a failure new or gone against every released run (this run's, the traced tests',
earlier runs' on the same checkout) is run again, one for each such outcome, and the released tests
where no other run of theirs is there: only what it fails both times and no released run did is the
fix's, and a test `corpora.toml` names under the suite's `differs`, with why, is reported apart.
They need `git`, `uv`, a C compiler, Rust (a default toolchain: `rustup default stable`) and
the network, once.

Each execution writes a folder of its own under `corpus-runs/`, named by the run's label and
the time: the run file, a record for each corpus, version and step, and `report.json`, `report.md`
and `tables/*.csv` made from them. The folder is committed as two files: `report.json`, which holds
the run's facts, every step's record and every table, and `listings.jsonl.gz`, its guesses, the
witness's verdicts, the types the trace saw and the released tests by name, a line each
(`tests/corpus/archive.py`); its `.gitignore` leaves out the rest, which stays on disk. Each release's
folder and the latest mega and super stay tracked: after keeping a run, `scripts/retire_runs.py` takes
the one it replaces out of the index, leaving it on disk and in git's history. Its paths
are written relative to the checkout or under `~`, and its user unnamed. A later run reads its records from its report (a stopped run's from `records/`), the latest by
when each started, and its own output is no change to the tree its facts record. `--resume FOLDER` carries on a stopped run under its label, its
time the sum of its executions', `--only NAME` keeps one to a corpus or set, and `--minus NAME` leaves out a corpus's, a set's or a run file's corpora
(`super.toml --minus original` measures only what `super` adds). Neither publishes. Each step is a
process of its own, started once the CPUs it's expected to keep busy and the memory it's expected to
hold are free: what it took in the last run under the same output, which its record keeps
(`tests/corpus/sizing.py`; `cpus` and `memory` in the run file share out less than the machine has).
A step that fails leaves its traceback under `logs/`; the run exits 1 for it, and for anything a fix
broke.

A run file with a `[publish]` table records a file per version in `docs/runs/`, linked from
[`docs/RUNS.md`](RUNS.md): offences per code, errors and warnings at each level, fixes, guesses,
anything a fix broke, and the share of bindings typed before and after fixing (by this checkout's
`--coverage`). Its `versions` may name releases too, each installed in an environment of its own.
With `section`, it records one file of the whole run instead: `tests/corpus/runs/basic.toml`,
`super.toml` and `mega.toml` ask every step of their corpora (`basic`'s the `original` seven, so its
rows compare with the other two's), and write `docs/runs/basic-corpora.md`, `super-corpora.md` and
`mega-corpora.md`, with the machine they ran on. Run super and mega before a release, outside a
sandbox. `super-fast.toml` and
`mega-fast.toml` measure the same corpora without publishing, a suite's tests only after each fix:
the tests as released are the latest earlier run's at the suite's tag on the same checkout
(`tests-released = false`), and nothing is traced. `mega.toml` takes them too, where the traced
tests' outcome equals that record's (`from`, `confirmed` in it). A record is taken only with the
same tag, checkout environment and parser version, which it and `facts.toml` keep. `errors.toml`
asks only what the type-error goals are judged by: each fix's errors by the suite's own checks, on
the seven corpora those goals name. `super-mypy.toml` measures the `super` corpora with mypy asked
for hints after the three servers, unpublished: a fix's copy takes its project's mypy settings
(`mypy.ini`, `.mypy.ini`, `setup.cfg`) with the rest, so mypy runs with the project's plugins, and
reads the suite's environment's packages.

Which run is the one: `pydantic.toml` for a change to what `--fix` infers, before and after;
`direction.toml` for which way and how far it moves the counts (every fast corpus, pydantic and
sqlalchemy, no suite steps), since the fast sets give each tier's change the right sign at about
twice its size; `errors.toml` for a change to what a guess or a hint breaks; and `super.toml` and
`mega.toml`, every step at full breadth, for a release alone.

Run files name their corpora by `tests/corpus/corpora.toml`'s sets, which may name other sets. The
tiers hold each other: `original`, the seven corpora a release records; `super`, those and every
fast corpus; `mega`, every corpus. Every corpus is in one of `fast-small`, `fast-large`,
`slow-small` and `slow-large`, split at the medians of its files and of its steps' seconds in a
super or mega run (`scripts/corpus_quadrants.py FOLDER...` prints them).

On a pull request that touches what `--fix` does, the Corpus coverage workflow comments with
pydantic's share of bindings typed as released, after `--fix`, and after `--fix --unsafe-fixes`,
beside the base branch's (a run of `tests/corpus/runs/coverage.toml`, with both), and edits the
comment on each push.

`local/.venv/bin/python -m tests.corpus.corpus_untyped` counts what `--fix` still can't type on the
same corpora, and why: each untyped binding by the statement that binds it and the shape of its
value, in annotated functions or not, and each call through an import by where it comes from. It
prints the tables [ROADMAP.md](ROADMAP.md) sizes its items by; `--rows FILE` also writes every
binding, as JSON lines.

CI also runs the tests on PyPy 3.11 and free-threaded Python 3.14, which install only the `test`
dependency group: every dev tool doesn't have wheels for them, and the tests don't need them all.

A compiled wheel, mypyc's build of `constricter/rules` and `constricter/fix`, is built from the
sdist, so nothing compiled lands beside the sources:
`HATCH_BUILD_HOOK_ENABLE_MYPYC=1 python -m build --no-isolation`, with the dev group (it includes
the `mypyc` group). CI's Compiled job builds one on Linux (with clang), macOS and Windows, on Python
3.11 and 3.14, and runs the tests against it (`pytest --import-mode=append`, the wheel installed
over the editable install); the release builds one for each platform and CPython (`build.yml`, by
cibuildwheel, in the unpacked sdist, which carries the `mypyc` group's hash-checked requirements as
`mypyc.txt`) beside the pure wheel, which PyPy, free-threaded builds, musllinux and 32-bit Windows
take. Compiled, code runs as its annotations say, not as Python would, where the two differ and no
type checker says so:

- `frozenset & d.keys()` (or `-`, `|`) is a `set`, where typeshed says `frozenset`: write
  `d.keys() & s`, or `frozenset.union` and `difference`.
- A capture inside a star or an or-pattern with `None` (`[_, *_] as args`, `int() | None as x`) is
  left unbound: capture the whole (`args=args`) and test it in the guard.
- A name bound again by `:=` after an `if (x := ...) is not None: return x` is taken for `None`: use
  another name.
- A `bool` bound to a name declared `int` is an `int`: test for `bool()` in the pattern, before it.
- `else:` after `if TYPE_CHECKING:` never runs (`constricter/overrides.py`, compiled by nothing, has
  the one that must).
- A frozen dataclass a worker is sent pickled defines `__getstate__` and `__setstate__`
  (`known.pickled`).
- A test that patches a module's global is marked `interpreted`: compiled callers call past it.

`local/.venv-mypyc/bin/python -m scripts.mypyc_trial` compiles a copy in a few minutes (a C file a
module, on every CPU, unoptimized) and runs the tests against it; `scripts/compiled_compare.py`
compares a check by a compiled wheel with this checkout's.

Markdown (markdownlint-cli2 and prettier, locked in `.github/package-lock.json`):

```bash
npm ci --prefix .github
git ls-files -z '*.md' | xargs -0 .github/node_modules/.bin/markdownlint-cli2
git ls-files -z '*.md' | xargs -0 .github/node_modules/.bin/prettier --check
```

To apply the rulesets in `.github/rulesets/` (repo admin):

```bash
gh api repos/ivylikethevine/python-constricter/rulesets --method POST --input .github/rulesets/main.json
gh api repos/ivylikethevine/python-constricter/rulesets --method POST --input .github/rulesets/tags.json
```

To publish, add a trusted publisher on PyPI (repository `ivylikethevine/python-constricter`,
workflow `release.yml`, environment `pypi`) and a `pypi` environment in the repo settings, then push
a `v*` tag (`git tag -a v0.5.0 -m v0.5.0`, then `git push origin v0.5.0`). The build's version is the
tag's (hatch-vcs); a build between tags is a dev version, `0.5.1.dev3+g1a2b3c4`.

## Disabled rules

Everything else is on. Some of these may be revisited.

| Tool               | Rule                                                                              | Why                                                                                                   |
| ------------------ | --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- |
| ruff               | `incorrect-blank-line-before-class`, `multi-line-summary-second-line` (D203/D213) | Each contradicts a rule that stays on (D211/D212); one of each pair has to go.                        |
| ruff (`tests/`)    | `assert` (S101)                                                                   | pytest works through `assert`.                                                                        |
| mypy, basedpyright | astroid's untyped calls and missing stubs                                         | astroid (pylint's parser) ships no type information.                                                  |
| pylint             | `too-many-instance-attributes` on `Module`, `Outside` and `ImportPlan`            | Each is a record of one file's tables, a field a table, built by keyword.                             |
| typos              | the word `astroid`                                                                | A real package name.                                                                                  |
| typos              | `constricter/fix/tables/*.json`, `stdlib_tables/partial.json`                     | Generated from typeshed: the standard library's own names, which typos takes for misspellings.        |
| typos              | `stdlib_tables/stub_sets.json`                                                    | Read from typeshed: its third-party stub sets' module names (pywin32's).                              |
| harden-runner      | `egress-policy: audit` in the weekly external-link check                          | External links can go anywhere.                                                                       |
| zizmor             | `self-repository` (`.github/zizmor.yml`)                                          | Scorecard reads the `$/` form it wants as an unpinned third-party action, so local actions stay `./`. |

## AI-assisted contributions

Generative AI is allowed here, for contributions exactly as for the maintainer's own work
([README's AI usage](../README.md#ai-usage)). The tool is fine; the change is still yours. Tick the
pull request template's AI disclosure when a tool wrote part of it, and only open the pull request
once you have understood, reviewed, and can stand behind every line as if you had written it by
hand. "The agent said so" is not an answer to a review comment.
