# Alt corpora

The run `alt` (`python -m tests.corpus`) on alt: constricter 0.4.7.dev1+gfa6079225.d20261118
(`9e8cf79f4809`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 6 minutes. Timings don't compare across machines, nor their seconds across runs, taken
beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus            | Version      | constricter | Files |       `LVA001` |     `LVA002` |       `LVA004` |   `LVA005` |  `LVA006` | `LVA009` | `LVA011` |  Total |
| ----------------- | ------------ | ----------- | ----: | -------------: | -----------: | -------------: | ---------: | --------: | -------: | -------: | -----: |
| healthchecks      | 5.1          | alt+dev     |   662 |          4,390 |          196 |          1,064 |          7 |         1 |        0 |        0 |  5,658 |
| mealie            | 3.33.0       | alt+dev     |   490 |          2,722 |          530 |            775 |         58 |         5 |        0 |        0 |  4,090 |
| llms-from-scratch | 5c086406c49b | alt+dev     |   223 |          6,958 |          911 |          2,040 |          0 |         0 |        0 |        0 |  9,909 |
| readthedocs       | 2026.12.15   | alt+dev     |   985 |          9,215 |          670 |          4,251 |          3 |         0 |        9 |        0 | 14,148 |
| polar             | ed009e8e55a9 | alt+dev     | 1,231 |         12,730 |        1,400 |          2,409 |        263 |        54 |        0 |        5 | 16,861 |
| handson-ml3       | ef1c9f5ab110 | alt+dev     |    29 |            373 |          121 |          1,458 |          0 |         0 |        0 |        0 |  1,952 |
| **Total**         |              | alt+dev     | 3,620 | 36,388 (69.2%) | 3,828 (7.3%) | 11,997 (22.8%) | 331 (0.6%) | 60 (0.1%) | 9 (0.0%) | 5 (0.0%) | 52,618 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus            | constricter |  `relaxed` |       `strict` |  `constrict` | `suffocate` |          Fixed |       Likely |       Guessed | Broken | Left | Left, likely |
| ----------------- | ----------- | ---------: | -------------: | -----------: | ----------: | -------------: | -----------: | ------------: | -----: | ---: | -----------: |
| healthchecks      | alt+dev     |  0 / 5,650 |    5,454 / 204 |    5,650 / 8 |   5,658 / 0 |  1,530 (27.0%) |   530 (9.4%) | 1,210 (21.4%) |      0 |    0 |            0 |
| mealie            | alt+dev     |  0 / 4,027 |    3,497 / 593 |   4,027 / 63 |   4,090 / 0 |  1,727 (42.2%) |  530 (13.0%) |   706 (17.3%) |      0 |    0 |            0 |
| llms-from-scratch | alt+dev     |  0 / 9,909 |    8,998 / 911 |    9,909 / 0 |   9,909 / 0 |  1,992 (20.1%) |   727 (7.3%) |    835 (8.4%) |      0 |    0 |            0 |
| readthedocs       | alt+dev     | 0 / 14,145 |   13,466 / 682 |   14,145 / 3 |  14,148 / 0 |  1,593 (11.3%) |   716 (5.1%) | 1,882 (13.3%) |      0 |    0 |            0 |
| polar             | alt+dev     | 0 / 16,539 | 15,139 / 1,722 | 16,539 / 322 |  16,861 / 0 |  5,500 (32.6%) |   810 (4.8%) |  1,315 (7.8%) |      0 |    0 |            0 |
| handson-ml3       | alt+dev     |  0 / 1,952 |    1,831 / 121 |    1,952 / 0 |   1,952 / 0 |    284 (14.5%) |  288 (14.8%) |   294 (15.1%) |      0 |    0 |            0 |
| **Total**         | alt+dev     | 0 / 52,222 | 48,385 / 4,233 | 52,222 / 396 |  52,618 / 0 | 12,626 (24.0%) | 3,601 (6.8%) | 6,242 (11.9%) |      0 |    0 |            0 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus            | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| ----------------- | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| healthchecks      | alt+dev     |              3.7% |         29.8% |            38.8% |                  50.4% | +26.1 pts, 27.1% of untyped | +46.7 pts, 48.5% of untyped |
| mealie            | alt+dev     |             36.9% |         63.9% |            72.2% |                  75.0% | +27.1 pts, 42.9% of untyped | +38.1 pts, 60.4% of untyped |
| llms-from-scratch | alt+dev     |              0.1% |         20.2% |            27.5% |                  28.6% | +20.1 pts, 20.1% of untyped | +28.5 pts, 28.5% of untyped |
| readthedocs       | alt+dev     |              0.9% |         12.0% |            17.0% |                  25.2% | +11.2 pts, 11.3% of untyped | +24.3 pts, 24.6% of untyped |
| polar             | alt+dev     |             34.8% |         56.5% |            59.7% |                  61.6% | +21.7 pts, 33.3% of untyped | +26.9 pts, 41.2% of untyped |
| handson-ml3       | alt+dev     |              0.0% |         14.5% |            29.3% |                  29.6% | +14.5 pts, 14.5% of untyped | +29.6 pts, 29.6% of untyped |
| **Total**         | alt+dev     |             18.1% |         37.9% |            43.5% |                  47.7% | +19.8 pts, 24.2% of untyped | +29.6 pts, 36.1% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus            | fix                |  fixed | certain | likely | guess | broken | left |  typed | bindings | seconds |
| ----------------- | ------------------ | -----: | ------: | -----: | ----: | -----: | ---: | -----: | -------: | ------: |
| healthchecks      | certain            |  1,530 |   1,530 |        |       |      0 |    0 |  1,750 |    5,870 |     5.3 |
| healthchecks      | likely             |  2,060 |   1,534 |    526 |       |      0 |    0 |  2,280 |    5,870 |    13.2 |
| healthchecks      | unsafe             |  2,740 |   1,530 |    526 |   684 |      0 |    0 |  2,960 |    5,870 |     8.6 |
| healthchecks      | infer-basedpyright |  3,097 |   1,540 |    542 | 1,015 |      0 |    0 |  3,317 |    5,870 |    28.8 |
| healthchecks      | infer-ty           |  3,133 |   1,539 |    537 | 1,057 |      0 |    0 |  3,353 |    5,870 |    30.7 |
| healthchecks      | infer-pyrefly      |  3,162 |   1,531 |    543 | 1,088 |      0 |    0 |  3,382 |    5,870 |    31.0 |
| mealie            | certain            |  1,727 |   1,727 |        |       |      0 |    0 |  4,078 |    6,379 |    33.6 |
| mealie            | likely             |  2,257 |   1,755 |    502 |       |      0 |    0 |  4,608 |    6,379 |    49.9 |
| mealie            | unsafe             |  2,433 |   1,731 |    502 |   200 |      0 |    0 |  4,784 |    6,379 |    36.5 |
| mealie            | infer-basedpyright |  2,938 |   1,729 |    506 |   703 |      0 |    0 |  5,289 |    6,379 |    56.3 |
| mealie            | infer-ty           |  2,916 |   1,728 |    511 |   677 |      0 |    0 |  5,267 |    6,379 |    55.3 |
| mealie            | infer-pyrefly      |  3,045 |   1,728 |    508 |   809 |      0 |    0 |  5,396 |    6,379 |    55.8 |
| mealie            | infer-trace        |  2,437 |   1,731 |    502 |   204 |      0 |    0 |  4,788 |    6,379 |    15.3 |
| llms-from-scratch | certain            |  1,992 |   1,992 |        |       |      0 |    0 |  2,001 |    9,918 |    15.8 |
| llms-from-scratch | likely             |  2,719 |   2,004 |    715 |       |      0 |    0 |  2,728 |    9,918 |    28.1 |
| llms-from-scratch | unsafe             |  2,827 |   1,992 |    715 |   120 |      0 |    0 |  2,836 |    9,918 |    19.7 |
| llms-from-scratch | infer-basedpyright |  2,864 |   1,992 |    715 |   157 |      0 |    0 |  2,873 |    9,918 |    16.9 |
| llms-from-scratch | infer-ty           |  2,865 |   1,992 |    716 |   157 |      0 |    0 |  2,874 |    9,918 |    17.9 |
| llms-from-scratch | infer-pyrefly      |  2,969 |   1,992 |    717 |   260 |      0 |    0 |  2,978 |    9,918 |    32.1 |
| readthedocs       | certain            |  1,593 |   1,593 |        |       |      0 |    0 |  1,717 |   14,273 |    16.2 |
| readthedocs       | likely             |  2,309 |   1,605 |    704 |       |      0 |    0 |  2,433 |   14,273 |    27.3 |
| readthedocs       | unsafe             |  3,475 |   1,593 |    703 | 1,179 |      0 |    0 |  3,599 |   14,273 |    23.4 |
| readthedocs       | infer-basedpyright |  3,768 |   1,596 |    705 | 1,467 |      0 |    0 |  3,892 |   14,273 |    84.7 |
| readthedocs       | infer-ty           |  3,587 |   1,593 |    702 | 1,292 |      0 |    0 |  3,711 |   14,273 |    60.3 |
| readthedocs       | infer-pyrefly      |  3,812 |   1,593 |    709 | 1,510 |      0 |    0 |  3,936 |   14,273 |    38.0 |
| polar             | certain            |  5,500 |   5,500 |        |       |      0 |    0 | 14,312 |   25,351 |    15.2 |
| polar             | likely             |  6,310 |   5,578 |    732 |       |      0 |    0 | 15,122 |   25,351 |    18.9 |
| polar             | unsafe             |  6,815 |   5,500 |    732 |   583 |      0 |    0 | 15,627 |   25,351 |    18.9 |
| polar             | infer-basedpyright | 10,199 |   5,508 |    777 | 3,914 |      0 |    0 | 19,011 |   25,351 |    51.7 |
| polar             | infer-ty           | 10,513 |   5,504 |    771 | 4,238 |      0 |    0 | 19,325 |   25,351 |    53.2 |
| polar             | infer-pyrefly      | 10,670 |   5,503 |    780 | 4,387 |      0 |    0 | 19,482 |   25,351 |    57.9 |
| handson-ml3       | certain            |    284 |     284 |        |       |      0 |    0 |    284 |    1,952 |     2.9 |
| handson-ml3       | likely             |    572 |     286 |    286 |       |      0 |    0 |    572 |    1,952 |     6.8 |
| handson-ml3       | unsafe             |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     2.6 |
| handson-ml3       | infer-basedpyright |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     6.8 |
| handson-ml3       | infer-ty           |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     6.0 |
| handson-ml3       | infer-pyrefly      |    578 |     284 |    286 |     8 |      0 |    0 |    578 |    1,952 |     4.2 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               | fixed | certain | likely | guess |
| ------------------ | ------------------------ | ----: | ------: | -----: | ----: |
| certain            | literal                  | 2,577 |   2,577 |        |       |
| certain            | call                     | 1,458 |   1,458 |        |       |
| certain            | stdlib                   |   957 |     957 |        |       |
| certain            | container+literal        |   843 |     843 |        |       |
| certain            | method                   |   711 |     711 |        |       |
| certain            | copy+loop                |   578 |     578 |        |       |
| certain            | alias                    |   469 |     469 |        |       |
| certain            | loop                     |   439 |     439 |        |       |
| certain            | builtin                  |   379 |     379 |        |       |
| certain            | await+method             |   322 |     322 |        |       |
| certain            | await                    |   220 |     220 |        |       |
| certain            | copy+loop+stdlib         |   201 |     201 |        |       |
| likely             | literal                  | 2,579 |   2,579 |        |       |
| likely             | constructor              | 2,357 |       4 |  2,353 |       |
| likely             | call                     | 1,468 |   1,462 |      6 |       |
| likely             | stdlib                   |   957 |     957 |        |       |
| likely             | container+literal        |   843 |     843 |        |       |
| likely             | method                   |   785 |     711 |     74 |       |
| likely             | copy+loop                |   590 |     590 |        |       |
| likely             | alias                    |   469 |     469 |        |       |
| likely             | loop                     |   439 |     439 |        |       |
| likely             | builtin                  |   379 |     379 |        |       |
| likely             | await+method             |   371 |     371 |        |       |
| likely             | attribute                |   247 |     184 |     63 |       |
| unsafe             | literal                  | 2,579 |   2,577 |        |     2 |
| unsafe             | constructor              | 2,357 |       4 |  2,353 |       |
| unsafe             | call                     | 1,468 |   1,462 |      6 |       |
| unsafe             | stdlib                   |   991 |     957 |        |    34 |
| unsafe             | container+literal        |   843 |     843 |        |       |
| unsafe             | method                   |   785 |     711 |     74 |       |
| unsafe             | copy+loop                |   621 |     578 |        |    43 |
| unsafe             | container+literal+member |   604 |         |        |   604 |
| unsafe             | literal+member           |   504 |         |        |   504 |
| unsafe             | alias                    |   469 |     469 |        |       |
| unsafe             | framework                |   443 |       4 |        |   439 |
| unsafe             | loop                     |   439 |     439 |        |       |
| infer-basedpyright | checker                  | 3,631 |         |        | 3,631 |
| infer-basedpyright | literal                  | 2,579 |   2,577 |        |     2 |
| infer-basedpyright | constructor              | 2,356 |       4 |  2,352 |       |
| infer-basedpyright | call                     | 1,470 |   1,458 |     12 |       |
| infer-basedpyright | stdlib                   |   988 |     955 |        |    33 |
| infer-basedpyright | container+literal        |   843 |     843 |        |       |
| infer-basedpyright | method                   |   834 |     715 |    119 |       |
| infer-basedpyright | await+method             |   757 |     323 |        |   434 |
| infer-basedpyright | copy+loop                |   680 |     578 |        |   102 |
| infer-basedpyright | container+literal+member |   604 |         |        |   604 |
| infer-basedpyright | literal+member           |   504 |         |        |   504 |
| infer-basedpyright | alias                    |   469 |     469 |        |       |
| infer-ty           | checker                  | 3,773 |         |        | 3,773 |
| infer-ty           | literal                  | 2,579 |   2,577 |        |     2 |
| infer-ty           | constructor              | 2,356 |       4 |  2,352 |       |
| infer-ty           | call                     | 1,469 |   1,458 |     11 |       |
| infer-ty           | stdlib                   |   987 |     955 |        |    32 |
| infer-ty           | container+literal        |   843 |     843 |        |       |
| infer-ty           | method                   |   829 |     715 |    114 |       |
| infer-ty           | await+method             |   757 |     323 |        |   434 |
| infer-ty           | copy+loop                |   702 |     578 |        |   124 |
| infer-ty           | container+literal+member |   604 |         |        |   604 |
| infer-ty           | literal+member           |   504 |         |        |   504 |
| infer-ty           | alias                    |   469 |     469 |        |       |
| infer-pyrefly      | checker                  | 4,328 |         |        | 4,328 |
| infer-pyrefly      | literal                  | 2,579 |   2,577 |        |     2 |
| infer-pyrefly      | constructor              | 2,356 |       4 |  2,352 |       |
| infer-pyrefly      | call                     | 1,470 |   1,458 |     12 |       |
| infer-pyrefly      | stdlib                   |   989 |     955 |        |    34 |
| infer-pyrefly      | container+literal        |   843 |     843 |        |       |
| infer-pyrefly      | method                   |   832 |     711 |    121 |       |
| infer-pyrefly      | await+method             |   757 |     323 |        |   434 |
| infer-pyrefly      | copy+loop                |   707 |     578 |        |   129 |
| infer-pyrefly      | container+literal+member |   604 |         |        |   604 |
| infer-pyrefly      | literal+member           |   504 |         |        |   504 |
| infer-pyrefly      | alias                    |   469 |     469 |        |       |
| infer-trace        | literal                  |   407 |     407 |        |       |
| infer-trace        | constructor              |   311 |         |    311 |       |
| infer-trace        | call                     |   265 |     262 |      3 |       |
| infer-trace        | stdlib                   |   165 |     159 |        |     6 |
| infer-trace        | method                   |   157 |     129 |     28 |       |
| infer-trace        | copy+loop                |   151 |     144 |        |     7 |
| infer-trace        | final+literal            |    51 |         |        |    51 |
| infer-trace        | attribute+method         |    45 |      27 |     18 |       |
| infer-trace        | constructor+returned     |    39 |         |     39 |       |
| infer-trace        | loop                     |    37 |      37 |        |       |
| infer-trace        | builtin                  |    34 |      34 |        |       |
| infer-trace        | container+literal        |    32 |      32 |        |       |
| infer-union        | agreed+checker           |   804 |         |        |   804 |
| infer-union        | constructor              |   661 |         |    661 |       |
| infer-union        | literal                  |   618 |     618 |        |       |
| infer-union        | call                     |   536 |     526 |     10 |       |
| infer-union        | method                   |   401 |     332 |     69 |       |
| infer-union        | framework                |   329 |       4 |        |   325 |
| infer-union        | stdlib                   |   322 |     314 |        |     8 |
| infer-union        | container+literal        |   279 |     279 |        |       |
| infer-union        | copy+loop                |   221 |     180 |        |    41 |
| infer-union        | container+literal+member |   193 |         |        |   193 |
| infer-union        | checker                  |   140 |         |        |   140 |
| infer-union        | literal+member           |    80 |         |        |    80 |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus            | untyped | guessed | unfixed | unparsed |
| ----------------- | ------: | ------: | ------: | -------: |
| healthchecks      |   5,650 |   1,210 |   2,910 |        0 |
| mealie            |   4,027 |     702 |   1,599 |        0 |
| llms-from-scratch |   9,909 |     835 |   7,082 |        0 |
| readthedocs       |  14,136 |   1,882 |  10,661 |        0 |
| polar             |  16,539 |   1,315 |   9,724 |        0 |
| handson-ml3       |   1,952 |     294 |   1,374 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus            | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| ----------------- | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| healthchecks      |    4 |        20.7 |       9.9 |    1 |                        66.7 |      72.1 | hyperfine |                yes |
| mealie            |    4 |       36.13 |     22.94 |    1 |                       148.3 |     172.0 | hyperfine |                yes |
| llms-from-scratch |    4 |       24.46 |     18.87 |    1 |                       120.8 |     129.0 | hyperfine |                yes |
| readthedocs       |    4 |       30.43 |     13.22 |    1 |                       188.3 |     189.0 | hyperfine |                yes |
| polar             |    4 |       36.03 |     12.22 |    1 |                       225.7 |     238.8 | hyperfine |                yes |
| handson-ml3       |    4 |        5.61 |      3.43 |    1 |                        46.8 |      47.9 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus | tier                |  told |  held | differed | resting on the trace |                   tests | seconds | untraced |
| ------ | ------------------- | ----: | ----: | -------: | -------------------: | ----------------------: | ------: | -------: |
| mealie |                     |       |       |          |                    4 | 3974 passed, 18 skipped |    63.7 |     77.5 |
| mealie | certain             | 1,131 | 1,122 |        9 |                      |                         |         |          |
| mealie | likely              |   336 |   332 |        4 |                      |                         |         |          |
| mealie | guess               |   112 |   112 |        0 |                      |                         |         |          |
| mealie | infer-union certain | 1,129 | 1,120 |        9 |                      |                         |         |          |
| mealie | infer-union likely  |   339 |   335 |        4 |                      |                         |         |          |
| mealie | infer-union guess   |   662 |   615 |       47 |                      |                         |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus | shape                                 | no fix | traced | one type |
| ------ | ------------------------------------- | -----: | -----: | -------: |
| mealie | `call: chained .method()`             |    387 |    345 |      298 |
| mealie | `call: imported class`                |    116 |      5 |        4 |
| mealie | `call: local.method()`                |    101 |     73 |       55 |
| mealie | `call: imported.attr()`               |     92 |     60 |       57 |
| mealie | `copy: local`                         |     92 |     83 |       79 |
| mealie | `call: param.method()`                |     92 |     85 |       66 |
| mealie | `call: self.method()`                 |     61 |     48 |       37 |
| mealie | `call: imported function`             |     53 |     43 |       37 |
| mealie | `call: module.func()`                 |     40 |     30 |       25 |
| mealie | `ListComp (unknown elements)`         |     34 |     27 |       24 |
| mealie | `conditional`                         |     33 |     30 |       18 |
| mealie | `attr: chained`                       |     31 |     29 |       19 |
| mealie | `boolop (or)`                         |     28 |     23 |       15 |
| mealie | `copy: param (annotated)`             |     25 |     19 |       10 |
| mealie | `binop (unknown operands)`            |     23 |     18 |       15 |
| mealie | `attr: local.x`                       |     23 |     18 |       15 |
| mealie | `dict (mixed/unknown elements)`       |     22 |     15 |       12 |
| mealie | `subscript: other`                    |     22 |     17 |       15 |
| mealie | `other constant`                      |     21 |      1 |        1 |
| mealie | `attr: param.x`                       |     20 |     19 |       19 |
| mealie | `empty list`                          |     19 |      0 |        0 |
| mealie | `attr: imported.x`                    |     16 |      3 |        3 |
| mealie | `DictComp (unknown elements)`         |     16 |     11 |        9 |
| mealie | `await: call: local.method()`         |     16 |     11 |        6 |
| mealie | `call: builtin enumerate()`           |     12 |      9 |        8 |
| mealie | `subscript: local[...]`               |     12 |      9 |        8 |
| mealie | `binop (one side literal)`            |     12 |      5 |        5 |
| mealie | `call: builtin getattr()`             |     11 |      7 |        5 |
| mealie | `None literal`                        |     11 |      6 |        6 |
| mealie | `call: global.method()`               |     10 |      6 |        4 |
| mealie | `list (mixed/unknown elements)`       |     10 |     10 |        7 |
| mealie | `empty dict`                          |     10 |      0 |        0 |
| mealie | `call: other name`                    |     10 |     10 |        6 |
| mealie | `SetComp (unknown elements)`          |      9 |      8 |        8 |
| mealie | `call: module function (unannotated)` |      8 |      5 |        4 |
| mealie | `copy: imported`                      |      8 |      3 |        3 |
| mealie | `attr: self.x`                        |      8 |      8 |        3 |
| mealie | `await: call: chained .method()`      |      8 |      6 |        2 |
| mealie | `call: module function (annotated)`   |      5 |      3 |        3 |
| mealie | `boolop (and)`                        |      5 |      5 |        5 |
| mealie | `call: other callee`                  |      5 |      0 |        0 |
| mealie | `call: builtin zip()`                 |      4 |      3 |        3 |
| mealie | `await: call: other name`             |      4 |      4 |        1 |
| mealie | `-`                                   |      4 |      0 |        0 |
| mealie | `call: capitalised`                   |      3 |      2 |        1 |
| mealie | `subscript: param[...]`               |      3 |      3 |        3 |
| mealie | `call: builtin list()`                |      3 |      3 |        3 |
| mealie | `call: builtin divmod()`              |      3 |      3 |        3 |
| mealie | `GeneratorExp (unknown elements)`     |      3 |      3 |        3 |
| mealie | `tuple (mixed/unknown elements)`      |      2 |      2 |        1 |
| mealie | `copy: param (unannotated)`           |      2 |      2 |        2 |
| mealie | `compare`                             |      2 |      2 |        2 |
| mealie | `copy: other`                         |      2 |      2 |        2 |
| mealie | `call: local name`                    |      2 |      2 |        1 |
| mealie | `call: other.method()`                |      2 |      2 |        2 |
| mealie | `await: call: self.method()`          |      2 |      2 |        1 |
| mealie | `call: builtin reversed()`            |      2 |      2 |        2 |
| mealie | `call: builtin sorted()`              |      2 |      2 |        2 |
| mealie | `await: call: module.func()`          |      2 |      0 |        0 |
| mealie | `attr: global.x`                      |      1 |      0 |        0 |
| mealie | `call: builtin.method()`              |      1 |      0 |        0 |
| mealie | `call: builtin frozenset()`           |      1 |      0 |        0 |
| mealie | `await: call: param name`             |      1 |      1 |        1 |
| mealie | `call: builtin int()`                 |      1 |      1 |        1 |
| mealie | `call: param name`                    |      1 |      1 |        0 |
| mealie | `await: call: other.method()`         |      1 |      1 |        1 |
| mealie | `copy: global`                        |      1 |      1 |        1 |
| mealie | `call: module class`                  |      1 |      0 |        0 |
| mealie | `call: builtin max()`                 |      1 |      1 |        1 |
| mealie | `call: builtin next()`                |      1 |      1 |        0 |
| mealie | `call: modclass.method()`             |      1 |      0 |        0 |
| mealie | `call: cls.method()`                  |      1 |      1 |        1 |
| mealie | `call: builtin set()`                 |      1 |      0 |        0 |
| mealie | `attr: modclass.x`                    |      1 |      0 |        0 |

Each package's own tests, as released and after each fix: the failures every fixed run has and no
released run, those gone, and the differences in tests its catalog entry names:

| corpus       | run                                 | same as released | summary                    | new failures | gone | named | skipped anew | skipped no more |
| ------------ | ----------------------------------- | ---------------- | -------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| healthchecks | released                            |                  | 1,796 ran                  |              |      |       |              |                 |
| healthchecks | fix-certain                         | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | fix-likely                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | fix-unsafe                          | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-basedpyright                  | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-pyrefly                       | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-ty                            | True             | as infer-union's (implied) |            0 |    0 |     0 |              |                 |
| healthchecks | infer-union                         | True             | 1,796 ran                  |            0 |    0 |     0 |              |                 |
| mealie       | released (from alt-12-19-2026-0937) |                  | 3,974 passed, 18 skipped   |              |      |       |              |                 |
| mealie       | fix-certain                         | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | fix-likely                          | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | fix-unsafe                          | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | infer-basedpyright                  | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | infer-pyrefly                       | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | infer-trace                         | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | infer-ty                            | True             | as infer-union's (implied) |            0 |    0 |     0 |            0 |               0 |
| mealie       | infer-union                         | True             | 3,974 passed, 18 skipped   |            0 |    0 |     0 |            0 |               0 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus       | run                | errors | new | gone |                                                   change |
| ------------ | ------------------ | -----: | --: | ---: | -------------------------------------------------------: |
| healthchecks | released           |      1 |     |      |                                                          |
| healthchecks | fix-certain        |      2 |   1 |    0 | 247 files changed, 1765 insertions(+), 1303 deletions(-) |
| healthchecks | fix-likely         |      4 |   3 |    0 | 272 files changed, 2302 insertions(+), 1812 deletions(-) |
| healthchecks | fix-unsafe         |      7 |   6 |    0 | 484 files changed, 2993 insertions(+), 2486 deletions(-) |
| healthchecks | infer-basedpyright |     10 |   9 |    0 | 488 files changed, 3474 insertions(+), 2818 deletions(-) |
| healthchecks | infer-pyrefly      |     10 |   9 |    0 | 489 files changed, 3545 insertions(+), 2860 deletions(-) |
| healthchecks | infer-ty           |      8 |   7 |    0 | 488 files changed, 3538 insertions(+), 2838 deletions(-) |
| healthchecks | infer-union        |     10 |   9 |    0 | 489 files changed, 3608 insertions(+), 2887 deletions(-) |
| mealie       | released           |      0 |     |      |                                                          |
| mealie       | fix-certain        |      0 |   0 |    0 | 277 files changed, 2204 insertions(+), 1284 deletions(-) |
| mealie       | fix-likely         |      8 |   8 |    0 | 313 files changed, 2812 insertions(+), 1789 deletions(-) |
| mealie       | fix-unsafe         |      9 |   9 |    0 | 317 files changed, 3035 insertions(+), 1940 deletions(-) |
| mealie       | infer-basedpyright |     16 |  16 |    0 | 326 files changed, 3732 insertions(+), 2418 deletions(-) |
| mealie       | infer-pyrefly      |     17 |  17 |    0 | 325 files changed, 3856 insertions(+), 2452 deletions(-) |
| mealie       | infer-trace        |      9 |   9 |    0 | 319 files changed, 3043 insertions(+), 1943 deletions(-) |
| mealie       | infer-ty           |     10 |  10 |    0 | 325 files changed, 3647 insertions(+), 2344 deletions(-) |
| mealie       | infer-union        |     17 |  17 |    0 | 327 files changed, 3906 insertions(+), 2486 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus            | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| ----------------- | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| healthchecks      | check                    |     0.4 |         0.2 |  0.5 |    0.05 |          3 |     0.72 | False |
| healthchecks      | fix-certain              |    12.2 |        26.7 |  2.2 |    0.74 |          2 |     0.92 | False |
| healthchecks      | fix-likely               |    17.6 |        45.1 |  2.6 |    0.96 |          3 |      1.2 | False |
| healthchecks      | fix-unsafe               |    14.2 |        35.0 |  2.5 |    0.83 |          3 |     1.04 | False |
| healthchecks      | infer-basedpyright       |    36.1 |        97.6 |  2.7 |     3.4 |          2 |     1.24 | False |
| healthchecks      | infer-ty                 |    39.9 |        65.0 |  1.6 |    1.53 |          1 |     0.41 | False |
| healthchecks      | infer-pyrefly            |    41.0 |        65.6 |  1.6 |    1.74 |          2 |     1.24 | False |
| healthchecks      | census                   |     4.4 |         9.0 |  2.0 |    0.58 |          3 |     0.72 | False |
| healthchecks      | coverage                 |     2.0 |         3.1 |  1.6 |    0.23 |          2 |     0.29 | False |
| healthchecks      | timing                   |    31.3 |        22.7 |  0.7 |    0.58 |          2 |     0.72 | False |
| healthchecks      | tests-released           |    19.4 |        16.4 |  0.8 |    0.14 |          1 |     0.17 | False |
| healthchecks      | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| healthchecks      | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| healthchecks      | infer-union              |    75.9 |       157.4 |  2.1 |    3.01 |          1 |     0.62 | False |
| healthchecks      | tests-infer-union        |    24.2 |        20.6 |  0.9 |    0.14 |          1 |     0.17 | False |
| healthchecks      | tests                    |     5.8 |         5.0 |  0.9 |    0.17 |          1 |     0.21 | False |
| healthchecks      | types-released           |     5.8 |         4.6 |  0.8 |    0.29 |          1 |     0.36 | False |
| healthchecks      | types-fix-certain        |     5.6 |         4.6 |  0.8 |    0.31 |          1 |     0.37 | False |
| healthchecks      | types-fix-likely         |     6.0 |         5.4 |  0.9 |    0.28 |          1 |     0.35 | False |
| healthchecks      | types-fix-unsafe         |     5.6 |         4.6 |  0.8 |    0.29 |          1 |     0.37 | False |
| healthchecks      | types-infer-basedpyright |     9.0 |         5.6 |  0.6 |    0.32 |          1 |     0.35 | False |
| healthchecks      | types-infer-ty           |    10.4 |         5.0 |  0.5 |    0.28 |          1 |     0.41 | False |
| healthchecks      | types-infer-pyrefly      |    11.2 |         5.4 |  0.5 |    0.28 |          1 |     0.35 | False |
| healthchecks      | types-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| healthchecks      | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mealie            | check                    |     0.8 |         0.3 |  0.4 |    0.04 |          2 |     2.26 | False |
| mealie            | fix-certain              |    64.1 |        62.2 |  1.0 |     2.2 |          2 |     2.74 | False |
| mealie            | fix-likely               |    70.7 |        87.1 |  1.2 |    2.34 |          2 |     2.91 | False |
| mealie            | fix-unsafe               |    53.9 |        79.9 |  1.5 |    2.33 |          2 |      2.9 | False |
| mealie            | infer-basedpyright       |    73.9 |        96.4 |  1.3 |    2.29 |          2 |     2.91 | False |
| mealie            | infer-ty                 |    74.1 |        96.8 |  1.3 |    2.32 |          2 |     2.91 | False |
| mealie            | infer-pyrefly            |    71.9 |        96.7 |  1.3 |    2.29 |          2 |     2.91 | False |
| mealie            | census                   |    17.2 |        23.7 |  1.4 |    1.82 |          2 |     2.26 | False |
| mealie            | coverage                 |     2.2 |         3.2 |  1.5 |    0.23 |          1 |     0.29 | False |
| mealie            | timing                   |    59.7 |        47.0 |  0.8 |    1.82 |          2 |     2.27 | False |
| mealie            | traced                   |    87.5 |       336.8 |  3.8 |    4.39 |          6 |      5.4 | False |
| mealie            | tests-released           |    77.7 |       318.4 |  4.1 |    3.97 |          2 |      9.4 | False |
| mealie            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie            | infer-union              |    25.3 |        48.0 |  1.9 |    2.36 |          2 |     2.92 | False |
| mealie            | tests-infer-union        |    37.2 |       198.5 |  5.3 |    3.95 |          7 |     4.95 | False |
| mealie            | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          2 |     0.21 | False |
| mealie            | types-released           |     2.2 |         2.0 |  0.9 |     0.2 |          1 |     0.25 | False |
| mealie            | types-fix-certain        |     1.2 |         1.0 |  0.8 |    0.19 |          1 |     0.24 | False |
| mealie            | types-fix-likely         |     1.2 |         1.0 |  0.8 |    0.18 |          1 |     0.22 | False |
| mealie            | types-fix-unsafe         |     0.6 |         0.5 |  0.8 |    0.14 |          1 |     0.17 | False |
| mealie            | types-infer-basedpyright |     3.6 |         2.5 |  0.7 |     0.2 |          1 |     0.21 | False |
| mealie            | types-infer-ty           |     3.4 |         2.1 |  0.6 |    0.17 |          1 |     0.21 | False |
| mealie            | types-infer-pyrefly      |     3.2 |         2.1 |  0.7 |    0.17 |          1 |     0.25 | False |
| mealie            | types-infer-trace        |     1.2 |         1.1 |  0.9 |    0.19 |          1 |     0.22 | False |
| mealie            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| llms-from-scratch | check                    |    14.8 |        18.4 |  1.2 |    0.85 |          2 |     0.92 | False |
| llms-from-scratch | fix-certain              |    27.4 |        40.0 |  1.5 |    0.97 |          2 |     1.09 | False |
| llms-from-scratch | fix-likely               |    49.3 |        54.1 |  1.1 |    0.99 |          2 |     1.24 | False |
| llms-from-scratch | fix-unsafe               |    42.1 |        48.3 |  1.1 |    0.93 |          2 |     1.15 | False |
| llms-from-scratch | infer-basedpyright       |    30.3 |        50.2 |  1.7 |    0.94 |          1 |     0.59 | False |
| llms-from-scratch | infer-ty                 |    33.7 |        49.3 |  1.5 |    0.94 |          1 |     0.59 | False |
| llms-from-scratch | infer-pyrefly            |    52.1 |        55.0 |  1.1 |    0.99 |          1 |     0.62 | False |
| llms-from-scratch | census                   |     2.8 |         2.1 |  0.8 |    0.08 |          2 |     0.92 | False |
| llms-from-scratch | coverage                 |     1.6 |         3.3 |  2.1 |    0.28 |          2 |     0.35 | False |
| llms-from-scratch | timing                   |    44.1 |        33.7 |  0.8 |    0.75 |          2 |     0.92 | False |
| readthedocs       | check                    |    15.6 |        26.9 |  1.7 |    1.39 |          2 |     1.64 | False |
| readthedocs       | fix-certain              |    31.6 |        60.2 |  1.9 |    1.57 |          3 |     1.86 | False |
| readthedocs       | fix-likely               |    45.0 |        91.2 |  2.0 |    1.89 |          2 |     2.26 | False |
| readthedocs       | fix-unsafe               |    40.2 |        79.6 |  2.0 |    1.72 |          2 |     2.09 | False |
| readthedocs       | infer-basedpyright       |   103.9 |       173.8 |  1.7 |    4.26 |          1 |     2.02 | False |
| readthedocs       | infer-ty                 |    84.3 |       120.0 |  1.4 |    2.43 |          1 |      1.5 | False |
| readthedocs       | infer-pyrefly            |    55.7 |       110.5 |  2.0 |    2.52 |          2 |     3.16 | False |
| readthedocs       | census                   |     6.6 |         4.4 |  0.7 |     0.1 |          2 |     1.64 | False |
| readthedocs       | coverage                 |     4.0 |         6.9 |  1.7 |    0.34 |          2 |     0.42 | False |
| readthedocs       | timing                   |    44.5 |        51.1 |  1.1 |    1.31 |          1 |     1.65 | False |
| polar             | check                    |    15.0 |        32.5 |  2.2 |    1.13 |          3 |     1.31 | False |
| polar             | fix-certain              |    31.0 |        79.0 |  2.5 |     1.3 |          3 |     1.62 | False |
| polar             | fix-likely               |    28.4 |        87.7 |  3.1 |    1.76 |          4 |      2.2 | False |
| polar             | fix-unsafe               |    33.6 |        97.4 |  2.9 |    1.56 |          3 |     1.95 | False |
| polar             | infer-basedpyright       |    67.9 |       135.1 |  2.0 |    1.85 |          1 |     1.16 | False |
| polar             | infer-ty                 |    80.7 |       136.2 |  1.7 |    1.86 |          1 |     0.77 | False |
| polar             | infer-pyrefly            |    83.5 |       135.4 |  1.6 |    1.85 |          1 |     0.77 | False |
| polar             | census                   |     7.8 |         6.2 |  0.8 |    0.12 |          3 |     1.31 | False |
| polar             | coverage                 |     5.2 |        11.9 |  2.3 |    0.46 |          3 |     0.57 | False |
| polar             | timing                   |    48.9 |        61.6 |  1.3 |    1.05 |          2 |     1.31 | False |
| handson-ml3       | check                    |     3.2 |         6.0 |  1.9 |    0.53 |          3 |      0.6 | False |
| handson-ml3       | fix-certain              |     7.0 |        19.1 |  2.7 |    0.88 |          4 |     1.15 | False |
| handson-ml3       | fix-likely               |    11.6 |        25.6 |  2.2 |    0.83 |          3 |     1.11 | False |
| handson-ml3       | fix-unsafe               |     6.6 |        19.9 |  3.0 |    0.88 |          4 |     1.01 | False |
| handson-ml3       | infer-basedpyright       |    14.2 |        26.2 |  1.8 |    0.84 |          2 |     0.64 | False |
| handson-ml3       | infer-ty                 |    12.2 |        22.7 |  1.9 |    0.85 |          1 |     0.51 | False |
| handson-ml3       | infer-pyrefly            |     8.6 |        23.1 |  2.7 |    0.86 |          1 |     0.54 | False |
| handson-ml3       | census                   |     1.0 |         0.8 |  0.8 |    0.08 |          3 |      0.6 | False |
| handson-ml3       | coverage                 |     3.2 |         3.7 |  1.2 |     0.5 |          2 |     0.62 | False |
| handson-ml3       | timing                   |     9.6 |        10.3 |  1.1 |    0.49 |          1 |     0.61 | False |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus | released                 | traced                   | same failures |
| ------ | ------------------------ | ------------------------ | ------------- |
| mealie | 3,974 passed, 18 skipped | 3,974 passed, 18 skipped | True          |

- healthchecks, alt+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- healthchecks, alt+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- healthchecks, alt+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- healthchecks, alt+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- healthchecks, alt+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- healthchecks, alt+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its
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
- readthedocs, alt+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from the
  store, so its seconds measure less of the checker
- readthedocs, alt+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- readthedocs, alt+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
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
