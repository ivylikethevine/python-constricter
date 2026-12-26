# Mutation runs

mutmut 3.8 over `constricter/`, the unit tests alone, by `scripts/mutation.py`: what the suite's
tests don't check, where line coverage, held at 100%, can't say. What's left of it is roadmap item
6; the modules mutmut can't reach were mutated apart
([COMPLETED.md](../COMPLETED.md#project), "Mutation testing where mutmut can't reach").

## How a run is made

`scripts/mutation.py` runs mutmut on a worktree of HEAD under `local/mutation/`, `--only` for a
first pass:

- Its copy takes `stdlib_tables/` (and the generated `partial.json`) and `.pre-commit-hooks.yaml`,
  which the tests read, and its pytest arguments go one a line, as mutmut reads them.
- It deselects the two tests that read the package's source as text, which mutmut rewrites, and
  the two trace tests whose subprocesses import `constricter` from a temporary directory, where
  mutmut finds no `setup.cfg`.
- It leaves unmutated a `case` pattern's negative number (`unchecked.py`'s `conversion=-1`), which
  mutmut 3.8 turns into an invalid `+1`: all 160 files mutate to valid Python, 43,411 mutants.
- It leaves two modules unmutated: the language servers' guard, run on the interpreter a venv is
  made from, which has no mutmut; and `trace.py`, whose `sys.monitoring` callbacks read the frame
  one up, where mutmut's trampolines put theirs.
- It mutates every line but those `pragma: no cover` names, rather than only the covered ones: at
  100% line coverage that's the same mutants, and the coverage run took `sys.monitoring` from the
  trace tests.
- mutmut runs pytest twice in one process, so `test_trace.py`'s forked-child test keeps
  `PYTEST_PLUGINS` it left set to itself.

A function run only as its module is imported (`classvars._builtin_bases`, the pylint plugin's
`_option`) survives every mutant, since mutmut forks each test run from a process that imported it
unmutated: those are recorded as such, not tested.

## The run of 2026-11-29

On a copy of `7867225` in the sandbox, every setup step passed (42,613 mutants). On a copy of
`12215c4`, `hinted.py` alone, 2 workers in the sandbox (16CPU/60GB): 764 mutants, 716 killed, 48
survived, 12 minutes in all.

The whole run started 2026-11-29 11:54 on `7867225` with 14 workers (16CPU/60GB) and ended at
16:25, 4 hours 31 minutes in all, mutmut exiting 0:

| Outcome   | Mutants | Share (%) |
| --------- | ------: | --------: |
| Killed    |  36,691 |      86.1 |
| Survived  |   5,886 |      13.8 |
| Timed out |      26 |       0.1 |
| No test   |      10 |       0.0 |
| **Total** |  42,613 |           |

The 10 with no test are `__main__`'s `run`. The most survivors by module, a class's methods
counted: `cli.options` 498, `witness` 200, `cli.lsp.connection` 192, `fix.index.modules` 170,
`fix.index.stubs.signatures` 151, `rules.binding` 119. The list, as `mutmut results` gave it, is
[mutation-11-29-2026-1154.txt](mutation-11-29-2026-1154.txt): each line a mutant's name
(`module.x_function__mutmut_N`) and how it ended.

## The triage of its survivors

Begun 2026-12-02 on a tree kept at `1c1428c` (`mutation.py NAME --keep`), with two scripts.
`scripts/mutants.py` reads each survivor's change from the tree's `mutants/` folder (seconds, no
test run), names its kind and the call it's in, settles those a rule covers and writes the rest by
module under `local/mutation/triage/`. `scripts/mutant_tests.py` runs tests against named mutants,
each in a process of its own and the checkout's tests as they are, so a test counts before it's
committed; a kill is believed only where the same tests pass with no mutant.

| Of the 5,886 survivors              | Mutants |
| ----------------------------------- | ------: |
| Settled by a rule                   |   1,626 |
| Killed by the suite, a process each |      44 |
| Read one by one                     |      24 |
| Left to read                        |   4,192 |

- Settled by a rule, 1,626, none read one by one: 919 a `cast`'s type, which nothing reads at run
  time; 114 `zip`'s `strict`, which raises only on lengths the caller rules out; 99 in four
  functions run only as their module is imported, before mutmut forks a test run
  (`plugins.pylint._option` 50, `classvars._builtin_bases` 27 and `_is_base` 7, `stdlib._table` 15);
  57 a `match`'s last `case _: pass` left out; 30 an `encoding` that's the locale's (UTF-8 wherever
  the tests run) or a codec's name in other case.
- Wording, 407 of those 1,626, not equivalent: 273 a `--help` text (`help`, `metavar`,
  `description`) and 134 a fix's reason as `--show-fixes` prints it (`Inference`'s second
  argument), which no test holds word for word. Left so, decided 2026-12-25: wording isn't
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
  [mutation-11-29-2026-1154-read.txt](mutation-11-29-2026-1154-read.txt), a mutant a line.
- Left to read, 4,192: 1,313 an operator (a condition forced true or false 467, `and` and `or`
  swapped 328, a `not` added 85), 1,109 a value replaced by `None`, 811 an argument left out, 569 a
  string, 298 a number, 92 other. The most by module: `fix.index.modules` 144,
  `fix.index.stubs.signatures` 131, `cli.lsp.connection` 124, `witness` 114.

At the 24's rate, about 100 an hour with their tests, the 4,192 are about 40 hours. The kept tree
is removed; `mutation.py NAME --keep` makes it again, 3 minutes with 2 workers on 16CPU/60GB.
