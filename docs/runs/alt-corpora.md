# Alt corpora

The run `alt` (`python -m tests.corpus`) on alt: constricter 0.4.7.dev1+gfa6079225.d20261118
(`a52b519509e8`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 7 minutes. Timings don't compare across machines, nor their seconds across runs, taken
beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus            | Version      | constricter | Files |       `LVA001` |     `LVA002` |       `LVA004` |   `LVA005` |  `LVA006` | `LVA009` | `LVA011` |  Total |
| ----------------- | ------------ | ----------- | ----: | -------------: | -----------: | -------------: | ---------: | --------: | -------: | -------: | -----: |
| healthchecks      | 5.1          | alt+dev     |   662 |          4,390 |          196 |          1,064 |          7 |         1 |        0 |        0 |  5,658 |
| mealie            | 3.33.0       | alt+dev     |   490 |          2,722 |          530 |            775 |         71 |         5 |        0 |        0 |  4,103 |
| llms-from-scratch | 5c086406c49b | alt+dev     |   223 |          6,958 |          911 |          2,040 |          0 |         0 |        0 |        0 |  9,909 |
| readthedocs       | 2026.12.15   | alt+dev     |   985 |          9,215 |          670 |          4,251 |          3 |         0 |        9 |        0 | 14,148 |
| polar             | ed009e8e55a9 | alt+dev     | 1,231 |         12,730 |        1,400 |          2,409 |        263 |        54 |        0 |        5 | 16,861 |
| handson-ml3       | ef1c9f5ab110 | alt+dev     |    29 |            373 |          121 |          1,458 |          0 |         0 |        0 |        0 |  1,952 |
| **Total**         |              | alt+dev     | 3,620 | 36,388 (69.1%) | 3,828 (7.3%) | 11,997 (22.8%) | 344 (0.7%) | 60 (0.1%) | 9 (0.0%) | 5 (0.0%) | 52,631 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus            | constricter |  `relaxed` |       `strict` |  `constrict` | `suffocate` |          Fixed |       Likely |       Guessed | Broken | Left | Left, likely |
| ----------------- | ----------- | ---------: | -------------: | -----------: | ----------: | -------------: | -----------: | ------------: | -----: | ---: | -----------: |
| healthchecks      | alt+dev     |  0 / 5,650 |    5,454 / 204 |    5,650 / 8 |   5,658 / 0 |  1,597 (28.2%) |   530 (9.4%) | 2,110 (37.3%) |      0 |    0 |            0 |
| mealie            | alt+dev     |  0 / 4,027 |    3,497 / 606 |   4,027 / 76 |   4,103 / 0 |  1,731 (42.2%) |  530 (12.9%) |   707 (17.2%) |      0 |    0 |            0 |
| llms-from-scratch | alt+dev     |  0 / 9,909 |    8,998 / 911 |    9,909 / 0 |   9,909 / 0 |  1,992 (20.1%) |   727 (7.3%) |    841 (8.5%) |      0 |    0 |            0 |
| readthedocs       | alt+dev     | 0 / 14,145 |   13,466 / 682 |   14,145 / 3 |  14,148 / 0 |  1,606 (11.4%) |   725 (5.1%) | 3,000 (21.2%) |      0 |    0 |            0 |
| polar             | alt+dev     | 0 / 16,539 | 15,139 / 1,722 | 16,539 / 322 |  16,861 / 0 |  5,507 (32.7%) |   809 (4.8%) |  1,313 (7.8%) |      0 |    0 |            0 |
| handson-ml3       | alt+dev     |  0 / 1,952 |    1,831 / 121 |    1,952 / 0 |   1,952 / 0 |    284 (14.5%) |  288 (14.8%) |   294 (15.1%) |      0 |    0 |            0 |
| **Total**         | alt+dev     | 0 / 52,222 | 48,385 / 4,246 | 52,222 / 409 |  52,631 / 0 | 12,717 (24.2%) | 3,609 (6.9%) | 8,265 (15.7%) |      0 |    0 |            0 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus            | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| ----------------- | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| healthchecks      | alt+dev     |              3.7% |         31.0% |            40.0% |                  66.9% | +27.2 pts, 28.3% of untyped | +63.2 pts, 65.6% of untyped |
| mealie            | alt+dev     |             36.9% |         64.0% |            72.3% |                  75.1% | +27.1 pts, 43.0% of untyped | +38.2 pts, 60.5% of untyped |
| llms-from-scratch | alt+dev     |              0.1% |         20.2% |            27.5% |                  28.7% | +20.1 pts, 20.1% of untyped | +28.6 pts, 28.6% of untyped |
| readthedocs       | alt+dev     |              0.9% |         12.1% |            17.2% |                  33.1% | +11.3 pts, 11.4% of untyped | +32.3 pts, 32.6% of untyped |
| polar             | alt+dev     |             34.8% |         56.5% |            59.7% |                  61.7% | +21.7 pts, 33.3% of untyped | +26.9 pts, 41.2% of untyped |
| handson-ml3       | alt+dev     |              0.0% |         14.5% |            29.3% |                  29.6% | +14.5 pts, 14.5% of untyped | +29.6 pts, 29.6% of untyped |
| **Total**         | alt+dev     |             18.1% |         38.0% |            43.7% |                  51.0% | +20.0 pts, 24.3% of untyped | +32.9 pts, 40.2% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus            | fix                |  fixed | certain | likely | guess | broken | left |  typed | bindings | seconds |
| ----------------- | ------------------ | -----: | ------: | -----: | ----: | -----: | ---: | -----: | -------: | ------: |
| healthchecks      | certain            |  1,597 |   1,597 |        |       |      0 |    0 |  1,817 |    5,870 |    17.5 |
| healthchecks      | likely             |  2,127 |   1,601 |    526 |       |      0 |    0 |  2,347 |    5,870 |    32.4 |
| healthchecks      | unsafe             |  3,707 |   1,597 |    526 | 1,584 |      0 |    0 |  3,927 |    5,870 |    14.0 |
| healthchecks      | infer-basedpyright |  4,008 |   1,607 |    542 | 1,859 |      0 |    0 |  4,228 |    5,870 |    27.9 |
| healthchecks      | infer-ty           |  4,044 |   1,606 |    537 | 1,901 |      0 |    0 |  4,264 |    5,870 |    17.0 |
| healthchecks      | infer-pyrefly      |  4,073 |   1,598 |    543 | 1,932 |      0 |    0 |  4,293 |    5,870 |    32.2 |
| healthchecks      | infer-trace        |  3,707 |   1,597 |    526 | 1,584 |      0 |    0 |  3,927 |    5,870 |    14.9 |
| mealie            | certain            |  1,731 |   1,731 |        |       |      0 |    0 |  4,082 |    6,379 |    26.0 |
| mealie            | likely             |  2,261 |   1,759 |    502 |       |      0 |    0 |  4,612 |    6,379 |    55.7 |
| mealie            | unsafe             |  2,438 |   1,735 |    502 |   201 |      0 |    0 |  4,789 |    6,379 |    28.0 |
| mealie            | infer-basedpyright |  2,938 |   1,733 |    506 |   699 |      0 |    0 |  5,289 |    6,379 |    29.2 |
| mealie            | infer-ty           |  2,916 |   1,732 |    511 |   673 |      0 |    0 |  5,267 |    6,379 |    27.1 |
| mealie            | infer-pyrefly      |  3,045 |   1,732 |    508 |   805 |      0 |    0 |  5,396 |    6,379 |    30.5 |
| mealie            | infer-trace        |  2,442 |   1,735 |    502 |   205 |      0 |    0 |  4,793 |    6,379 |    15.5 |
| llms-from-scratch | certain            |  1,992 |   1,992 |        |       |      0 |    0 |  2,001 |    9,918 |    11.2 |
| llms-from-scratch | likely             |  2,719 |   2,004 |    715 |       |      0 |    0 |  2,728 |    9,918 |    16.2 |
| llms-from-scratch | unsafe             |  2,833 |   1,992 |    715 |   126 |      0 |    0 |  2,842 |    9,918 |    12.8 |
| llms-from-scratch | infer-basedpyright |  2,870 |   1,992 |    715 |   163 |      0 |    0 |  2,879 |    9,918 |    36.7 |
| llms-from-scratch | infer-ty           |  2,871 |   1,992 |    716 |   163 |      0 |    0 |  2,880 |    9,918 |    20.8 |
| llms-from-scratch | infer-pyrefly      |  2,975 |   1,992 |    717 |   266 |      0 |    0 |  2,984 |    9,918 |    32.0 |
| readthedocs       | certain            |  1,606 |   1,606 |        |       |      0 |    0 |  1,730 |   14,273 |    27.1 |
| readthedocs       | likely             |  2,331 |   1,620 |    711 |       |      0 |    0 |  2,455 |   14,273 |    44.5 |
| readthedocs       | unsafe             |  4,606 |   1,606 |    709 | 2,291 |      0 |    0 |  4,730 |   14,273 |    49.8 |
| readthedocs       | infer-basedpyright |  5,144 |   1,607 |    713 | 2,824 |      0 |    1 |  5,268 |   14,273 |   147.6 |
| readthedocs       | infer-ty           |  4,795 |   1,606 |    709 | 2,480 |      0 |    0 |  4,919 |   14,273 |    65.2 |
| readthedocs       | infer-pyrefly      |  5,225 |   1,606 |    714 | 2,905 |      0 |    0 |  5,349 |   14,273 |    98.3 |
| polar             | certain            |  5,507 |   5,507 |        |       |      0 |    0 | 14,319 |   25,351 |    12.5 |
| polar             | likely             |  6,316 |   5,585 |    731 |       |      0 |    0 | 15,128 |   25,351 |    54.4 |
| polar             | unsafe             |  6,820 |   5,507 |    731 |   582 |      0 |    0 | 15,632 |   25,351 |    23.7 |
| polar             | infer-basedpyright | 10,205 |   5,515 |    776 | 3,914 |      0 |    0 | 19,017 |   25,351 |    29.0 |
| polar             | infer-ty           | 10,518 |   5,511 |    770 | 4,237 |      0 |    0 | 19,330 |   25,351 |    34.9 |
| polar             | infer-pyrefly      | 10,676 |   5,510 |    779 | 4,387 |      0 |    0 | 19,488 |   25,351 |    60.3 |
| handson-ml3       | certain            |    284 |     284 |        |       |      0 |    0 |    284 |    1,952 |     8.2 |
| handson-ml3       | likely             |    572 |     286 |    286 |       |      0 |    0 |    572 |    1,952 |     7.0 |
| handson-ml3       | unsafe             |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     3.7 |
| handson-ml3       | infer-basedpyright |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     5.3 |
| handson-ml3       | infer-ty           |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     6.7 |
| handson-ml3       | infer-pyrefly      |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |    15.7 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               | fixed | certain | likely | guess |
| ------------------ | ------------------------ | ----: | ------: | -----: | ----: |
| certain            | literal                  | 2,577 |   2,577 |        |       |
| certain            | call                     | 1,461 |   1,461 |        |       |
| certain            | stdlib                   |   959 |     959 |        |       |
| certain            | container+literal        |   843 |     843 |        |       |
| certain            | method                   |   720 |     720 |        |       |
| certain            | copy+loop                |   579 |     579 |        |       |
| certain            | alias                    |   469 |     469 |        |       |
| certain            | loop                     |   439 |     439 |        |       |
| certain            | builtin                  |   379 |     379 |        |       |
| certain            | await+method             |   322 |     322 |        |       |
| certain            | attribute                |   244 |     244 |        |       |
| certain            | await                    |   221 |     221 |        |       |
| likely             | literal                  | 2,579 |   2,579 |        |       |
| likely             | constructor              | 2,340 |       4 |  2,336 |       |
| likely             | call                     | 1,471 |   1,465 |      6 |       |
| likely             | stdlib                   |   959 |     959 |        |       |
| likely             | container+literal        |   843 |     843 |        |       |
| likely             | method                   |   794 |     720 |     74 |       |
| likely             | copy+loop                |   593 |     593 |        |       |
| likely             | alias                    |   469 |     469 |        |       |
| likely             | loop                     |   439 |     439 |        |       |
| likely             | builtin                  |   379 |     379 |        |       |
| likely             | await+method             |   371 |     371 |        |       |
| likely             | attribute                |   308 |     244 |     64 |       |
| unsafe             | literal                  | 2,579 |   2,577 |        |     2 |
| unsafe             | constructor              | 2,340 |       4 |  2,336 |       |
| unsafe             | call                     | 1,471 |   1,465 |      6 |       |
| unsafe             | stdlib                   |   994 |     959 |        |    35 |
| unsafe             | attribute+method+public  |   895 |         |        |   895 |
| unsafe             | container+literal        |   843 |     843 |        |       |
| unsafe             | method                   |   794 |     720 |     74 |       |
| unsafe             | copy+loop                |   636 |     579 |        |    57 |
| unsafe             | container+literal+member |   604 |         |        |   604 |
| unsafe             | literal+member           |   504 |         |        |   504 |
| unsafe             | call+declared            |   492 |         |        |   492 |
| unsafe             | alias                    |   469 |     469 |        |       |
| infer-basedpyright | checker                  | 3,779 |         |        | 3,779 |
| infer-basedpyright | literal                  | 2,579 |   2,577 |        |     2 |
| infer-basedpyright | constructor              | 2,338 |       4 |  2,334 |       |
| infer-basedpyright | call                     | 1,473 |   1,461 |     12 |       |
| infer-basedpyright | stdlib                   |   990 |     957 |        |    33 |
| infer-basedpyright | attribute+method+public  |   895 |         |        |   895 |
| infer-basedpyright | container+literal        |   843 |     843 |        |       |
| infer-basedpyright | method                   |   843 |     724 |    119 |       |
| infer-basedpyright | await+method             |   757 |     323 |        |   434 |
| infer-basedpyright | copy+loop                |   701 |     579 |        |   122 |
| infer-basedpyright | container+literal+member |   604 |         |        |   604 |
| infer-basedpyright | literal+member           |   504 |         |        |   504 |
| infer-ty           | checker                  | 3,759 |         |        | 3,759 |
| infer-ty           | literal                  | 2,579 |   2,577 |        |     2 |
| infer-ty           | constructor              | 2,339 |       4 |  2,335 |       |
| infer-ty           | call                     | 1,472 |   1,461 |     11 |       |
| infer-ty           | stdlib                   |   990 |     957 |        |    33 |
| infer-ty           | attribute+method+public  |   895 |         |        |   895 |
| infer-ty           | container+literal        |   843 |     843 |        |       |
| infer-ty           | method                   |   839 |     724 |    115 |       |
| infer-ty           | await+method             |   757 |     323 |        |   434 |
| infer-ty           | copy+loop                |   717 |     579 |        |   138 |
| infer-ty           | container+literal+member |   604 |         |        |   604 |
| infer-ty           | literal+member           |   504 |         |        |   504 |
| infer-pyrefly      | checker                  | 4,512 |         |        | 4,512 |
| infer-pyrefly      | literal                  | 2,579 |   2,577 |        |     2 |
| infer-pyrefly      | constructor              | 2,338 |       4 |  2,334 |       |
| infer-pyrefly      | call                     | 1,473 |   1,461 |     12 |       |
| infer-pyrefly      | stdlib                   |   992 |     957 |        |    35 |
| infer-pyrefly      | attribute+method+public  |   895 |         |        |   895 |
| infer-pyrefly      | container+literal        |   843 |     843 |        |       |
| infer-pyrefly      | method                   |   842 |     720 |    122 |       |
| infer-pyrefly      | await+method             |   757 |     323 |        |   434 |
| infer-pyrefly      | copy+loop                |   723 |     579 |        |   144 |
| infer-pyrefly      | container+literal+member |   604 |         |        |   604 |
| infer-pyrefly      | literal+member           |   504 |         |        |   504 |
| infer-trace        | attribute+method+public  |   895 |         |        |   895 |
| infer-trace        | constructor              |   662 |         |    662 |       |
| infer-trace        | literal                  |   618 |     618 |        |       |
| infer-trace        | call                     |   533 |     530 |      3 |       |
| infer-trace        | method                   |   394 |     336 |     58 |       |
| infer-trace        | framework                |   329 |       4 |        |   325 |
| infer-trace        | stdlib                   |   325 |     315 |        |    10 |
| infer-trace        | container+literal        |   279 |     279 |        |       |
| infer-trace        | container+literal+member |   193 |         |        |   193 |
| infer-trace        | copy+loop                |   188 |     180 |        |     8 |
| infer-trace        | attribute                |    92 |      82 |     10 |       |
| infer-trace        | literal+member           |    80 |         |        |    80 |
| infer-union        | attribute+method+public  |   895 |         |        |   895 |
| infer-union        | agreed+checker           |   733 |         |        |   733 |
| infer-union        | constructor              |   661 |         |    661 |       |
| infer-union        | literal                  |   618 |     618 |        |       |
| infer-union        | call                     |   536 |     526 |     10 |       |
| infer-union        | method                   |   405 |     336 |     69 |       |
| infer-union        | framework                |   329 |       4 |        |   325 |
| infer-union        | stdlib                   |   322 |     314 |        |     8 |
| infer-union        | container+literal        |   279 |     279 |        |       |
| infer-union        | copy+loop                |   221 |     180 |        |    41 |
| infer-union        | container+literal+member |   193 |         |        |   193 |
| infer-union        | checker                  |   140 |         |        |   140 |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus            | untyped | guessed | unfixed | unparsed |
| ----------------- | ------: | ------: | ------: | -------: |
| healthchecks      |   5,650 |   2,110 |   1,943 |        0 |
| mealie            |   4,027 |     703 |   1,594 |        0 |
| llms-from-scratch |   9,909 |     841 |   7,076 |        0 |
| readthedocs       |  14,136 |   2,999 |   9,531 |        0 |
| polar             |  16,539 |   1,313 |   9,719 |        0 |
| handson-ml3       |   1,952 |     294 |   1,374 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus            | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| ----------------- | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| healthchecks      |    4 |       25.87 |      6.66 |    1 |                        70.6 |      76.0 | hyperfine |                yes |
| mealie            |    4 |       37.39 |     37.25 |    1 |                       149.9 |     173.4 | hyperfine |                yes |
| llms-from-scratch |    4 |       14.88 |     10.15 |    1 |                       121.2 |     129.6 | hyperfine |                yes |
| readthedocs       |    4 |       42.72 |     22.52 |    1 |                       299.5 |     254.3 | hyperfine |                yes |
| polar             |    4 |        34.4 |     14.65 |    1 |                       227.7 |     241.8 | hyperfine |                yes |
| handson-ml3       |    4 |        9.11 |      6.46 |    1 |                        46.8 |      48.0 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus       | tier                |  told |  held | differed | resting on the trace |                   tests | seconds | untraced |
| ------------ | ------------------- | ----: | ----: | -------: | -------------------: | ----------------------: | ------: | -------: |
| healthchecks |                     |       |       |          |                    0 |      Ran 1796 tests: OK |    32.0 |     21.5 |
| healthchecks | certain             | 1,299 | 1,296 |        3 |                      |                         |         |          |
| healthchecks | likely              |   505 |   505 |        0 |                      |                         |         |          |
| healthchecks | guess               | 1,312 | 1,312 |        0 |                      |                         |         |          |
| healthchecks | infer-union certain | 1,300 | 1,297 |        3 |                      |                         |         |          |
| healthchecks | infer-union likely  |   521 |   521 |        0 |                      |                         |         |          |
| healthchecks | infer-union guess   | 1,646 | 1,646 |        0 |                      |                         |         |          |
| mealie       |                     |       |       |          |                    4 | 3974 passed, 18 skipped |    48.0 |     77.5 |
| mealie       | certain             | 1,132 | 1,123 |        9 |                      |                         |         |          |
| mealie       | likely              |   338 |   334 |        4 |                      |                         |         |          |
| mealie       | guess               |   113 |   113 |        0 |                      |                         |         |          |
| mealie       | infer-union certain | 1,130 | 1,121 |        9 |                      |                         |         |          |
| mealie       | infer-union likely  |   341 |   337 |        4 |                      |                         |         |          |
| mealie       | infer-union guess   |   655 |   608 |       47 |                      |                         |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus       | shape                                 | no fix | traced | one type |
| ------------ | ------------------------------------- | -----: | -----: | -------: |
| healthchecks | `subscript: other`                    |    327 |    319 |      315 |
| healthchecks | `call: chained .method()`             |    310 |    279 |      266 |
| healthchecks | `call: imported.attr()`               |    249 |      8 |        8 |
| healthchecks | `list (mixed/unknown elements)`       |    248 |      6 |        5 |
| healthchecks | `dict (mixed/unknown elements)`       |    159 |    127 |      121 |
| healthchecks | `call: local.method()`                |    108 |     92 |       82 |
| healthchecks | `tuple (mixed/unknown elements)`      |     86 |     23 |       20 |
| healthchecks | `attr: chained`                       |     62 |     57 |       57 |
| healthchecks | `call: param.method()`                |     41 |     40 |       36 |
| healthchecks | `attr: param.x`                       |     34 |     30 |       30 |
| healthchecks | `call: module.func()`                 |     32 |     23 |       22 |
| healthchecks | `call: module class`                  |     30 |     15 |       15 |
| healthchecks | `DictComp (unknown elements)`         |     27 |     27 |       27 |
| healthchecks | `copy: local`                         |     24 |     20 |       18 |
| healthchecks | `subscript: local[...]`               |     20 |     18 |       14 |
| healthchecks | `binop (unknown operands)`            |     18 |     16 |       15 |
| healthchecks | `call: builtin list()`                |     18 |     17 |       17 |
| healthchecks | `other constant`                      |     17 |      2 |        2 |
| healthchecks | `call: imported function`             |     15 |     10 |        9 |
| healthchecks | `empty dict`                          |     13 |      0 |        0 |
| healthchecks | `empty list`                          |     13 |      0 |        0 |
| healthchecks | `call: builtin set()`                 |     10 |      3 |        3 |
| healthchecks | `ListComp (unknown elements)`         |     10 |     10 |        9 |
| healthchecks | `copy: param (annotated)`             |      7 |      1 |        1 |
| healthchecks | `attr: imported.x`                    |      7 |      6 |        5 |
| healthchecks | `boolop (or)`                         |      7 |      3 |        3 |
| healthchecks | `call: imported class`                |      7 |      1 |        1 |
| healthchecks | `attr: local.x`                       |      5 |      4 |        4 |
| healthchecks | `conditional`                         |      5 |      3 |        3 |
| healthchecks | `None literal`                        |      5 |      3 |        3 |
| healthchecks | `compare`                             |      4 |      4 |        4 |
| healthchecks | `subscript: param[...]`               |      3 |      3 |        1 |
| healthchecks | `call: builtin min()`                 |      3 |      3 |        3 |
| healthchecks | `call: self.method()`                 |      2 |      2 |        2 |
| healthchecks | `attr: self.x`                        |      2 |      2 |        1 |
| healthchecks | `copy: global`                        |      2 |      1 |        1 |
| healthchecks | `binop (one side literal)`            |      2 |      0 |        0 |
| healthchecks | `call: builtin sorted()`              |      2 |      2 |        2 |
| healthchecks | `call: builtin enumerate()`           |      2 |      2 |        2 |
| healthchecks | `call: capitalised`                   |      1 |      0 |        0 |
| healthchecks | `copy: modclass`                      |      1 |      0 |        0 |
| healthchecks | `boolop (and)`                        |      1 |      1 |        1 |
| healthchecks | `set (mixed/unknown elements)`        |      1 |      1 |        1 |
| healthchecks | `attr: module.x`                      |      1 |      1 |        1 |
| healthchecks | `call: global.method()`               |      1 |      1 |        1 |
| healthchecks | `call: local name`                    |      1 |      1 |        0 |
| mealie       | `call: chained .method()`             |    387 |    343 |      297 |
| mealie       | `call: imported class`                |    116 |      5 |        4 |
| mealie       | `call: local.method()`                |    100 |     72 |       54 |
| mealie       | `call: imported.attr()`               |     92 |     60 |       57 |
| mealie       | `copy: local`                         |     92 |     82 |       78 |
| mealie       | `call: param.method()`                |     88 |     81 |       62 |
| mealie       | `call: self.method()`                 |     61 |     48 |       37 |
| mealie       | `call: imported function`             |     53 |     43 |       37 |
| mealie       | `call: module.func()`                 |     40 |     30 |       25 |
| mealie       | `ListComp (unknown elements)`         |     34 |     27 |       24 |
| mealie       | `conditional`                         |     33 |     29 |       18 |
| mealie       | `attr: chained`                       |     31 |     29 |       19 |
| mealie       | `boolop (or)`                         |     28 |     23 |       15 |
| mealie       | `copy: param (annotated)`             |     25 |     19 |        9 |
| mealie       | `binop (unknown operands)`            |     23 |     18 |       15 |
| mealie       | `attr: local.x`                       |     23 |     18 |       16 |
| mealie       | `dict (mixed/unknown elements)`       |     22 |     15 |       12 |
| mealie       | `subscript: other`                    |     22 |     17 |       15 |
| mealie       | `other constant`                      |     21 |      1 |        1 |
| mealie       | `attr: param.x`                       |     20 |     19 |       19 |
| mealie       | `empty list`                          |     19 |      0 |        0 |
| mealie       | `attr: imported.x`                    |     16 |      3 |        3 |
| mealie       | `DictComp (unknown elements)`         |     16 |     11 |        9 |
| mealie       | `await: call: local.method()`         |     16 |     11 |        6 |
| mealie       | `call: builtin enumerate()`           |     12 |      9 |        8 |
| mealie       | `subscript: local[...]`               |     12 |      9 |        8 |
| mealie       | `binop (one side literal)`            |     12 |      5 |        5 |
| mealie       | `call: builtin getattr()`             |     11 |      7 |        5 |
| mealie       | `None literal`                        |     11 |      6 |        6 |
| mealie       | `call: global.method()`               |     10 |      6 |        4 |
| mealie       | `list (mixed/unknown elements)`       |     10 |     10 |        7 |
| mealie       | `empty dict`                          |     10 |      0 |        0 |
| mealie       | `call: other name`                    |     10 |     10 |        6 |
| mealie       | `SetComp (unknown elements)`          |      9 |      8 |        8 |
| mealie       | `call: module function (unannotated)` |      8 |      5 |        4 |
| mealie       | `copy: imported`                      |      8 |      3 |        3 |
| mealie       | `attr: self.x`                        |      8 |      8 |        3 |
| mealie       | `await: call: chained .method()`      |      8 |      6 |        3 |
| mealie       | `call: module function (annotated)`   |      5 |      3 |        3 |
| mealie       | `boolop (and)`                        |      5 |      5 |        5 |
| mealie       | `call: other callee`                  |      5 |      0 |        0 |
| mealie       | `call: builtin zip()`                 |      4 |      3 |        3 |
| mealie       | `await: call: other name`             |      4 |      4 |        1 |
| mealie       | `-`                                   |      4 |      0 |        0 |
| mealie       | `call: capitalised`                   |      3 |      2 |        1 |
| mealie       | `subscript: param[...]`               |      3 |      3 |        3 |
| mealie       | `call: builtin list()`                |      3 |      3 |        3 |
| mealie       | `call: builtin divmod()`              |      3 |      3 |        3 |
| mealie       | `GeneratorExp (unknown elements)`     |      3 |      3 |        3 |
| mealie       | `tuple (mixed/unknown elements)`      |      2 |      2 |        1 |
| mealie       | `copy: param (unannotated)`           |      2 |      2 |        2 |
| mealie       | `compare`                             |      2 |      2 |        2 |
| mealie       | `copy: other`                         |      2 |      2 |        2 |
| mealie       | `call: local name`                    |      2 |      2 |        1 |
| mealie       | `call: other.method()`                |      2 |      2 |        2 |
| mealie       | `await: call: self.method()`          |      2 |      2 |        1 |
| mealie       | `call: builtin reversed()`            |      2 |      2 |        2 |
| mealie       | `call: builtin sorted()`              |      2 |      2 |        2 |
| mealie       | `await: call: module.func()`          |      2 |      0 |        0 |
| mealie       | `attr: global.x`                      |      1 |      0 |        0 |
| mealie       | `call: builtin.method()`              |      1 |      0 |        0 |
| mealie       | `call: builtin frozenset()`           |      1 |      0 |        0 |
| mealie       | `await: call: param name`             |      1 |      1 |        1 |
| mealie       | `call: builtin int()`                 |      1 |      1 |        1 |
| mealie       | `call: param name`                    |      1 |      1 |        0 |
| mealie       | `await: call: other.method()`         |      1 |      1 |        1 |
| mealie       | `copy: global`                        |      1 |      1 |        1 |
| mealie       | `call: module class`                  |      1 |      0 |        0 |
| mealie       | `call: builtin max()`                 |      1 |      1 |        1 |
| mealie       | `call: builtin next()`                |      1 |      1 |        0 |
| mealie       | `call: modclass.method()`             |      1 |      0 |        0 |
| mealie       | `call: cls.method()`                  |      1 |      1 |        1 |
| mealie       | `call: builtin set()`                 |      1 |      0 |        0 |
| mealie       | `attr: modclass.x`                    |      1 |      0 |        0 |

Each package's own tests, as released and after each fix: the failures every fixed run has and no
released run, those gone, and the differences in tests its catalog entry names:

| corpus       | run                                  | same as released | summary                    | new failures | gone | named | skipped anew | skipped no more |
| ------------ | ------------------------------------ | ---------------- | -------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| healthchecks | released (from mega-12-21-2026-1347) |                  | 1,796 ran                  |              |      |       |              |                 |
| healthchecks | fix-certain                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | fix-likely                           | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | fix-unsafe                           | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-basedpyright                   | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-pyrefly                        | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-trace                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-ty                             | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-union                          | True             | 1,796 ran                  |            0 |    0 |     0 |              |                 |
| mealie       | released (from alt-12-19-2026-0937)  |                  | 3,974 passed, 18 skipped   |              |      |       |              |                 |
| mealie       | fix-certain                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | fix-likely                           | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | fix-unsafe                           | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | infer-basedpyright                   | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | infer-pyrefly                        | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | infer-trace                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | infer-ty                             | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| mealie       | infer-union                          | True             | 3,974 passed, 18 skipped   |            0 |    0 |     0 |              |                 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus       | run                | errors | new | gone |                                                   change |
| ------------ | ------------------ | -----: | --: | ---: | -------------------------------------------------------: |
| healthchecks | released           |      1 |     |      |                                                          |
| healthchecks | fix-certain        |      2 |   1 |    0 | 251 files changed, 1865 insertions(+), 1370 deletions(-) |
| healthchecks | fix-likely         |      4 |   3 |    0 | 274 files changed, 2402 insertions(+), 1879 deletions(-) |
| healthchecks | fix-unsafe         |      7 |   6 |    0 | 511 files changed, 4368 insertions(+), 3453 deletions(-) |
| healthchecks | infer-basedpyright |     10 |   9 |    0 | 514 files changed, 4749 insertions(+), 3729 deletions(-) |
| healthchecks | infer-pyrefly      |     10 |   9 |    0 | 515 files changed, 4820 insertions(+), 3771 deletions(-) |
| healthchecks | infer-trace        |      7 |   6 |    0 | 511 files changed, 4368 insertions(+), 3453 deletions(-) |
| healthchecks | infer-ty           |      8 |   7 |    0 | 514 files changed, 4807 insertions(+), 3749 deletions(-) |
| healthchecks | infer-union        |     10 |   9 |    0 | 515 files changed, 4877 insertions(+), 3798 deletions(-) |
| mealie       | released           |      0 |     |      |                                                          |
| mealie       | fix-certain        |      0 |   0 |    0 | 277 files changed, 2208 insertions(+), 1288 deletions(-) |
| mealie       | fix-likely         |      8 |   8 |    0 | 313 files changed, 2816 insertions(+), 1793 deletions(-) |
| mealie       | fix-unsafe         |      9 |   9 |    0 | 317 files changed, 3040 insertions(+), 1945 deletions(-) |
| mealie       | infer-basedpyright |     16 |  16 |    0 | 326 files changed, 3732 insertions(+), 2418 deletions(-) |
| mealie       | infer-pyrefly      |     17 |  17 |    0 | 325 files changed, 3856 insertions(+), 2452 deletions(-) |
| mealie       | infer-trace        |      9 |   9 |    0 | 319 files changed, 3048 insertions(+), 1948 deletions(-) |
| mealie       | infer-ty           |     10 |  10 |    0 | 325 files changed, 3647 insertions(+), 2344 deletions(-) |
| mealie       | infer-union        |     17 |  17 |    0 | 327 files changed, 3906 insertions(+), 2486 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus            | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| ----------------- | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| healthchecks      | check                    |     0.6 |         0.3 |  0.5 |    0.05 |          3 |     0.72 | False |
| healthchecks      | fix-certain              |    26.0 |        34.8 |  1.3 |    0.76 |          3 |     0.92 | False |
| healthchecks      | fix-likely               |    41.9 |        59.5 |  1.4 |    0.99 |          3 |      1.2 | False |
| healthchecks      | fix-unsafe               |    29.8 |        45.4 |  1.5 |    0.85 |          3 |     1.04 | False |
| healthchecks      | infer-basedpyright       |    42.5 |        63.8 |  1.5 |    1.01 |          2 |     2.83 | False |
| healthchecks      | infer-ty                 |    26.1 |        55.8 |  2.1 |    1.01 |          1 |     0.96 | False |
| healthchecks      | infer-pyrefly            |    42.1 |        61.4 |  1.5 |    1.01 |          1 |     1.09 | False |
| healthchecks      | census                   |     9.8 |        13.9 |  1.4 |     0.6 |          3 |     0.72 | False |
| healthchecks      | coverage                 |     2.6 |         3.2 |  1.2 |    0.23 |          2 |     0.29 | False |
| healthchecks      | timing                   |    33.3 |        25.8 |  0.8 |     0.6 |          1 |     0.72 | False |
| healthchecks      | traced                   |    63.3 |        69.4 |  1.1 |    0.89 |          2 |     0.66 | False |
| healthchecks      | tests-released           |    22.1 |        17.5 |  0.8 |    0.18 |          1 |     0.17 | False |
| healthchecks      | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| healthchecks      | infer-union              |    40.4 |        62.9 |  1.6 |    1.03 |          2 |     2.51 | False |
| healthchecks      | tests-infer-union        |    16.4 |        15.7 |  1.0 |    0.14 |          1 |     0.17 | False |
| healthchecks      | tests                    |     0.6 |         0.5 |  0.8 |    0.11 |          1 |     0.21 | False |
| healthchecks      | types-released           |     5.2 |         4.5 |  0.9 |    0.32 |          1 |     0.36 | False |
| healthchecks      | types-fix-certain        |    10.2 |         5.9 |  0.6 |    0.32 |          1 |     0.39 | False |
| healthchecks      | types-fix-likely         |     5.4 |         4.4 |  0.8 |    0.28 |          1 |     0.35 | False |
| healthchecks      | types-fix-unsafe         |     0.8 |         0.4 |  0.5 |    0.04 |          1 |     0.36 | False |
| healthchecks      | types-infer-basedpyright |    16.4 |         6.7 |  0.4 |    0.28 |          1 |      0.4 | False |
| healthchecks      | types-infer-ty           |    10.2 |         6.5 |  0.6 |    0.33 |          1 |     0.35 | False |
| healthchecks      | types-infer-pyrefly      |    13.4 |         5.7 |  0.4 |    0.28 |          1 |     0.35 | False |
| healthchecks      | types-infer-trace        |    11.5 |         6.4 |  0.6 |    0.29 |          1 |     0.04 | False |
| healthchecks      | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mealie            | check                    |     0.8 |         0.3 |  0.4 |    0.04 |          2 |     2.27 | False |
| mealie            | fix-certain              |    59.7 |        61.7 |  1.0 |    2.21 |          1 |     2.75 | False |
| mealie            | fix-likely               |    96.5 |        92.8 |  1.0 |    2.35 |          2 |     2.92 | False |
| mealie            | fix-unsafe               |    47.5 |        76.0 |  1.6 |    2.34 |          2 |     2.91 | False |
| mealie            | infer-basedpyright       |    45.1 |        76.8 |  1.7 |    2.35 |          2 |     2.86 | False |
| mealie            | infer-ty                 |    44.0 |        76.8 |  1.7 |    2.35 |          2 |      2.9 | False |
| mealie            | infer-pyrefly            |    50.5 |        79.1 |  1.6 |    2.35 |          1 |     1.43 | False |
| mealie            | census                   |    16.0 |        23.2 |  1.4 |    1.84 |          2 |     2.27 | False |
| mealie            | coverage                 |     4.6 |         4.1 |  0.9 |    0.23 |          2 |     0.29 | False |
| mealie            | timing                   |    75.3 |        51.2 |  0.7 |     1.8 |          1 |     2.27 | False |
| mealie            | traced                   |    72.0 |       291.3 |  4.0 |    4.34 |          5 |     5.49 | False |
| mealie            | tests-released           |    77.7 |       318.4 |  4.1 |    3.97 |          2 |      9.4 | False |
| mealie            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | infer-union              |    25.2 |        48.1 |  1.9 |    2.36 |          2 |     2.95 | False |
| mealie            | tests-infer-union        |    35.4 |       187.2 |  5.3 |    4.03 |          7 |     4.94 | False |
| mealie            | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          2 |     0.21 | False |
| mealie            | types-released           |     1.6 |         1.5 |  0.9 |     0.2 |          1 |     0.25 | False |
| mealie            | types-fix-certain        |     1.0 |         1.0 |  1.0 |    0.19 |          1 |     0.24 | False |
| mealie            | types-fix-likely         |     1.2 |         1.0 |  0.8 |    0.18 |          1 |     0.22 | False |
| mealie            | types-fix-unsafe         |     0.6 |         0.5 |  0.8 |    0.14 |          1 |     0.17 | False |
| mealie            | types-infer-basedpyright |     3.4 |         2.4 |  0.7 |     0.2 |          1 |     0.25 | False |
| mealie            | types-infer-ty           |     2.6 |         1.9 |  0.7 |    0.17 |          1 |     0.21 | False |
| mealie            | types-infer-pyrefly      |     3.0 |         1.9 |  0.6 |    0.17 |          1 |     0.21 | False |
| mealie            | types-infer-trace        |     1.2 |         1.1 |  0.9 |    0.19 |          1 |     0.24 | False |
| mealie            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| llms-from-scratch | check                    |    10.1 |        16.0 |  1.6 |    0.75 |          2 |     1.06 | False |
| llms-from-scratch | fix-certain              |    23.7 |        38.1 |  1.6 |    0.88 |          2 |     1.21 | False |
| llms-from-scratch | fix-likely               |    26.7 |        47.1 |  1.8 |    0.99 |          2 |     1.24 | False |
| llms-from-scratch | fix-unsafe               |    24.7 |        41.4 |  1.7 |    0.93 |          2 |     1.16 | False |
| llms-from-scratch | infer-basedpyright       |    51.3 |        56.8 |  1.1 |    0.94 |          1 |     0.59 | False |
| llms-from-scratch | infer-ty                 |    36.0 |        51.2 |  1.4 |    0.94 |          1 |     0.59 | False |
| llms-from-scratch | infer-pyrefly            |    64.7 |        60.2 |  0.9 |     1.0 |          1 |     0.62 | False |
| llms-from-scratch | census                   |     4.6 |         2.3 |  0.5 |    0.08 |          2 |     1.06 | False |
| llms-from-scratch | coverage                 |     3.4 |         3.7 |  1.1 |    0.28 |          3 |     0.35 | False |
| llms-from-scratch | timing                   |    25.4 |        29.1 |  1.1 |    0.75 |          1 |     0.94 | False |
| readthedocs       | check                    |    25.0 |        36.9 |  1.5 |    2.08 |          2 |     1.74 | False |
| readthedocs       | fix-certain              |    76.0 |        92.9 |  1.2 |    2.46 |          2 |     1.96 | False |
| readthedocs       | fix-likely               |    68.5 |       125.3 |  1.8 |    3.01 |          3 |     2.36 | False |
| readthedocs       | fix-unsafe               |    94.7 |       136.4 |  1.4 |    2.83 |          2 |     2.15 | False |
| readthedocs       | infer-basedpyright       |   173.5 |       365.5 |  2.1 |    8.68 |          2 |     5.32 | False |
| readthedocs       | infer-ty                 |    95.9 |       167.4 |  1.7 |    4.06 |          1 |     1.52 | False |
| readthedocs       | infer-pyrefly            |   142.4 |       204.5 |  1.4 |    4.39 |          2 |     3.15 | False |
| readthedocs       | census                   |     5.8 |         4.4 |  0.8 |     0.1 |          2 |     1.74 | False |
| readthedocs       | coverage                 |     5.2 |         6.8 |  1.3 |    0.34 |          2 |     0.42 | False |
| readthedocs       | timing                   |    65.7 |        71.9 |  1.1 |    2.09 |          2 |     1.64 | False |
| polar             | check                    |    11.1 |        30.4 |  2.7 |    1.06 |          3 |     1.41 | False |
| polar             | fix-certain              |    26.5 |        72.7 |  2.7 |     1.3 |          3 |     1.62 | False |
| polar             | fix-likely               |    70.7 |       131.2 |  1.9 |    1.78 |          4 |      2.2 | False |
| polar             | fix-unsafe               |    53.7 |       109.4 |  2.0 |    1.57 |          3 |     1.95 | False |
| polar             | infer-basedpyright       |    47.7 |       122.9 |  2.6 |    1.87 |          2 |     2.31 | False |
| polar             | infer-ty                 |    65.1 |       133.7 |  2.1 |    1.88 |          1 |     1.16 | False |
| polar             | infer-pyrefly            |    78.3 |       142.5 |  1.8 |    1.87 |          1 |     1.16 | False |
| polar             | census                   |     7.6 |         6.2 |  0.8 |    0.12 |          3 |     1.41 | False |
| polar             | coverage                 |     8.6 |        13.0 |  1.5 |    0.46 |          3 |     0.57 | False |
| polar             | timing                   |    49.7 |        61.4 |  1.2 |    1.06 |          2 |     1.31 | False |
| handson-ml3       | check                    |     2.3 |         5.6 |  2.4 |    0.41 |          2 |     0.66 | False |
| handson-ml3       | fix-certain              |    14.8 |        20.3 |  1.4 |    0.84 |          3 |      1.1 | False |
| handson-ml3       | fix-likely               |    14.4 |        24.2 |  1.7 |    0.82 |          3 |     1.04 | False |
| handson-ml3       | fix-unsafe               |     9.6 |        19.3 |  2.0 |    0.84 |          4 |      1.1 | False |
| handson-ml3       | infer-basedpyright       |    11.2 |        23.2 |  2.1 |    0.76 |          2 |     1.05 | False |
| handson-ml3       | infer-ty                 |    12.0 |        24.4 |  2.0 |    0.84 |          1 |     0.53 | False |
| handson-ml3       | infer-pyrefly            |    26.5 |        26.0 |  1.0 |    0.82 |          2 |     0.72 | False |
| handson-ml3       | census                   |     2.0 |         1.0 |  0.5 |    0.08 |          2 |     0.66 | False |
| handson-ml3       | coverage                 |     2.8 |         3.5 |  1.2 |    0.44 |          2 |     0.62 | False |
| handson-ml3       | timing                   |    16.4 |        11.6 |  0.7 |    0.53 |          2 |     0.61 | False |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus       | released                 | traced                   | same failures |
| ------------ | ------------------------ | ------------------------ | ------------- |
| healthchecks | 1,796 ran                | 1,796 ran                | True          |
| mealie       | 3,974 passed, 18 skipped | 3,974 passed, 18 skipped | True          |

- healthchecks, alt+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- healthchecks, alt+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- healthchecks, alt+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- healthchecks, alt+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- healthchecks, alt+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- healthchecks, alt+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mealie, alt+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- mealie, alt+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mealie, alt+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, alt+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, alt+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, alt+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- llms-from-scratch, alt+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from
  the store, so its seconds measure less of the checker
- llms-from-scratch, alt+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- llms-from-scratch, alt+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- readthedocs, alt+dev, infer-basedpyright: held 8.68 GB beside other steps
- polar, alt+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- polar, alt+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- polar, alt+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- handson-ml3, alt+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- handson-ml3, alt+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- handson-ml3, alt+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
