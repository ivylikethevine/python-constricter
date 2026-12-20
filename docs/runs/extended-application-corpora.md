# Extended application corpora

The run `alt-apps-extended` (`python -m tests.corpus`) on alt-apps-extended: constricter
0.4.7.dev1+gfa6079225.d20261118 (`9e8cf79f4809`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`,
each step a process of its own, started once the CPUs it's expected to keep busy and the memory it's
expected to hold are free. The run took 20 minutes. Timings don't compare across machines, nor their
seconds across runs, taken beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus                | Version      | constricter           | Files |       `LVA001` |     `LVA002` |       `LVA004` |  `LVA005` |  `LVA006` | `LVA009` | `LVA011` |  Total |
| --------------------- | ------------ | --------------------- | ----: | -------------: | -----------: | -------------: | --------: | --------: | -------: | -------: | -----: |
| beets                 | 2.15.0       | alt-apps-extended+dev |    71 |          1,142 |          292 |            260 |        16 |        11 |        0 |        2 |  1,723 |
| ctfd                  | 3.8.9        | alt-apps-extended+dev |   178 |          1,954 |          166 |            730 |         4 |         0 |        1 |        0 |  2,855 |
| babybuddy             | 2.11.0       | alt-apps-extended+dev |   215 |          1,578 |          148 |          1,294 |         1 |         0 |        0 |        0 |  3,021 |
| inventree             | 1.7.7        | alt-apps-extended+dev |   659 |         10,222 |        1,695 |          5,373 |        36 |         1 |        5 |        0 | 17,332 |
| yt-dlp                | 2026.12.12   | alt-apps-extended+dev | 1,044 |         19,350 |        2,435 |          6,953 |         4 |         0 |        0 |        0 | 28,742 |
| machine-learning-book | 63bee951ca45 | alt-apps-extended+dev |    70 |            865 |          334 |          2,117 |         0 |         0 |        0 |        0 |  3,316 |
| **Total**             |              | alt-apps-extended+dev | 2,237 | 35,111 (61.6%) | 5,070 (8.9%) | 16,727 (29.4%) | 61 (0.1%) | 12 (0.0%) | 6 (0.0%) | 2 (0.0%) | 56,989 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus                | constricter           |  `relaxed` |       `strict` | `constrict` | `suffocate` |         Fixed |       Likely |       Guessed | Broken | Left | Left, likely |
| --------------------- | --------------------- | ---------: | -------------: | ----------: | ----------: | ------------: | -----------: | ------------: | -----: | ---: | -----------: |
| beets                 | alt-apps-extended+dev |  0 / 1,694 |    1,402 / 321 |  1,694 / 29 |   1,723 / 0 |   806 (46.8%) |   148 (8.6%) |   251 (14.6%) |      0 |    0 |            0 |
| ctfd                  | alt-apps-extended+dev |  0 / 2,851 |    2,684 / 171 |   2,851 / 4 |   2,855 / 0 |   361 (12.6%) |   258 (9.0%) |   559 (19.6%) |      0 |    0 |            0 |
| babybuddy             | alt-apps-extended+dev |  0 / 3,020 |    2,872 / 149 |   3,020 / 1 |   3,021 / 0 |    251 (8.3%) |   164 (5.4%) |   446 (14.8%) |      0 |    0 |            0 |
| inventree             | alt-apps-extended+dev | 0 / 17,295 | 15,595 / 1,737 | 17,295 / 37 |  17,332 / 0 | 2,648 (15.3%) |   606 (3.5%) | 2,800 (16.2%) |      0 |    0 |            0 |
| yt-dlp                | alt-apps-extended+dev | 0 / 28,738 | 26,303 / 2,439 |  28,738 / 4 |  28,742 / 0 |  2,176 (7.6%) |   470 (1.6%) | 4,631 (16.1%) |      0 |    0 |            0 |
| machine-learning-book | alt-apps-extended+dev |  0 / 3,316 |    2,982 / 334 |   3,316 / 0 |   3,316 / 0 |   608 (18.3%) |  515 (15.5%) |   557 (16.8%) |      0 |    0 |            0 |
| **Total**             | alt-apps-extended+dev | 0 / 56,914 | 51,838 / 5,151 | 56,914 / 75 |  56,989 / 0 | 6,850 (12.0%) | 2,161 (3.8%) | 9,244 (16.2%) |      0 |    0 |            0 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus                | constricter           | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| --------------------- | --------------------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| beets                 | alt-apps-extended+dev |             17.8% |         56.9% |            64.1% |                  69.1% | +39.1 pts, 47.6% of untyped | +51.3 pts, 62.4% of untyped |
| ctfd                  | alt-apps-extended+dev |              3.5% |         15.8% |            24.5% |                  34.7% | +12.2 pts, 12.7% of untyped | +31.1 pts, 32.2% of untyped |
| babybuddy             | alt-apps-extended+dev |              0.3% |          8.6% |            14.0% |                  23.3% |   +8.3 pts, 8.3% of untyped | +23.0 pts, 23.1% of untyped |
| inventree             | alt-apps-extended+dev |              1.8% |         16.9% |            20.3% |                  32.8% | +15.0 pts, 15.3% of untyped | +30.9 pts, 31.5% of untyped |
| yt-dlp                | alt-apps-extended+dev |              0.4% |          7.9% |             9.5% |                  24.0% |   +7.5 pts, 7.6% of untyped | +23.6 pts, 23.7% of untyped |
| machine-learning-book | alt-apps-extended+dev |              0.0% |         18.3% |            33.9% |                  35.1% | +18.3 pts, 18.3% of untyped | +35.1 pts, 35.1% of untyped |
| **Total**             | alt-apps-extended+dev |              1.6% |         13.4% |            17.2% |                  29.4% | +11.8 pts, 12.0% of untyped | +27.8 pts, 28.3% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus                | fix                | fixed | certain | likely | guess | broken | left | typed | bindings | seconds |
| --------------------- | ------------------ | ----: | ------: | -----: | ----: | -----: | ---: | ----: | -------: | ------: |
| beets                 | certain            |   806 |     806 |        |       |      0 |    0 | 1,172 |    2,060 |     2.9 |
| beets                 | likely             |   954 |     806 |    148 |       |      0 |    0 | 1,320 |    2,060 |     7.2 |
| beets                 | unsafe             | 1,057 |     806 |    146 |   105 |      0 |    0 | 1,423 |    2,060 |     4.8 |
| beets                 | infer-basedpyright | 1,267 |     810 |    154 |   303 |      0 |    0 | 1,633 |    2,060 |     6.1 |
| beets                 | infer-ty           | 1,289 |     810 |    158 |   321 |      0 |    0 | 1,655 |    2,060 |     6.9 |
| beets                 | infer-pyrefly      | 1,325 |     810 |    156 |   359 |      0 |    0 | 1,691 |    2,060 |     6.2 |
| beets                 | infer-trace        | 1,058 |     807 |    146 |   105 |      0 |    0 | 1,424 |    2,060 |     3.9 |
| ctfd                  | certain            |   361 |     361 |        |       |      0 |    0 |   466 |    2,958 |    13.8 |
| ctfd                  | likely             |   619 |     371 |    248 |       |      0 |    0 |   724 |    2,958 |    13.0 |
| ctfd                  | unsafe             |   920 |     361 |    247 |   312 |      0 |    0 | 1,025 |    2,958 |    16.2 |
| ctfd                  | infer-basedpyright | 1,055 |     362 |    249 |   444 |      0 |    0 | 1,160 |    2,958 |    28.8 |
| ctfd                  | infer-ty           | 1,022 |     361 |    247 |   414 |      0 |    0 | 1,127 |    2,958 |    11.1 |
| ctfd                  | infer-pyrefly      | 1,061 |     362 |    245 |   454 |      0 |    0 | 1,166 |    2,958 |    18.3 |
| ctfd                  | infer-trace        |   920 |     361 |    247 |   312 |      0 |    0 | 1,025 |    2,958 |    13.7 |
| babybuddy             | certain            |   251 |     251 |        |       |      0 |    0 |   261 |    3,030 |     5.6 |
| babybuddy             | likely             |   415 |     256 |    159 |       |      0 |    0 |   425 |    3,030 |    18.9 |
| babybuddy             | unsafe             |   697 |     251 |    159 |   287 |      0 |    0 |   707 |    3,030 |     8.3 |
| babybuddy             | infer-basedpyright |   767 |     251 |    160 |   356 |      0 |    0 |   777 |    3,030 |    13.5 |
| babybuddy             | infer-ty           |   764 |     251 |    159 |   354 |      0 |    0 |   774 |    3,030 |    21.2 |
| babybuddy             | infer-pyrefly      |   799 |     251 |    159 |   389 |      0 |    0 |   809 |    3,030 |    21.1 |
| inventree             | certain            | 2,648 |   2,648 |        |       |      0 |    0 | 2,972 |   17,614 |    50.1 |
| inventree             | likely             | 3,254 |   2,672 |    582 |       |      0 |    0 | 3,578 |   17,614 |    50.9 |
| inventree             | unsafe             | 5,448 |   2,649 |    582 | 2,217 |      0 |    0 | 5,772 |   17,614 |    37.0 |
| inventree             | infer-basedpyright | 5,983 |   2,652 |    593 | 2,738 |      0 |    0 | 6,307 |   17,614 |    98.7 |
| inventree             | infer-ty           | 6,001 |   2,650 |    597 | 2,754 |      0 |    0 | 6,325 |   17,614 |    61.8 |
| inventree             | infer-pyrefly      | 5,993 |   2,651 |    590 | 2,752 |      0 |    0 | 6,317 |   17,614 |    63.4 |
| yt-dlp                | certain            | 2,176 |   2,176 |        |       |      0 |    0 | 2,279 |   28,841 |    22.0 |
| yt-dlp                | likely             | 2,646 |   2,193 |    453 |       |      0 |    0 | 2,749 |   28,841 |    29.0 |
| yt-dlp                | unsafe             | 6,807 |   2,176 |    451 | 4,180 |      0 |    0 | 6,910 |   28,841 |    41.3 |
| yt-dlp                | infer-basedpyright | 7,522 |   2,177 |    453 | 4,892 |      0 |    1 | 7,625 |   28,841 |    53.3 |
| yt-dlp                | infer-ty           | 7,002 |   2,176 |    452 | 4,374 |      0 |    0 | 7,105 |   28,841 |    44.4 |
| yt-dlp                | infer-pyrefly      | 7,454 |   2,177 |    452 | 4,825 |      0 |    0 | 7,557 |   28,841 |    56.9 |
| yt-dlp                | infer-trace        | 6,845 |   2,178 |    450 | 4,217 |      0 |    0 | 6,948 |   28,841 |    30.0 |
| machine-learning-book | certain            |   608 |     608 |        |       |      0 |    0 |   608 |    3,316 |    29.2 |
| machine-learning-book | likely             | 1,123 |     614 |    509 |       |      0 |    0 | 1,123 |    3,316 |    51.9 |
| machine-learning-book | unsafe             | 1,165 |     608 |    508 |    49 |      0 |    0 | 1,165 |    3,316 |    37.8 |
| machine-learning-book | infer-basedpyright | 1,192 |     607 |    511 |    74 |      0 |    0 | 1,192 |    3,316 |    27.5 |
| machine-learning-book | infer-ty           | 1,178 |     607 |    510 |    61 |      0 |    0 | 1,178 |    3,316 |    37.9 |
| machine-learning-book | infer-pyrefly      | 1,186 |     607 |    509 |    70 |      0 |    0 | 1,186 |    3,316 |    26.7 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               | fixed | certain | likely | guess |
| ------------------ | ------------------------ | ----: | ------: | -----: | ----: |
| certain            | literal                  | 1,463 |   1,463 |        |       |
| certain            | call                     |   810 |     810 |        |       |
| certain            | stdlib                   |   726 |     726 |        |       |
| certain            | container+literal        |   514 |     514 |        |       |
| certain            | loop                     |   407 |     407 |        |       |
| certain            | container+literal+loop   |   394 |     394 |        |       |
| certain            | builtin                  |   384 |     384 |        |       |
| certain            | copy+loop                |   268 |     268 |        |       |
| certain            | method                   |   186 |     186 |        |       |
| certain            | literal+method           |   145 |     145 |        |       |
| certain            | conditional+literal      |   108 |     108 |        |       |
| certain            | open                     |    67 |      67 |        |       |
| likely             | literal                  | 1,463 |   1,463 |        |       |
| likely             | constructor              | 1,182 |       3 |  1,179 |       |
| likely             | call                     |   813 |     810 |      3 |       |
| likely             | stdlib                   |   728 |     728 |        |       |
| likely             | container+literal        |   514 |     514 |        |       |
| likely             | loop                     |   407 |     407 |        |       |
| likely             | container+literal+loop   |   394 |     394 |        |       |
| likely             | builtin                  |   384 |     384 |        |       |
| likely             | copy+loop                |   291 |     291 |        |       |
| likely             | method                   |   247 |     186 |     61 |       |
| likely             | literal+method           |   145 |     145 |        |       |
| likely             | conditional+literal      |   131 |     108 |     23 |       |
| unsafe             | literal+member           | 3,560 |         |        | 3,560 |
| unsafe             | framework                | 1,571 |         |        | 1,571 |
| unsafe             | literal                  | 1,463 |   1,463 |        |       |
| unsafe             | constructor              | 1,182 |       3 |  1,179 |       |
| unsafe             | call                     |   813 |     810 |      3 |       |
| unsafe             | stdlib                   |   809 |     726 |        |    83 |
| unsafe             | container+literal+member |   808 |         |        |   808 |
| unsafe             | container+literal        |   514 |     514 |        |       |
| unsafe             | loop                     |   407 |     407 |        |       |
| unsafe             | container+literal+loop   |   394 |     394 |        |       |
| unsafe             | builtin                  |   385 |     384 |        |     1 |
| unsafe             | copy+loop                |   339 |     268 |        |    71 |
| infer-basedpyright | literal+member           | 3,560 |         |        | 3,560 |
| infer-basedpyright | framework                | 1,571 |         |        | 1,571 |
| infer-basedpyright | checker                  | 1,469 |         |        | 1,469 |
| infer-basedpyright | literal                  | 1,463 |   1,463 |        |       |
| infer-basedpyright | constructor              | 1,182 |       3 |  1,179 |       |
| infer-basedpyright | call                     |   817 |     810 |      7 |       |
| infer-basedpyright | stdlib                   |   809 |     725 |        |    84 |
| infer-basedpyright | container+literal+member |   808 |         |        |   808 |
| infer-basedpyright | container+literal        |   514 |     514 |        |       |
| infer-basedpyright | loop                     |   407 |     407 |        |       |
| infer-basedpyright | container+literal+loop   |   394 |     394 |        |       |
| infer-basedpyright | builtin                  |   385 |     384 |        |     1 |
| infer-ty           | literal+member           | 3,560 |         |        | 3,560 |
| infer-ty           | framework                | 1,571 |         |        | 1,571 |
| infer-ty           | literal                  | 1,463 |   1,463 |        |       |
| infer-ty           | constructor              | 1,182 |       3 |  1,179 |       |
| infer-ty           | checker                  |   921 |         |        |   921 |
| infer-ty           | call                     |   820 |     810 |     10 |       |
| infer-ty           | stdlib                   |   810 |     725 |        |    85 |
| infer-ty           | container+literal+member |   808 |         |        |   808 |
| infer-ty           | container+literal        |   514 |     514 |        |       |
| infer-ty           | loop                     |   407 |     407 |        |       |
| infer-ty           | container+literal+loop   |   394 |     394 |        |       |
| infer-ty           | copy+loop                |   389 |     268 |        |   121 |
| infer-pyrefly      | literal+member           | 3,560 |         |        | 3,560 |
| infer-pyrefly      | framework                | 1,571 |         |        | 1,571 |
| infer-pyrefly      | literal                  | 1,463 |   1,463 |        |       |
| infer-pyrefly      | checker                  | 1,452 |         |        | 1,452 |
| infer-pyrefly      | constructor              | 1,180 |       3 |  1,177 |       |
| infer-pyrefly      | call                     |   818 |     810 |      8 |       |
| infer-pyrefly      | stdlib                   |   809 |     725 |        |    84 |
| infer-pyrefly      | container+literal+member |   808 |         |        |   808 |
| infer-pyrefly      | container+literal        |   514 |     514 |        |       |
| infer-pyrefly      | loop                     |   407 |     407 |        |       |
| infer-pyrefly      | container+literal+loop   |   394 |     394 |        |       |
| infer-pyrefly      | builtin                  |   385 |     384 |        |     1 |
| infer-trace        | literal+member           | 3,154 |         |        | 3,154 |
| infer-trace        | literal                  |   774 |     774 |        |       |
| infer-trace        | container+literal+member |   498 |         |        |   498 |
| infer-trace        | stdlib                   |   462 |     386 |        |    76 |
| infer-trace        | constructor              |   353 |       3 |    350 |       |
| infer-trace        | builtin                  |   239 |     238 |        |     1 |
| infer-trace        | returned                 |   198 |      49 |        |   149 |
| infer-trace        | container+literal        |   176 |     176 |        |       |
| infer-trace        | framework                |   168 |         |        |   168 |
| infer-trace        | loop                     |   168 |     168 |        |       |
| infer-trace        | container+literal+loop   |   160 |     160 |        |       |
| infer-trace        | call                     |   159 |     157 |      2 |       |
| infer-union        | literal+member           | 3,560 |         |        | 3,560 |
| infer-union        | framework                | 1,571 |         |        | 1,571 |
| infer-union        | literal                  | 1,283 |   1,283 |        |       |
| infer-union        | agreed+checker           | 1,105 |         |        | 1,105 |
| infer-union        | checker                  | 1,059 |         |        | 1,059 |
| infer-union        | call                     |   811 |     801 |     10 |       |
| infer-union        | container+literal+member |   808 |         |        |   808 |
| infer-union        | stdlib                   |   783 |     698 |        |    85 |
| infer-union        | constructor              |   712 |       3 |    709 |       |
| infer-union        | container+literal        |   390 |     390 |        |       |
| infer-union        | copy+loop                |   383 |     244 |        |   139 |
| infer-union        | container+literal+loop   |   380 |     380 |        |       |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus                | untyped | guessed | unfixed | unparsed |
| --------------------- | ------: | ------: | ------: | -------: |
| beets                 |   1,694 |     251 |     637 |        0 |
| ctfd                  |   2,850 |     558 |   1,931 |        0 |
| babybuddy             |   3,020 |     446 |   2,323 |        0 |
| inventree             |  17,290 |   2,800 |  11,842 |        0 |
| yt-dlp                |  28,738 |   4,631 |  21,931 |        0 |
| machine-learning-book |   3,316 |     557 |   2,151 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus                | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| --------------------- | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| beets                 |    4 |        3.34 |      2.23 |    1 |                        25.7 |      27.8 | hyperfine |                yes |
| ctfd                  |    4 |        5.53 |       5.5 |    1 |                        45.4 |      52.8 | hyperfine |                yes |
| babybuddy             |    4 |       11.62 |     11.35 |    1 |                        47.2 |      53.9 | hyperfine |                yes |
| inventree             |    4 |       47.46 |     28.21 |    1 |                       305.3 |     309.9 | hyperfine |                yes |
| yt-dlp                |    4 |       36.82 |     14.12 |    1 |                       207.2 |     224.2 | hyperfine |                yes |
| machine-learning-book |    4 |       26.76 |     14.47 |    1 |                       182.9 |     192.1 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus | tier                | told | held | differed | resting on the trace |                                                               tests | seconds | untraced |
| ------ | ------------------- | ---: | ---: | -------: | -------------------: | ------------------------------------------------------------------: | ------: | -------: |
| beets  |                     |      |      |          |                    0 | 3006 passed, 131 skipped, 11 xfailed, 9 warnings, 8 subtests passed |    19.2 |     20.5 |
| beets  | certain             |  604 |  601 |        3 |                      |                                                                     |         |          |
| beets  | likely              |  107 |  106 |        1 |                      |                                                                     |         |          |
| beets  | guess               |   69 |   64 |        5 |                      |                                                                     |         |          |
| beets  | infer-union certain |  607 |  604 |        3 |                      |                                                                     |         |          |
| beets  | infer-union likely  |  117 |  116 |        1 |                      |                                                                     |         |          |
| beets  | infer-union guess   |  283 |  276 |        7 |                      |                                                                     |         |          |
| ctfd   |                     |      |      |          |                    0 |                             ERROR: Unknown config option: cache_dir |    10.1 |      7.2 |
| ctfd   | certain             |    0 |    0 |        0 |                      |                                                                     |         |          |
| ctfd   | likely              |    0 |    0 |        0 |                      |                                                                     |         |          |
| ctfd   | guess               |    0 |    0 |        0 |                      |                                                                     |         |          |
| ctfd   | infer-union certain |    0 |    0 |        0 |                      |                                                                     |         |          |
| ctfd   | infer-union likely  |    0 |    0 |        0 |                      |                                                                     |         |          |
| ctfd   | infer-union guess   |    0 |    0 |        0 |                      |                                                                     |         |          |
| yt-dlp |                     |      |      |          |                   38 |        913 passed, 402 skipped, 5861 deselected, 67 subtests passed |   130.1 |    144.6 |
| yt-dlp | certain             |  363 |  362 |        1 |                      |                                                                     |         |          |
| yt-dlp | likely              |   65 |   65 |        0 |                      |                                                                     |         |          |
| yt-dlp | guess               |   80 |   79 |        1 |                      |                                                                     |         |          |
| yt-dlp | infer-union certain |  366 |  365 |        1 |                      |                                                                     |         |          |
| yt-dlp | infer-union likely  |   64 |   63 |        1 |                      |                                                                     |         |          |
| yt-dlp | infer-union guess   |  229 |  224 |        5 |                      |                                                                     |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus | shape                                 | no fix | traced | one type |
| ------ | ------------------------------------- | -----: | -----: | -------: |
| beets  | `call: chained .method()`             |     68 |     58 |       46 |
| beets  | `other constant`                      |     41 |      5 |        5 |
| beets  | `empty list`                          |     34 |      0 |        0 |
| beets  | `call: local.method()`                |     32 |     31 |       21 |
| beets  | `call: imported.attr()`               |     27 |     20 |       19 |
| beets  | `call: module.func()`                 |     24 |     12 |       10 |
| beets  | `copy: local`                         |     24 |     19 |       16 |
| beets  | `binop (unknown operands)`            |     20 |     12 |       11 |
| beets  | `conditional`                         |     20 |     19 |       14 |
| beets  | `call: param.method()`                |     18 |     17 |        9 |
| beets  | `attr: param.x`                       |     17 |     16 |       15 |
| beets  | `tuple (mixed/unknown elements)`      |     16 |      6 |        5 |
| beets  | `attr: chained`                       |     16 |     13 |       12 |
| beets  | `attr: local.x`                       |     16 |     15 |       13 |
| beets  | `attr: self.x`                        |     15 |     14 |       11 |
| beets  | `call: builtin list()`                |     15 |     14 |       14 |
| beets  | `ListComp (unknown elements)`         |     14 |      9 |        7 |
| beets  | `copy: param (annotated)`             |     13 |     13 |       12 |
| beets  | `call: builtin set()`                 |     13 |      6 |        6 |
| beets  | `call: imported function`             |     13 |      9 |        8 |
| beets  | `call: module function (annotated)`   |     12 |     11 |       10 |
| beets  | `call: self.method()`                 |     12 |     11 |        6 |
| beets  | `None literal`                        |     12 |     10 |       10 |
| beets  | `copy: builtin`                       |     10 |      0 |        0 |
| beets  | `attr: imported.x`                    |     10 |      2 |        1 |
| beets  | `subscript: other`                    |      9 |      9 |        9 |
| beets  | `DictComp (unknown elements)`         |      8 |      5 |        2 |
| beets  | `empty dict`                          |      7 |      0 |        0 |
| beets  | `call: other name`                    |      6 |      6 |        2 |
| beets  | `subscript: local[...]`               |      6 |      6 |        4 |
| beets  | `call: builtin enumerate()`           |      5 |      5 |        4 |
| beets  | `boolop (or)`                         |      5 |      3 |        1 |
| beets  | `copy: other`                         |      5 |      3 |        3 |
| beets  | `SetComp (unknown elements)`          |      5 |      4 |        4 |
| beets  | `call: builtin getattr()`             |      5 |      2 |        1 |
| beets  | `dict (mixed/unknown elements)`       |      4 |      2 |        0 |
| beets  | `list (mixed/unknown elements)`       |      4 |      4 |        4 |
| beets  | `subscript: imported[...]`            |      4 |      0 |        0 |
| beets  | `attr: modclass.x`                    |      3 |      1 |        1 |
| beets  | `copy: self`                          |      3 |      3 |        3 |
| beets  | `call: builtin dict()`                |      3 |      2 |        1 |
| beets  | `subscript: param[...]`               |      3 |      3 |        2 |
| beets  | `binop (one side literal)`            |      3 |      1 |        1 |
| beets  | `attr: module.x`                      |      3 |      3 |        3 |
| beets  | `call: builtin abs()`                 |      2 |      0 |        0 |
| beets  | `compare`                             |      2 |      2 |        2 |
| beets  | `call: builtin iter()`                |      2 |      2 |        2 |
| beets  | `call: local name`                    |      2 |      1 |        0 |
| beets  | `copy: imported`                      |      2 |      0 |        0 |
| beets  | `call: builtin tuple()`               |      2 |      2 |        2 |
| beets  | `call: builtin next()`                |      2 |      1 |        1 |
| beets  | `call: builtin sum()`                 |      2 |      2 |        1 |
| beets  | `call: builtin zip()`                 |      2 |      2 |        2 |
| beets  | `subscript: self[...]`                |      1 |      1 |        1 |
| beets  | `subscript: builtin[...]`             |      1 |      0 |        0 |
| beets  | `unaryop USub`                        |      1 |      0 |        0 |
| beets  | `set (mixed/unknown elements)`        |      1 |      1 |        1 |
| beets  | `Yield`                               |      1 |      1 |        0 |
| beets  | `call: other.method()`                |      1 |      1 |        1 |
| beets  | `attr: cls.x`                         |      1 |      0 |        0 |
| beets  | `copy: modclass`                      |      1 |      0 |        0 |
| beets  | `call: builtin max()`                 |      1 |      1 |        1 |
| beets  | `call: builtin reversed()`            |      1 |      1 |        0 |
| beets  | `copy: param (unannotated)`           |      1 |      1 |        0 |
| beets  | `call: imported class`                |      1 |      1 |        0 |
| beets  | `call: global.method()`               |      1 |      1 |        1 |
| beets  | `call: builtin compile()`             |      1 |      1 |        1 |
| beets  | `call: other callee`                  |      1 |      1 |        0 |
| beets  | `call: builtin len()`                 |      1 |      1 |        1 |
| ctfd   | `call: imported function`             |    326 |      0 |        0 |
| ctfd   | `call: chained .method()`             |    235 |      0 |        0 |
| ctfd   | `call: global.method()`               |    210 |      0 |        0 |
| ctfd   | `call: imported class`                |    200 |      0 |        0 |
| ctfd   | `call: local.method()`                |    184 |      0 |        0 |
| ctfd   | `call: imported.attr()`               |     90 |      0 |        0 |
| ctfd   | `call: param.method()`                |     70 |      0 |        0 |
| ctfd   | `dict (mixed/unknown elements)`       |     50 |      0 |        0 |
| ctfd   | `empty list`                          |     43 |      0 |        0 |
| ctfd   | `copy: local`                         |     43 |      0 |        0 |
| ctfd   | `attr: local.x`                       |     40 |      0 |        0 |
| ctfd   | `ListComp (unknown elements)`         |     37 |      0 |        0 |
| ctfd   | `call: module.func()`                 |     30 |      0 |        0 |
| ctfd   | `binop (unknown operands)`            |     30 |      0 |        0 |
| ctfd   | `subscript: other`                    |     28 |      0 |        0 |
| ctfd   | `boolop (or)`                         |     27 |      0 |        0 |
| ctfd   | `empty dict`                          |     23 |      0 |        0 |
| ctfd   | `subscript: local[...]`               |     19 |      0 |        0 |
| ctfd   | `call: module function (unannotated)` |     17 |      0 |        0 |
| ctfd   | `None literal`                        |     15 |      0 |        0 |
| ctfd   | `SetComp (unknown elements)`          |     15 |      0 |        0 |
| ctfd   | `copy: param (unannotated)`           |     12 |      0 |        0 |
| ctfd   | `tuple (mixed/unknown elements)`      |     12 |      0 |        0 |
| ctfd   | `copy: imported`                      |     12 |      0 |        0 |
| ctfd   | `call: builtin enumerate()`           |     12 |      0 |        0 |
| ctfd   | `other constant`                      |     12 |      0 |        0 |
| ctfd   | `call: other.method()`                |     11 |      0 |        0 |
| ctfd   | `list (mixed/unknown elements)`       |     11 |      0 |        0 |
| ctfd   | `call: builtin getattr()`             |     10 |      0 |        0 |
| ctfd   | `DictComp (unknown elements)`         |      9 |      0 |        0 |
| ctfd   | `call: builtin dict()`                |      8 |      0 |        0 |
| ctfd   | `call: capitalised`                   |      8 |      0 |        0 |
| ctfd   | `attr: imported.x`                    |      7 |      0 |        0 |
| ctfd   | `attr: chained`                       |      6 |      0 |        0 |
| ctfd   | `compare`                             |      6 |      0 |        0 |
| ctfd   | `binop (one side literal)`            |      5 |      0 |        0 |
| ctfd   | `conditional`                         |      5 |      0 |        0 |
| ctfd   | `boolop (and)`                        |      5 |      0 |        0 |
| ctfd   | `call: builtin list()`                |      5 |      0 |        0 |
| ctfd   | `call: cls.method()`                  |      4 |      0 |        0 |
| ctfd   | `copy: other`                         |      4 |      0 |        0 |
| ctfd   | `attr: param.x`                       |      4 |      0 |        0 |
| ctfd   | `call: local name`                    |      3 |      0 |        0 |
| ctfd   | `call: builtin abs()`                 |      3 |      0 |        0 |
| ctfd   | `attr: self.x`                        |      3 |      0 |        0 |
| ctfd   | `call: other callee`                  |      2 |      0 |        0 |
| ctfd   | `call: builtin reversed()`            |      2 |      0 |        0 |
| ctfd   | `subscript: global[...]`              |      2 |      0 |        0 |
| ctfd   | `call: builtin open()`                |      2 |      0 |        0 |
| ctfd   | `copy: modclass`                      |      2 |      0 |        0 |
| ctfd   | `call: builtin zip()`                 |      2 |      0 |        0 |
| ctfd   | `copy: builtin`                       |      2 |      0 |        0 |
| ctfd   | `call: builtin set()`                 |      1 |      0 |        0 |
| ctfd   | `call: builtin sorted()`              |      1 |      0 |        0 |
| ctfd   | `call: self.method()`                 |      1 |      0 |        0 |
| ctfd   | `call: builtin tuple()`               |      1 |      0 |        0 |
| ctfd   | `call: module class`                  |      1 |      0 |        0 |
| ctfd   | `empty tuple`                         |      1 |      0 |        0 |
| ctfd   | `subscript: other[...]`               |      1 |      0 |        0 |
| ctfd   | `copy: global`                        |      1 |      0 |        0 |
| yt-dlp | `call: self.method()`                 |  5,717 |     88 |       64 |
| yt-dlp | `call: imported function`             |  2,673 |     78 |       64 |
| yt-dlp | `list (mixed/unknown elements)`       |  1,768 |     15 |       15 |
| yt-dlp | `call: local.method()`                |  1,549 |     87 |       60 |
| yt-dlp | `call: chained .method()`             |  1,345 |     77 |       66 |
| yt-dlp | `boolop (or)`                         |  1,013 |     37 |       33 |
| yt-dlp | `other constant`                      |    752 |      4 |        4 |
| yt-dlp | `subscript: other`                    |    736 |     10 |        8 |
| yt-dlp | `empty list`                          |    693 |      0 |        0 |
| yt-dlp | `subscript: local[...]`               |    561 |     19 |       19 |
| yt-dlp | `dict (mixed/unknown elements)`       |    554 |     26 |       21 |
| yt-dlp | `tuple (mixed/unknown elements)`      |    494 |     40 |       34 |
| yt-dlp | `copy: local`                         |    481 |     37 |       29 |
| yt-dlp | `call: module.func()`                 |    346 |     49 |       42 |
| yt-dlp | `None literal`                        |    336 |     13 |       13 |
| yt-dlp | `call: param.method()`                |    303 |     78 |       63 |
| yt-dlp | `empty dict`                          |    263 |      0 |        0 |
| yt-dlp | `conditional`                         |    233 |     42 |       32 |
| yt-dlp | `ListComp (unknown elements)`         |    177 |      9 |        8 |
| yt-dlp | `call: other name`                    |    163 |     39 |       32 |
| yt-dlp | `call: module function (unannotated)` |    147 |     48 |       40 |
| yt-dlp | `copy: param (unannotated)`           |    140 |     55 |       50 |
| yt-dlp | `binop (one side literal)`            |    120 |      9 |        9 |
| yt-dlp | `call: other.method()`                |    115 |     12 |        8 |
| yt-dlp | `subscript: param[...]`               |    114 |     21 |       20 |
| yt-dlp | `call: builtin enumerate()`           |    108 |     20 |       14 |
| yt-dlp | `binop (unknown operands)`            |     97 |     19 |       18 |
| yt-dlp | `call: builtin next()`                |     74 |      9 |        6 |
| yt-dlp | `compare`                             |     71 |      6 |        6 |
| yt-dlp | `attr: chained`                       |     66 |      3 |        3 |
| yt-dlp | `call: imported.attr()`               |     63 |     12 |        8 |
| yt-dlp | `call: builtin set()`                 |     56 |      2 |        2 |
| yt-dlp | `Lambda`                              |     43 |     10 |       10 |
| yt-dlp | `call: builtin list()`                |     41 |      7 |        6 |
| yt-dlp | `boolop (and)`                        |     33 |      4 |        4 |
| yt-dlp | `DictComp (unknown elements)`         |     32 |      5 |        5 |
| yt-dlp | `attr: self.x`                        |     30 |     10 |        9 |
| yt-dlp | `attr: module.x`                      |     30 |      0 |        0 |
| yt-dlp | `copy: other`                         |     24 |      8 |        7 |
| yt-dlp | `GeneratorExp (unknown elements)`     |     24 |      2 |        2 |
| yt-dlp | `attr: local.x`                       |     21 |      2 |        2 |
| yt-dlp | `call: builtin tuple()`               |     20 |      5 |        4 |
| yt-dlp | `call: modclass.method()`             |     19 |      2 |        2 |
| yt-dlp | `call: builtin map()`                 |     16 |      3 |        2 |
| yt-dlp | `call: imported class`                |     15 |      3 |        3 |
| yt-dlp | `call: builtin dict()`                |     14 |      3 |        2 |
| yt-dlp | `call: local name`                    |     14 |      2 |        2 |
| yt-dlp | `call: builtin zip()`                 |     13 |      7 |        6 |
| yt-dlp | `attr: imported.x`                    |     13 |      3 |        3 |
| yt-dlp | `call: cls.method()`                  |     13 |      1 |        1 |
| yt-dlp | `JoinedStr`                           |     12 |      0 |        0 |
| yt-dlp | `call: builtin sorted()`              |     11 |      2 |        2 |
| yt-dlp | `call: builtin getattr()`             |     10 |      1 |        0 |
| yt-dlp | `call: builtin open()`                |      9 |      1 |        1 |
| yt-dlp | `copy: imported`                      |      8 |      1 |        1 |
| yt-dlp | `attr: other.x`                       |      8 |      3 |        3 |
| yt-dlp | `call: param name`                    |      8 |      3 |        3 |
| yt-dlp | `copy: modclass`                      |      8 |      1 |        1 |
| yt-dlp | `call: other callee`                  |      7 |      3 |        0 |
| yt-dlp | `call: builtin divmod()`              |      7 |      3 |        3 |
| yt-dlp | `set (mixed/unknown elements)`        |      6 |      1 |        1 |
| yt-dlp | `attr: param.x`                       |      6 |      3 |        2 |
| yt-dlp | `copy: builtin`                       |      6 |      0 |        0 |
| yt-dlp | `call: builtin reversed()`            |      6 |      2 |        2 |
| yt-dlp | `call: builtin.method()`              |      6 |      1 |        1 |
| yt-dlp | `call: builtin min()`                 |      5 |      3 |        3 |
| yt-dlp | `empty tuple`                         |      5 |      0 |        0 |
| yt-dlp | `call: builtin filter()`              |      5 |      1 |        0 |
| yt-dlp | `subscript: other[...]`               |      4 |      3 |        2 |
| yt-dlp | `SetComp (unknown elements)`          |      4 |      1 |        1 |
| yt-dlp | `call: builtin max()`                 |      4 |      1 |        1 |
| yt-dlp | `call: builtin pow()`                 |      4 |      1 |        1 |
| yt-dlp | `attr: modclass.x`                    |      3 |      0 |        0 |
| yt-dlp | `copy: self`                          |      3 |      3 |        3 |
| yt-dlp | `call: builtin iter()`                |      3 |      1 |        1 |
| yt-dlp | `copy: global`                        |      3 |      1 |        1 |
| yt-dlp | `call: builtin range()`               |      3 |      3 |        3 |
| yt-dlp | `call: str-literal.method()`          |      2 |      0 |        0 |
| yt-dlp | `call: cls name`                      |      2 |      1 |        1 |
| yt-dlp | `call: builtin object()`              |      2 |      0 |        0 |
| yt-dlp | `call: builtin staticmethod()`        |      2 |      0 |        0 |
| yt-dlp | `call: capitalised`                   |      2 |      0 |        0 |
| yt-dlp | `attr: global.x`                      |      2 |      0 |        0 |
| yt-dlp | `subscript: self[...]`                |      2 |      2 |        2 |
| yt-dlp | `subscript: imported[...]`            |      1 |      0 |        0 |
| yt-dlp | `call: builtin float()`               |      1 |      1 |        1 |
| yt-dlp | `attr: builtin.x`                     |      1 |      0 |        0 |
| yt-dlp | `await: call: local.method()`         |      1 |      0 |        0 |
| yt-dlp | `subscript: global[...]`              |      1 |      0 |        0 |
| yt-dlp | `call: builtin str()`                 |      1 |      0 |        0 |
| yt-dlp | `call: builtin int()`                 |      1 |      0 |        0 |
| yt-dlp | `call: builtin sum()`                 |      1 |      1 |        1 |
| yt-dlp | `call: builtin frozenset()`           |      1 |      0 |        0 |
| yt-dlp | `copy: param (annotated)`             |      1 |      1 |        0 |

Each package's own tests, as released and after each fix: the failures every fixed run has and no
released run, those gone, and the differences in tests its catalog entry names:

| corpus    | run                                               | same as released | summary                               | new failures | gone | named | skipped anew | skipped no more |
| --------- | ------------------------------------------------- | ---------------- | ------------------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| beets     | released (from alt-apps-extended-12-19-2026-1420) |                  | 3,006 passed, 131 skipped, 11 xfailed |              |      |       |              |                 |
| beets     | fix-certain                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | fix-likely                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | fix-unsafe                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | infer-basedpyright                                | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | infer-pyrefly                                     | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | infer-trace                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | infer-ty                                          | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| beets     | infer-union                                       | True             | 3,006 passed, 131 skipped, 11 xfailed |            0 |    0 |     0 |            0 |               0 |
| ctfd      | released                                          |                  |                                       |              |      |       |              |                 |
| ctfd      | fix-certain                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | fix-likely                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | fix-unsafe                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | infer-basedpyright                                | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | infer-pyrefly                                     | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | infer-trace                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | infer-ty                                          | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| ctfd      | infer-union                                       | True             |                                       |            0 |    0 |     0 |              |                 |
| babybuddy | released                                          |                  | 450 ran                               |              |      |       |              |                 |
| babybuddy | fix-certain                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | fix-likely                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | fix-unsafe                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | infer-basedpyright                                | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | infer-pyrefly                                     | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | infer-ty                                          | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| babybuddy | infer-union                                       | True             | 450 ran                               |            0 |    0 |     0 |              |                 |
| inventree | released                                          |                  | 10 failures, 2,094 ran, 13 skipped    |              |      |       |              |                 |
| inventree | fix-certain                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | fix-likely                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | fix-unsafe                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | infer-basedpyright                                | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | infer-pyrefly                                     | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | infer-ty                                          | True             | as infer-union's (implied)            |            0 |    0 |     0 |              |                 |
| inventree | infer-union                                       | True             | 10 failures, 2,094 ran, 13 skipped    |            0 |    0 |     0 |              |                 |
| yt-dlp    | released (from alt-apps-extended-12-19-2026-1034) |                  | 913 passed, 402 skipped               |              |      |       |              |                 |
| yt-dlp    | fix-certain                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | fix-likely                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | fix-unsafe                                        | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | infer-basedpyright                                | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | infer-pyrefly                                     | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | infer-trace                                       | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | infer-ty                                          | True             | as infer-union's (implied)            |            0 |    0 |     0 |            0 |               0 |
| yt-dlp    | infer-union                                       | True             | 913 passed, 402 skipped               |            0 |    0 |     0 |            0 |               0 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus | run                | errors | new | gone |                                                 change |
| ------ | ------------------ | -----: | --: | ---: | -----------------------------------------------------: |
| beets  | released           |      0 |     |      |                                                        |
| beets  | fix-certain        |      0 |   0 |    0 |  59 files changed, 843 insertions(+), 534 deletions(-) |
| beets  | fix-likely         |      7 |   7 |    0 |  60 files changed, 992 insertions(+), 654 deletions(-) |
| beets  | fix-unsafe         |     18 |  18 |    0 | 60 files changed, 1101 insertions(+), 736 deletions(-) |
| beets  | infer-basedpyright |     12 |  12 |    0 | 60 files changed, 1322 insertions(+), 924 deletions(-) |
| beets  | infer-pyrefly      |      8 |   8 |    0 | 61 files changed, 1379 insertions(+), 935 deletions(-) |
| beets  | infer-trace        |     18 |  18 |    0 | 60 files changed, 1102 insertions(+), 737 deletions(-) |
| beets  | infer-ty           |     12 |  12 |    0 | 60 files changed, 1344 insertions(+), 928 deletions(-) |
| beets  | infer-union        |      8 |   8 |    0 | 61 files changed, 1411 insertions(+), 962 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus                | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| --------------------- | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| beets                 | check                    |     3.8 |         4.2 |  1.1 |    0.29 |          2 |     0.45 | False |
| beets                 | fix-certain              |     6.4 |        10.7 |  1.7 |    0.36 |          2 |     0.45 | False |
| beets                 | fix-likely               |    12.0 |        14.2 |  1.2 |    0.44 |          2 |     0.56 | False |
| beets                 | fix-unsafe               |    10.0 |        14.0 |  1.4 |    0.39 |          2 |     0.49 | False |
| beets                 | infer-basedpyright       |    12.0 |        14.3 |  1.2 |    0.39 |          1 |     0.24 | False |
| beets                 | infer-ty                 |    10.4 |        15.8 |  1.5 |     0.4 |          2 |     0.52 | False |
| beets                 | infer-pyrefly            |    10.8 |        13.7 |  1.3 |    0.39 |          2 |     0.49 | False |
| beets                 | census                   |     1.0 |         0.7 |  0.7 |    0.04 |          2 |     0.45 | False |
| beets                 | coverage                 |     1.9 |         1.8 |  0.9 |     0.2 |          2 |     0.25 | False |
| beets                 | timing                   |     6.0 |         7.3 |  1.2 |    0.29 |          2 |     0.36 | False |
| beets                 | traced                   |    26.2 |       110.3 |  4.2 |    1.94 |          4 |     2.46 | False |
| beets                 | tests-released           |    21.1 |        78.1 |  3.7 |     1.8 |          1 |      2.9 | False |
| beets                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.05 | False |
| beets                 | infer-union              |    13.0 |        18.7 |  1.4 |     0.4 |          2 |      0.5 | False |
| beets                 | tests-infer-union        |    15.8 |        74.4 |  4.7 |    1.74 |          5 |     2.05 | False |
| beets                 | tests                    |     2.4 |         2.3 |  1.0 |    0.17 |          2 |     0.21 | False |
| beets                 | types-released           |     7.0 |         3.7 |  0.5 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-certain        |     3.4 |         2.7 |  0.8 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-likely         |     6.6 |         4.8 |  0.7 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-unsafe         |     5.6 |         4.7 |  0.8 |    0.22 |          1 |     0.14 | False |
| beets                 | types-infer-basedpyright |     5.0 |         3.4 |  0.7 |    0.22 |          1 |     0.27 | False |
| beets                 | types-infer-ty           |     8.4 |         4.1 |  0.5 |    0.22 |          1 |     0.27 | False |
| beets                 | types-infer-pyrefly      |     7.8 |         4.8 |  0.6 |    0.22 |          1 |     0.26 | False |
| beets                 | types-infer-trace        |     3.8 |         3.4 |  0.9 |    0.22 |          1 |     0.27 | False |
| beets                 | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| ctfd                  | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.47 | False |
| ctfd                  | fix-certain              |    22.0 |        24.8 |  1.1 |    0.77 |          2 |     0.61 | False |
| ctfd                  | fix-likely               |    18.6 |        23.7 |  1.3 |    0.77 |          2 |     0.61 | False |
| ctfd                  | fix-unsafe               |    22.8 |        28.5 |  1.2 |    0.84 |          2 |     0.61 | False |
| ctfd                  | infer-basedpyright       |    40.5 |       110.0 |  2.7 |    4.06 |          2 |     3.31 | False |
| ctfd                  | infer-ty                 |    19.3 |        29.1 |  1.5 |    1.24 |          2 |     1.62 | False |
| ctfd                  | infer-pyrefly            |    25.4 |        40.5 |  1.6 |     1.6 |          1 |     0.76 | False |
| ctfd                  | census                   |     6.4 |         7.7 |  1.2 |    0.62 |          2 |     0.47 | False |
| ctfd                  | coverage                 |     1.6 |         1.6 |  1.0 |     0.2 |          2 |     0.47 | False |
| ctfd                  | timing                   |    11.4 |        12.6 |  1.1 |    0.62 |          2 |     0.47 | False |
| ctfd                  | traced                   |    30.0 |        37.5 |  1.2 |    0.82 |          2 |      2.0 | False |
| ctfd                  | tests-released           |     8.0 |        12.4 |  1.6 |    0.32 |          2 |      2.0 | False |
| ctfd                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-fix-likely         |     0.6 |         0.2 |  0.3 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          3 |      3.0 | False |
| ctfd                  | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          3 |      3.0 | False |
| ctfd                  | infer-union              |    53.2 |       126.8 |  2.4 |    3.27 |          2 |     3.31 | False |
| ctfd                  | tests-infer-union        |     5.9 |        18.7 |  3.2 |    0.46 |          4 |      4.0 | False |
| ctfd                  | tests                    |     4.6 |         4.1 |  0.9 |    0.17 |          3 |      3.0 | False |
| babybuddy             | check                    |     4.4 |         7.2 |  1.6 |    0.64 |          2 |     0.89 | False |
| babybuddy             | fix-certain              |    12.2 |        18.5 |  1.5 |    0.78 |          2 |     0.97 | False |
| babybuddy             | fix-likely               |    30.0 |        37.3 |  1.2 |    0.87 |          2 |     1.09 | False |
| babybuddy             | fix-unsafe               |    14.2 |        23.9 |  1.7 |    0.81 |          2 |     1.02 | False |
| babybuddy             | infer-basedpyright       |    20.0 |        31.3 |  1.6 |    0.87 |          1 |     2.15 | False |
| babybuddy             | infer-ty                 |    29.7 |        31.4 |  1.1 |    0.86 |          1 |     0.84 | False |
| babybuddy             | infer-pyrefly            |    32.2 |        40.9 |  1.3 |    0.87 |          1 |     1.01 | False |
| babybuddy             | census                   |     1.2 |         1.0 |  0.8 |    0.05 |          2 |     0.89 | False |
| babybuddy             | coverage                 |     1.5 |         2.0 |  1.3 |    0.21 |          2 |     0.26 | False |
| babybuddy             | timing                   |    24.0 |        23.7 |  1.0 |    0.64 |          1 |      0.8 | False |
| babybuddy             | tests-released           |    43.9 |        37.7 |  0.9 |     0.2 |          1 |     0.25 | False |
| babybuddy             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| babybuddy             | infer-union              |    36.2 |        38.7 |  1.1 |    0.88 |          1 |     2.01 | False |
| babybuddy             | tests-infer-union        |    50.3 |        40.1 |  0.8 |    0.21 |          1 |     0.26 | False |
| babybuddy             | tests                    |     4.4 |         4.0 |  0.9 |    0.17 |          1 |     0.21 | False |
| inventree             | check                    |     0.8 |         0.4 |  0.5 |    0.08 |          2 |     2.29 | False |
| inventree             | fix-certain              |    91.6 |       127.6 |  1.4 |    2.17 |          2 |     2.71 | False |
| inventree             | fix-likely               |    73.2 |       153.7 |  2.1 |    2.48 |          3 |      3.1 | False |
| inventree             | fix-unsafe               |    62.7 |       131.5 |  2.1 |    2.39 |          3 |     2.99 | False |
| inventree             | infer-basedpyright       |   134.3 |       199.8 |  1.5 |    2.52 |          1 |     4.56 | False |
| inventree             | infer-ty                 |    87.7 |       169.3 |  1.9 |    2.52 |          1 |     2.62 | False |
| inventree             | infer-pyrefly            |    88.5 |       170.1 |  1.9 |    2.52 |          1 |     2.42 | False |
| inventree             | census                   |    38.5 |        54.1 |  1.4 |    1.83 |          2 |     2.29 | False |
| inventree             | coverage                 |     3.6 |         8.1 |  2.2 |    0.38 |          2 |     0.49 | False |
| inventree             | timing                   |    76.3 |        90.0 |  1.2 |    1.83 |          2 |     2.29 | False |
| inventree             | tests-released           |   609.5 |       517.5 |  0.8 |    0.83 |          1 |     0.39 | False |
| inventree             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.39 | False |
| inventree             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| inventree             | infer-union              |   144.0 |       215.1 |  1.5 |    2.55 |          1 |     2.55 | False |
| inventree             | tests-infer-union        |   463.8 |       410.0 |  0.9 |    0.78 |          1 |     0.31 | False |
| inventree             | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          1 |     0.21 | False |
| yt-dlp                | check                    |    19.6 |        35.9 |  1.8 |    0.95 |          3 |     1.19 | False |
| yt-dlp                | fix-certain              |    44.5 |        82.1 |  1.8 |     1.1 |          2 |     1.34 | False |
| yt-dlp                | fix-likely               |    43.1 |        93.3 |  2.2 |    1.32 |          3 |     1.65 | False |
| yt-dlp                | fix-unsafe               |    68.7 |       107.5 |  1.6 |    1.38 |          2 |     1.72 | False |
| yt-dlp                | infer-basedpyright       |    86.5 |       132.0 |  1.5 |    1.44 |          1 |      0.9 | False |
| yt-dlp                | infer-ty                 |    78.0 |       117.8 |  1.5 |    1.43 |          1 |     0.89 | False |
| yt-dlp                | infer-pyrefly            |    88.9 |       131.0 |  1.5 |    1.43 |          2 |     1.79 | False |
| yt-dlp                | census                   |     7.7 |         6.5 |  0.8 |    0.16 |          3 |     1.19 | False |
| yt-dlp                | coverage                 |     3.6 |         9.4 |  2.6 |    0.47 |          3 |     0.59 | False |
| yt-dlp                | timing                   |    51.5 |        59.2 |  1.1 |    0.95 |          2 |     1.19 | False |
| yt-dlp                | traced                   |   181.0 |       195.2 |  1.1 |     1.4 |          1 |     1.75 | False |
| yt-dlp                | tests-released           |   145.6 |        82.5 |  0.6 |    0.29 |          1 |      1.0 | False |
| yt-dlp                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | infer-union              |    45.4 |       105.6 |  2.3 |     1.5 |          1 |     0.76 | False |
| yt-dlp                | tests-infer-union        |    54.6 |        27.0 |  0.5 |    0.25 |          1 |     0.31 | False |
| yt-dlp                | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          1 |     0.21 | False |
| machine-learning-book | check                    |    25.7 |         0.4 |  0.0 |    0.04 |          3 |     1.81 | False |
| machine-learning-book | fix-certain              |    60.0 |       140.7 |  2.3 |    1.82 |          3 |     2.55 | False |
| machine-learning-book | fix-likely               |    75.8 |       164.7 |  2.2 |    1.99 |          3 |     2.69 | False |
| machine-learning-book | fix-unsafe               |    70.4 |       145.1 |  2.1 |    1.81 |          3 |     2.41 | False |
| machine-learning-book | infer-basedpyright       |    49.1 |       119.7 |  2.4 |    1.74 |          3 |      2.1 | False |
| machine-learning-book | infer-ty                 |    63.1 |       114.5 |  1.8 |    1.82 |          2 |     1.66 | False |
| machine-learning-book | infer-pyrefly            |    45.8 |       124.6 |  2.7 |    1.77 |          4 |     2.34 | False |
| machine-learning-book | census                   |    26.6 |        54.2 |  2.0 |    1.24 |          3 |     1.81 | False |
| machine-learning-book | coverage                 |     3.4 |        11.4 |  3.4 |    1.23 |          4 |      1.3 | False |
| machine-learning-book | timing                   |    41.7 |        53.8 |  1.3 |    1.43 |          2 |     1.75 | False |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus | released                              | traced                                | same failures |
| ------ | ------------------------------------- | ------------------------------------- | ------------- |
| beets  | 3,006 passed, 131 skipped, 11 xfailed | 3,006 passed, 131 skipped, 11 xfailed | True          |
| ctfd   |                                       |                                       | False         |
| yt-dlp | 913 passed, 402 skipped               | 913 passed, 402 skipped               | True          |

- beets, alt-apps-extended+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from
  the store, so its seconds measure less of the checker
- beets, alt-apps-extended+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, alt-apps-extended+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- beets, alt-apps-extended+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- beets, alt-apps-extended+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- beets, alt-apps-extended+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- ctfd, alt-apps-extended+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- ctfd, alt-apps-extended+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store,
  so its seconds measure less of the checker
- ctfd, alt-apps-extended+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came
  from the store, so its seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from
  the store, so its seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- babybuddy, alt-apps-extended+dev, infer-union: ty's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came
  from the store, so its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from
  the store, so its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- inventree, alt-apps-extended+dev, infer-union: ty's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came
  from the store, so its seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-union: basedpyright's hints for 6 of 6 rounds came from the
  store, so its seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-union: pyrefly's hints for 6 of 6 rounds came from the store,
  so its seconds measure less of the checker
- yt-dlp, alt-apps-extended+dev, infer-union: ty's hints for 6 of 6 rounds came from the store, so
  its seconds measure less of the checker
- machine-learning-book, alt-apps-extended+dev, infer-basedpyright: basedpyright's hints for 4 of 4
  rounds came from the store, so its seconds measure less of the checker
- machine-learning-book, alt-apps-extended+dev, infer-ty: ty's hints for 4 of 4 rounds came from the
  store, so its seconds measure less of the checker
- machine-learning-book, alt-apps-extended+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds
  came from the store, so its seconds measure less of the checker
