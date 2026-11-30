# Super corpora

The run `super` (`python -m tests.corpus`) on super: constricter 0.4.7.dev1+gfa6079225.d20261118
(`9ac9f68be98a`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 50 minutes. Made in stages: fixes on 9ac9f68be98a, traced on 9ac9f68be98a, tests on
9ac9f68be98a, timed on 9ac9f68be98a. Timings don't compare across machines, nor their seconds across
runs, taken beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus             | Version  | constricter | Files |        `LVA001` |      `LVA002` | `LVA003` |       `LVA004` |     `LVA005` |   `LVA006` |  `LVA009` | `LVA011` |   Total |
| ------------------ | -------- | ----------- | ----: | --------------: | ------------: | -------: | -------------: | -----------: | ---------: | --------: | -------: | ------: |
| standard library   | 3.14.7   | super+dev   | 1,867 |          88,565 |        12,334 |        0 |         12,772 |           57 |         14 |         8 |        0 | 113,750 |
| django             | 5.2.18   | super+dev   |   883 |           9,926 |         2,166 |        0 |          5,084 |            0 |          0 |         1 |        0 |  17,177 |
| sqlalchemy         | 2.1.4    | super+dev   |   258 |           8,825 |         1,636 |        0 |          2,471 |          572 |        128 |         2 |        1 |  13,635 |
| pydantic           | 2.14.0   | super+dev   |   105 |           2,072 |           440 |        0 |            605 |          184 |         15 |         0 |        0 |   3,316 |
| pandas             | 3.0.6    | super+dev   | 1,420 |          73,367 |         2,778 |        0 |          1,648 |          134 |          2 |         1 |        1 |  77,931 |
| twisted            | 12.3.0   | super+dev   |   819 |          13,310 |         1,349 |        0 |          3,215 |            0 |          0 |         0 |        0 |  17,874 |
| pip                | 20.3.4   | super+dev   |   366 |           5,902 |         1,150 |        0 |          1,871 |            0 |          0 |         0 |        0 |   8,923 |
| structlog          | 26.1.0   | super+dev   |    21 |             156 |            47 |        0 |            113 |           12 |          1 |         0 |        0 |     329 |
| attrs              | 26.1.0   | super+dev   |    13 |             285 |            50 |        0 |             58 |            2 |          0 |         1 |        0 |     396 |
| click              | 8.5.0    | super+dev   |    17 |             481 |            58 |        0 |             68 |           28 |          1 |         0 |        0 |     636 |
| hypercorn          | 0.18.0   | super+dev   |    39 |             220 |            67 |        0 |             68 |            8 |          0 |         0 |        0 |     363 |
| starlette          | 1.7.0    | super+dev   |    36 |             499 |            99 |        0 |            146 |           18 |          0 |         0 |        0 |     762 |
| werkzeug           | 3.1.9    | super+dev   |    52 |             835 |           235 |        0 |            223 |           15 |          1 |         0 |        0 |   1,309 |
| mkdocs             | 1.6.1    | super+dev   |    61 |           1,674 |           198 |        0 |            459 |            8 |          0 |         0 |        0 |   2,339 |
| httpx              | 0.28.1   | super+dev   |    23 |             395 |           112 |        0 |             62 |            1 |          0 |         0 |        0 |     570 |
| black              | 26.10.0  | super+dev   |    25 |             996 |           232 |        0 |             45 |            5 |          4 |         0 |        0 |   1,282 |
| fastapi            | 0.142.2  | super+dev   |    52 |             586 |           105 |        0 |             51 |           98 |          5 |         0 |        0 |     845 |
| cattrs             | 26.2.1   | super+dev   |    36 |             420 |            70 |        0 |             30 |            9 |          1 |         0 |        0 |     530 |
| pytest             | 9.1.1    | super+dev   |    78 |           2,363 |           470 |        0 |            167 |           33 |          9 |         0 |        0 |   3,042 |
| botocore           | 1.43.108 | super+dev   |    76 |           2,825 |           367 |        0 |            594 |            2 |          0 |         0 |        0 |   3,788 |
| uvicorn            | 0.54.0   | super+dev   |    45 |             363 |            71 |        0 |             55 |           11 |          4 |         0 |        0 |     504 |
| mcp                | 2.3.0    | super+dev   |   124 |           1,356 |           173 |        0 |            191 |          105 |          8 |         0 |        0 |   1,833 |
| requests           | 2.34.2   | super+dev   |    19 |             305 |            62 |        0 |             32 |           10 |          0 |         0 |        0 |     409 |
| rich               | 15.0.0   | super+dev   |   100 |           1,612 |           258 |        0 |            308 |            6 |          7 |         0 |        0 |   2,191 |
| urllib3            | 2.8.0    | super+dev   |    36 |             443 |            57 |        0 |            134 |            5 |          1 |         2 |        0 |     642 |
| sqlmodel           | 0.0.48   | super+dev   |    16 |              86 |            18 |        0 |             21 |           17 |          0 |         0 |        0 |     142 |
| marshmallow        | 4.3.1    | super+dev   |    14 |             147 |            50 |        0 |            105 |           20 |          3 |         0 |        0 |     325 |
| textual            | 8.2.8    | super+dev   |   247 |           4,979 |           718 |        0 |            786 |           31 |         26 |         0 |        0 |   6,540 |
| pdm                | 2.29.2   | super+dev   |   128 |           2,114 |           417 |        0 |            182 |           37 |          2 |         0 |        0 |   2,752 |
| strawberry-graphql | 0.332.0  | super+dev   |   244 |           1,436 |           243 |        0 |            127 |          137 |          2 |         0 |        0 |   1,945 |
| pygments           | 2.21.0   | super+dev   |   343 |           1,124 |           539 |        0 |          6,003 |            0 |          0 |         0 |        0 |   7,666 |
| streamlink         | 8.6.1    | super+dev   |   227 |           2,080 |           310 |        0 |            639 |           37 |         11 |         0 |        0 |   3,077 |
| sphinx             | 9.1.0    | super+dev   |   243 |           5,505 |         1,336 |        1 |          1,131 |           73 |         29 |         5 |        3 |   8,083 |
| tox                | 4.64.9   | super+dev   |   129 |           1,369 |           286 |        0 |            107 |           18 |          5 |         0 |        0 |   1,785 |
| trio               | 0.34.0   | super+dev   |   144 |           2,540 |           245 |        0 |            199 |           39 |          2 |         0 |        0 |   3,025 |
| langchain-core     | 1.7.0    | super+dev   |   182 |           2,872 |           632 |        0 |            226 |          182 |         10 |         0 |        0 |   3,922 |
| matplotlib         | 3.11.2   | super+dev   |   256 |          20,464 |         2,224 |        0 |          1,392 |            7 |          4 |         3 |        1 |  24,095 |
| **Total**          |          | super+dev   | 8,744 | 262,497 (77.7%) | 31,602 (9.4%) | 1 (0.0%) | 41,388 (12.3%) | 1,921 (0.6%) | 295 (0.1%) | 23 (0.0%) | 6 (0.0%) | 337,733 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus             | constricter |   `relaxed` |         `strict` |     `constrict` | `suffocate` |          Fixed |         Likely |        Guessed | Broken | Left | Left, likely |
| ------------------ | ----------- | ----------: | ---------------: | --------------: | ----------: | -------------: | -------------: | -------------: | -----: | ---: | -----------: |
| standard library   | super+dev   | 0 / 113,679 | 101,337 / 12,413 |    113,679 / 71 | 113,750 / 0 | 37,413 (32.9%) |   7,005 (6.2%) | 14,266 (12.5%) |      0 |    0 |            0 |
| django             | super+dev   |  0 / 17,177 |   15,010 / 2,167 |      17,177 / 0 |  17,177 / 0 |  2,625 (15.3%) |     735 (4.3%) |  2,892 (16.8%) |      0 |    0 |            0 |
| sqlalchemy         | super+dev   |  0 / 12,934 |   11,296 / 2,339 |    12,934 / 701 |  13,635 / 0 |  2,146 (15.7%) |     446 (3.3%) |   1,153 (8.5%) |      0 |    0 |            0 |
| pydantic           | super+dev   |   0 / 3,117 |      2,677 / 639 |     3,117 / 199 |   3,316 / 0 |  1,203 (36.3%) |     151 (4.6%) |    414 (12.5%) |      0 |    0 |            0 |
| pandas             | super+dev   |  0 / 77,794 |   75,015 / 2,916 |    77,794 / 137 |  77,931 / 0 | 17,867 (22.9%) | 24,334 (31.2%) | 25,484 (32.7%) |      0 |    0 |            0 |
| twisted            | super+dev   |  0 / 17,874 |   16,525 / 1,349 |      17,874 / 0 |  17,874 / 0 |  2,435 (13.6%) |  3,742 (20.9%) |  4,830 (27.0%) |      0 |    0 |            0 |
| pip                | super+dev   |   0 / 8,923 |    7,773 / 1,150 |       8,923 / 0 |   8,923 / 0 |  2,243 (25.1%) |     495 (5.5%) |  1,346 (15.1%) |      0 |    0 |            0 |
| structlog          | super+dev   |     0 / 316 |         269 / 60 |        316 / 13 |     329 / 0 |     98 (29.8%) |      15 (4.6%) |      28 (8.5%) |      0 |    0 |            0 |
| attrs              | super+dev   |     0 / 394 |         343 / 53 |         394 / 2 |     396 / 0 |     93 (23.5%) |       9 (2.3%) |      14 (3.5%) |      0 |    0 |            0 |
| click              | super+dev   |     0 / 607 |         549 / 87 |        607 / 29 |     636 / 0 |    311 (48.9%) |      27 (4.2%) |     64 (10.1%) |      0 |    0 |            0 |
| hypercorn          | super+dev   |     0 / 355 |         288 / 75 |         355 / 8 |     363 / 0 |    137 (37.7%) |      20 (5.5%) |     58 (16.0%) |      0 |    0 |            0 |
| starlette          | super+dev   |     0 / 744 |        645 / 117 |        744 / 18 |     762 / 0 |    322 (42.3%) |     76 (10.0%) |    117 (15.4%) |      0 |    0 |            0 |
| werkzeug           | super+dev   |   0 / 1,293 |      1,058 / 251 |      1,293 / 16 |   1,309 / 0 |    545 (41.6%) |      72 (5.5%) |    138 (10.5%) |      0 |    0 |            0 |
| mkdocs             | super+dev   |   0 / 2,331 |      2,133 / 206 |       2,331 / 8 |   2,339 / 0 |    826 (35.3%) |    430 (18.4%) |    552 (23.6%) |      0 |    0 |            0 |
| httpx              | super+dev   |     0 / 569 |        457 / 113 |         569 / 1 |     570 / 0 |    240 (42.1%) |     69 (12.1%) |     84 (14.7%) |      0 |    0 |            0 |
| black              | super+dev   |   0 / 1,273 |      1,041 / 241 |       1,273 / 9 |   1,282 / 0 |    714 (55.7%) |    128 (10.0%) |    169 (13.2%) |      0 |    0 |            0 |
| fastapi            | super+dev   |     0 / 742 |        637 / 208 |       742 / 103 |     845 / 0 |    265 (31.4%) |      45 (5.3%) |      71 (8.4%) |      0 |    0 |            0 |
| cattrs             | super+dev   |     0 / 520 |         450 / 80 |        520 / 10 |     530 / 0 |    114 (21.5%) |      35 (6.6%) |     53 (10.0%) |      0 |    0 |            0 |
| pytest             | super+dev   |   0 / 3,000 |      2,530 / 512 |      3,000 / 42 |   3,042 / 0 |  1,376 (45.2%) |     160 (5.3%) |    313 (10.3%) |      0 |    0 |            0 |
| botocore           | super+dev   |   0 / 3,786 |      3,419 / 369 |       3,786 / 2 |   3,788 / 0 |    548 (14.5%) |     183 (4.8%) |    656 (17.3%) |      0 |    0 |            0 |
| uvicorn            | super+dev   |     0 / 489 |         418 / 86 |        489 / 15 |     504 / 0 |    236 (46.8%) |      32 (6.3%) |     57 (11.3%) |      0 |    0 |            0 |
| mcp                | super+dev   |   0 / 1,720 |      1,547 / 286 |     1,720 / 113 |   1,833 / 0 |    720 (39.3%) |     162 (8.8%) |    248 (13.5%) |      0 |    0 |            0 |
| requests           | super+dev   |     0 / 399 |         337 / 72 |        399 / 10 |     409 / 0 |     96 (23.5%) |       9 (2.2%) |      17 (4.2%) |      0 |    0 |            0 |
| rich               | super+dev   |   0 / 2,178 |      1,920 / 271 |      2,178 / 13 |   2,191 / 0 |  1,022 (46.6%) |    306 (14.0%) |    433 (19.8%) |      0 |    0 |            0 |
| urllib3            | super+dev   |     0 / 636 |         577 / 65 |         636 / 6 |     642 / 0 |    259 (40.3%) |      42 (6.5%) |     79 (12.3%) |      0 |    0 |            0 |
| sqlmodel           | super+dev   |     0 / 125 |         107 / 35 |        125 / 17 |     142 / 0 |      11 (7.7%) |       5 (3.5%) |      10 (7.0%) |      0 |    0 |            0 |
| marshmallow        | super+dev   |     0 / 302 |         252 / 73 |        302 / 23 |     325 / 0 |     51 (15.7%) |       5 (1.5%) |     52 (16.0%) |      0 |    0 |            0 |
| textual            | super+dev   |   0 / 6,483 |      5,765 / 775 |      6,483 / 57 |   6,540 / 0 |  2,800 (42.8%) |     507 (7.8%) |    774 (11.8%) |      0 |    0 |            0 |
| pdm                | super+dev   |   0 / 2,713 |      2,296 / 456 |      2,713 / 39 |   2,752 / 0 |  1,246 (45.3%) |     218 (7.9%) |    364 (13.2%) |      0 |    0 |            0 |
| strawberry-graphql | super+dev   |   0 / 1,806 |      1,563 / 382 |     1,806 / 139 |   1,945 / 0 |    657 (33.8%) |     174 (8.9%) |    241 (12.4%) |      0 |    0 |            0 |
| pygments           | super+dev   |   0 / 7,666 |      7,127 / 539 |       7,666 / 0 |   7,666 / 0 |     736 (9.6%) |      81 (1.1%) |  4,617 (60.2%) |      0 |    0 |            0 |
| streamlink         | super+dev   |   0 / 3,029 |      2,719 / 358 |      3,029 / 48 |   3,077 / 0 |    701 (22.8%) |     138 (4.5%) |    579 (18.8%) |      0 |    0 |            0 |
| sphinx             | super+dev   |   0 / 7,978 |    6,636 / 1,447 |     7,977 / 106 |   8,083 / 0 |  3,392 (42.0%) |     539 (6.7%) |    943 (11.7%) |      0 |    0 |            0 |
| tox                | super+dev   |   0 / 1,762 |      1,476 / 309 |      1,762 / 23 |   1,785 / 0 |    985 (55.2%) |     103 (5.8%) |     158 (8.9%) |      0 |    0 |            0 |
| trio               | super+dev   |   0 / 2,984 |      2,739 / 286 |      2,984 / 41 |   3,025 / 0 |  1,106 (36.6%) |     271 (9.0%) |    332 (11.0%) |      0 |    0 |            0 |
| langchain-core     | super+dev   |   0 / 3,730 |      3,098 / 824 |     3,730 / 192 |   3,922 / 0 |  1,702 (43.4%) |     204 (5.2%) |     307 (7.8%) |      0 |    0 |            0 |
| matplotlib         | super+dev   |  0 / 24,083 |   21,856 / 2,239 |     24,083 / 12 |  24,095 / 0 |  7,498 (31.1%) |   2,107 (8.7%) |  2,789 (11.6%) |      0 |    0 |            0 |
| **Total**          | super+dev   | 0 / 335,511 | 303,885 / 33,848 | 335,510 / 2,223 | 337,733 / 0 | 94,739 (28.1%) | 43,080 (12.8%) | 64,702 (19.2%) |      0 |    0 |            0 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus             | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| ------------------ | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| standard library   | super+dev   |              1.2% |         33.7% |            39.8% |                  46.1% | +32.5 pts, 32.9% of untyped | +44.9 pts, 45.5% of untyped |
| django             | super+dev   |              0.0% |         15.3% |            19.6% |                  32.1% | +15.3 pts, 15.3% of untyped | +32.1 pts, 32.1% of untyped |
| sqlalchemy         | super+dev   |             15.3% |         29.3% |            32.2% |                  36.8% | +14.0 pts, 16.5% of untyped | +21.6 pts, 25.4% of untyped |
| pydantic           | super+dev   |             22.4% |         52.4% |            56.1% |                  62.7% | +29.9 pts, 38.6% of untyped | +40.2 pts, 51.9% of untyped |
| pandas             | super+dev   |              1.6% |         24.2% |            55.0% |                  56.4% | +22.6 pts, 23.0% of untyped | +54.8 pts, 55.7% of untyped |
| twisted            | super+dev   |              0.0% |         13.6% |            34.6% |                  40.6% | +13.6 pts, 13.6% of untyped | +40.6 pts, 40.6% of untyped |
| pip                | super+dev   |              1.5% |         26.3% |            31.7% |                  41.1% | +24.7 pts, 25.1% of untyped | +39.6 pts, 40.2% of untyped |
| structlog          | super+dev   |             25.6% |         48.7% |            52.2% |                  55.3% | +23.1 pts, 31.0% of untyped | +29.6 pts, 39.9% of untyped |
| attrs              | super+dev   |              0.8% |         24.2% |            26.5% |                  27.8% | +23.5 pts, 23.7% of untyped | +27.0 pts, 27.2% of untyped |
| click              | super+dev   |             31.5% |         66.5% |            69.6% |                  73.7% | +35.1 pts, 51.2% of untyped | +42.3 pts, 61.7% of untyped |
| hypercorn          | super+dev   |             32.4% |         58.5% |            62.3% |                  69.5% | +26.1 pts, 38.6% of untyped | +37.1 pts, 54.9% of untyped |
| starlette          | super+dev   |             10.3% |         49.1% |            58.3% |                  63.2% | +38.8 pts, 43.3% of untyped | +53.0 pts, 59.0% of untyped |
| werkzeug           | super+dev   |             14.3% |         50.4% |            55.2% |                  59.6% | +36.1 pts, 42.2% of untyped | +45.3 pts, 52.8% of untyped |
| mkdocs             | super+dev   |              4.5% |         38.4% |            56.0% |                  60.9% | +33.8 pts, 35.4% of untyped | +56.4 pts, 59.1% of untyped |
| httpx              | super+dev   |              6.3% |         45.8% |            57.2% |                  59.6% | +39.5 pts, 42.2% of untyped | +53.4 pts, 56.9% of untyped |
| black              | super+dev   |             15.9% |         63.1% |            71.5% |                  74.2% | +47.2 pts, 56.1% of untyped | +58.4 pts, 69.4% of untyped |
| fastapi            | super+dev   |             42.0% |         62.7% |            66.2% |                  68.3% | +20.7 pts, 35.7% of untyped | +26.3 pts, 45.3% of untyped |
| cattrs             | super+dev   |              7.0% |         27.4% |            33.6% |                  36.9% | +20.4 pts, 21.9% of untyped | +29.9 pts, 32.1% of untyped |
| pytest             | super+dev   |             12.1% |         52.4% |            57.1% |                  61.6% | +40.3 pts, 45.8% of untyped | +49.4 pts, 56.2% of untyped |
| botocore           | super+dev   |              0.5% |         14.9% |            19.7% |                  32.1% | +14.4 pts, 14.5% of untyped | +31.6 pts, 31.8% of untyped |
| uvicorn            | super+dev   |             23.6% |         60.5% |            65.5% |                  69.4% | +36.9 pts, 48.3% of untyped | +45.8 pts, 59.9% of untyped |
| mcp                | super+dev   |             30.7% |         59.7% |            66.3% |                  69.7% | +29.0 pts, 41.9% of untyped | +39.0 pts, 56.3% of untyped |
| requests           | super+dev   |             28.6% |         45.8% |            47.4% |                  48.8% | +17.2 pts, 24.1% of untyped | +20.2 pts, 28.3% of untyped |
| rich               | super+dev   |             13.4% |         54.1% |            66.2% |                  71.3% | +40.6 pts, 46.9% of untyped | +57.8 pts, 66.8% of untyped |
| urllib3            | super+dev   |             25.8% |         56.1% |            61.1% |                  65.4% | +30.3 pts, 40.9% of untyped | +39.5 pts, 53.3% of untyped |
| sqlmodel           | super+dev   |             23.8% |         30.5% |            33.5% |                  36.6% |   +6.7 pts, 8.8% of untyped | +12.8 pts, 16.8% of untyped |
| marshmallow        | super+dev   |             20.1% |         33.6% |            34.9% |                  47.4% | +13.5 pts, 16.9% of untyped | +27.2 pts, 34.1% of untyped |
| textual            | super+dev   |             15.6% |         52.0% |            58.6% |                  62.1% | +36.5 pts, 43.2% of untyped | +46.6 pts, 55.1% of untyped |
| pdm                | super+dev   |             11.7% |         52.2% |            59.3% |                  64.0% | +40.5 pts, 45.8% of untyped | +52.3 pts, 59.2% of untyped |
| strawberry-graphql | super+dev   |             30.1% |         55.5% |            62.2% |                  64.8% | +25.4 pts, 36.4% of untyped | +34.8 pts, 49.7% of untyped |
| pygments           | super+dev   |              0.0% |          9.6% |            10.7% |                  69.8% |   +9.6 pts, 9.6% of untyped | +69.8 pts, 69.8% of untyped |
| streamlink         | super+dev   |             42.8% |         56.0% |            58.6% |                  66.9% | +13.2 pts, 23.1% of untyped | +24.2 pts, 42.3% of untyped |
| sphinx             | super+dev   |             10.4% |         48.5% |            54.6% |                  59.1% | +38.1 pts, 42.5% of untyped | +48.7 pts, 54.4% of untyped |
| tox                | super+dev   |             16.0% |         63.0% |            67.9% |                  70.5% | +46.9 pts, 55.9% of untyped | +54.5 pts, 64.9% of untyped |
| trio               | super+dev   |             15.0% |         46.4% |            54.0% |                  55.8% | +31.3 pts, 36.9% of untyped | +40.7 pts, 47.9% of untyped |
| langchain-core     | super+dev   |             20.6% |         56.8% |            61.2% |                  63.4% | +36.2 pts, 45.6% of untyped | +42.8 pts, 53.9% of untyped |
| matplotlib         | super+dev   |              0.7% |         31.6% |            40.3% |                  43.1% | +30.9 pts, 31.1% of untyped | +42.4 pts, 42.7% of untyped |
| **Total**          | super+dev   |              5.0% |         31.8% |            44.0% |                  50.1% | +26.8 pts, 28.2% of untyped | +45.2 pts, 47.5% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus             | fix                |  fixed | certain | likely |  guess | broken | left |  typed | bindings | seconds |
| ------------------ | ------------------ | -----: | ------: | -----: | -----: | -----: | ---: | -----: | -------: | ------: |
| standard library   | certain            | 37,413 |  37,413 |        |        |      0 |    0 | 38,742 |  115,001 |    80.9 |
| standard library   | likely             | 44,418 |  37,689 |  6,729 |        |      0 |    0 | 45,747 |  115,001 |   116.8 |
| standard library   | unsafe             | 51,679 |  37,420 |  6,709 |  7,550 |      0 |    0 | 53,008 |  115,001 |    99.4 |
| standard library   | infer-basedpyright | 59,379 |  37,422 |  7,121 | 14,836 |      0 |    4 | 60,708 |  115,001 |   132.4 |
| standard library   | infer-ty           | 57,535 |  37,452 |  7,080 | 13,003 |      0 |    1 | 58,864 |  115,001 |   123.8 |
| standard library   | infer-pyrefly      | 59,791 |  37,411 |  7,177 | 15,203 |      0 |    9 | 61,120 |  115,001 |   122.0 |
| django             | certain            |  2,625 |   2,625 |        |        |      0 |    0 |  2,630 |   17,181 |    18.4 |
| django             | likely             |  3,360 |   2,630 |    730 |        |      0 |    0 |  3,365 |   17,181 |    18.8 |
| django             | unsafe             |  5,517 |   2,625 |    728 |  2,164 |      0 |    0 |  5,522 |   17,181 |    19.5 |
| django             | infer-basedpyright |  5,909 |   2,619 |    741 |  2,549 |      0 |    0 |  5,914 |   17,181 |    34.0 |
| django             | infer-ty           |  5,728 |   2,626 |    736 |  2,366 |      0 |    0 |  5,733 |   17,181 |    32.9 |
| django             | infer-pyrefly      |  6,194 |   2,614 |    749 |  2,831 |      0 |    0 |  6,199 |   17,181 |    36.9 |
| django             | infer-trace        |  6,061 |   2,625 |    758 |  2,678 |      0 |    0 |  6,066 |   17,181 |    17.2 |
| sqlalchemy         | certain            |  2,146 |   2,146 |        |        |      0 |    0 |  4,481 |   15,304 |    14.7 |
| sqlalchemy         | likely             |  2,592 |   2,154 |    438 |        |      0 |    0 |  4,927 |   15,304 |    21.9 |
| sqlalchemy         | unsafe             |  3,299 |   2,146 |    438 |    715 |      0 |    0 |  5,634 |   15,304 |    27.4 |
| sqlalchemy         | infer-basedpyright |  4,019 |   2,148 |    476 |  1,395 |      0 |    0 |  6,354 |   15,304 |    33.4 |
| sqlalchemy         | infer-ty           |  3,962 |   2,148 |    465 |  1,349 |      0 |    0 |  6,297 |   15,304 |    34.9 |
| sqlalchemy         | infer-pyrefly      |  4,284 |   2,147 |    478 |  1,659 |      0 |    0 |  6,619 |   15,304 |    33.1 |
| sqlalchemy         | infer-trace        |  3,453 |   2,146 |    438 |    869 |      0 |    0 |  5,788 |   15,304 |    13.6 |
| pydantic           | certain            |  1,203 |   1,203 |        |        |      0 |    0 |  2,105 |    4,019 |     4.4 |
| pydantic           | likely             |  1,354 |   1,210 |    144 |        |      0 |    0 |  2,256 |    4,019 |     6.0 |
| pydantic           | unsafe             |  1,617 |   1,203 |    143 |    271 |      0 |    0 |  2,519 |    4,019 |     4.8 |
| pydantic           | infer-basedpyright |  1,835 |   1,204 |    146 |    485 |      0 |    0 |  2,737 |    4,019 |     6.7 |
| pydantic           | infer-ty           |  1,784 |   1,204 |    143 |    437 |      0 |    0 |  2,686 |    4,019 |     5.2 |
| pydantic           | infer-pyrefly      |  1,867 |   1,204 |    144 |    519 |      0 |    0 |  2,769 |    4,019 |    10.3 |
| pydantic           | infer-trace        |  1,618 |   1,203 |    143 |    272 |      0 |    0 |  2,520 |    4,019 |     3.2 |
| pandas             | certain            | 17,867 |  17,867 |        |        |      0 |    0 | 19,136 |   79,062 |    54.7 |
| pandas             | likely             | 42,201 |  18,089 | 24,112 |        |      0 |    0 | 43,470 |   79,062 |   128.3 |
| pandas             | unsafe             | 43,351 |  17,865 | 24,083 |  1,403 |      0 |    0 | 44,620 |   79,062 |   175.6 |
| pandas             | infer-basedpyright | 48,629 |  17,861 | 24,090 |  6,678 |      0 |    0 | 49,898 |   79,062 |   198.9 |
| pandas             | infer-ty           | 48,686 |  17,873 | 24,091 |  6,722 |      0 |    3 | 49,955 |   79,062 |   200.4 |
| pandas             | infer-pyrefly      | 50,939 |  17,859 | 24,043 |  9,037 |      0 |    2 | 52,208 |   79,062 |   157.9 |
| pandas             | infer-trace        | 44,786 |  17,868 | 23,954 |  2,964 |      0 |    0 | 46,055 |   79,062 |   132.3 |
| twisted            | certain            |  2,435 |   2,435 |        |        |      0 |    0 |  2,435 |   17,874 |     6.9 |
| twisted            | likely             |  6,177 |   2,453 |  3,724 |        |      0 |    0 |  6,177 |   17,874 |    13.5 |
| twisted            | unsafe             |  7,265 |   2,434 |  3,724 |  1,107 |      0 |    0 |  7,265 |   17,874 |    12.1 |
| twisted            | infer-basedpyright |  8,605 |   2,435 |  3,740 |  2,430 |      0 |    0 |  8,605 |   17,874 |    20.4 |
| twisted            | infer-ty           |  7,647 |   2,434 |  3,735 |  1,478 |      0 |    0 |  7,647 |   17,874 |    15.8 |
| twisted            | infer-pyrefly      |  8,468 |   2,434 |  3,744 |  2,290 |      0 |    0 |  8,468 |   17,874 |    16.8 |
| pip                | certain            |  2,243 |   2,243 |        |        |      0 |    0 |  2,380 |    9,064 |     7.8 |
| pip                | likely             |  2,738 |   2,250 |    488 |        |      0 |    0 |  2,875 |    9,064 |     9.8 |
| pip                | unsafe             |  3,589 |   2,243 |    486 |    860 |      0 |    0 |  3,726 |    9,064 |     9.6 |
| pip                | infer-basedpyright |  4,312 |   2,244 |    530 |  1,538 |      0 |    0 |  4,449 |    9,064 |    20.7 |
| pip                | infer-ty           |  3,878 |   2,244 |    501 |  1,133 |      0 |    4 |  4,015 |    9,064 |    14.0 |
| pip                | infer-pyrefly      |  4,200 |   2,242 |    522 |  1,436 |      0 |    0 |  4,337 |    9,064 |    13.0 |
| structlog          | certain            |     98 |      98 |        |        |      0 |    0 |    207 |      425 |     0.9 |
| structlog          | likely             |    113 |      98 |     15 |        |      0 |    0 |    222 |      425 |     1.5 |
| structlog          | unsafe             |    126 |      98 |     15 |     13 |      0 |    0 |    235 |      425 |     0.9 |
| structlog          | infer-basedpyright |    150 |      98 |     16 |     36 |      0 |    0 |    259 |      425 |     1.9 |
| structlog          | infer-ty           |    137 |      98 |     16 |     23 |      0 |    0 |    246 |      425 |     1.6 |
| structlog          | infer-pyrefly      |    147 |      98 |     17 |     32 |      0 |    0 |    256 |      425 |     1.1 |
| structlog          | infer-trace        |    126 |      98 |     15 |     13 |      0 |    0 |    235 |      425 |     0.9 |
| attrs              | certain            |     93 |      93 |        |        |      0 |    0 |     96 |      396 |     1.2 |
| attrs              | likely             |    102 |      94 |      8 |        |      0 |    0 |    105 |      396 |     1.2 |
| attrs              | unsafe             |    107 |      93 |      8 |      6 |      0 |    0 |    110 |      396 |     1.4 |
| attrs              | infer-basedpyright |    126 |      93 |      8 |     25 |      0 |    0 |    129 |      396 |     1.5 |
| attrs              | infer-ty           |    118 |      93 |      8 |     17 |      0 |    0 |    121 |      396 |     2.0 |
| attrs              | infer-pyrefly      |    123 |      93 |      8 |     22 |      0 |    0 |    126 |      396 |     2.3 |
| attrs              | infer-trace        |    110 |      93 |      9 |      8 |      0 |    0 |    113 |      396 |     2.0 |
| click              | certain            |    311 |     311 |        |        |      0 |    0 |    590 |      887 |     1.1 |
| click              | likely             |    338 |     312 |     26 |        |      0 |    0 |    617 |      887 |     1.6 |
| click              | unsafe             |    375 |     311 |     26 |     38 |      0 |    0 |    654 |      887 |     1.4 |
| click              | infer-basedpyright |    437 |     311 |     30 |     96 |      0 |    0 |    716 |      887 |     3.1 |
| click              | infer-ty           |    453 |     311 |     28 |    114 |      0 |    0 |    732 |      887 |     2.2 |
| click              | infer-pyrefly      |    460 |     311 |     31 |    118 |      0 |    0 |    739 |      887 |     2.0 |
| click              | infer-trace        |    375 |     311 |     26 |     38 |      0 |    0 |    654 |      887 |     1.4 |
| hypercorn          | certain            |    137 |     137 |        |        |      0 |    0 |    307 |      525 |     1.1 |
| hypercorn          | likely             |    157 |     137 |     20 |        |      0 |    0 |    327 |      525 |     1.1 |
| hypercorn          | unsafe             |    195 |     137 |     20 |     38 |      0 |    0 |    365 |      525 |     1.2 |
| hypercorn          | infer-basedpyright |    222 |     137 |     21 |     64 |      0 |    0 |    392 |      525 |     1.8 |
| hypercorn          | infer-ty           |    231 |     137 |     21 |     73 |      0 |    0 |    401 |      525 |     1.7 |
| hypercorn          | infer-pyrefly      |    247 |     138 |     26 |     83 |      0 |    0 |    417 |      525 |     1.8 |
| hypercorn          | infer-trace        |    195 |     137 |     20 |     38 |      0 |    0 |    365 |      525 |     2.1 |
| starlette          | certain            |    322 |     322 |        |        |      0 |    0 |    407 |      829 |     1.1 |
| starlette          | likely             |    398 |     323 |     75 |        |      0 |    0 |    483 |      829 |     2.6 |
| starlette          | unsafe             |    439 |     322 |     75 |     42 |      0 |    0 |    524 |      829 |     1.6 |
| starlette          | infer-basedpyright |    522 |     322 |     74 |    126 |      0 |    0 |    607 |      829 |     2.4 |
| starlette          | infer-ty           |    508 |     322 |     74 |    112 |      0 |    0 |    593 |      829 |     2.0 |
| starlette          | infer-pyrefly      |    510 |     322 |     74 |    114 |      0 |    0 |    595 |      829 |     1.5 |
| starlette          | infer-trace        |    439 |     322 |     75 |     42 |      0 |    0 |    524 |      829 |     1.2 |
| werkzeug           | certain            |    545 |     545 |        |        |      0 |    0 |    761 |    1,509 |     2.8 |
| werkzeug           | likely             |    617 |     546 |     71 |        |      0 |    0 |    833 |    1,509 |     2.8 |
| werkzeug           | unsafe             |    683 |     545 |     71 |     67 |      0 |    0 |    899 |    1,509 |     2.1 |
| werkzeug           | infer-basedpyright |    798 |     545 |     82 |    171 |      0 |    0 |  1,014 |    1,509 |     3.2 |
| werkzeug           | infer-ty           |    824 |     545 |     84 |    195 |      0 |    0 |  1,040 |    1,509 |     3.3 |
| werkzeug           | infer-pyrefly      |    880 |     546 |     82 |    252 |      0 |    0 |  1,096 |    1,509 |     3.1 |
| werkzeug           | infer-trace        |    683 |     545 |     71 |     67 |      0 |    0 |    899 |    1,509 |     1.8 |
| mkdocs             | certain            |    826 |     826 |        |        |      0 |    0 |    937 |    2,443 |     1.9 |
| mkdocs             | likely             |  1,256 |     858 |    398 |        |      0 |    0 |  1,367 |    2,443 |     3.9 |
| mkdocs             | unsafe             |  1,378 |     826 |    398 |    154 |      0 |    0 |  1,489 |    2,443 |     4.7 |
| mkdocs             | infer-basedpyright |  1,474 |     826 |    405 |    243 |      0 |    0 |  1,585 |    2,443 |     5.7 |
| mkdocs             | infer-ty           |  1,501 |     826 |    410 |    265 |      0 |    0 |  1,612 |    2,443 |     4.0 |
| mkdocs             | infer-pyrefly      |  1,559 |     826 |    413 |    320 |      0 |    0 |  1,670 |    2,443 |     3.4 |
| mkdocs             | infer-trace        |  1,390 |     827 |    398 |    165 |      0 |    0 |  1,501 |    2,443 |     1.9 |
| httpx              | certain            |    240 |     240 |        |        |      0 |    0 |    278 |      607 |     0.9 |
| httpx              | likely             |    309 |     250 |     59 |        |      0 |    0 |    347 |      607 |     1.2 |
| httpx              | unsafe             |    324 |     240 |     59 |     25 |      0 |    0 |    362 |      607 |     2.0 |
| httpx              | infer-basedpyright |    411 |     240 |     64 |    107 |      0 |    0 |    449 |      607 |     1.8 |
| httpx              | infer-ty           |    394 |     241 |     63 |     90 |      0 |    0 |    432 |      607 |     2.3 |
| httpx              | infer-pyrefly      |    408 |     241 |     64 |    103 |      0 |    0 |    446 |      607 |     1.7 |
| httpx              | infer-trace        |    324 |     240 |     59 |     25 |      0 |    0 |    362 |      607 |     1.3 |
| black              | certain            |    714 |     714 |        |        |      0 |    0 |    954 |    1,513 |     1.1 |
| black              | likely             |    842 |     727 |    115 |        |      0 |    0 |  1,082 |    1,513 |     1.7 |
| black              | unsafe             |    883 |     714 |    115 |     54 |      0 |    0 |  1,123 |    1,513 |     1.3 |
| black              | infer-basedpyright |  1,042 |     714 |    121 |    207 |      0 |    0 |  1,282 |    1,513 |     1.8 |
| black              | infer-ty           |  1,072 |     714 |    121 |    237 |      0 |    0 |  1,312 |    1,513 |     2.0 |
| black              | infer-pyrefly      |  1,084 |     714 |    119 |    251 |      0 |    0 |  1,324 |    1,513 |     2.0 |
| black              | infer-trace        |    883 |     714 |    115 |     54 |      0 |    0 |  1,123 |    1,513 |     1.2 |
| fastapi            | certain            |    265 |     265 |        |        |      0 |    0 |    802 |    1,279 |     2.6 |
| fastapi            | likely             |    310 |     271 |     39 |        |      0 |    0 |    847 |    1,279 |     4.6 |
| fastapi            | unsafe             |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     3.4 |
| fastapi            | infer-basedpyright |    379 |     265 |     38 |     76 |      0 |    0 |    916 |    1,279 |     3.6 |
| fastapi            | infer-ty           |    379 |     265 |     37 |     77 |      0 |    0 |    916 |    1,279 |     4.6 |
| fastapi            | infer-pyrefly      |    402 |     265 |     40 |     97 |      0 |    0 |    939 |    1,279 |     4.5 |
| fastapi            | infer-trace        |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     4.3 |
| cattrs             | certain            |    114 |     114 |        |        |      0 |    0 |    153 |      559 |     1.0 |
| cattrs             | likely             |    149 |     121 |     28 |        |      0 |    0 |    188 |      559 |     1.4 |
| cattrs             | unsafe             |    167 |     117 |     27 |     23 |      0 |    0 |    206 |      559 |     1.9 |
| cattrs             | infer-basedpyright |    200 |     116 |     30 |     54 |      0 |    0 |    239 |      559 |     1.6 |
| cattrs             | infer-ty           |    203 |     114 |     28 |     61 |      0 |    0 |    242 |      559 |     2.6 |
| cattrs             | infer-pyrefly      |    211 |     114 |     32 |     65 |      0 |    0 |    250 |      559 |     1.5 |
| cattrs             | infer-trace        |    167 |     117 |     27 |     23 |      0 |    0 |    206 |      559 |     0.9 |
| pytest             | certain            |  1,376 |   1,376 |        |        |      0 |    0 |  1,791 |    3,418 |     6.0 |
| pytest             | likely             |  1,536 |   1,381 |    155 |        |      0 |    0 |  1,951 |    3,418 |     6.4 |
| pytest             | unsafe             |  1,689 |   1,376 |    155 |    158 |      0 |    0 |  2,104 |    3,418 |     4.1 |
| pytest             | infer-basedpyright |  2,020 |   1,376 |    173 |    471 |      0 |    0 |  2,435 |    3,418 |     8.1 |
| pytest             | infer-ty           |  2,027 |   1,376 |    175 |    476 |      0 |    0 |  2,442 |    3,418 |     5.6 |
| pytest             | infer-pyrefly      |  2,097 |   1,376 |    177 |    544 |      0 |    0 |  2,512 |    3,418 |     7.6 |
| pytest             | infer-trace        |  1,706 |   1,376 |    155 |    175 |      0 |    0 |  2,121 |    3,418 |     2.9 |
| botocore           | certain            |    548 |     548 |        |        |      0 |    0 |    566 |    3,806 |     4.5 |
| botocore           | likely             |    731 |     550 |    181 |        |      0 |    0 |    749 |    3,806 |     6.5 |
| botocore           | unsafe             |  1,204 |     546 |    179 |    479 |      0 |    0 |  1,222 |    3,806 |     6.1 |
| botocore           | infer-basedpyright |  1,339 |     541 |    178 |    620 |      0 |    0 |  1,357 |    3,806 |     9.1 |
| botocore           | infer-ty           |  1,261 |     546 |    180 |    535 |      0 |    0 |  1,279 |    3,806 |     7.0 |
| botocore           | infer-pyrefly      |  1,325 |     541 |    176 |    608 |      0 |    0 |  1,343 |    3,806 |     6.8 |
| botocore           | infer-trace        |  1,535 |     546 |    199 |    790 |      0 |    0 |  1,553 |    3,806 |     8.5 |
| uvicorn            | certain            |    236 |     236 |        |        |      0 |    0 |    387 |      640 |     1.4 |
| uvicorn            | likely             |    268 |     236 |     32 |        |      0 |    0 |    419 |      640 |     2.1 |
| uvicorn            | unsafe             |    293 |     236 |     32 |     25 |      0 |    0 |    444 |      640 |     2.1 |
| uvicorn            | infer-basedpyright |    378 |     236 |     35 |    107 |      0 |    0 |    529 |      640 |     2.2 |
| uvicorn            | infer-ty           |    362 |     237 |     32 |     93 |      0 |    0 |    513 |      640 |     2.4 |
| uvicorn            | infer-pyrefly      |    383 |     237 |     35 |    111 |      0 |    0 |    534 |      640 |     2.1 |
| uvicorn            | infer-trace        |    293 |     236 |     32 |     25 |      0 |    0 |    444 |      640 |     1.7 |
| mcp                | certain            |    720 |     720 |        |        |      0 |    0 |  1,483 |    2,483 |     2.0 |
| mcp                | likely             |    882 |     726 |    156 |        |      0 |    0 |  1,645 |    2,483 |     5.5 |
| mcp                | unsafe             |    968 |     720 |    156 |     92 |      0 |    0 |  1,731 |    2,483 |     4.8 |
| mcp                | infer-basedpyright |  1,170 |     721 |    164 |    285 |      0 |    0 |  1,933 |    2,483 |     5.4 |
| mcp                | infer-ty           |  1,165 |     721 |    163 |    281 |      0 |    0 |  1,928 |    2,483 |     4.9 |
| mcp                | infer-pyrefly      |  1,211 |     721 |    159 |    331 |      0 |    0 |  1,974 |    2,483 |     5.0 |
| mcp                | infer-trace        |    968 |     720 |    156 |     92 |      0 |    0 |  1,731 |    2,483 |     3.1 |
| requests           | certain            |     96 |      96 |        |        |      0 |    0 |    256 |      559 |     1.6 |
| requests           | likely             |    105 |      96 |      9 |        |      0 |    0 |    265 |      559 |     1.1 |
| requests           | unsafe             |    113 |      96 |      9 |      8 |      0 |    0 |    273 |      559 |     1.4 |
| requests           | infer-basedpyright |    221 |      96 |     16 |    109 |      0 |    0 |    381 |      559 |     1.6 |
| requests           | infer-ty           |    223 |      96 |     13 |    114 |      0 |    0 |    383 |      559 |     1.2 |
| requests           | infer-pyrefly      |    242 |      96 |     15 |    131 |      0 |    0 |    402 |      559 |     1.6 |
| requests           | infer-trace        |    113 |      96 |      9 |      8 |      0 |    0 |    273 |      559 |     1.1 |
| rich               | certain            |  1,022 |   1,022 |        |        |      0 |    0 |  1,360 |    2,516 |     1.7 |
| rich               | likely             |  1,328 |   1,033 |    295 |        |      0 |    0 |  1,666 |    2,516 |     4.2 |
| rich               | unsafe             |  1,455 |   1,022 |    293 |    140 |      0 |    0 |  1,793 |    2,516 |     2.1 |
| rich               | infer-basedpyright |  1,773 |   1,022 |    296 |    455 |      0 |    0 |  2,111 |    2,516 |     4.2 |
| rich               | infer-ty           |  1,737 |   1,022 |    305 |    410 |      0 |    0 |  2,075 |    2,516 |     5.0 |
| rich               | infer-pyrefly      |  1,823 |   1,022 |    311 |    490 |      0 |    0 |  2,161 |    2,516 |     3.4 |
| rich               | infer-trace        |  1,455 |   1,022 |    293 |    140 |      0 |    0 |  1,793 |    2,516 |     2.8 |
| urllib3            | certain            |    259 |     259 |        |        |      0 |    0 |    480 |      855 |     1.1 |
| urllib3            | likely             |    301 |     261 |     40 |        |      0 |    0 |    522 |      855 |     1.2 |
| urllib3            | unsafe             |    338 |     259 |     40 |     39 |      0 |    0 |    559 |      855 |     2.3 |
| urllib3            | infer-basedpyright |    413 |     259 |     40 |    114 |      0 |    0 |    634 |      855 |     3.0 |
| urllib3            | infer-ty           |    417 |     259 |     40 |    118 |      0 |    0 |    638 |      855 |     2.4 |
| urllib3            | infer-pyrefly      |    434 |     259 |     40 |    135 |      0 |    0 |    655 |      855 |     2.6 |
| urllib3            | infer-trace        |    338 |     259 |     40 |     39 |      0 |    0 |    559 |      855 |     3.5 |
| sqlmodel           | certain            |     11 |      11 |        |        |      0 |    0 |     50 |      164 |     1.2 |
| sqlmodel           | likely             |     16 |      11 |      5 |        |      0 |    0 |     55 |      164 |     2.1 |
| sqlmodel           | unsafe             |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     1.6 |
| sqlmodel           | infer-basedpyright |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     2.0 |
| sqlmodel           | infer-ty           |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     2.1 |
| sqlmodel           | infer-pyrefly      |     30 |      11 |      5 |     14 |      0 |    0 |     69 |      164 |     2.6 |
| sqlmodel           | infer-trace        |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     1.3 |
| marshmallow        | certain            |     51 |      51 |        |        |      0 |    0 |    127 |      378 |     0.9 |
| marshmallow        | likely             |     56 |      51 |      5 |        |      0 |    0 |    132 |      378 |     0.9 |
| marshmallow        | unsafe             |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     1.4 |
| marshmallow        | infer-basedpyright |    119 |      51 |      5 |     63 |      0 |    0 |    195 |      378 |     1.4 |
| marshmallow        | infer-ty           |    118 |      51 |      5 |     62 |      0 |    0 |    194 |      378 |     1.8 |
| marshmallow        | infer-pyrefly      |    125 |      51 |      5 |     69 |      0 |    0 |    201 |      378 |     1.6 |
| marshmallow        | infer-trace        |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     0.8 |
| textual            | certain            |  2,800 |   2,800 |        |        |      0 |    0 |  3,994 |    7,677 |     3.6 |
| textual            | likely             |  3,307 |   2,823 |    484 |        |      0 |    0 |  4,501 |    7,677 |     7.6 |
| textual            | unsafe             |  3,574 |   2,800 |    483 |    291 |      0 |    0 |  4,768 |    7,677 |     8.7 |
| textual            | infer-basedpyright |  4,687 |   2,800 |    557 |  1,330 |      0 |    0 |  5,881 |    7,677 |     7.0 |
| textual            | infer-ty           |  4,824 |   2,800 |    565 |  1,459 |      0 |    0 |  6,018 |    7,677 |     8.6 |
| textual            | infer-pyrefly      |  4,933 |   2,800 |    565 |  1,568 |      0 |    0 |  6,127 |    7,677 |     7.0 |
| pdm                | certain            |  1,246 |   1,246 |        |        |      0 |    0 |  1,607 |    3,079 |     5.3 |
| pdm                | likely             |  1,464 |   1,262 |    202 |        |      0 |    0 |  1,825 |    3,079 |     7.1 |
| pdm                | unsafe             |  1,610 |   1,246 |    201 |    163 |      0 |    0 |  1,971 |    3,079 |     6.4 |
| pdm                | infer-basedpyright |  1,939 |   1,251 |    217 |    471 |      0 |    0 |  2,300 |    3,079 |     8.2 |
| pdm                | infer-ty           |  1,984 |   1,251 |    220 |    513 |      0 |    0 |  2,345 |    3,079 |     9.4 |
| pdm                | infer-pyrefly      |  2,044 |   1,251 |    224 |    569 |      0 |    0 |  2,405 |    3,079 |     7.9 |
| pdm                | infer-trace        |  1,610 |   1,246 |    201 |    163 |      0 |    0 |  1,971 |    3,079 |     3.4 |
| strawberry-graphql | certain            |    657 |     657 |        |        |      0 |    0 |  1,433 |    2,582 |     5.5 |
| strawberry-graphql | likely             |    831 |     659 |    172 |        |      0 |    0 |  1,607 |    2,582 |     4.7 |
| strawberry-graphql | unsafe             |    898 |     657 |    172 |     69 |      0 |    0 |  1,674 |    2,582 |     5.6 |
| strawberry-graphql | infer-basedpyright |  1,043 |     659 |    174 |    210 |      0 |    0 |  1,819 |    2,582 |     8.2 |
| strawberry-graphql | infer-ty           |  1,046 |     659 |    173 |    214 |      0 |    0 |  1,822 |    2,582 |     8.8 |
| strawberry-graphql | infer-pyrefly      |  1,045 |     658 |    171 |    216 |      0 |    0 |  1,821 |    2,582 |     7.4 |
| strawberry-graphql | infer-trace        |    898 |     657 |    172 |     69 |      0 |    0 |  1,674 |    2,582 |     3.1 |
| pygments           | certain            |    736 |     736 |        |        |      0 |    0 |    736 |    7,666 |     5.4 |
| pygments           | likely             |    817 |     739 |     78 |        |      0 |    0 |    817 |    7,666 |     8.6 |
| pygments           | unsafe             |  5,353 |     736 |     78 |  4,539 |      0 |    0 |  5,353 |    7,666 |     8.4 |
| pygments           | infer-basedpyright |  5,446 |     736 |     85 |  4,625 |      0 |    0 |  5,446 |    7,666 |    12.9 |
| pygments           | infer-ty           |  5,450 |     736 |     85 |  4,629 |      0 |    0 |  5,450 |    7,666 |    10.2 |
| pygments           | infer-pyrefly      |  5,518 |     736 |     85 |  4,697 |      0 |    0 |  5,518 |    7,666 |    12.7 |
| pygments           | infer-trace        |  5,463 |     731 |    103 |  4,629 |      0 |    0 |  5,463 |    7,666 |    10.6 |
| streamlink         | certain            |    701 |     701 |        |        |      0 |    0 |  2,963 |    5,291 |     4.5 |
| streamlink         | likely             |    839 |     704 |    135 |        |      0 |    0 |  3,101 |    5,291 |     6.4 |
| streamlink         | unsafe             |  1,280 |     701 |    135 |    444 |      0 |    0 |  3,542 |    5,291 |     5.8 |
| streamlink         | infer-basedpyright |  1,627 |     704 |    156 |    767 |      0 |    0 |  3,889 |    5,291 |     8.2 |
| streamlink         | infer-ty           |  1,523 |     703 |    151 |    669 |      0 |    0 |  3,785 |    5,291 |     7.2 |
| streamlink         | infer-pyrefly      |  1,555 |     704 |    153 |    698 |      0 |    0 |  3,817 |    5,291 |     7.5 |
| streamlink         | infer-trace        |  1,288 |     701 |    135 |    452 |      0 |    0 |  3,550 |    5,291 |     3.3 |
| sphinx             | certain            |  3,392 |   3,392 |        |        |      0 |    0 |  4,320 |    8,901 |     8.0 |
| sphinx             | likely             |  3,931 |   3,407 |    524 |        |      0 |    0 |  4,859 |    8,901 |    10.7 |
| sphinx             | unsafe             |  4,335 |   3,392 |    523 |    420 |      0 |    0 |  5,263 |    8,901 |    10.2 |
| sphinx             | infer-basedpyright |  5,090 |   3,393 |    551 |  1,146 |      0 |    0 |  6,018 |    8,901 |    14.6 |
| sphinx             | infer-ty           |  5,204 |   3,392 |    550 |  1,262 |      0 |    0 |  6,132 |    8,901 |    12.1 |
| sphinx             | infer-pyrefly      |  5,326 |   3,393 |    554 |  1,379 |      0 |    0 |  6,254 |    8,901 |    12.7 |
| sphinx             | infer-trace        |  4,335 |   3,392 |    523 |    420 |      0 |    0 |  5,263 |    8,901 |     9.7 |
| tox                | certain            |    985 |     985 |        |        |      0 |    0 |  1,321 |    2,098 |     2.3 |
| tox                | likely             |  1,088 |     986 |    102 |        |      0 |    0 |  1,424 |    2,098 |     4.2 |
| tox                | unsafe             |  1,143 |     985 |    102 |     56 |      0 |    0 |  1,479 |    2,098 |     2.1 |
| tox                | infer-basedpyright |  1,357 |     987 |    118 |    252 |      0 |    0 |  1,693 |    2,098 |     4.5 |
| tox                | infer-ty           |  1,390 |     987 |    117 |    286 |      0 |    0 |  1,726 |    2,098 |     5.0 |
| tox                | infer-pyrefly      |  1,431 |     987 |    117 |    327 |      0 |    0 |  1,767 |    2,098 |     3.1 |
| tox                | infer-trace        |  1,143 |     985 |    102 |     56 |      0 |    0 |  1,479 |    2,098 |     2.2 |
| trio               | certain            |  1,106 |   1,106 |        |        |      0 |    0 |  1,637 |    3,531 |     3.4 |
| trio               | likely             |  1,377 |   1,110 |    267 |        |      0 |    0 |  1,908 |    3,531 |     5.6 |
| trio               | unsafe             |  1,438 |   1,106 |    267 |     65 |      0 |    0 |  1,969 |    3,531 |     6.1 |
| trio               | infer-basedpyright |  1,696 |   1,107 |    273 |    316 |      0 |    0 |  2,227 |    3,531 |     4.1 |
| trio               | infer-ty           |  1,822 |   1,107 |    273 |    442 |      0 |    0 |  2,353 |    3,531 |     6.9 |
| trio               | infer-pyrefly      |  1,927 |   1,107 |    274 |    546 |      0 |    0 |  2,458 |    3,531 |     4.1 |
| trio               | infer-trace        |  1,438 |   1,106 |    267 |     65 |      0 |    0 |  1,969 |    3,531 |     4.7 |
| langchain-core     | certain            |  1,702 |   1,702 |        |        |      0 |    0 |  2,668 |    4,696 |     4.8 |
| langchain-core     | likely             |  1,906 |   1,706 |    200 |        |      0 |    0 |  2,872 |    4,696 |     6.0 |
| langchain-core     | unsafe             |  2,009 |   1,702 |    200 |    107 |      0 |    0 |  2,975 |    4,696 |     7.9 |
| langchain-core     | infer-basedpyright |  2,245 |   1,702 |    209 |    334 |      0 |    0 |  3,211 |    4,696 |    14.3 |
| langchain-core     | infer-ty           |  2,259 |   1,702 |    210 |    347 |      0 |    0 |  3,225 |    4,696 |    12.9 |
| langchain-core     | infer-pyrefly      |  2,353 |   1,702 |    218 |    433 |      0 |    0 |  3,319 |    4,696 |    12.2 |
| langchain-core     | infer-trace        |  2,009 |   1,702 |    200 |    107 |      0 |    0 |  2,975 |    4,696 |    11.1 |
| matplotlib         | certain            |  7,498 |   7,498 |        |        |      0 |    0 |  7,676 |   24,261 |    41.8 |
| matplotlib         | likely             |  9,605 |   7,563 |  2,042 |        |      0 |    0 |  9,783 |   24,261 |    53.2 |
| matplotlib         | unsafe             | 10,287 |   7,507 |  2,037 |    743 |      0 |    0 | 10,465 |   24,261 |    49.0 |
| matplotlib         | infer-basedpyright | 11,871 |   7,517 |  2,131 |  2,223 |      0 |    0 | 12,049 |   24,261 |    75.4 |
| matplotlib         | infer-ty           | 11,910 |   7,507 |  2,143 |  2,260 |      0 |    0 | 12,088 |   24,261 |    79.3 |
| matplotlib         | infer-pyrefly      | 12,989 |   7,503 |  2,139 |  3,347 |      0 |    0 | 13,167 |   24,261 |    81.8 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               |  fixed | certain | likely |  guess |
| ------------------ | ------------------------ | -----: | ------: | -----: | -----: |
| certain            | literal                  | 20,721 |  20,721 |        |        |
| certain            | stdlib                   | 15,287 |  15,287 |        |        |
| certain            | call                     |  8,600 |   8,600 |        |        |
| certain            | container+literal        |  5,268 |   5,268 |        |        |
| certain            | method                   |  3,630 |   3,630 |        |        |
| certain            | builtin                  |  3,380 |   3,380 |        |        |
| certain            | loop                     |  3,146 |   3,146 |        |        |
| certain            | call+unpack              |  2,916 |   2,916 |        |        |
| certain            | copy+loop                |  2,797 |   2,797 |        |        |
| certain            | container+literal+loop   |  1,856 |   1,856 |        |        |
| certain            | literal+method           |  1,324 |   1,324 |        |        |
| certain            | open                     |  1,318 |   1,318 |        |        |
| likely             | constructor              | 30,912 |     269 | 30,643 |        |
| likely             | literal                  | 20,724 |  20,724 |        |        |
| likely             | stdlib                   | 15,377 |  15,377 |        |        |
| likely             | call                     |  9,212 |   8,614 |    598 |        |
| likely             | container+literal        |  5,268 |   5,268 |        |        |
| likely             | method                   |  5,097 |   3,659 |  1,438 |        |
| likely             | builtin                  |  3,380 |   3,380 |        |        |
| likely             | copy+loop                |  3,287 |   2,815 |    472 |        |
| likely             | loop                     |  3,149 |   3,149 |        |        |
| likely             | call+unpack              |  2,916 |   2,916 |        |        |
| likely             | container+literal+loop   |  1,856 |   1,856 |        |        |
| likely             | literal+method           |  1,324 |   1,324 |        |        |
| unsafe             | constructor              | 30,909 |     269 | 30,640 |        |
| unsafe             | literal                  | 20,723 |  20,719 |        |      4 |
| unsafe             | stdlib                   | 15,768 |  15,289 |        |    479 |
| unsafe             | call                     |  9,197 |   8,600 |    597 |        |
| unsafe             | literal+member           |  7,000 |         |        |  7,000 |
| unsafe             | container+literal        |  5,268 |   5,268 |        |        |
| unsafe             | method                   |  5,071 |   3,633 |  1,438 |        |
| unsafe             | builtin                  |  3,380 |   3,380 |        |        |
| unsafe             | returned                 |  3,306 |     975 |        |  2,331 |
| unsafe             | copy+loop                |  3,267 |   2,797 |    470 |        |
| unsafe             | loop                     |  3,146 |   3,146 |        |        |
| unsafe             | call+unpack              |  2,919 |   2,916 |        |      3 |
| infer-basedpyright | constructor              | 30,843 |     268 | 30,575 |        |
| infer-basedpyright | literal                  | 20,724 |  20,720 |        |      4 |
| infer-basedpyright | checker                  | 19,814 |         |        | 19,814 |
| infer-basedpyright | stdlib                   | 15,890 |  15,235 |        |    655 |
| infer-basedpyright | call                     |  9,300 |   8,598 |    702 |        |
| infer-basedpyright | literal+member           |  6,999 |         |        |  6,999 |
| infer-basedpyright | method                   |  5,290 |   3,642 |  1,648 |        |
| infer-basedpyright | container+literal        |  5,270 |   5,270 |        |        |
| infer-basedpyright | copy+loop                |  3,728 |   2,798 |    930 |        |
| infer-basedpyright | returned                 |  3,510 |     956 |        |  2,554 |
| infer-basedpyright | builtin                  |  3,380 |   3,380 |        |        |
| infer-basedpyright | loop                     |  3,146 |   3,146 |        |        |
| infer-ty           | constructor              | 30,847 |     269 | 30,578 |        |
| infer-ty           | literal                  | 20,723 |  20,719 |        |      4 |
| infer-ty           | checker                  | 17,176 |         |        | 17,176 |
| infer-ty           | stdlib                   | 15,903 |  15,251 |        |    652 |
| infer-ty           | call                     |  9,252 |   8,598 |    654 |        |
| infer-ty           | literal+member           |  7,000 |         |        |  7,000 |
| infer-ty           | container+literal        |  5,269 |   5,269 |        |        |
| infer-ty           | method                   |  5,262 |   3,642 |  1,620 |        |
| infer-ty           | copy+loop                |  3,650 |   2,798 |    852 |        |
| infer-ty           | returned                 |  3,457 |     976 |        |  2,481 |
| infer-ty           | builtin                  |  3,380 |   3,380 |        |        |
| infer-ty           | loop                     |  3,146 |   3,146 |        |        |
| infer-pyrefly      | constructor              | 30,780 |     268 | 30,512 |        |
| infer-pyrefly      | checker                  | 25,167 |         |        | 25,167 |
| infer-pyrefly      | literal                  | 20,723 |  20,719 |        |      4 |
| infer-pyrefly      | stdlib                   | 15,889 |  15,236 |        |    653 |
| infer-pyrefly      | call                     |  9,251 |   8,598 |    653 |        |
| infer-pyrefly      | literal+member           |  6,999 |         |        |  6,999 |
| infer-pyrefly      | method                   |  5,302 |   3,640 |  1,662 |        |
| infer-pyrefly      | container+literal        |  5,271 |   5,271 |        |        |
| infer-pyrefly      | copy+loop                |  3,766 |   2,797 |    969 |        |
| infer-pyrefly      | returned                 |  3,498 |     956 |        |  2,542 |
| infer-pyrefly      | builtin                  |  3,380 |   3,380 |        |        |
| infer-pyrefly      | loop                     |  3,146 |   3,146 |        |        |
| infer-trace        | constructor              | 21,998 |      15 | 21,983 |        |
| infer-trace        | literal                  |  9,956 |   9,955 |        |      1 |
| infer-trace        | call                     |  7,873 |   7,329 |    544 |        |
| infer-trace        | literal+member           |  5,168 |         |        |  5,168 |
| infer-trace        | method                   |  3,787 |   2,555 |  1,232 |        |
| infer-trace        | stdlib                   |  2,801 |   2,677 |        |    124 |
| infer-trace        | traced                   |  2,518 |         |        |  2,518 |
| infer-trace        | container+literal+member |  2,305 |         |        |  2,305 |
| infer-trace        | container+literal        |  2,163 |   2,163 |        |        |
| infer-trace        | copy+loop                |  1,574 |   1,341 |    233 |        |
| infer-trace        | builtin                  |  1,407 |   1,407 |        |        |
| infer-trace        | loop                     |    968 |     968 |        |        |
| infer-union        | constructor              | 21,896 |      15 | 21,881 |        |
| infer-union        | agreed+checker           | 10,123 |         |        | 10,123 |
| infer-union        | literal                  |  9,956 |   9,955 |        |      1 |
| infer-union        | call                     |  7,914 |   7,327 |    587 |        |
| infer-union        | literal+member           |  5,168 |         |        |  5,168 |
| infer-union        | checker                  |  4,824 |         |        |  4,824 |
| infer-union        | method                   |  3,935 |   2,562 |  1,373 |        |
| infer-union        | stdlib                   |  2,803 |   2,664 |        |    139 |
| infer-union        | traced                   |  2,481 |         |        |  2,481 |
| infer-union        | container+literal+member |  2,305 |         |        |  2,305 |
| infer-union        | container+literal        |  2,165 |   2,165 |        |        |
| infer-union        | copy+loop                |  1,780 |   1,341 |    439 |        |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus             | untyped | guessed | unfixed | unparsed |
| ------------------ | ------: | ------: | ------: | -------: |
| standard library   | 113,671 |  14,257 |  62,002 |        0 |
| django             |  17,176 |   2,892 |  11,659 |        0 |
| sqlalchemy         |  12,932 |   1,153 |   9,633 |        0 |
| pydantic           |   3,117 |     414 |   1,500 |        0 |
| pandas             |  77,793 |  25,222 |  34,704 |        0 |
| twisted            |  17,874 |   4,827 |  10,612 |        0 |
| pip                |   8,923 |   1,346 |   5,334 |        0 |
| structlog          |     316 |      28 |     190 |        0 |
| attrs              |     393 |      14 |     286 |        0 |
| click              |     607 |      64 |     232 |        0 |
| hypercorn          |     355 |      58 |     160 |        0 |
| starlette          |     744 |     117 |     305 |        0 |
| werkzeug           |   1,293 |     138 |     610 |        0 |
| mkdocs             |   2,331 |     552 |     953 |        0 |
| httpx              |     569 |      84 |     245 |        0 |
| black              |   1,273 |     169 |     390 |        0 |
| fastapi            |     742 |      71 |     406 |        0 |
| cattrs             |     520 |      44 |     364 |        0 |
| pytest             |   3,000 |     313 |   1,311 |        0 |
| botocore           |   3,786 |     656 |   2,582 |        0 |
| uvicorn            |     489 |      57 |     196 |        0 |
| mcp                |   1,720 |     248 |     752 |        0 |
| requests           |     399 |      17 |     286 |        0 |
| rich               |   2,178 |     433 |     723 |        0 |
| urllib3            |     634 |      79 |     296 |        0 |
| sqlmodel           |     125 |      10 |     104 |        0 |
| marshmallow        |     302 |      52 |     199 |        0 |
| textual            |   6,483 |     774 |   2,909 |        0 |
| pdm                |   2,713 |     364 |   1,103 |        0 |
| strawberry-graphql |   1,806 |     241 |     908 |        0 |
| pygments           |   7,666 |   4,617 |   2,313 |        0 |
| streamlink         |   3,029 |     579 |   1,749 |        0 |
| sphinx             |   7,972 |     943 |   3,638 |        0 |
| tox                |   1,762 |     158 |     619 |        0 |
| trio               |   2,984 |     332 |   1,546 |        0 |
| langchain-core     |   3,730 |     307 |   1,721 |        0 |
| matplotlib         |  24,080 |   2,769 |  13,816 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus             | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| ------------------ | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| standard library   |    4 |        71.2 |     27.84 |    1 |                       982.8 |    1030.3 | hyperfine |                yes |
| django             |    4 |       15.66 |      5.84 |    1 |                       201.4 |     214.3 | hyperfine |                yes |
| sqlalchemy         |    4 |       13.92 |      7.74 |    1 |                       174.5 |     182.5 | hyperfine |                yes |
| pydantic           |    4 |        2.87 |      1.83 |    1 |                        34.9 |      37.8 | hyperfine |                yes |
| pandas             |    4 |       81.91 |     27.17 |    1 |                      1200.2 |    1232.7 | hyperfine |                yes |
| twisted            |    4 |       10.31 |      3.99 |    1 |                       137.9 |     147.9 | hyperfine |                yes |
| pip                |    4 |        7.06 |      3.09 |    1 |                       100.3 |     106.8 | hyperfine |                yes |
| structlog          |    4 |        0.49 |       0.5 |    1 |                         5.2 |       6.5 | hyperfine |                yes |
| attrs              |    4 |         0.4 |      0.59 |    1 |                         4.2 |       5.3 | hyperfine |                yes |
| click              |    4 |        0.73 |      0.58 |    1 |                         7.7 |       8.9 | hyperfine |                yes |
| hypercorn          |    4 |        0.49 |      0.36 |    1 |                         6.0 |       7.5 | hyperfine |                yes |
| starlette          |    4 |        0.74 |      0.64 |    1 |                         7.9 |       9.5 | hyperfine |                yes |
| werkzeug           |    4 |        1.21 |      0.84 |    1 |                        14.9 |      16.5 | hyperfine |                yes |
| mkdocs             |    4 |        1.93 |       1.1 |    1 |                        17.8 |      20.5 | hyperfine |                yes |
| httpx              |    4 |        0.86 |      0.51 |    1 |                         7.6 |       8.9 | hyperfine |                yes |
| black              |    4 |        0.92 |      0.47 |    1 |                        11.9 |      13.3 | hyperfine |                yes |
| fastapi            |    4 |        1.28 |      1.37 |    1 |                        14.0 |      16.0 | hyperfine |                yes |
| cattrs             |    4 |        0.68 |      0.77 |    1 |                         7.6 |       9.2 | hyperfine |                yes |
| pytest             |    4 |        2.99 |      1.75 |    1 |                        29.9 |      32.5 | hyperfine |                yes |
| botocore           |    4 |        3.45 |      1.96 |    1 |                        40.5 |      43.2 | hyperfine |                yes |
| uvicorn            |    4 |        0.81 |      0.66 |    1 |                         8.9 |      10.5 | hyperfine |                yes |
| mcp                |    4 |        2.21 |      1.31 |    1 |                        23.1 |      25.8 | hyperfine |                yes |
| requests           |    4 |        0.41 |      0.37 |    1 |                         4.9 |       6.2 | hyperfine |                yes |
| rich               |    4 |        1.87 |       1.1 |    1 |                        25.9 |      27.5 | hyperfine |                yes |
| urllib3            |    4 |        1.05 |      0.53 |    1 |                         8.6 |      10.0 | hyperfine |                yes |
| sqlmodel           |    4 |         0.5 |      0.51 |    1 |                         6.8 |       9.7 | hyperfine |                yes |
| marshmallow        |    4 |        0.42 |      0.49 |    1 |                         3.9 |       5.0 | hyperfine |                yes |
| textual            |    4 |        4.03 |      1.85 |    1 |                        53.6 |      57.8 | hyperfine |                yes |
| pdm                |    4 |        2.65 |      1.79 |    1 |                        36.9 |      40.9 | hyperfine |                yes |
| strawberry-graphql |    4 |        3.06 |      2.05 |    1 |                        35.5 |      40.0 | hyperfine |                yes |
| pygments           |    4 |        5.25 |      2.57 |    1 |                        69.9 |      73.9 | hyperfine |                yes |
| streamlink         |    4 |        3.68 |      1.93 |    1 |                        42.1 |      45.3 | hyperfine |                yes |
| sphinx             |    4 |        7.64 |      1.95 |    1 |                        87.2 |      90.4 | hyperfine |                yes |
| tox                |    4 |        1.75 |      1.11 |    1 |                        20.8 |      22.1 | hyperfine |                yes |
| trio               |    4 |        2.83 |      1.69 |    1 |                        33.6 |      35.2 | hyperfine |                yes |
| langchain-core     |    4 |        3.46 |      2.47 |    1 |                        42.9 |      47.0 | hyperfine |                yes |
| matplotlib         |    4 |       37.31 |     15.18 |    1 |                       532.9 |     553.0 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus             | tier                |   told |   held | differed | resting on the trace |                                                                   tests | seconds | untraced |
| ------------------ | ------------------- | -----: | -----: | -------: | -------------------: | ----------------------------------------------------------------------: | ------: | -------: |
| django             |                     |        |        |          |                  485 | Ran 17585 tests: FAILED (failures=5, skipped=1149, expected failures=5) |    70.8 |     58.8 |
| django             | certain             |    982 |    981 |        1 |                      |                                                                         |         |          |
| django             | likely              |    340 |    339 |        1 |                      |                                                                         |         |          |
| django             | guess               |    399 |    382 |       17 |                      |                                                                         |         |          |
| django             | infer-union certain |    967 |    966 |        1 |                      |                                                                         |         |          |
| django             | infer-union likely  |    358 |    356 |        2 |                      |                                                                         |         |          |
| django             | infer-union guess   |    941 |    907 |       34 |                      |                                                                         |         |          |
| sqlalchemy         |                     |        |        |          |                  152 |                                    29521 passed, 975 skipped, 1 warning |   109.8 |    127.1 |
| sqlalchemy         | certain             |  1,195 |  1,167 |       28 |                      |                                                                         |         |          |
| sqlalchemy         | likely              |    188 |    184 |        4 |                      |                                                                         |         |          |
| sqlalchemy         | guess               |    137 |    134 |        3 |                      |                                                                         |         |          |
| sqlalchemy         | infer-union certain |  1,196 |  1,168 |       28 |                      |                                                                         |         |          |
| sqlalchemy         | infer-union likely  |    219 |    213 |        6 |                      |                                                                         |         |          |
| sqlalchemy         | infer-union guess   |    756 |    734 |       22 |                      |                                                                         |         |          |
| pydantic           |                     |        |        |          |                    1 |                         65 failed, 6900 passed, 350 skipped, 29 xfailed |    56.4 |     68.4 |
| pydantic           | certain             |    535 |    530 |        5 |                      |                                                                         |         |          |
| pydantic           | likely              |     49 |     49 |        0 |                      |                                                                         |         |          |
| pydantic           | guess               |     31 |     31 |        0 |                      |                                                                         |         |          |
| pydantic           | infer-union certain |    535 |    530 |        5 |                      |                                                                         |         |          |
| pydantic           | infer-union likely  |     50 |     50 |        0 |                      |                                                                         |         |          |
| pydantic           | infer-union guess   |    153 |    153 |        0 |                      |                                                                         |         |          |
| pandas             |                     |        |        |          |                1,560 |                   165411 passed, 24659 skipped, 753 xfailed, 84 xpassed |   160.6 |    110.6 |
| pandas             | certain             | 13,651 | 13,536 |      115 |                      |                                                                         |         |          |
| pandas             | likely              | 20,625 | 20,551 |       74 |                      |                                                                         |         |          |
| pandas             | guess               |    933 |    893 |       40 |                      |                                                                         |         |          |
| pandas             | infer-union certain | 13,654 | 13,539 |      115 |                      |                                                                         |         |          |
| pandas             | infer-union likely  | 20,396 | 20,316 |       80 |                      |                                                                         |         |          |
| pandas             | infer-union guess   |  7,682 |  7,502 |      180 |                      |                                                                         |         |          |
| structlog          |                     |        |        |          |                    0 |                           24 failed, 860 passed, 37 skipped, 2 warnings |     2.2 |      2.7 |
| structlog          | certain             |     64 |     64 |        0 |                      |                                                                         |         |          |
| structlog          | likely              |      6 |      6 |        0 |                      |                                                                         |         |          |
| structlog          | guess               |      6 |      6 |        0 |                      |                                                                         |         |          |
| structlog          | infer-union certain |     64 |     64 |        0 |                      |                                                                         |         |          |
| structlog          | infer-union likely  |      8 |      8 |        0 |                      |                                                                         |         |          |
| structlog          | infer-union guess   |     26 |     26 |        0 |                      |                                                                         |         |          |
| attrs              |                     |        |        |          |                    2 |                             1 failed, 1382 passed, 2 skipped, 2 xfailed |     7.7 |      2.5 |
| attrs              | certain             |     73 |     73 |        0 |                      |                                                                         |         |          |
| attrs              | likely              |      8 |      8 |        0 |                      |                                                                         |         |          |
| attrs              | guess               |      4 |      4 |        0 |                      |                                                                         |         |          |
| attrs              | infer-union certain |     73 |     73 |        0 |                      |                                                                         |         |          |
| attrs              | infer-union likely  |      8 |      8 |        0 |                      |                                                                         |         |          |
| attrs              | infer-union guess   |     21 |     19 |        2 |                      |                                                                         |         |          |
| click              |                     |        |        |          |                    0 |                    1991 passed, 24 skipped, 31000 deselected, 1 xfailed |     5.0 |      8.2 |
| click              | certain             |    229 |    229 |        0 |                      |                                                                         |         |          |
| click              | likely              |     18 |     17 |        1 |                      |                                                                         |         |          |
| click              | guess               |     26 |     26 |        0 |                      |                                                                         |         |          |
| click              | infer-union certain |    229 |    229 |        0 |                      |                                                                         |         |          |
| click              | infer-union likely  |     21 |     20 |        1 |                      |                                                                         |         |          |
| click              | infer-union guess   |     93 |     93 |        0 |                      |                                                                         |         |          |
| hypercorn          |                     |        |        |          |                    0 |                                                    2 failed, 194 passed |     8.7 |      8.7 |
| hypercorn          | certain             |     63 |     63 |        0 |                      |                                                                         |         |          |
| hypercorn          | likely              |     12 |     12 |        0 |                      |                                                                         |         |          |
| hypercorn          | guess               |     11 |     11 |        0 |                      |                                                                         |         |          |
| hypercorn          | infer-union certain |     64 |     64 |        0 |                      |                                                                         |         |          |
| hypercorn          | infer-union likely  |     17 |     17 |        0 |                      |                                                                         |         |          |
| hypercorn          | infer-union guess   |     40 |     39 |        1 |                      |                                                                         |         |          |
| starlette          |                     |        |        |          |                    0 |                                       1271 passed, 2 skipped, 2 xfailed |     7.2 |     19.5 |
| starlette          | certain             |    201 |    200 |        1 |                      |                                                                         |         |          |
| starlette          | likely              |     64 |     64 |        0 |                      |                                                                         |         |          |
| starlette          | guess               |     31 |     31 |        0 |                      |                                                                         |         |          |
| starlette          | infer-union certain |    201 |    200 |        1 |                      |                                                                         |         |          |
| starlette          | infer-union likely  |     63 |     63 |        0 |                      |                                                                         |         |          |
| starlette          | infer-union guess   |    121 |    121 |        0 |                      |                                                                         |         |          |
| werkzeug           |                     |        |        |          |                    0 |                              1 failed, 979 passed, 1 skipped, 1 warning |    14.7 |     10.6 |
| werkzeug           | certain             |    366 |    362 |        4 |                      |                                                                         |         |          |
| werkzeug           | likely              |     49 |     49 |        0 |                      |                                                                         |         |          |
| werkzeug           | guess               |     34 |     34 |        0 |                      |                                                                         |         |          |
| werkzeug           | infer-union certain |    367 |    363 |        4 |                      |                                                                         |         |          |
| werkzeug           | infer-union likely  |     55 |     55 |        0 |                      |                                                                         |         |          |
| werkzeug           | infer-union guess   |    166 |    166 |        0 |                      |                                                                         |         |          |
| mkdocs             |                     |        |        |          |                   12 |                 Ran 724 tests: FAILED (failures=2, errors=2, skipped=4) |     9.9 |     10.5 |
| mkdocs             | certain             |    643 |    642 |        1 |                      |                                                                         |         |          |
| mkdocs             | likely              |    378 |    378 |        0 |                      |                                                                         |         |          |
| mkdocs             | guess               |    129 |    129 |        0 |                      |                                                                         |         |          |
| mkdocs             | infer-union certain |    643 |    642 |        1 |                      |                                                                         |         |          |
| mkdocs             | infer-union likely  |    389 |    389 |        0 |                      |                                                                         |         |          |
| mkdocs             | infer-union guess   |    283 |    282 |        1 |                      |                                                                         |         |          |
| httpx              |                     |        |        |          |                    0 |                                        1 failed, 1416 passed, 1 skipped |     4.8 |     10.2 |
| httpx              | certain             |    187 |    187 |        0 |                      |                                                                         |         |          |
| httpx              | likely              |     50 |     50 |        0 |                      |                                                                         |         |          |
| httpx              | guess               |     16 |     16 |        0 |                      |                                                                         |         |          |
| httpx              | infer-union certain |    188 |    188 |        0 |                      |                                                                         |         |          |
| httpx              | infer-union likely  |     54 |     54 |        0 |                      |                                                                         |         |          |
| httpx              | infer-union guess   |    104 |    103 |        1 |                      |                                                                         |         |          |
| black              |                     |        |        |          |                    0 |                                519 passed, 1 skipped, 9 subtests passed |     7.0 |      5.8 |
| black              | certain             |    611 |    611 |        0 |                      |                                                                         |         |          |
| black              | likely              |    103 |    103 |        0 |                      |                                                                         |         |          |
| black              | guess               |     42 |     42 |        0 |                      |                                                                         |         |          |
| black              | infer-union certain |    611 |    611 |        0 |                      |                                                                         |         |          |
| black              | infer-union likely  |    106 |    106 |        0 |                      |                                                                         |         |          |
| black              | infer-union guess   |    225 |    225 |        0 |                      |                                                                         |         |          |
| fastapi            |                     |        |        |          |                    0 |                                      3551 passed, 17 skipped, 4 xfailed |    16.3 |     14.5 |
| fastapi            | certain             |    231 |    231 |        0 |                      |                                                                         |         |          |
| fastapi            | likely              |     32 |     32 |        0 |                      |                                                                         |         |          |
| fastapi            | guess               |     23 |     23 |        0 |                      |                                                                         |         |          |
| fastapi            | infer-union certain |    231 |    231 |        0 |                      |                                                                         |         |          |
| fastapi            | infer-union likely  |     34 |     33 |        1 |                      |                                                                         |         |          |
| fastapi            | infer-union guess   |     86 |     86 |        0 |                      |                                                                         |         |          |
| cattrs             |                     |        |        |          |                    0 |                                                  994 passed, 15 xfailed |    22.5 |     20.6 |
| cattrs             | certain             |    108 |    106 |        2 |                      |                                                                         |         |          |
| cattrs             | likely              |     22 |     22 |        0 |                      |                                                                         |         |          |
| cattrs             | guess               |     19 |     19 |        0 |                      |                                                                         |         |          |
| cattrs             | infer-union certain |    105 |    103 |        2 |                      |                                                                         |         |          |
| cattrs             | infer-union likely  |     27 |     26 |        1 |                      |                                                                         |         |          |
| cattrs             | infer-union guess   |     70 |     66 |        4 |                      |                                                                         |         |          |
| pytest             |                     |        |        |          |                   14 |     46 failed, 4059 passed, 110 skipped, 14 xfailed, 1 xpassed, 1 error |    38.2 |     22.3 |
| pytest             | certain             |  1,107 |  1,096 |       11 |                      |                                                                         |         |          |
| pytest             | likely              |    126 |    126 |        0 |                      |                                                                         |         |          |
| pytest             | guess               |    120 |    120 |        0 |                      |                                                                         |         |          |
| pytest             | infer-union certain |  1,107 |  1,096 |       11 |                      |                                                                         |         |          |
| pytest             | infer-union likely  |    146 |    146 |        0 |                      |                                                                         |         |          |
| pytest             | infer-union guess   |    443 |    441 |        2 |                      |                                                                         |         |          |
| botocore           |                     |        |        |          |                  289 |                                       7 failed, 4593 passed, 96 skipped |    31.5 |     29.1 |
| botocore           | certain             |    332 |    331 |        1 |                      |                                                                         |         |          |
| botocore           | likely              |    148 |    148 |        0 |                      |                                                                         |         |          |
| botocore           | guess               |    134 |    126 |        8 |                      |                                                                         |         |          |
| botocore           | infer-union certain |    329 |    328 |        1 |                      |                                                                         |         |          |
| botocore           | infer-union likely  |    148 |    147 |        1 |                      |                                                                         |         |          |
| botocore           | infer-union guess   |    298 |    289 |        9 |                      |                                                                         |         |          |
| uvicorn            |                     |        |        |          |                    0 |                                                 1350 passed, 12 skipped |    40.6 |     30.1 |
| uvicorn            | certain             |    170 |    166 |        4 |                      |                                                                         |         |          |
| uvicorn            | likely              |     27 |     27 |        0 |                      |                                                                         |         |          |
| uvicorn            | guess               |     16 |     16 |        0 |                      |                                                                         |         |          |
| uvicorn            | infer-union certain |    171 |    167 |        4 |                      |                                                                         |         |          |
| uvicorn            | infer-union likely  |     30 |     30 |        0 |                      |                                                                         |         |          |
| uvicorn            | infer-union guess   |     97 |     93 |        4 |                      |                                                                         |         |          |
| mcp                |                     |        |        |          |                    0 |                             3 failed, 6092 passed, 8 skipped, 1 xfailed |    18.5 |     13.9 |
| mcp                | certain             |    536 |    536 |        0 |                      |                                                                         |         |          |
| mcp                | likely              |    137 |    136 |        1 |                      |                                                                         |         |          |
| mcp                | guess               |     59 |     58 |        1 |                      |                                                                         |         |          |
| mcp                | infer-union certain |    536 |    536 |        0 |                      |                                                                         |         |          |
| mcp                | infer-union likely  |    145 |    144 |        1 |                      |                                                                         |         |          |
| mcp                | infer-union guess   |    276 |    272 |        4 |                      |                                                                         |         |          |
| requests           |                     |        |        |          |                    0 |                          617 passed, 15 skipped, 1 xpassed, 18 warnings |    21.8 |     24.1 |
| requests           | certain             |     63 |     62 |        1 |                      |                                                                         |         |          |
| requests           | likely              |      8 |      8 |        0 |                      |                                                                         |         |          |
| requests           | guess               |      5 |      5 |        0 |                      |                                                                         |         |          |
| requests           | infer-union certain |     63 |     62 |        1 |                      |                                                                         |         |          |
| requests           | infer-union likely  |     15 |     15 |        0 |                      |                                                                         |         |          |
| requests           | infer-union guess   |    112 |    112 |        0 |                      |                                                                         |         |          |
| rich               |                     |        |        |          |                    0 |                                                  956 passed, 25 skipped |     5.4 |      4.8 |
| rich               | certain             |    810 |    810 |        0 |                      |                                                                         |         |          |
| rich               | likely              |    148 |    147 |        1 |                      |                                                                         |         |          |
| rich               | guess               |     71 |     71 |        0 |                      |                                                                         |         |          |
| rich               | infer-union certain |    810 |    810 |        0 |                      |                                                                         |         |          |
| rich               | infer-union likely  |    167 |    166 |        1 |                      |                                                                         |         |          |
| rich               | infer-union guess   |    418 |    418 |        0 |                      |                                                                         |         |          |
| urllib3            |                     |        |        |          |                    0 |                        2418 passed, 288 skipped, 4 xfailed, 71 warnings |    63.9 |     54.9 |
| urllib3            | certain             |    151 |    150 |        1 |                      |                                                                         |         |          |
| urllib3            | likely              |     32 |     31 |        1 |                      |                                                                         |         |          |
| urllib3            | guess               |     13 |     13 |        0 |                      |                                                                         |         |          |
| urllib3            | infer-union certain |    151 |    150 |        1 |                      |                                                                         |         |          |
| urllib3            | infer-union likely  |     32 |     31 |        1 |                      |                                                                         |         |          |
| urllib3            | infer-union guess   |     89 |     87 |        2 |                      |                                                                         |         |          |
| sqlmodel           |                     |        |        |          |                    0 |                                       1 failed, 267 passed, 41 warnings |     7.6 |      7.3 |
| sqlmodel           | certain             |      6 |      6 |        0 |                      |                                                                         |         |          |
| sqlmodel           | likely              |      4 |      4 |        0 |                      |                                                                         |         |          |
| sqlmodel           | guess               |      1 |      1 |        0 |                      |                                                                         |         |          |
| sqlmodel           | infer-union certain |      6 |      6 |        0 |                      |                                                                         |         |          |
| sqlmodel           | infer-union likely  |      4 |      4 |        0 |                      |                                                                         |         |          |
| sqlmodel           | infer-union guess   |      8 |      8 |        0 |                      |                                                                         |         |          |
| marshmallow        |                     |        |        |          |                    0 |                                                             1188 passed |     1.6 |      2.2 |
| marshmallow        | certain             |     35 |     34 |        1 |                      |                                                                         |         |          |
| marshmallow        | likely              |      3 |      3 |        0 |                      |                                                                         |         |          |
| marshmallow        | guess               |      0 |      0 |        0 |                      |                                                                         |         |          |
| marshmallow        | infer-union certain |     35 |     34 |        1 |                      |                                                                         |         |          |
| marshmallow        | infer-union likely  |      3 |      3 |        0 |                      |                                                                         |         |          |
| marshmallow        | infer-union guess   |     21 |     20 |        1 |                      |                                                                         |         |          |
| pdm                |                     |        |        |          |                    0 |                                     1472 passed, 1 skipped, 60 warnings |    15.9 |     20.0 |
| pdm                | certain             |    938 |    935 |        3 |                      |                                                                         |         |          |
| pdm                | likely              |    136 |    136 |        0 |                      |                                                                         |         |          |
| pdm                | guess               |    101 |    100 |        1 |                      |                                                                         |         |          |
| pdm                | infer-union certain |    939 |    936 |        3 |                      |                                                                         |         |          |
| pdm                | infer-union likely  |    154 |    154 |        0 |                      |                                                                         |         |          |
| pdm                | infer-union guess   |    418 |    415 |        3 |                      |                                                                         |         |          |
| strawberry-graphql |                     |        |        |          |                    0 | 51 failed, 2521 passed, 3293 skipped, 7 xfailed, 35 warnings, 25 errors |    14.6 |     11.9 |
| strawberry-graphql | certain             |    417 |    411 |        6 |                      |                                                                         |         |          |
| strawberry-graphql | likely              |     99 |     98 |        1 |                      |                                                                         |         |          |
| strawberry-graphql | guess               |     42 |     42 |        0 |                      |                                                                         |         |          |
| strawberry-graphql | infer-union certain |    419 |    413 |        6 |                      |                                                                         |         |          |
| strawberry-graphql | infer-union likely  |    102 |    100 |        2 |                      |                                                                         |         |          |
| strawberry-graphql | infer-union guess   |    144 |    140 |        4 |                      |                                                                         |         |          |
| pygments           |                     |        |        |          |                   89 |                                                 5330 passed, 16 skipped |    17.3 |     21.3 |
| pygments           | certain             |    291 |    291 |        0 |                      |                                                                         |         |          |
| pygments           | likely              |     61 |     61 |        0 |                      |                                                                         |         |          |
| pygments           | guess               |     90 |     90 |        0 |                      |                                                                         |         |          |
| pygments           | infer-union certain |    286 |    286 |        0 |                      |                                                                         |         |          |
| pygments           | infer-union likely  |     72 |     72 |        0 |                      |                                                                         |         |          |
| pygments           | infer-union guess   |    200 |    200 |        0 |                      |                                                                         |         |          |
| streamlink         |                     |        |        |          |                    8 |                            15 failed, 7233 passed, 36 skipped, 9 errors |    10.9 |     21.7 |
| streamlink         | certain             |    287 |    286 |        1 |                      |                                                                         |         |          |
| streamlink         | likely              |     47 |     47 |        0 |                      |                                                                         |         |          |
| streamlink         | guess               |     46 |     46 |        0 |                      |                                                                         |         |          |
| streamlink         | infer-union certain |    289 |    288 |        1 |                      |                                                                         |         |          |
| streamlink         | infer-union likely  |     65 |     60 |        5 |                      |                                                                         |         |          |
| streamlink         | infer-union guess   |    202 |    200 |        2 |                      |                                                                         |         |          |
| sphinx             |                     |        |        |          |                    0 |                          8 failed, 2393 passed, 23 skipped, 35 warnings |    34.5 |     15.1 |
| sphinx             | certain             |  2,124 |  2,093 |       31 |                      |                                                                         |         |          |
| sphinx             | likely              |    426 |    425 |        1 |                      |                                                                         |         |          |
| sphinx             | guess               |    219 |    215 |        4 |                      |                                                                         |         |          |
| sphinx             | infer-union certain |  2,125 |  2,094 |       31 |                      |                                                                         |         |          |
| sphinx             | infer-union likely  |    443 |    439 |        4 |                      |                                                                         |         |          |
| sphinx             | infer-union guess   |    934 |    899 |       35 |                      |                                                                         |         |          |
| tox                |                     |        |        |          |                    0 |                            17 failed, 8525 passed, 31 skipped, 6 errors |    32.6 |     17.5 |
| tox                | certain             |    741 |    737 |        4 |                      |                                                                         |         |          |
| tox                | likely              |     76 |     76 |        0 |                      |                                                                         |         |          |
| tox                | guess               |     28 |     28 |        0 |                      |                                                                         |         |          |
| tox                | infer-union certain |    743 |    739 |        4 |                      |                                                                         |         |          |
| tox                | infer-union likely  |     88 |     88 |        0 |                      |                                                                         |         |          |
| tox                | infer-union guess   |    261 |    260 |        1 |                      |                                                                         |         |          |
| trio               |                     |        |        |          |                    0 |                                       871 passed, 23 skipped, 3 xfailed |    64.3 |     65.2 |
| trio               | certain             |    878 |    876 |        2 |                      |                                                                         |         |          |
| trio               | likely              |    226 |    226 |        0 |                      |                                                                         |         |          |
| trio               | guess               |     38 |     38 |        0 |                      |                                                                         |         |          |
| trio               | infer-union certain |    879 |    877 |        2 |                      |                                                                         |         |          |
| trio               | infer-union likely  |    234 |    234 |        0 |                      |                                                                         |         |          |
| trio               | infer-union guess   |    469 |    463 |        6 |                      |                                                                         |         |          |
| langchain-core     |                     |        |        |          |                    0 |     1 failed, 2409 passed, 20 skipped, 9 xfailed, 1 xpassed, 9 warnings |    19.7 |      9.8 |
| langchain-core     | certain             |  1,020 |  1,015 |        5 |                      |                                                                         |         |          |
| langchain-core     | likely              |    141 |    141 |        0 |                      |                                                                         |         |          |
| langchain-core     | guess               |     65 |     62 |        3 |                      |                                                                         |         |          |
| langchain-core     | infer-union certain |  1,020 |  1,015 |        5 |                      |                                                                         |         |          |
| langchain-core     | infer-union likely  |    161 |    161 |        0 |                      |                                                                         |         |          |
| langchain-core     | infer-union guess   |    314 |    307 |        7 |                      |                                                                         |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus             | shape                                        | no fix | traced | one type |
| ------------------ | -------------------------------------------- | -----: | -----: | -------: |
| django             | `call: chained .method()`                    |  1,346 |    953 |      601 |
| django             | `call: self.method()`                        |    978 |    654 |      418 |
| django             | `call: param.method()`                       |    654 |    475 |      375 |
| django             | `call: imported function`                    |    654 |    275 |      199 |
| django             | `call: local.method()`                       |    545 |    384 |      264 |
| django             | `empty list`                                 |    449 |      0 |        0 |
| django             | `copy: local`                                |    434 |    319 |      222 |
| django             | `attr: chained`                              |    406 |    279 |      183 |
| django             | `copy: param (unannotated)`                  |    348 |    236 |      142 |
| django             | `attr: self.x`                               |    342 |    268 |      143 |
| django             | `other constant`                             |    330 |     22 |       22 |
| django             | `None literal`                               |    319 |    104 |      104 |
| django             | `call: imported.attr()`                      |    301 |    144 |       96 |
| django             | `subscript: other`                           |    265 |    197 |      161 |
| django             | `dict (mixed/unknown elements)`              |    237 |    104 |       73 |
| django             | `empty dict`                                 |    201 |      0 |        0 |
| django             | `call: module function (unannotated)`        |    185 |    129 |       91 |
| django             | `tuple (mixed/unknown elements)`             |    176 |     95 |       72 |
| django             | `copy: imported`                             |    175 |      8 |        7 |
| django             | `call: builtin getattr()`                    |    174 |    154 |       72 |
| django             | `subscript: local[...]`                      |    173 |    108 |       89 |
| django             | `attr: local.x`                              |    170 |    129 |       92 |
| django             | `ListComp (unknown elements)`                |    165 |    119 |       82 |
| django             | `list (mixed/unknown elements)`              |    159 |     56 |       44 |
| django             | `conditional`                                |    157 |    127 |       65 |
| django             | `subscript: param[...]`                      |    136 |    111 |       93 |
| django             | `binop (unknown operands)`                   |    130 |     84 |       77 |
| django             | `attr: param.x`                              |    124 |    101 |       73 |
| django             | `boolop (or)`                                |    112 |     93 |       70 |
| django             | `call: builtin set()`                        |    109 |     16 |       12 |
| django             | `attr: imported.x`                           |    105 |     21 |       17 |
| django             | `call: imported class`                       |     95 |     14 |       14 |
| django             | `call: module.func()`                        |     94 |     70 |       60 |
| django             | `call: builtin enumerate()`                  |     85 |     67 |       38 |
| django             | `call: builtin sorted()`                     |     77 |     64 |       58 |
| django             | `call: builtin list()`                       |     62 |     48 |       35 |
| django             | `subscript: imported[...]`                   |     59 |     40 |       36 |
| django             | `DictComp (unknown elements)`                |     57 |     37 |       21 |
| django             | `call: builtin zip()`                        |     56 |     36 |       13 |
| django             | `call: other name`                           |     52 |     36 |       21 |
| django             | `call: local name`                           |     51 |     35 |       16 |
| django             | `call: builtin property()`                   |     49 |      0 |        0 |
| django             | `boolop (and)`                               |     42 |     29 |       22 |
| django             | `call: global.method()`                      |     42 |     28 |       16 |
| django             | `SetComp (unknown elements)`                 |     40 |     21 |       17 |
| django             | `copy: other`                                |     40 |      8 |        6 |
| django             | `empty tuple`                                |     39 |      0 |        0 |
| django             | `compare`                                    |     35 |     20 |       20 |
| django             | `call: builtin next()`                       |     32 |     31 |       27 |
| django             | `call: module class`                         |     31 |      7 |        7 |
| django             | `GeneratorExp (unknown elements)`            |     29 |     27 |       26 |
| django             | `binop (one side literal)`                   |     29 |      6 |        6 |
| django             | `copy: modclass`                             |     27 |      0 |        0 |
| django             | `copy: moddef`                               |     26 |      0 |        0 |
| django             | `copy: global`                               |     25 |      4 |        4 |
| django             | `call: other callee`                         |     24 |     16 |       12 |
| django             | `attr: module.x`                             |     21 |      5 |        4 |
| django             | `call: builtin iter()`                       |     21 |     17 |       15 |
| django             | `call: builtin reversed()`                   |     19 |     16 |        7 |
| django             | `await: call: self.method()`                 |     18 |     14 |        6 |
| django             | `call: builtin tuple()`                      |     18 |     14 |        8 |
| django             | `attr: modclass.x`                           |     17 |      1 |        1 |
| django             | `call: builtin type()`                       |     17 |     14 |       10 |
| django             | `await: call: chained .method()`             |     17 |     17 |        3 |
| django             | `call: other.method()`                       |     15 |     11 |        6 |
| django             | `call: builtin object()`                     |     14 |      2 |        2 |
| django             | `call: modclass.method()`                    |     14 |      5 |        5 |
| django             | `binop: literal % formatting`                |     13 |      8 |        8 |
| django             | `attr: cls.x`                                |     12 |     12 |       10 |
| django             | `copy: builtin`                              |     12 |      1 |        1 |
| django             | `call: builtin staticmethod()`               |     11 |      0 |        0 |
| django             | `call: builtin max()`                        |     11 |      7 |        7 |
| django             | `copy: self`                                 |      9 |      7 |        4 |
| django             | `call: capitalised`                          |      9 |      6 |        3 |
| django             | `await: call: other name`                    |      9 |      9 |        8 |
| django             | `call: cls.method()`                         |      9 |      6 |        4 |
| django             | `call: builtin dict()`                       |      8 |      7 |        3 |
| django             | `set (mixed/unknown elements)`               |      7 |      4 |        4 |
| django             | `call: builtin map()`                        |      7 |      3 |        2 |
| django             | `call: builtin min()`                        |      6 |      2 |        2 |
| django             | `call: builtin frozenset()`                  |      6 |      1 |        1 |
| django             | `attr: global.x`                             |      6 |      1 |        1 |
| django             | `await: call: module.func()`                 |      6 |      0 |        0 |
| django             | `call: builtin.method()`                     |      5 |      3 |        3 |
| django             | `call: param name`                           |      5 |      5 |        1 |
| django             | `await: call: param name`                    |      4 |      4 |        3 |
| django             | `call: builtin sum()`                        |      4 |      3 |        3 |
| django             | `call: builtin filter()`                     |      4 |      4 |        4 |
| django             | `call: builtin divmod()`                     |      4 |      4 |        4 |
| django             | `call: builtin str()`                        |      3 |      2 |        2 |
| django             | `call: builtin len()`                        |      3 |      2 |        2 |
| django             | `call: str-literal.method()`                 |      3 |      3 |        3 |
| django             | `attr: other.x`                              |      3 |      3 |        2 |
| django             | `await: call: param.method()`                |      2 |      2 |        0 |
| django             | `subscript: self[...]`                       |      2 |      1 |        0 |
| django             | `call: global name`                          |      2 |      0 |        0 |
| django             | `call: builtin slice()`                      |      2 |      1 |        1 |
| django             | `await: call: other callee`                  |      2 |      2 |        2 |
| django             | `JoinedStr`                                  |      2 |      1 |        1 |
| django             | `attr: builtin.x`                            |      2 |      1 |        1 |
| django             | `call: builtin int()`                        |      2 |      1 |        1 |
| django             | `call: bytes-literal.method()`               |      2 |      1 |        1 |
| django             | `subscript: global[...]`                     |      2 |      2 |        2 |
| django             | `await: call: local.method()`                |      1 |      1 |        0 |
| django             | `await: call: module function (unannotated)` |      1 |      1 |        1 |
| django             | `call: builtin abs()`                        |      1 |      1 |        1 |
| django             | `await: call: local name`                    |      1 |      1 |        0 |
| django             | `await: call: other.method()`                |      1 |      1 |        0 |
| django             | `call: builtin vars()`                       |      1 |      1 |        0 |
| django             | `call: builtin super()`                      |      1 |      1 |        1 |
| django             | `subscript: other[...]`                      |      1 |      1 |        0 |
| django             | `await: call: imported function`             |      1 |      1 |        0 |
| django             | `call: builtin __import__()`                 |      1 |      1 |        1 |
| django             | `call: builtin repr()`                       |      1 |      1 |        1 |
| django             | `call: builtin memoryview()`                 |      1 |      1 |        1 |
| sqlalchemy         | `call: chained .method()`                    |    940 |    453 |      305 |
| sqlalchemy         | `other constant`                             |    602 |      8 |        8 |
| sqlalchemy         | `attr: chained`                              |    570 |    282 |      215 |
| sqlalchemy         | `call: self.method()`                        |    567 |    295 |      158 |
| sqlalchemy         | `call: local.method()`                       |    521 |    282 |      177 |
| sqlalchemy         | `call: param.method()`                       |    446 |    273 |      162 |
| sqlalchemy         | `attr: self.x`                               |    358 |    277 |      153 |
| sqlalchemy         | `subscript: other`                           |    354 |    217 |      137 |
| sqlalchemy         | `copy: local`                                |    351 |    218 |      133 |
| sqlalchemy         | `call: imported function`                    |    334 |    157 |       87 |
| sqlalchemy         | `call: imported.attr()`                      |    317 |    166 |      108 |
| sqlalchemy         | `attr: param.x`                              |    312 |    248 |      149 |
| sqlalchemy         | `attr: local.x`                              |    253 |    200 |      123 |
| sqlalchemy         | `tuple (mixed/unknown elements)`             |    202 |    135 |       91 |
| sqlalchemy         | `copy: param (unannotated)`                  |    183 |    136 |       92 |
| sqlalchemy         | `subscript: local[...]`                      |    173 |     93 |       54 |
| sqlalchemy         | `None literal`                               |    172 |     73 |       73 |
| sqlalchemy         | `ListComp (unknown elements)`                |    158 |    119 |       69 |
| sqlalchemy         | `copy: modclass`                             |    147 |      1 |        1 |
| sqlalchemy         | `attr: imported.x`                           |    145 |     17 |       17 |
| sqlalchemy         | `copy: imported`                             |    118 |      1 |        1 |
| sqlalchemy         | `call: builtin list()`                       |    117 |     76 |       46 |
| sqlalchemy         | `empty list`                                 |    114 |      0 |        0 |
| sqlalchemy         | `call: module.func()`                        |    107 |     51 |       43 |
| sqlalchemy         | `copy: param (annotated)`                    |    106 |     87 |       49 |
| sqlalchemy         | `dict (mixed/unknown elements)`              |    103 |     16 |       14 |
| sqlalchemy         | `call: builtin getattr()`                    |    100 |     83 |       38 |
| sqlalchemy         | `call: param name`                           |     90 |     36 |       13 |
| sqlalchemy         | `empty dict`                                 |     82 |      0 |        0 |
| sqlalchemy         | `call: builtin set()`                        |     82 |     34 |       23 |
| sqlalchemy         | `binop (unknown operands)`                   |     81 |     42 |       31 |
| sqlalchemy         | `call: other name`                           |     76 |     58 |       33 |
| sqlalchemy         | `subscript: param[...]`                      |     74 |     59 |       36 |
| sqlalchemy         | `boolop (or)`                                |     73 |     59 |       47 |
| sqlalchemy         | `conditional`                                |     71 |     41 |       23 |
| sqlalchemy         | `call: local name`                           |     63 |     51 |       23 |
| sqlalchemy         | `copy: other`                                |     63 |     20 |       15 |
| sqlalchemy         | `list (mixed/unknown elements)`              |     62 |     18 |       10 |
| sqlalchemy         | `DictComp (unknown elements)`                |     61 |     35 |       15 |
| sqlalchemy         | `call: module function (unannotated)`        |     59 |     49 |       37 |
| sqlalchemy         | `call: builtin zip()`                        |     57 |     39 |       20 |
| sqlalchemy         | `copy: global`                               |     50 |      6 |        6 |
| sqlalchemy         | `call: builtin dict()`                       |     49 |     24 |       12 |
| sqlalchemy         | `call: builtin enumerate()`                  |     39 |     29 |        6 |
| sqlalchemy         | `call: builtin tuple()`                      |     38 |     15 |        5 |
| sqlalchemy         | `call: other.method()`                       |     36 |     20 |       10 |
| sqlalchemy         | `SetComp (unknown elements)`                 |     35 |     22 |       16 |
| sqlalchemy         | `call: imported class`                       |     33 |      7 |        7 |
| sqlalchemy         | `call: module function (annotated)`          |     32 |     29 |       14 |
| sqlalchemy         | `call: cls.method()`                         |     30 |     24 |       16 |
| sqlalchemy         | `boolop (and)`                               |     25 |     25 |       21 |
| sqlalchemy         | `call: builtin.method()`                     |     24 |     23 |       10 |
| sqlalchemy         | `call: module class`                         |     23 |     15 |       15 |
| sqlalchemy         | `attr: modclass.x`                           |     21 |      0 |        0 |
| sqlalchemy         | `attr: cls.x`                                |     21 |     21 |       11 |
| sqlalchemy         | `empty tuple`                                |     16 |      0 |        0 |
| sqlalchemy         | `compare`                                    |     15 |      9 |        9 |
| sqlalchemy         | `call: builtin type()`                       |     15 |     10 |        3 |
| sqlalchemy         | `call: other callee`                         |     15 |     11 |        5 |
| sqlalchemy         | `await: call: imported function`             |     15 |     13 |        8 |
| sqlalchemy         | `attr: global.x`                             |     14 |      0 |        0 |
| sqlalchemy         | `GeneratorExp (unknown elements)`            |     13 |      6 |        6 |
| sqlalchemy         | `call: global.method()`                      |     13 |     11 |        9 |
| sqlalchemy         | `copy: moddef`                               |     13 |      0 |        0 |
| sqlalchemy         | `call: builtin sorted()`                     |     12 |      6 |        5 |
| sqlalchemy         | `subscript: global[...]`                     |     12 |     11 |        9 |
| sqlalchemy         | `call: global name`                          |     12 |     12 |        4 |
| sqlalchemy         | `attr: module.x`                             |     11 |      9 |        9 |
| sqlalchemy         | `copy: builtin`                              |     11 |      0 |        0 |
| sqlalchemy         | `attr: other.x`                              |     10 |      7 |        7 |
| sqlalchemy         | `call: builtin object()`                     |     10 |      6 |        6 |
| sqlalchemy         | `call: modclass.method()`                    |      8 |      8 |        5 |
| sqlalchemy         | `subscript: other[...]`                      |      8 |      8 |        4 |
| sqlalchemy         | `call: builtin reversed()`                   |      8 |      6 |        5 |
| sqlalchemy         | `copy: self`                                 |      7 |      6 |        5 |
| sqlalchemy         | `await: call: chained .method()`             |      6 |      1 |        1 |
| sqlalchemy         | `call: builtin __import__()`                 |      5 |      2 |        2 |
| sqlalchemy         | `set (mixed/unknown elements)`               |      5 |      3 |        2 |
| sqlalchemy         | `await: call: self.method()`                 |      4 |      4 |        4 |
| sqlalchemy         | `call: self name`                            |      4 |      4 |        2 |
| sqlalchemy         | `call: builtin frozenset()`                  |      4 |      0 |        0 |
| sqlalchemy         | `call: builtin int()`                        |      3 |      1 |        1 |
| sqlalchemy         | `binop (one side literal)`                   |      3 |      3 |        3 |
| sqlalchemy         | `call: builtin bool()`                       |      3 |      3 |        3 |
| sqlalchemy         | `subscript: imported[...]`                   |      3 |      2 |        1 |
| sqlalchemy         | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| sqlalchemy         | `await: call: local.method()`                |      2 |      0 |        0 |
| sqlalchemy         | `unaryop USub`                               |      2 |      1 |        1 |
| sqlalchemy         | `call: builtin next()`                       |      2 |      2 |        0 |
| sqlalchemy         | `call: builtin max()`                        |      2 |      2 |        2 |
| sqlalchemy         | `call: builtin globals()`                    |      2 |      1 |        1 |
| sqlalchemy         | `call: builtin eval()`                       |      2 |      2 |        0 |
| sqlalchemy         | `subscript: self[...]`                       |      2 |      2 |        0 |
| sqlalchemy         | `call: builtin vars()`                       |      2 |      2 |        2 |
| sqlalchemy         | `call: builtin sum()`                        |      2 |      0 |        0 |
| sqlalchemy         | `await: call: module function (unannotated)` |      2 |      2 |        2 |
| sqlalchemy         | `await: copy: param (annotated)`             |      1 |      0 |        0 |
| sqlalchemy         | `JoinedStr`                                  |      1 |      1 |        1 |
| sqlalchemy         | `call: builtin len()`                        |      1 |      1 |        1 |
| sqlalchemy         | `await: call: module.func()`                 |      1 |      0 |        0 |
| sqlalchemy         | `await: call: builtin anext()`               |      1 |      0 |        0 |
| sqlalchemy         | `call: builtin property()`                   |      1 |      0 |        0 |
| sqlalchemy         | `subscript: modclass[...]`                   |      1 |      0 |        0 |
| sqlalchemy         | `call: builtin str()`                        |      1 |      1 |        1 |
| sqlalchemy         | `binop: literal % formatting`                |      1 |      1 |        1 |
| sqlalchemy         | `call: capitalised`                          |      1 |      1 |        1 |
| sqlalchemy         | `call: builtin id()`                         |      1 |      1 |        1 |
| sqlalchemy         | `await: copy: local`                         |      1 |      1 |        0 |
| sqlalchemy         | `call: str-literal.method()`                 |      1 |      1 |        1 |
| pydantic           | `call: chained .method()`                    |    124 |     53 |       35 |
| pydantic           | `call: imported function`                    |    111 |     61 |       42 |
| pydantic           | `call: local.method()`                       |    111 |     55 |       30 |
| pydantic           | `call: param.method()`                       |     98 |     59 |       31 |
| pydantic           | `call: self.method()`                        |     55 |     32 |        9 |
| pydantic           | `call: builtin getattr()`                    |     53 |     29 |       17 |
| pydantic           | `call: module function (annotated)`          |     53 |     14 |        8 |
| pydantic           | `attr: param.x`                              |     45 |     25 |       12 |
| pydantic           | `conditional`                                |     37 |     18 |       10 |
| pydantic           | `copy: param (annotated)`                    |     36 |     20 |       12 |
| pydantic           | `copy: local`                                |     35 |     16 |       12 |
| pydantic           | `tuple (mixed/unknown elements)`             |     35 |      8 |        6 |
| pydantic           | `call: imported.attr()`                      |     33 |     28 |       10 |
| pydantic           | `attr: chained`                              |     33 |      5 |        4 |
| pydantic           | `subscript: other`                           |     31 |     11 |        3 |
| pydantic           | `boolop (or)`                                |     27 |     14 |        6 |
| pydantic           | `subscript: param[...]`                      |     26 |     15 |       12 |
| pydantic           | `empty dict`                                 |     25 |      0 |        0 |
| pydantic           | `attr: local.x`                              |     25 |      8 |        5 |
| pydantic           | `call: module class`                         |     23 |      2 |        2 |
| pydantic           | `dict (mixed/unknown elements)`              |     22 |     15 |       11 |
| pydantic           | `binop (unknown operands)`                   |     21 |      8 |        6 |
| pydantic           | `copy: imported`                             |     21 |      2 |        2 |
| pydantic           | `attr: cls.x`                                |     20 |      6 |        4 |
| pydantic           | `call: module.func()`                        |     20 |      9 |        6 |
| pydantic           | `subscript: imported[...]`                   |     20 |      1 |        0 |
| pydantic           | `None literal`                               |     19 |     10 |       10 |
| pydantic           | `other constant`                             |     18 |      1 |        1 |
| pydantic           | `ListComp (unknown elements)`                |     16 |      7 |        3 |
| pydantic           | `empty list`                                 |     16 |      0 |        0 |
| pydantic           | `DictComp (unknown elements)`                |     15 |      2 |        1 |
| pydantic           | `copy: builtin`                              |     14 |      0 |        0 |
| pydantic           | `call: builtin zip()`                        |     13 |      2 |        2 |
| pydantic           | `subscript: local[...]`                      |     12 |      4 |        4 |
| pydantic           | `copy: global`                               |     12 |      5 |        3 |
| pydantic           | `attr: self.x`                               |     12 |      5 |        2 |
| pydantic           | `call: builtin tuple()`                      |     12 |      5 |        4 |
| pydantic           | `call: builtin enumerate()`                  |     12 |      2 |        1 |
| pydantic           | `call: builtin dict()`                       |     12 |      1 |        0 |
| pydantic           | `call: param name`                           |     11 |     11 |        6 |
| pydantic           | `call: other name`                           |     10 |      5 |        3 |
| pydantic           | `call: builtin list()`                       |     10 |      7 |        6 |
| pydantic           | `set (mixed/unknown elements)`               |     10 |      0 |        0 |
| pydantic           | `call: builtin set()`                        |      8 |      1 |        1 |
| pydantic           | `GeneratorExp (unknown elements)`            |      8 |      2 |        2 |
| pydantic           | `call: builtin reversed()`                   |      7 |      6 |        2 |
| pydantic           | `call: global.method()`                      |      7 |      1 |        0 |
| pydantic           | `call: builtin object()`                     |      6 |      1 |        1 |
| pydantic           | `copy: other`                                |      6 |      5 |        5 |
| pydantic           | `attr: imported.x`                           |      6 |      2 |        2 |
| pydantic           | `call: cls.method()`                         |      6 |      2 |        1 |
| pydantic           | `call: local name`                           |      5 |      3 |        2 |
| pydantic           | `call: capitalised`                          |      5 |      2 |        2 |
| pydantic           | `list (mixed/unknown elements)`              |      5 |      3 |        2 |
| pydantic           | `attr: module.x`                             |      4 |      0 |        0 |
| pydantic           | `-`                                          |      4 |      0 |        0 |
| pydantic           | `call: builtin type()`                       |      4 |      3 |        0 |
| pydantic           | `call: other.method()`                       |      4 |      4 |        2 |
| pydantic           | `call: imported class`                       |      4 |      0 |        0 |
| pydantic           | `call: builtin next()`                       |      4 |      2 |        1 |
| pydantic           | `call: global name`                          |      4 |      4 |        4 |
| pydantic           | `SetComp (unknown elements)`                 |      3 |      2 |        0 |
| pydantic           | `compare`                                    |      3 |      0 |        0 |
| pydantic           | `attr: modclass.x`                           |      3 |      2 |        2 |
| pydantic           | `call: builtin.method()`                     |      3 |      3 |        2 |
| pydantic           | `NamedExpr`                                  |      2 |      0 |        0 |
| pydantic           | `call: builtin len()`                        |      2 |      2 |        2 |
| pydantic           | `attr: builtin.x`                            |      2 |      0 |        0 |
| pydantic           | `copy: cls`                                  |      2 |      2 |        1 |
| pydantic           | `subscript: builtin[...]`                    |      2 |      0 |        0 |
| pydantic           | `attr: other.x`                              |      2 |      0 |        0 |
| pydantic           | `subscript: global[...]`                     |      2 |      1 |        1 |
| pydantic           | `call: builtin max()`                        |      2 |      2 |        2 |
| pydantic           | `call: builtin min()`                        |      2 |      2 |        2 |
| pydantic           | `call: str-literal.method()`                 |      2 |      0 |        0 |
| pydantic           | `call: builtin globals()`                    |      1 |      1 |        1 |
| pydantic           | `copy: moddef`                               |      1 |      0 |        0 |
| pydantic           | `call: modclass.method()`                    |      1 |      1 |        1 |
| pydantic           | `binop (one side literal)`                   |      1 |      1 |        1 |
| pydantic           | `call: builtin iter()`                       |      1 |      0 |        0 |
| pydantic           | `call: builtin open()`                       |      1 |      0 |        0 |
| pydantic           | `copy: self`                                 |      1 |      0 |        0 |
| pandas             | `call: local.method()`                       |  5,920 |  4,892 |    4,549 |
| pandas             | `call: chained .method()`                    |  4,525 |  3,478 |    3,154 |
| pandas             | `call: module.func()`                        |  3,333 |  2,199 |    2,091 |
| pandas             | `copy: param (unannotated)`                  |  1,955 |  1,735 |      793 |
| pandas             | `subscript: other`                           |  1,510 |  1,226 |    1,093 |
| pandas             | `call: imported function`                    |  1,438 |  1,033 |      877 |
| pandas             | `call: param.method()`                       |  1,404 |    978 |      771 |
| pandas             | `binop (unknown operands)`                   |  1,100 |    952 |      803 |
| pandas             | `subscript: local[...]`                      |    948 |    756 |      707 |
| pandas             | `list (mixed/unknown elements)`              |    778 |    532 |      399 |
| pandas             | `call: param name`                           |    769 |    726 |      269 |
| pandas             | `attr: chained`                              |    768 |    511 |      415 |
| pandas             | `call: imported class`                       |    736 |    631 |      626 |
| pandas             | `call: self.method()`                        |    585 |    394 |      236 |
| pandas             | `call: other callee`                         |    503 |    418 |      340 |
| pandas             | `conditional`                                |    470 |    379 |      202 |
| pandas             | `attr: local.x`                              |    424 |    318 |      257 |
| pandas             | `copy: local`                                |    412 |    272 |      192 |
| pandas             | `subscript: param[...]`                      |    384 |    276 |      167 |
| pandas             | `tuple (mixed/unknown elements)`             |    370 |    224 |      173 |
| pandas             | `ListComp (unknown elements)`                |    359 |    185 |      131 |
| pandas             | `compare`                                    |    347 |    271 |      250 |
| pandas             | `dict (mixed/unknown elements)`              |    331 |    207 |      180 |
| pandas             | `call: imported.attr()`                      |    328 |    231 |      162 |
| pandas             | `call: builtin getattr()`                    |    307 |    224 |      153 |
| pandas             | `call: builtin zip()`                        |    306 |    209 |      150 |
| pandas             | `call: local name`                           |    293 |    252 |      146 |
| pandas             | `attr: param.x`                              |    281 |    188 |      101 |
| pandas             | `empty list`                                 |    276 |      0 |        0 |
| pandas             | `call: module function (unannotated)`        |    275 |    133 |       82 |
| pandas             | `attr: self.x`                               |    274 |    192 |      105 |
| pandas             | `binop (one side literal)`                   |    253 |    199 |      178 |
| pandas             | `call: builtin enumerate()`                  |    233 |    156 |      108 |
| pandas             | `other constant`                             |    177 |     47 |       47 |
| pandas             | `call: builtin list()`                       |    170 |    126 |       86 |
| pandas             | `None literal`                               |    157 |    113 |      113 |
| pandas             | `Lambda`                                     |    120 |     75 |       75 |
| pandas             | `call: global.method()`                      |    118 |      4 |        2 |
| pandas             | `attr: module.x`                             |    116 |     79 |       77 |
| pandas             | `call: other name`                           |    113 |     75 |       52 |
| pandas             | `attr: imported.x`                           |     93 |     22 |       22 |
| pandas             | `empty dict`                                 |     90 |      0 |        0 |
| pandas             | `copy: imported`                             |     89 |     50 |       50 |
| pandas             | `call: module function (annotated)`          |     85 |     47 |       24 |
| pandas             | `copy: other`                                |     78 |      7 |        4 |
| pandas             | `copy: param (annotated)`                    |     70 |     46 |       31 |
| pandas             | `GeneratorExp (unknown elements)`            |     70 |     61 |       61 |
| pandas             | `call: capitalised`                          |     60 |     59 |       58 |
| pandas             | `copy: builtin`                              |     59 |     43 |       43 |
| pandas             | `DictComp (unknown elements)`                |     57 |     42 |       32 |
| pandas             | `call: builtin set()`                        |     49 |     18 |       13 |
| pandas             | `unaryop Invert`                             |     40 |     28 |       26 |
| pandas             | `call: other.method()`                       |     39 |     20 |       15 |
| pandas             | `boolop (and)`                               |     35 |     20 |       19 |
| pandas             | `call: builtin next()`                       |     35 |     29 |       21 |
| pandas             | `call: builtin divmod()`                     |     35 |     24 |       24 |
| pandas             | `boolop (or)`                                |     32 |     20 |       20 |
| pandas             | `call: builtin dict()`                       |     31 |     11 |        6 |
| pandas             | `call: builtin sorted()`                     |     29 |     23 |       22 |
| pandas             | `call: builtin tuple()`                      |     26 |     17 |        9 |
| pandas             | `call: builtin type()`                       |     26 |     25 |        6 |
| pandas             | `call: builtin slice()`                      |     25 |     22 |       22 |
| pandas             | `call: cls name`                             |     22 |     15 |        1 |
| pandas             | `call: builtin open()`                       |     20 |     13 |        6 |
| pandas             | `unaryop USub`                               |     19 |     14 |       14 |
| pandas             | `call: builtin max()`                        |     19 |     15 |       13 |
| pandas             | `copy: self`                                 |     18 |     16 |       10 |
| pandas             | `subscript: self[...]`                       |     18 |     16 |       11 |
| pandas             | `subscript: imported[...]`                   |     17 |     13 |       11 |
| pandas             | `copy: moddef`                               |     17 |      0 |        0 |
| pandas             | `attr: other.x`                              |     14 |      1 |        1 |
| pandas             | `SetComp (unknown elements)`                 |     14 |     10 |        5 |
| pandas             | `copy: global`                               |     13 |      7 |        6 |
| pandas             | `subscript: global[...]`                     |     13 |     11 |        4 |
| pandas             | `call: cls.method()`                         |     13 |     12 |        9 |
| pandas             | `set (mixed/unknown elements)`               |     12 |      5 |        5 |
| pandas             | `call: builtin min()`                        |     12 |      7 |        6 |
| pandas             | `call: modclass.method()`                    |     11 |      8 |        8 |
| pandas             | `call: builtin len()`                        |     11 |      4 |        4 |
| pandas             | `copy: modclass`                             |     10 |      0 |        0 |
| pandas             | `call: builtin.method()`                     |      9 |      8 |        7 |
| pandas             | `JoinedStr`                                  |      8 |      4 |        4 |
| pandas             | `attr: cls.x`                                |      7 |      5 |        4 |
| pandas             | `call: builtin map()`                        |      7 |      7 |        7 |
| pandas             | `call: builtin abs()`                        |      7 |      6 |        6 |
| pandas             | `call: module class`                         |      7 |      3 |        2 |
| pandas             | `subscript: other[...]`                      |      6 |      3 |        3 |
| pandas             | `call: builtin iter()`                       |      6 |      4 |        3 |
| pandas             | `call: builtin property()`                   |      5 |      0 |        0 |
| pandas             | `call: builtin frozenset()`                  |      5 |      1 |        1 |
| pandas             | `call: builtin eval()`                       |      5 |      5 |        5 |
| pandas             | `call: builtin sum()`                        |      4 |      2 |        2 |
| pandas             | `call: builtin range()`                      |      4 |      2 |        2 |
| pandas             | `call: builtin pow()`                        |      4 |      4 |        4 |
| pandas             | `call: builtin all()`                        |      3 |      2 |        2 |
| pandas             | `call: global name`                          |      3 |      0 |        0 |
| pandas             | `call: builtin round()`                      |      3 |      1 |        1 |
| pandas             | `unaryop UAdd`                               |      3 |      3 |        3 |
| pandas             | `copy: cls`                                  |      2 |      0 |        0 |
| pandas             | `call: builtin object()`                     |      2 |      1 |        1 |
| pandas             | `call: str-literal.method()`                 |      2 |      1 |        1 |
| pandas             | `call: self name`                            |      1 |      1 |        1 |
| pandas             | `attr: modclass.x`                           |      1 |      1 |        1 |
| pandas             | `call: builtin ord()`                        |      1 |      0 |        0 |
| pandas             | `call: builtin isinstance()`                 |      1 |      1 |        1 |
| pandas             | `call: builtin float()`                      |      1 |      0 |        0 |
| pandas             | `call: builtin reversed()`                   |      1 |      0 |        0 |
| pandas             | `call: builtin bytes()`                      |      1 |      1 |        1 |
| pandas             | `attr: builtin.x`                            |      1 |      1 |        1 |
| pandas             | `empty tuple`                                |      1 |      0 |        0 |
| pandas             | `call: builtin repr()`                       |      1 |      1 |        1 |
| structlog          | `copy: other`                                |     47 |      2 |        2 |
| structlog          | `call: param.method()`                       |     27 |     23 |       11 |
| structlog          | `call: imported.attr()`                      |     16 |     15 |       13 |
| structlog          | `attr: chained`                              |     12 |      2 |        2 |
| structlog          | `call: chained .method()`                    |      8 |      6 |        5 |
| structlog          | `call: module function (annotated)`          |      7 |      2 |        1 |
| structlog          | `copy: param (annotated)`                    |      5 |      5 |        4 |
| structlog          | `call: imported function`                    |      5 |      1 |        1 |
| structlog          | `copy: local`                                |      5 |      5 |        5 |
| structlog          | `call: self.method()`                        |      4 |      4 |        0 |
| structlog          | `empty list`                                 |      4 |      0 |        0 |
| structlog          | `call: module.func()`                        |      4 |      3 |        2 |
| structlog          | `attr: self.x`                               |      3 |      3 |        1 |
| structlog          | `boolop (or)`                                |      3 |      3 |        2 |
| structlog          | `tuple (mixed/unknown elements)`             |      3 |      2 |        1 |
| structlog          | `subscript: imported[...]`                   |      3 |      3 |        3 |
| structlog          | `None literal`                               |      3 |      2 |        2 |
| structlog          | `DictComp (unknown elements)`                |      3 |      3 |        3 |
| structlog          | `call: builtin object()`                     |      3 |      0 |        0 |
| structlog          | `copy: global`                               |      3 |      0 |        0 |
| structlog          | `call: builtin getattr()`                    |      3 |      3 |        1 |
| structlog          | `await: call: chained .method()`             |      2 |      0 |        0 |
| structlog          | `dict (mixed/unknown elements)`              |      2 |      1 |        1 |
| structlog          | `empty dict`                                 |      2 |      0 |        0 |
| structlog          | `subscript: global[...]`                     |      2 |      2 |        2 |
| structlog          | `subscript: other`                           |      2 |      2 |        1 |
| structlog          | `copy: moddef`                               |      1 |      0 |        0 |
| structlog          | `call: local name`                           |      1 |      1 |        0 |
| structlog          | `conditional`                                |      1 |      1 |        0 |
| structlog          | `call: local.method()`                       |      1 |      1 |        1 |
| structlog          | `other constant`                             |      1 |      1 |        1 |
| structlog          | `call: builtin type()`                       |      1 |      1 |        1 |
| structlog          | `binop (unknown operands)`                   |      1 |      1 |        1 |
| structlog          | `attr: param.x`                              |      1 |      1 |        0 |
| structlog          | `subscript: local[...]`                      |      1 |      1 |        0 |
| attrs              | `call: imported function`                    |     35 |      6 |        3 |
| attrs              | `copy: param (unannotated)`                  |     18 |     17 |        6 |
| attrs              | `call: module function (annotated)`          |     18 |     15 |       10 |
| attrs              | `call: module function (unannotated)`        |     16 |     15 |        8 |
| attrs              | `call: local.method()`                       |     12 |      9 |        2 |
| attrs              | `empty list`                                 |     11 |      0 |        0 |
| attrs              | `empty dict`                                 |     11 |      0 |        0 |
| attrs              | `attr: self.x`                               |     11 |     11 |        7 |
| attrs              | `call: builtin getattr()`                    |     10 |      7 |        2 |
| attrs              | `call: module.func()`                        |      8 |      6 |        1 |
| attrs              | `copy: local`                                |      8 |      8 |        8 |
| attrs              | `ListComp (unknown elements)`                |      8 |      5 |        3 |
| attrs              | `attr: local.x`                              |      8 |      7 |        5 |
| attrs              | `conditional`                                |      7 |      4 |        4 |
| attrs              | `call: self.method()`                        |      6 |      6 |        0 |
| attrs              | `compare`                                    |      5 |      0 |        0 |
| attrs              | `call: param.method()`                       |      5 |      3 |        2 |
| attrs              | `tuple (mixed/unknown elements)`             |      5 |      4 |        4 |
| attrs              | `copy: imported`                             |      4 |      0 |        0 |
| attrs              | `dict (mixed/unknown elements)`              |      4 |      3 |        2 |
| attrs              | `call: builtin type()`                       |      4 |      3 |        0 |
| attrs              | `attr: modclass.x`                           |      4 |      3 |        3 |
| attrs              | `DictComp (unknown elements)`                |      4 |      0 |        0 |
| attrs              | `boolop (or)`                                |      4 |      3 |        3 |
| attrs              | `attr: param.x`                              |      3 |      3 |        1 |
| attrs              | `call: builtin set()`                        |      3 |      1 |        1 |
| attrs              | `attr: cls.x`                                |      3 |      3 |        2 |
| attrs              | `attr: chained`                              |      3 |      2 |        1 |
| attrs              | `call: chained .method()`                    |      3 |      3 |        0 |
| attrs              | `call: global.method()`                      |      3 |      2 |        2 |
| attrs              | `call: builtin zip()`                        |      3 |      3 |        2 |
| attrs              | `subscript: param[...]`                      |      3 |      3 |        2 |
| attrs              | `copy: moddef`                               |      3 |      1 |        1 |
| attrs              | `copy: other`                                |      3 |      3 |        1 |
| attrs              | `call: other name`                           |      2 |      1 |        1 |
| attrs              | `call: builtin list()`                       |      2 |      2 |        2 |
| attrs              | `call: builtin object()`                     |      2 |      0 |        0 |
| attrs              | `binop (unknown operands)`                   |      2 |      1 |        1 |
| attrs              | `call: other callee`                         |      2 |      2 |        0 |
| attrs              | `call: builtin tuple()`                      |      2 |      2 |        2 |
| attrs              | `subscript: other[...]`                      |      2 |      2 |        2 |
| attrs              | `boolop (and)`                               |      2 |      2 |        2 |
| attrs              | `call: module class`                         |      2 |      2 |        2 |
| attrs              | `subscript: imported[...]`                   |      1 |      0 |        0 |
| attrs              | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| attrs              | `call: param name`                           |      1 |      0 |        0 |
| attrs              | `attr: builtin.x`                            |      1 |      0 |        0 |
| attrs              | `call: imported.attr()`                      |      1 |      0 |        0 |
| attrs              | `call: builtin compile()`                    |      1 |      1 |        1 |
| attrs              | `call: builtin reversed()`                   |      1 |      1 |        0 |
| attrs              | `subscript: other`                           |      1 |      0 |        0 |
| attrs              | `SetComp (unknown elements)`                 |      1 |      0 |        0 |
| attrs              | `call: builtin hash()`                       |      1 |      1 |        1 |
| attrs              | `copy: param (annotated)`                    |      1 |      1 |        1 |
| attrs              | `call: builtin dict()`                       |      1 |      0 |        0 |
| click              | `call: chained .method()`                    |     26 |     21 |       15 |
| click              | `other constant`                             |     17 |      0 |        0 |
| click              | `call: imported function`                    |     16 |     12 |        8 |
| click              | `call: self.method()`                        |     12 |     11 |        3 |
| click              | `call: local.method()`                       |     12 |      9 |        7 |
| click              | `call: builtin getattr()`                    |      9 |      5 |        3 |
| click              | `empty list`                                 |      9 |      0 |        0 |
| click              | `call: module.func()`                        |      9 |      4 |        4 |
| click              | `attr: imported.x`                           |      9 |      6 |        6 |
| click              | `None literal`                               |      9 |      7 |        7 |
| click              | `conditional`                                |      9 |      7 |        7 |
| click              | `attr: self.x`                               |      7 |      5 |        3 |
| click              | `call: param.method()`                       |      7 |      5 |        4 |
| click              | `call: other name`                           |      6 |      4 |        4 |
| click              | `attr: global.x`                             |      5 |      0 |        0 |
| click              | `copy: param (annotated)`                    |      5 |      2 |        2 |
| click              | `call: module function (annotated)`          |      4 |      4 |        0 |
| click              | `copy: local`                                |      4 |      2 |        2 |
| click              | `call: other callee`                         |      4 |      1 |        1 |
| click              | `call: capitalised`                          |      4 |      0 |        0 |
| click              | `GeneratorExp (unknown elements)`            |      4 |      4 |        4 |
| click              | `boolop (and)`                               |      4 |      4 |        4 |
| click              | `call: imported.attr()`                      |      3 |      2 |        1 |
| click              | `call: imported class`                       |      3 |      2 |        2 |
| click              | `subscript: other`                           |      3 |      2 |        2 |
| click              | `attr: module.x`                             |      3 |      3 |        2 |
| click              | `boolop (or)`                                |      2 |      2 |        2 |
| click              | `binop (unknown operands)`                   |      2 |      1 |        1 |
| click              | `call: other.method()`                       |      2 |      2 |        1 |
| click              | `list (mixed/unknown elements)`              |      2 |      1 |        1 |
| click              | `call: global name`                          |      2 |      0 |        0 |
| click              | `copy: builtin`                              |      2 |      0 |        0 |
| click              | `copy: imported`                             |      1 |      1 |        1 |
| click              | `call: builtin dict()`                       |      1 |      1 |        1 |
| click              | `binop (one side literal)`                   |      1 |      0 |        0 |
| click              | `call: global.method()`                      |      1 |      0 |        0 |
| click              | `call: builtin.method()`                     |      1 |      1 |        1 |
| click              | `empty dict`                                 |      1 |      0 |        0 |
| click              | `attr: other.x`                              |      1 |      1 |        1 |
| click              | `DictComp (unknown elements)`                |      1 |      0 |        0 |
| click              | `JoinedStr`                                  |      1 |      0 |        0 |
| click              | `attr: param.x`                              |      1 |      1 |        0 |
| click              | `copy: other`                                |      1 |      0 |        0 |
| click              | `call: local name`                           |      1 |      1 |        0 |
| click              | `call: param name`                           |      1 |      1 |        0 |
| click              | `call: module class`                         |      1 |      1 |        1 |
| click              | `attr: chained`                              |      1 |      1 |        1 |
| click              | `ListComp (unknown elements)`                |      1 |      1 |        1 |
| click              | `subscript: param[...]`                      |      1 |      0 |        0 |
| hypercorn          | `call: chained .method()`                    |     24 |     15 |       12 |
| hypercorn          | `call: module.func()`                        |     13 |      8 |        8 |
| hypercorn          | `call: local.method()`                       |     12 |      2 |        1 |
| hypercorn          | `call: param.method()`                       |     11 |      2 |        1 |
| hypercorn          | `attr: param.x`                              |     11 |      8 |        8 |
| hypercorn          | `None literal`                               |     10 |      3 |        3 |
| hypercorn          | `binop (unknown operands)`                   |      9 |      1 |        1 |
| hypercorn          | `call: imported class`                       |      7 |      3 |        3 |
| hypercorn          | `subscript: param[...]`                      |      6 |      6 |        6 |
| hypercorn          | `call: other.method()`                       |      5 |      3 |        3 |
| hypercorn          | `await: call: chained .method()`             |      4 |      1 |        1 |
| hypercorn          | `binop (one side literal)`                   |      4 |      0 |        0 |
| hypercorn          | `call: imported function`                    |      4 |      0 |        0 |
| hypercorn          | `await: call: param name`                    |      3 |      3 |        2 |
| hypercorn          | `call: self.method()`                        |      3 |      1 |        1 |
| hypercorn          | `copy: local`                                |      3 |      2 |        2 |
| hypercorn          | `dict (mixed/unknown elements)`              |      2 |      1 |        1 |
| hypercorn          | `list (mixed/unknown elements)`              |      2 |      1 |        1 |
| hypercorn          | `copy: imported`                             |      2 |      0 |        0 |
| hypercorn          | `empty list`                                 |      2 |      0 |        0 |
| hypercorn          | `attr: chained`                              |      2 |      1 |        1 |
| hypercorn          | `call: other callee`                         |      2 |      2 |        2 |
| hypercorn          | `tuple (mixed/unknown elements)`             |      2 |      0 |        0 |
| hypercorn          | `call: builtin object()`                     |      1 |      0 |        0 |
| hypercorn          | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| hypercorn          | `call: module function (annotated)`          |      1 |      1 |        1 |
| hypercorn          | `boolop (or)`                                |      1 |      1 |        1 |
| hypercorn          | `other constant`                             |      1 |      0 |        0 |
| hypercorn          | `await: call: local.method()`                |      1 |      0 |        0 |
| hypercorn          | `call: builtin property()`                   |      1 |      0 |        0 |
| hypercorn          | `attr: self.x`                               |      1 |      0 |        0 |
| hypercorn          | `subscript: local[...]`                      |      1 |      0 |        0 |
| hypercorn          | `DictComp (unknown elements)`                |      1 |      1 |        1 |
| hypercorn          | `call: builtin open()`                       |      1 |      0 |        0 |
| hypercorn          | `copy: modclass`                             |      1 |      0 |        0 |
| hypercorn          | `call: builtin next()`                       |      1 |      1 |        1 |
| hypercorn          | `call: builtin min()`                        |      1 |      1 |        1 |
| hypercorn          | `copy: other`                                |      1 |      0 |        0 |
| hypercorn          | `call: builtin eval()`                       |      1 |      0 |        0 |
| hypercorn          | `call: builtin getattr()`                    |      1 |      0 |        0 |
| starlette          | `call: param.method()`                       |     33 |     29 |       20 |
| starlette          | `call: local.method()`                       |     30 |     22 |       17 |
| starlette          | `call: chained .method()`                    |     22 |     20 |       14 |
| starlette          | `call: builtin reversed()`                   |     15 |      4 |        2 |
| starlette          | `subscript: param[...]`                      |     14 |     14 |       13 |
| starlette          | `attr: self.x`                               |     11 |      8 |        4 |
| starlette          | `await: call: self.method()`                 |     10 |      9 |        2 |
| starlette          | `call: module.func()`                        |      9 |      9 |        7 |
| starlette          | `other constant`                             |      9 |      0 |        0 |
| starlette          | `call: imported function`                    |      9 |      9 |        7 |
| starlette          | `tuple (mixed/unknown elements)`             |      8 |      7 |        6 |
| starlette          | `call: self.method()`                        |      8 |      7 |        6 |
| starlette          | `call: other callee`                         |      8 |      8 |        8 |
| starlette          | `await: call: module.func()`                 |      7 |      7 |        6 |
| starlette          | `attr: chained`                              |      6 |      6 |        5 |
| starlette          | `copy: param (annotated)`                    |      6 |      5 |        2 |
| starlette          | `dict (mixed/unknown elements)`              |      6 |      2 |        2 |
| starlette          | `None literal`                               |      5 |      4 |        4 |
| starlette          | `conditional`                                |      5 |      5 |        2 |
| starlette          | `subscript: local[...]`                      |      5 |      5 |        4 |
| starlette          | `copy: local`                                |      5 |      4 |        4 |
| starlette          | `ListComp (unknown elements)`                |      5 |      4 |        4 |
| starlette          | `call: builtin getattr()`                    |      5 |      5 |        3 |
| starlette          | `call: builtin dict()`                       |      5 |      2 |        2 |
| starlette          | `await: call: local.method()`                |      5 |      4 |        3 |
| starlette          | `attr: local.x`                              |      4 |      4 |        4 |
| starlette          | `boolop (or)`                                |      4 |      4 |        3 |
| starlette          | `binop (unknown operands)`                   |      4 |      1 |        1 |
| starlette          | `await: call: other name`                    |      4 |      4 |        2 |
| starlette          | `call: builtin set()`                        |      4 |      3 |        3 |
| starlette          | `call: imported class`                       |      3 |      3 |        2 |
| starlette          | `await: call: chained .method()`             |      3 |      3 |        2 |
| starlette          | `await: call: param name`                    |      3 |      3 |        1 |
| starlette          | `await: call: local name`                    |      2 |      2 |        2 |
| starlette          | `subscript: other`                           |      2 |      2 |        1 |
| starlette          | `attr: param.x`                              |      2 |      2 |        1 |
| starlette          | `boolop (and)`                               |      2 |      2 |        2 |
| starlette          | `subscript: imported[...]`                   |      2 |      1 |        0 |
| starlette          | `call: global.method()`                      |      1 |      1 |        1 |
| starlette          | `attr: imported.x`                           |      1 |      1 |        1 |
| starlette          | `binop (one side literal)`                   |      1 |      0 |        0 |
| starlette          | `copy: imported`                             |      1 |      0 |        0 |
| starlette          | `await: call: other.method()`                |      1 |      1 |        1 |
| starlette          | `copy: other`                                |      1 |      1 |        0 |
| starlette          | `await: call: imported function`             |      1 |      0 |        0 |
| starlette          | `set (mixed/unknown elements)`               |      1 |      1 |        1 |
| starlette          | `call: module function (annotated)`          |      1 |      1 |        1 |
| starlette          | `empty dict`                                 |      1 |      0 |        0 |
| starlette          | `call: builtin sorted()`                     |      1 |      1 |        1 |
| starlette          | `empty list`                                 |      1 |      0 |        0 |
| starlette          | `attr: module.x`                             |      1 |      0 |        0 |
| starlette          | `call: other.method()`                       |      1 |      1 |        1 |
| starlette          | `attr: other.x`                              |      1 |      1 |        1 |
| werkzeug           | `other constant`                             |     81 |      4 |        4 |
| werkzeug           | `call: chained .method()`                    |     63 |     43 |       29 |
| werkzeug           | `call: param.method()`                       |     32 |     29 |       22 |
| werkzeug           | `call: imported function`                    |     32 |     17 |       15 |
| werkzeug           | `copy: local`                                |     31 |     18 |       13 |
| werkzeug           | `call: local.method()`                       |     30 |     16 |       12 |
| werkzeug           | `call: module function (annotated)`          |     27 |     12 |        8 |
| werkzeug           | `empty list`                                 |     23 |      0 |        0 |
| werkzeug           | `call: other callee`                         |     20 |      0 |        0 |
| werkzeug           | `attr: self.x`                               |     19 |     15 |       13 |
| werkzeug           | `call: module.func()`                        |     17 |     10 |        8 |
| werkzeug           | `call: builtin getattr()`                    |     16 |     16 |        9 |
| werkzeug           | `call: self.method()`                        |     15 |     11 |        8 |
| werkzeug           | `copy: self`                                 |     13 |     11 |        6 |
| werkzeug           | `call: other name`                           |     11 |      9 |        8 |
| werkzeug           | `None literal`                               |     11 |     10 |       10 |
| werkzeug           | `subscript: other`                           |     10 |      3 |        3 |
| werkzeug           | `copy: param (annotated)`                    |      9 |      4 |        2 |
| werkzeug           | `list (mixed/unknown elements)`              |      9 |      8 |        7 |
| werkzeug           | `call: local name`                           |      8 |      8 |        7 |
| werkzeug           | `call: builtin set()`                        |      7 |      0 |        0 |
| werkzeug           | `call: builtin enumerate()`                  |      6 |      6 |        2 |
| werkzeug           | `tuple (mixed/unknown elements)`             |      6 |      4 |        1 |
| werkzeug           | `subscript: local[...]`                      |      5 |      5 |        4 |
| werkzeug           | `call: builtin next()`                       |      5 |      5 |        4 |
| werkzeug           | `attr: chained`                              |      5 |      2 |        2 |
| werkzeug           | `call: global.method()`                      |      5 |      5 |        3 |
| werkzeug           | `attr: local.x`                              |      5 |      3 |        3 |
| werkzeug           | `call: other.method()`                       |      5 |      5 |        5 |
| werkzeug           | `boolop (or)`                                |      5 |      2 |        2 |
| werkzeug           | `call: builtin iter()`                       |      4 |      4 |        4 |
| werkzeug           | `empty dict`                                 |      4 |      0 |        0 |
| werkzeug           | `call: imported class`                       |      4 |      1 |        1 |
| werkzeug           | `attr: module.x`                             |      4 |      1 |        1 |
| werkzeug           | `subscript: param[...]`                      |      4 |      3 |        3 |
| werkzeug           | `binop (unknown operands)`                   |      4 |      4 |        4 |
| werkzeug           | `ListComp (unknown elements)`                |      3 |      1 |        1 |
| werkzeug           | `call: builtin repr()`                       |      3 |      3 |        3 |
| werkzeug           | `call: imported.attr()`                      |      3 |      3 |        2 |
| werkzeug           | `copy: imported`                             |      3 |      0 |        0 |
| werkzeug           | `call: param name`                           |      3 |      2 |        1 |
| werkzeug           | `dict (mixed/unknown elements)`              |      3 |      3 |        3 |
| werkzeug           | `subscript: self[...]`                       |      2 |      2 |        0 |
| werkzeug           | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| werkzeug           | `call: builtin hash()`                       |      2 |      2 |        2 |
| werkzeug           | `attr: param.x`                              |      2 |      2 |        1 |
| werkzeug           | `call: builtin min()`                        |      2 |      1 |        1 |
| werkzeug           | `conditional`                                |      2 |      2 |        0 |
| werkzeug           | `call: builtin sorted()`                     |      2 |      0 |        0 |
| werkzeug           | `call: builtin zip()`                        |      2 |      0 |        0 |
| werkzeug           | `GeneratorExp (unknown elements)`            |      1 |      1 |        1 |
| werkzeug           | `call: builtin object()`                     |      1 |      0 |        0 |
| werkzeug           | `call: str-literal.method()`                 |      1 |      1 |        1 |
| werkzeug           | `compare`                                    |      1 |      1 |        1 |
| werkzeug           | `binop (one side literal)`                   |      1 |      1 |        1 |
| werkzeug           | `call: builtin max()`                        |      1 |      1 |        1 |
| werkzeug           | `attr: modclass.x`                           |      1 |      0 |        0 |
| werkzeug           | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| werkzeug           | `copy: moddef`                               |      1 |      1 |        1 |
| werkzeug           | `attr: other.x`                              |      1 |      1 |        0 |
| werkzeug           | `call: builtin list()`                       |      1 |      1 |        1 |
| werkzeug           | `copy: other`                                |      1 |      1 |        1 |
| werkzeug           | `copy: builtin`                              |      1 |      0 |        0 |
| werkzeug           | `subscript: other[...]`                      |      1 |      0 |        0 |
| werkzeug           | `call: builtin compile()`                    |      1 |      1 |        1 |
| werkzeug           | `JoinedStr`                                  |      1 |      0 |        0 |
| werkzeug           | `call: builtin.method()`                     |      1 |      0 |        0 |
| werkzeug           | `copy: global`                               |      1 |      0 |        0 |
| werkzeug           | `call: capitalised`                          |      1 |      1 |        1 |
| werkzeug           | `call: builtin __import__()`                 |      1 |      1 |        1 |
| werkzeug           | `call: builtin property()`                   |      1 |      0 |        0 |
| mkdocs             | `call: imported.attr()`                      |    327 |      7 |        7 |
| mkdocs             | `call: self.method()`                        |    114 |    106 |      103 |
| mkdocs             | `call: local.method()`                       |     56 |     31 |       31 |
| mkdocs             | `dict (mixed/unknown elements)`              |     43 |     33 |       33 |
| mkdocs             | `attr: param.x`                              |     36 |     31 |       30 |
| mkdocs             | `call: param.method()`                       |     31 |     23 |       20 |
| mkdocs             | `call: imported function`                    |     30 |     14 |       13 |
| mkdocs             | `call: chained .method()`                    |     29 |     19 |       17 |
| mkdocs             | `tuple (mixed/unknown elements)`             |     29 |     29 |        9 |
| mkdocs             | `copy: local`                                |     25 |     19 |       15 |
| mkdocs             | `attr: chained`                              |     25 |     21 |       21 |
| mkdocs             | `call: module.func()`                        |     24 |     10 |        9 |
| mkdocs             | `call: other name`                           |     15 |      0 |        0 |
| mkdocs             | `call: other callee`                         |     15 |      0 |        0 |
| mkdocs             | `list (mixed/unknown elements)`              |     13 |     10 |        8 |
| mkdocs             | `attr: self.x`                               |     12 |     12 |        7 |
| mkdocs             | `call: module class`                         |     12 |      1 |        1 |
| mkdocs             | `copy: param (unannotated)`                  |     10 |     10 |        7 |
| mkdocs             | `subscript: other`                           |      9 |      7 |        7 |
| mkdocs             | `call: module function (annotated)`          |      8 |      4 |        2 |
| mkdocs             | `attr: local.x`                              |      8 |      5 |        5 |
| mkdocs             | `subscript: param[...]`                      |      7 |      6 |        5 |
| mkdocs             | `copy: param (annotated)`                    |      6 |      5 |        3 |
| mkdocs             | `empty list`                                 |      6 |      0 |        0 |
| mkdocs             | `None literal`                               |      6 |      6 |        6 |
| mkdocs             | `conditional`                                |      4 |      4 |        4 |
| mkdocs             | `subscript: imported[...]`                   |      4 |      0 |        0 |
| mkdocs             | `call: builtin zip()`                        |      4 |      2 |        0 |
| mkdocs             | `call: other.method()`                       |      4 |      4 |        4 |
| mkdocs             | `call: module function (unannotated)`        |      3 |      1 |        0 |
| mkdocs             | `call: imported class`                       |      3 |      2 |        2 |
| mkdocs             | `subscript: local[...]`                      |      3 |      1 |        1 |
| mkdocs             | `empty dict`                                 |      3 |      0 |        0 |
| mkdocs             | `other constant`                             |      3 |      0 |        0 |
| mkdocs             | `call: builtin reversed()`                   |      2 |      1 |        1 |
| mkdocs             | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| mkdocs             | `call: builtin open()`                       |      2 |      1 |        1 |
| mkdocs             | `call: capitalised`                          |      2 |      1 |        1 |
| mkdocs             | `call: builtin sorted()`                     |      1 |      0 |        0 |
| mkdocs             | `call: builtin dict()`                       |      1 |      1 |        1 |
| mkdocs             | `call: builtin set()`                        |      1 |      0 |        0 |
| mkdocs             | `JoinedStr`                                  |      1 |      0 |        0 |
| mkdocs             | `call: builtin tuple()`                      |      1 |      0 |        0 |
| mkdocs             | `copy: global`                               |      1 |      0 |        0 |
| mkdocs             | `call: builtin getattr()`                    |      1 |      1 |        1 |
| mkdocs             | `call: local name`                           |      1 |      0 |        0 |
| mkdocs             | `copy: self`                                 |      1 |      1 |        1 |
| mkdocs             | `boolop (or)`                                |      1 |      1 |        1 |
| mkdocs             | `ListComp (unknown elements)`                |      1 |      1 |        1 |
| mkdocs             | `copy: modclass`                             |      1 |      0 |        0 |
| mkdocs             | `call: builtin enumerate()`                  |      1 |      1 |        1 |
| mkdocs             | `call: builtin max()`                        |      1 |      1 |        1 |
| mkdocs             | `attr: builtin.x`                            |      1 |      0 |        0 |
| mkdocs             | `call: param name`                           |      1 |      0 |        0 |
| mkdocs             | `SetComp (unknown elements)`                 |      1 |      1 |        1 |
| mkdocs             | `binop (one side literal)`                   |      1 |      1 |        1 |
| httpx              | `call: param.method()`                       |     26 |     19 |       12 |
| httpx              | `call: local.method()`                       |     24 |     18 |       16 |
| httpx              | `attr: self.x`                               |     24 |     20 |       14 |
| httpx              | `call: chained .method()`                    |     23 |     21 |       17 |
| httpx              | `subscript: imported[...]`                   |     18 |      0 |        0 |
| httpx              | `subscript: other`                           |     17 |      2 |        2 |
| httpx              | `boolop (or)`                                |     11 |      9 |        9 |
| httpx              | `call: self.method()`                        |      9 |      6 |        4 |
| httpx              | `attr: chained`                              |      8 |      6 |        6 |
| httpx              | `dict (mixed/unknown elements)`              |      8 |      7 |        7 |
| httpx              | `subscript: param[...]`                      |      8 |      4 |        4 |
| httpx              | `ListComp (unknown elements)`                |      8 |      6 |        6 |
| httpx              | `copy: local`                                |      7 |      2 |        2 |
| httpx              | `None literal`                               |      7 |      7 |        7 |
| httpx              | `call: imported class`                       |      5 |      5 |        5 |
| httpx              | `conditional`                                |      5 |      5 |        3 |
| httpx              | `call: module.func()`                        |      4 |      2 |        2 |
| httpx              | `empty list`                                 |      4 |      0 |        0 |
| httpx              | `copy: param (annotated)`                    |      4 |      4 |        3 |
| httpx              | `Yield`                                      |      3 |      3 |        3 |
| httpx              | `tuple (mixed/unknown elements)`             |      3 |      3 |        3 |
| httpx              | `attr: param.x`                              |      3 |      2 |        2 |
| httpx              | `call: other name`                           |      2 |      2 |        2 |
| httpx              | `list (mixed/unknown elements)`              |      2 |      2 |        2 |
| httpx              | `await: call: chained .method()`             |      2 |      1 |        1 |
| httpx              | `call: builtin reversed()`                   |      2 |      1 |        1 |
| httpx              | `call: builtin locals()`                     |      1 |      0 |        0 |
| httpx              | `await: call: local.method()`                |      1 |      0 |        0 |
| httpx              | `call: builtin list()`                       |      1 |      1 |        1 |
| httpx              | `call: builtin dict()`                       |      1 |      1 |        1 |
| httpx              | `other constant`                             |      1 |      1 |        1 |
| httpx              | `call: builtin.method()`                     |      1 |      1 |        1 |
| httpx              | `copy: modclass`                             |      1 |      0 |        0 |
| httpx              | `await: call: other.method()`                |      1 |      0 |        0 |
| black              | `attr: param.x`                              |     59 |     56 |       30 |
| black              | `subscript: other`                           |     36 |     31 |       17 |
| black              | `attr: local.x`                              |     34 |     31 |       23 |
| black              | `call: local.method()`                       |     32 |     30 |       21 |
| black              | `attr: chained`                              |     19 |     15 |       12 |
| black              | `copy: local`                                |     18 |     15 |       12 |
| black              | `call: chained .method()`                    |     17 |     14 |       12 |
| black              | `copy: builtin`                              |     16 |      0 |        0 |
| black              | `call: imported function`                    |     13 |      5 |        4 |
| black              | `subscript: local[...]`                      |     12 |     11 |       11 |
| black              | `boolop (and)`                               |     11 |      9 |        7 |
| black              | `conditional`                                |     10 |      9 |        5 |
| black              | `empty list`                                 |     10 |      0 |        0 |
| black              | `call: builtin enumerate()`                  |      8 |      7 |        3 |
| black              | `call: module function (annotated)`          |      7 |      5 |        5 |
| black              | `call: module.func()`                        |      7 |      4 |        4 |
| black              | `copy: param (annotated)`                    |      7 |      6 |        6 |
| black              | `call: param.method()`                       |      6 |      6 |        4 |
| black              | `binop (one side literal)`                   |      5 |      5 |        5 |
| black              | `attr: imported.x`                           |      4 |      4 |        4 |
| black              | `binop (unknown operands)`                   |      4 |      4 |        4 |
| black              | `list (mixed/unknown elements)`              |      4 |      4 |        2 |
| black              | `tuple (mixed/unknown elements)`             |      4 |      3 |        1 |
| black              | `call: builtin next()`                       |      4 |      4 |        4 |
| black              | `call: builtin set()`                        |      3 |      1 |        1 |
| black              | `compare`                                    |      3 |      2 |        2 |
| black              | `call: builtin list()`                       |      3 |      3 |        3 |
| black              | `None literal`                               |      3 |      3 |        3 |
| black              | `attr: self.x`                               |      3 |      2 |        1 |
| black              | `copy: imported`                             |      2 |      1 |        1 |
| black              | `call: builtin getattr()`                    |      2 |      2 |        0 |
| black              | `SetComp (unknown elements)`                 |      2 |      2 |        2 |
| black              | `ListComp (unknown elements)`                |      2 |      1 |        1 |
| black              | `boolop (or)`                                |      2 |      2 |        2 |
| black              | `call: other name`                           |      2 |      2 |        2 |
| black              | `call: builtin min()`                        |      1 |      1 |        1 |
| black              | `call: builtin.method()`                     |      1 |      1 |        1 |
| black              | `call: builtin max()`                        |      1 |      1 |        1 |
| black              | `DictComp (unknown elements)`                |      1 |      1 |        1 |
| black              | `dict (mixed/unknown elements)`              |      1 |      1 |        1 |
| black              | `call: builtin iter()`                       |      1 |      1 |        1 |
| black              | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| black              | `attr: module.x`                             |      1 |      1 |        1 |
| black              | `call: other.method()`                       |      1 |      0 |        0 |
| black              | `call: param name`                           |      1 |      1 |        1 |
| black              | `unaryop USub`                               |      1 |      1 |        1 |
| black              | `empty dict`                                 |      1 |      0 |        0 |
| black              | `call: global.method()`                      |      1 |      1 |        1 |
| black              | `other constant`                             |      1 |      0 |        0 |
| black              | `subscript: global[...]`                     |      1 |      0 |        0 |
| black              | `attr: other.x`                              |      1 |      1 |        1 |
| fastapi            | `call: module function (annotated)`          |     41 |     28 |       13 |
| fastapi            | `call: chained .method()`                    |     41 |     39 |       18 |
| fastapi            | `call: imported function`                    |     38 |     31 |        7 |
| fastapi            | `call: local.method()`                       |     27 |     19 |       15 |
| fastapi            | `call: param.method()`                       |     27 |     24 |       11 |
| fastapi            | `call: builtin getattr()`                    |     25 |     22 |       17 |
| fastapi            | `copy: local`                                |     18 |     18 |       11 |
| fastapi            | `attr: local.x`                              |     13 |     13 |        7 |
| fastapi            | `attr: self.x`                               |     12 |     11 |        6 |
| fastapi            | `dict (mixed/unknown elements)`              |     11 |      5 |        2 |
| fastapi            | `conditional`                                |     11 |     11 |        6 |
| fastapi            | `empty dict`                                 |      9 |      0 |        0 |
| fastapi            | `boolop (or)`                                |      9 |      7 |        4 |
| fastapi            | `call: imported class`                       |      7 |      7 |        7 |
| fastapi            | `DictComp (unknown elements)`                |      6 |      4 |        3 |
| fastapi            | `None literal`                               |      6 |      6 |        6 |
| fastapi            | `copy: param (annotated)`                    |      6 |      5 |        2 |
| fastapi            | `call: module.func()`                        |      6 |      6 |        5 |
| fastapi            | `ListComp (unknown elements)`                |      5 |      4 |        1 |
| fastapi            | `attr: param.x`                              |      5 |      4 |        4 |
| fastapi            | `call: other callee`                         |      5 |      5 |        5 |
| fastapi            | `call: global.method()`                      |      5 |      3 |        2 |
| fastapi            | `call: builtin dict()`                       |      5 |      2 |        0 |
| fastapi            | `call: other.method()`                       |      4 |      4 |        3 |
| fastapi            | `await: call: module function (annotated)`   |      4 |      4 |        1 |
| fastapi            | `attr: modclass.x`                           |      4 |      0 |        0 |
| fastapi            | `tuple (mixed/unknown elements)`             |      3 |      3 |        0 |
| fastapi            | `attr: chained`                              |      3 |      3 |        1 |
| fastapi            | `call: builtin reversed()`                   |      3 |      2 |        0 |
| fastapi            | `binop (unknown operands)`                   |      3 |      3 |        2 |
| fastapi            | `list (mixed/unknown elements)`              |      3 |      3 |        2 |
| fastapi            | `await: call: other name`                    |      3 |      3 |        1 |
| fastapi            | `call: other name`                           |      3 |      3 |        2 |
| fastapi            | `copy: other`                                |      3 |      1 |        0 |
| fastapi            | `copy: imported`                             |      2 |      0 |        0 |
| fastapi            | `SetComp (unknown elements)`                 |      2 |      2 |        1 |
| fastapi            | `subscript: param[...]`                      |      2 |      1 |        0 |
| fastapi            | `call: builtin set()`                        |      2 |      2 |        2 |
| fastapi            | `empty list`                                 |      2 |      0 |        0 |
| fastapi            | `await: call: imported function`             |      2 |      2 |        1 |
| fastapi            | `call: local name`                           |      2 |      2 |        1 |
| fastapi            | `call: builtin tuple()`                      |      2 |      2 |        1 |
| fastapi            | `subscript: local[...]`                      |      2 |      2 |        2 |
| fastapi            | `copy: global`                               |      1 |      1 |        1 |
| fastapi            | `subscript: other`                           |      1 |      0 |        0 |
| fastapi            | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| fastapi            | `boolop (and)`                               |      1 |      1 |        0 |
| fastapi            | `await: call: param.method()`                |      1 |      1 |        1 |
| fastapi            | `await: call: other.method()`                |      1 |      1 |        1 |
| fastapi            | `await: call: local.method()`                |      1 |      1 |        1 |
| fastapi            | `call: builtin object()`                     |      1 |      0 |        0 |
| fastapi            | `call: self.method()`                        |      1 |      1 |        1 |
| fastapi            | `other constant`                             |      1 |      0 |        0 |
| fastapi            | `call: imported.attr()`                      |      1 |      1 |        1 |
| fastapi            | `call: builtin type()`                       |      1 |      1 |        0 |
| fastapi            | `compare`                                    |      1 |      1 |        1 |
| fastapi            | `attr: other.x`                              |      1 |      1 |        0 |
| cattrs             | `call: imported function`                    |     54 |     42 |       13 |
| cattrs             | `attr: local.x`                              |     20 |     19 |       12 |
| cattrs             | `empty dict`                                 |     20 |      0 |        0 |
| cattrs             | `copy: local`                                |     19 |     19 |        9 |
| cattrs             | `call: builtin getattr()`                    |     18 |     15 |        4 |
| cattrs             | `empty list`                                 |     18 |      0 |        0 |
| cattrs             | `attr: param.x`                              |     15 |     15 |        7 |
| cattrs             | `call: chained .method()`                    |     13 |     11 |        7 |
| cattrs             | `copy: imported`                             |     11 |      3 |        3 |
| cattrs             | `conditional`                                |     10 |     10 |        5 |
| cattrs             | `attr: global.x`                             |      9 |      1 |        0 |
| cattrs             | `call: builtin set()`                        |      8 |      3 |        0 |
| cattrs             | `subscript: local[...]`                      |      8 |      6 |        5 |
| cattrs             | `call: local.method()`                       |      8 |      8 |        4 |
| cattrs             | `boolop (or)`                                |      7 |      6 |        2 |
| cattrs             | `SetComp (unknown elements)`                 |      7 |      7 |        3 |
| cattrs             | `copy: builtin`                              |      6 |      4 |        4 |
| cattrs             | `call: param.method()`                       |      6 |      5 |        4 |
| cattrs             | `subscript: other`                           |      6 |      5 |        0 |
| cattrs             | `call: builtin zip()`                        |      6 |      6 |        2 |
| cattrs             | `subscript: param[...]`                      |      6 |      6 |        4 |
| cattrs             | `copy: param (annotated)`                    |      6 |      5 |        2 |
| cattrs             | `None literal`                               |      6 |      6 |        6 |
| cattrs             | `call: module function (annotated)`          |      6 |      6 |        2 |
| cattrs             | `attr: imported.x`                           |      5 |      4 |        0 |
| cattrs             | `attr: chained`                              |      5 |      5 |        5 |
| cattrs             | `call: other.method()`                       |      5 |      5 |        3 |
| cattrs             | `dict (mixed/unknown elements)`              |      5 |      5 |        0 |
| cattrs             | `DictComp (unknown elements)`                |      4 |      1 |        0 |
| cattrs             | `call: builtin enumerate()`                  |      4 |      4 |        2 |
| cattrs             | `attr: self.x`                               |      4 |      4 |        1 |
| cattrs             | `ListComp (unknown elements)`                |      4 |      4 |        3 |
| cattrs             | `call: self.method()`                        |      3 |      2 |        1 |
| cattrs             | `call: local name`                           |      3 |      3 |        0 |
| cattrs             | `call: builtin tuple()`                      |      3 |      3 |        0 |
| cattrs             | `binop (unknown operands)`                   |      2 |      2 |        1 |
| cattrs             | `copy: param (unannotated)`                  |      2 |      2 |        0 |
| cattrs             | `compare`                                    |      2 |      2 |        2 |
| cattrs             | `list (mixed/unknown elements)`              |      2 |      2 |        2 |
| cattrs             | `tuple (mixed/unknown elements)`             |      2 |      2 |        2 |
| cattrs             | `call: other name`                           |      2 |      2 |        2 |
| cattrs             | `subscript: imported[...]`                   |      2 |      2 |        2 |
| cattrs             | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| cattrs             | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| cattrs             | `call: builtin type()`                       |      1 |      0 |        0 |
| cattrs             | `empty tuple`                                |      1 |      0 |        0 |
| cattrs             | `subscript: builtin[...]`                    |      1 |      1 |        1 |
| cattrs             | `boolop (and)`                               |      1 |      1 |        0 |
| cattrs             | `call: imported class`                       |      1 |      0 |        0 |
| cattrs             | `call: builtin sorted()`                     |      1 |      1 |        1 |
| cattrs             | `copy: moddef`                               |      1 |      0 |        0 |
| cattrs             | `call: builtin dict()`                       |      1 |      1 |        0 |
| cattrs             | `call: param name`                           |      1 |      1 |        0 |
| cattrs             | `call: other callee`                         |      1 |      1 |        0 |
| pytest             | `call: chained .method()`                    |    157 |    129 |      101 |
| pytest             | `call: self.method()`                        |     88 |     78 |       64 |
| pytest             | `attr: chained`                              |     68 |     56 |       50 |
| pytest             | `copy: local`                                |     61 |     48 |       38 |
| pytest             | `call: local.method()`                       |     55 |     42 |       36 |
| pytest             | `attr: param.x`                              |     55 |     47 |       38 |
| pytest             | `call: builtin getattr()`                    |     51 |     41 |       25 |
| pytest             | `call: param.method()`                       |     51 |     46 |       42 |
| pytest             | `empty list`                                 |     49 |      0 |        0 |
| pytest             | `call: module.func()`                        |     45 |     31 |       24 |
| pytest             | `attr: local.x`                              |     45 |     35 |       24 |
| pytest             | `subscript: other`                           |     42 |     30 |       19 |
| pytest             | `attr: self.x`                               |     28 |     27 |       17 |
| pytest             | `None literal`                               |     27 |     22 |       22 |
| pytest             | `conditional`                                |     27 |     24 |       17 |
| pytest             | `tuple (mixed/unknown elements)`             |     23 |     22 |       20 |
| pytest             | `copy: param (annotated)`                    |     23 |     18 |       10 |
| pytest             | `call: module function (annotated)`          |     22 |     21 |        7 |
| pytest             | `binop (unknown operands)`                   |     20 |     15 |       12 |
| pytest             | `call: imported class`                       |     19 |      4 |        4 |
| pytest             | `other constant`                             |     17 |      5 |        5 |
| pytest             | `boolop (or)`                                |     17 |     12 |       11 |
| pytest             | `call: other callee`                         |     17 |      4 |        4 |
| pytest             | `ListComp (unknown elements)`                |     15 |     12 |       10 |
| pytest             | `call: imported.attr()`                      |     15 |     10 |        9 |
| pytest             | `call: other name`                           |     14 |     12 |        9 |
| pytest             | `call: builtin list()`                       |     12 |     10 |        9 |
| pytest             | `call: module class`                         |     12 |     10 |       10 |
| pytest             | `call: imported function`                    |     11 |      9 |        7 |
| pytest             | `call: builtin enumerate()`                  |     10 |      7 |        3 |
| pytest             | `Yield`                                      |     10 |      7 |        7 |
| pytest             | `copy: other`                                |     10 |      0 |        0 |
| pytest             | `subscript: local[...]`                      |      9 |      7 |        6 |
| pytest             | `DictComp (unknown elements)`                |      9 |      5 |        2 |
| pytest             | `list (mixed/unknown elements)`              |      9 |      7 |        6 |
| pytest             | `call: builtin reversed()`                   |      9 |      7 |        5 |
| pytest             | `dict (mixed/unknown elements)`              |      8 |      4 |        4 |
| pytest             | `call: module function (unannotated)`        |      8 |      5 |        5 |
| pytest             | `call: builtin sorted()`                     |      8 |      7 |        7 |
| pytest             | `compare`                                    |      7 |      7 |        7 |
| pytest             | `unaryop USub`                               |      7 |      1 |        1 |
| pytest             | `attr: module.x`                             |      7 |      5 |        2 |
| pytest             | `subscript: global[...]`                     |      7 |      7 |        7 |
| pytest             | `subscript: param[...]`                      |      6 |      4 |        2 |
| pytest             | `binop (one side literal)`                   |      6 |      6 |        6 |
| pytest             | `-`                                          |      6 |      0 |        0 |
| pytest             | `copy: param (unannotated)`                  |      5 |      5 |        2 |
| pytest             | `empty dict`                                 |      5 |      0 |        0 |
| pytest             | `GeneratorExp (unknown elements)`            |      4 |      4 |        4 |
| pytest             | `call: builtin type()`                       |      4 |      3 |        0 |
| pytest             | `call: builtin zip()`                        |      4 |      4 |        3 |
| pytest             | `call: other.method()`                       |      4 |      4 |        3 |
| pytest             | `call: modclass.method()`                    |      4 |      4 |        4 |
| pytest             | `call: builtin.method()`                     |      4 |      2 |        1 |
| pytest             | `call: builtin dict()`                       |      3 |      3 |        3 |
| pytest             | `call: builtin max()`                        |      3 |      3 |        3 |
| pytest             | `copy: modclass`                             |      3 |      0 |        0 |
| pytest             | `call: builtin set()`                        |      3 |      2 |        0 |
| pytest             | `call: builtin compile()`                    |      3 |      3 |        3 |
| pytest             | `copy: self`                                 |      2 |      2 |        2 |
| pytest             | `call: builtin str()`                        |      2 |      2 |        2 |
| pytest             | `boolop (and)`                               |      2 |      2 |        0 |
| pytest             | `call: cls.method()`                         |      2 |      2 |        2 |
| pytest             | `copy: imported`                             |      2 |      2 |        2 |
| pytest             | `call: global.method()`                      |      2 |      2 |        2 |
| pytest             | `call: builtin abs()`                        |      2 |      0 |        0 |
| pytest             | `call: builtin sum()`                        |      2 |      2 |        2 |
| pytest             | `call: builtin property()`                   |      1 |      0 |        0 |
| pytest             | `Lambda`                                     |      1 |      1 |        1 |
| pytest             | `JoinedStr`                                  |      1 |      1 |        1 |
| pytest             | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| pytest             | `call: builtin ascii()`                      |      1 |      0 |        0 |
| pytest             | `call: builtin repr()`                       |      1 |      1 |        1 |
| pytest             | `attr: global.x`                             |      1 |      0 |        0 |
| pytest             | `call: builtin open()`                       |      1 |      1 |        1 |
| pytest             | `call: global name`                          |      1 |      1 |        1 |
| pytest             | `SetComp (unknown elements)`                 |      1 |      1 |        0 |
| pytest             | `call: builtin object()`                     |      1 |      1 |        1 |
| pytest             | `copy: builtin`                              |      1 |      0 |        0 |
| pytest             | `call: builtin staticmethod()`               |      1 |      0 |        0 |
| pytest             | `call: param name`                           |      1 |      1 |        1 |
| pytest             | `subscript: other[...]`                      |      1 |      1 |        1 |
| pytest             | `call: builtin tuple()`                      |      1 |      0 |        0 |
| pytest             | `attr: modclass.x`                           |      1 |      0 |        0 |
| pytest             | `call: cls name`                             |      1 |      1 |        1 |
| pytest             | `call: local name`                           |      1 |      1 |        1 |
| pytest             | `call: builtin len()`                        |      1 |      1 |        1 |
| pytest             | `call: str-literal.method()`                 |      1 |      1 |        1 |
| pytest             | `call: builtin hasattr()`                    |      1 |      1 |        1 |
| pytest             | `call: builtin eval()`                       |      1 |      1 |        1 |
| pytest             | `call: builtin min()`                        |      1 |      0 |        0 |
| botocore           | `call: self.method()`                        |    362 |    318 |      206 |
| botocore           | `call: chained .method()`                    |    345 |    294 |      184 |
| botocore           | `call: param.method()`                       |    245 |    214 |      140 |
| botocore           | `call: local.method()`                       |    233 |    197 |      124 |
| botocore           | `copy: param (unannotated)`                  |    100 |     92 |       67 |
| botocore           | `subscript: other`                           |     97 |     77 |       62 |
| botocore           | `call: imported function`                    |     84 |     66 |       56 |
| botocore           | `attr: param.x`                              |     79 |     74 |       37 |
| botocore           | `empty dict`                                 |     76 |      0 |        0 |
| botocore           | `subscript: local[...]`                      |     75 |     69 |       47 |
| botocore           | `copy: local`                                |     71 |     66 |       52 |
| botocore           | `dict (mixed/unknown elements)`              |     70 |     36 |       27 |
| botocore           | `subscript: param[...]`                      |     65 |     53 |       32 |
| botocore           | `attr: self.x`                               |     60 |     56 |       31 |
| botocore           | `attr: chained`                              |     55 |     38 |       33 |
| botocore           | `empty list`                                 |     48 |      0 |        0 |
| botocore           | `call: module.func()`                        |     37 |     26 |       14 |
| botocore           | `call: module function (unannotated)`        |     33 |     26 |       19 |
| botocore           | `binop (unknown operands)`                   |     30 |     26 |       22 |
| botocore           | `tuple (mixed/unknown elements)`             |     25 |     16 |       16 |
| botocore           | `None literal`                               |     25 |     20 |       20 |
| botocore           | `attr: local.x`                              |     24 |     22 |       17 |
| botocore           | `list (mixed/unknown elements)`              |     23 |     16 |       14 |
| botocore           | `call: builtin getattr()`                    |     20 |     13 |        8 |
| botocore           | `ListComp (unknown elements)`                |     20 |     17 |       15 |
| botocore           | `boolop (or)`                                |     17 |     13 |        9 |
| botocore           | `call: global.method()`                      |     17 |     12 |       11 |
| botocore           | `call: local name`                           |     16 |     13 |        5 |
| botocore           | `call: imported.attr()`                      |     15 |     11 |       11 |
| botocore           | `other constant`                             |     14 |      4 |        4 |
| botocore           | `call: builtin enumerate()`                  |     13 |     11 |        6 |
| botocore           | `call: other.method()`                       |     13 |     11 |        9 |
| botocore           | `compare`                                    |     12 |      8 |        8 |
| botocore           | `boolop (and)`                               |     11 |      8 |        8 |
| botocore           | `call: builtin sorted()`                     |     10 |     10 |        9 |
| botocore           | `copy: modclass`                             |     10 |      0 |        0 |
| botocore           | `call: imported class`                       |     10 |      1 |        1 |
| botocore           | `copy: global`                               |      9 |      1 |        1 |
| botocore           | `call: modclass.method()`                    |      9 |      9 |        9 |
| botocore           | `copy: other`                                |      9 |      0 |        0 |
| botocore           | `call: builtin type()`                       |      8 |      8 |        3 |
| botocore           | `attr: module.x`                             |      8 |      1 |        1 |
| botocore           | `copy: imported`                             |      7 |      1 |        1 |
| botocore           | `conditional`                                |      6 |      4 |        3 |
| botocore           | `call: builtin iter()`                       |      6 |      5 |        5 |
| botocore           | `DictComp (unknown elements)`                |      6 |      3 |        3 |
| botocore           | `call: builtin list()`                       |      5 |      3 |        3 |
| botocore           | `call: builtin zip()`                        |      5 |      5 |        2 |
| botocore           | `copy: builtin`                              |      5 |      0 |        0 |
| botocore           | `binop (one side literal)`                   |      4 |      4 |        4 |
| botocore           | `call: builtin next()`                       |      4 |      2 |        2 |
| botocore           | `call: module class`                         |      3 |      3 |        3 |
| botocore           | `call: param name`                           |      3 |      2 |        1 |
| botocore           | `call: builtin object()`                     |      3 |      0 |        0 |
| botocore           | `call: other name`                           |      3 |      1 |        0 |
| botocore           | `call: cls name`                             |      2 |      2 |        2 |
| botocore           | `call: other callee`                         |      2 |      2 |        0 |
| botocore           | `attr: imported.x`                           |      2 |      2 |        1 |
| botocore           | `JoinedStr`                                  |      2 |      1 |        1 |
| botocore           | `copy: self`                                 |      2 |      2 |        1 |
| botocore           | `call: builtin min()`                        |      2 |      2 |        1 |
| botocore           | `call: builtin dict()`                       |      1 |      1 |        0 |
| botocore           | `subscript: other[...]`                      |      1 |      1 |        1 |
| botocore           | `SetComp (unknown elements)`                 |      1 |      1 |        1 |
| botocore           | `attr: modclass.x`                           |      1 |      1 |        1 |
| botocore           | `subscript: global[...]`                     |      1 |      1 |        0 |
| botocore           | `call: builtin tuple()`                      |      1 |      0 |        0 |
| botocore           | `call: capitalised`                          |      1 |      1 |        1 |
| uvicorn            | `call: chained .method()`                    |     32 |     31 |       26 |
| uvicorn            | `call: param.method()`                       |     30 |     26 |       17 |
| uvicorn            | `binop (unknown operands)`                   |     14 |      9 |        6 |
| uvicorn            | `conditional`                                |      9 |      8 |        5 |
| uvicorn            | `subscript: param[...]`                      |      7 |      7 |        6 |
| uvicorn            | `copy: local`                                |      6 |      5 |        5 |
| uvicorn            | `dict (mixed/unknown elements)`              |      6 |      2 |        2 |
| uvicorn            | `call: self.method()`                        |      6 |      5 |        1 |
| uvicorn            | `call: local.method()`                       |      6 |      6 |        5 |
| uvicorn            | `attr: chained`                              |      6 |      6 |        6 |
| uvicorn            | `attr: local.x`                              |      6 |      6 |        6 |
| uvicorn            | `attr: self.x`                               |      6 |      5 |        4 |
| uvicorn            | `call: module.func()`                        |      5 |      0 |        0 |
| uvicorn            | `copy: imported`                             |      4 |      3 |        3 |
| uvicorn            | `await: call: param name`                    |      4 |      4 |        0 |
| uvicorn            | `ListComp (unknown elements)`                |      4 |      3 |        3 |
| uvicorn            | `boolop (or)`                                |      4 |      3 |        3 |
| uvicorn            | `await: call: self.method()`                 |      4 |      2 |        0 |
| uvicorn            | `call: imported function`                    |      3 |      3 |        3 |
| uvicorn            | `call: module function (annotated)`          |      3 |      3 |        1 |
| uvicorn            | `empty list`                                 |      3 |      0 |        0 |
| uvicorn            | `list (mixed/unknown elements)`              |      3 |      3 |        3 |
| uvicorn            | `attr: module.x`                             |      2 |      1 |        1 |
| uvicorn            | `subscript: global[...]`                     |      2 |      2 |        2 |
| uvicorn            | `call: builtin getattr()`                    |      2 |      2 |        2 |
| uvicorn            | `copy: param (annotated)`                    |      2 |      1 |        1 |
| uvicorn            | `call: builtin max()`                        |      2 |      2 |        2 |
| uvicorn            | `tuple (mixed/unknown elements)`             |      2 |      0 |        0 |
| uvicorn            | `DictComp (unknown elements)`                |      2 |      1 |        1 |
| uvicorn            | `copy: global`                               |      2 |      2 |        2 |
| uvicorn            | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| uvicorn            | `call: builtin hasattr()`                    |      1 |      1 |        1 |
| uvicorn            | `await: call: other name`                    |      1 |      1 |        0 |
| uvicorn            | `other constant`                             |      1 |      1 |        1 |
| uvicorn            | `subscript: local[...]`                      |      1 |      1 |        1 |
| uvicorn            | `call: local name`                           |      1 |      1 |        0 |
| uvicorn            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| uvicorn            | `copy: self`                                 |      1 |      1 |        0 |
| uvicorn            | `call: builtin list()`                       |      1 |      1 |        1 |
| mcp                | `call: chained .method()`                    |     73 |     67 |       42 |
| mcp                | `call: other callee`                         |     50 |     44 |       44 |
| mcp                | `call: imported function`                    |     46 |     39 |       21 |
| mcp                | `call: param.method()`                       |     42 |     41 |       15 |
| mcp                | `conditional`                                |     41 |     39 |       19 |
| mcp                | `call: module.func()`                        |     39 |     33 |       19 |
| mcp                | `copy: local`                                |     36 |     30 |       21 |
| mcp                | `call: local.method()`                       |     35 |     31 |       10 |
| mcp                | `call: module function (annotated)`          |     20 |     19 |       10 |
| mcp                | `attr: param.x`                              |     19 |     19 |        9 |
| mcp                | `call: imported class`                       |     18 |      6 |        6 |
| mcp                | `call: imported.attr()`                      |     17 |     17 |       14 |
| mcp                | `await: call: param.method()`                |     16 |     13 |       10 |
| mcp                | `await: call: self.method()`                 |     16 |     16 |        7 |
| mcp                | `await: call: local.method()`                |     15 |     13 |       10 |
| mcp                | `attr: local.x`                              |     14 |     14 |        9 |
| mcp                | `boolop (or)`                                |     13 |     10 |        9 |
| mcp                | `attr: self.x`                               |     12 |     12 |        7 |
| mcp                | `attr: chained`                              |     12 |     12 |        6 |
| mcp                | `await: call: chained .method()`             |     12 |     12 |        5 |
| mcp                | `None literal`                               |     11 |      8 |        8 |
| mcp                | `tuple (mixed/unknown elements)`             |     11 |      8 |        6 |
| mcp                | `subscript: other`                           |     10 |     10 |        9 |
| mcp                | `call: builtin getattr()`                    |     10 |      7 |        3 |
| mcp                | `copy: param (annotated)`                    |     10 |      9 |        7 |
| mcp                | `ListComp (unknown elements)`                |     10 |      9 |        8 |
| mcp                | `Yield`                                      |     10 |      9 |        9 |
| mcp                | `dict (mixed/unknown elements)`              |     10 |      9 |        9 |
| mcp                | `call: self.method()`                        |      9 |      8 |        6 |
| mcp                | `copy: other`                                |      9 |      7 |        7 |
| mcp                | `call: global.method()`                      |      9 |      7 |        3 |
| mcp                | `await: call: param name`                    |      5 |      5 |        2 |
| mcp                | `call: other.method()`                       |      5 |      4 |        3 |
| mcp                | `call: module class`                         |      5 |      5 |        5 |
| mcp                | `copy: imported`                             |      4 |      1 |        1 |
| mcp                | `boolop (and)`                               |      4 |      4 |        4 |
| mcp                | `subscript: local[...]`                      |      4 |      3 |        3 |
| mcp                | `SetComp (unknown elements)`                 |      4 |      4 |        4 |
| mcp                | `-`                                          |      4 |      0 |        0 |
| mcp                | `await: call: module function (annotated)`   |      4 |      4 |        0 |
| mcp                | `call: builtin next()`                       |      4 |      4 |        1 |
| mcp                | `binop (unknown operands)`                   |      4 |      1 |        0 |
| mcp                | `call: builtin enumerate()`                  |      4 |      4 |        4 |
| mcp                | `list (mixed/unknown elements)`              |      3 |      3 |        3 |
| mcp                | `await: call: other name`                    |      3 |      3 |        0 |
| mcp                | `await: call: local name`                    |      3 |      3 |        1 |
| mcp                | `copy: builtin`                              |      3 |      0 |        0 |
| mcp                | `call: module function (unannotated)`        |      2 |      0 |        0 |
| mcp                | `other constant`                             |      2 |      0 |        0 |
| mcp                | `call: builtin tuple()`                      |      2 |      1 |        0 |
| mcp                | `subscript: imported[...]`                   |      2 |      2 |        2 |
| mcp                | `attr: other.x`                              |      2 |      2 |        1 |
| mcp                | `await: call: module.func()`                 |      2 |      0 |        0 |
| mcp                | `await: call: imported function`             |      2 |      2 |        0 |
| mcp                | `call: builtin dict()`                       |      2 |      1 |        1 |
| mcp                | `DictComp (unknown elements)`                |      2 |      1 |        1 |
| mcp                | `call: builtin object()`                     |      2 |      1 |        1 |
| mcp                | `binop (one side literal)`                   |      1 |      1 |        1 |
| mcp                | `empty dict`                                 |      1 |      0 |        0 |
| mcp                | `set (mixed/unknown elements)`               |      1 |      1 |        1 |
| mcp                | `call: param name`                           |      1 |      1 |        1 |
| mcp                | `await: copy: param (annotated)`             |      1 |      1 |        1 |
| mcp                | `copy: global`                               |      1 |      0 |        0 |
| mcp                | `call: builtin set()`                        |      1 |      1 |        1 |
| mcp                | `call: builtin reversed()`                   |      1 |      1 |        0 |
| mcp                | `call: other name`                           |      1 |      1 |        0 |
| mcp                | `call: builtin sorted()`                     |      1 |      0 |        0 |
| mcp                | `compare`                                    |      1 |      1 |        1 |
| mcp                | `await: call: other.method()`                |      1 |      1 |        0 |
| mcp                | `call: builtin frozenset()`                  |      1 |      1 |        1 |
| mcp                | `subscript: param[...]`                      |      1 |      0 |        0 |
| requests           | `call: imported function`                    |     43 |     40 |       36 |
| requests           | `copy: local`                                |     30 |     25 |       13 |
| requests           | `call: chained .method()`                    |     16 |     15 |       12 |
| requests           | `call: local.method()`                       |     15 |     13 |       11 |
| requests           | `None literal`                               |     14 |     11 |       11 |
| requests           | `call: param.method()`                       |     13 |     13 |        9 |
| requests           | `call: module.func()`                        |     13 |     11 |       10 |
| requests           | `subscript: other`                           |     10 |      8 |        8 |
| requests           | `call: self.method()`                        |     10 |      9 |        6 |
| requests           | `call: builtin iter()`                       |      9 |      4 |        4 |
| requests           | `dict (mixed/unknown elements)`              |      8 |      6 |        5 |
| requests           | `copy: param (annotated)`                    |      8 |      7 |        5 |
| requests           | `tuple (mixed/unknown elements)`             |      8 |      5 |        5 |
| requests           | `attr: local.x`                              |      7 |      7 |        4 |
| requests           | `call: builtin getattr()`                    |      7 |      6 |        2 |
| requests           | `other constant`                             |      6 |      6 |        6 |
| requests           | `JoinedStr`                                  |      5 |      5 |        5 |
| requests           | `attr: chained`                              |      4 |      4 |        4 |
| requests           | `boolop (or)`                                |      4 |      4 |        3 |
| requests           | `compare`                                    |      4 |      2 |        2 |
| requests           | `call: module class`                         |      4 |      4 |        4 |
| requests           | `call: imported class`                       |      3 |      3 |        3 |
| requests           | `binop (one side literal)`                   |      3 |      1 |        1 |
| requests           | `call: local name`                           |      3 |      3 |        2 |
| requests           | `attr: module.x`                             |      3 |      1 |        1 |
| requests           | `copy: global`                               |      3 |      0 |        0 |
| requests           | `attr: param.x`                              |      3 |      3 |        3 |
| requests           | `binop (unknown operands)`                   |      3 |      2 |        2 |
| requests           | `call: module function (annotated)`          |      3 |      2 |        2 |
| requests           | `boolop (and)`                               |      2 |      2 |        1 |
| requests           | `call: builtin list()`                       |      2 |      2 |        2 |
| requests           | `ListComp (unknown elements)`                |      2 |      1 |        1 |
| requests           | `conditional`                                |      2 |      1 |        1 |
| requests           | `DictComp (unknown elements)`                |      2 |      0 |        0 |
| requests           | `call: global.method()`                      |      2 |      2 |        2 |
| requests           | `call: capitalised`                          |      1 |      0 |        0 |
| requests           | `attr: self.x`                               |      1 |      1 |        0 |
| requests           | `attr: imported.x`                           |      1 |      0 |        0 |
| requests           | `call: param name`                           |      1 |      1 |        1 |
| requests           | `call: global name`                          |      1 |      1 |        1 |
| requests           | `call: other callee`                         |      1 |      1 |        1 |
| requests           | `call: builtin chr()`                        |      1 |      1 |        1 |
| requests           | `GeneratorExp (unknown elements)`            |      1 |      0 |        0 |
| requests           | `list (mixed/unknown elements)`              |      1 |      1 |        1 |
| requests           | `call: str-literal.method()`                 |      1 |      0 |        0 |
| requests           | `subscript: param[...]`                      |      1 |      1 |        1 |
| requests           | `subscript: imported[...]`                   |      1 |      1 |        1 |
| rich               | `attr: local.x`                              |     59 |     51 |       51 |
| rich               | `call: imported function`                    |     56 |     36 |       34 |
| rich               | `conditional`                                |     40 |     33 |       27 |
| rich               | `copy: local`                                |     39 |     35 |       28 |
| rich               | `attr: self.x`                               |     37 |     33 |       28 |
| rich               | `attr: chained`                              |     35 |     21 |       21 |
| rich               | `call: local.method()`                       |     33 |     23 |       20 |
| rich               | `binop (unknown operands)`                   |     28 |     23 |       23 |
| rich               | `call: chained .method()`                    |     25 |     13 |       12 |
| rich               | `copy: imported`                             |     23 |     22 |       22 |
| rich               | `call: module.func()`                        |     22 |      8 |        5 |
| rich               | `copy: param (annotated)`                    |     21 |     19 |       12 |
| rich               | `call: other name`                           |     18 |     11 |       10 |
| rich               | `copy: modclass`                             |     18 |     16 |       16 |
| rich               | `call: local name`                           |     16 |     11 |       10 |
| rich               | `call: module class`                         |     16 |      1 |        1 |
| rich               | `other constant`                             |     14 |      6 |        6 |
| rich               | `attr: imported.x`                           |     11 |      9 |        9 |
| rich               | `call: imported.attr()`                      |     11 |      6 |        6 |
| rich               | `attr: param.x`                              |     11 |      7 |        6 |
| rich               | `subscript: local[...]`                      |     11 |     10 |        9 |
| rich               | `call: self.method()`                        |     11 |     10 |        8 |
| rich               | `dict (mixed/unknown elements)`              |     10 |      1 |        1 |
| rich               | `call: param.method()`                       |     10 |      9 |        9 |
| rich               | `boolop (or)`                                |     10 |     10 |        5 |
| rich               | `ListComp (unknown elements)`                |     10 |     10 |        6 |
| rich               | `call: builtin enumerate()`                  |      8 |      6 |        6 |
| rich               | `list (mixed/unknown elements)`              |      7 |      1 |        1 |
| rich               | `binop (one side literal)`                   |      7 |      7 |        7 |
| rich               | `call: builtin getattr()`                    |      7 |      5 |        2 |
| rich               | `copy: other`                                |      6 |      6 |        6 |
| rich               | `call: builtin iter()`                       |      6 |      6 |        6 |
| rich               | `subscript: other`                           |      5 |      3 |        3 |
| rich               | `call: global.method()`                      |      5 |      0 |        0 |
| rich               | `call: builtin zip()`                        |      5 |      5 |        5 |
| rich               | `copy: builtin`                              |      5 |      1 |        1 |
| rich               | `call: imported class`                       |      4 |      1 |        1 |
| rich               | `compare`                                    |      4 |      4 |        4 |
| rich               | `call: builtin list()`                       |      4 |      3 |        3 |
| rich               | `tuple (mixed/unknown elements)`             |      4 |      1 |        1 |
| rich               | `boolop (and)`                               |      4 |      4 |        3 |
| rich               | `call: builtin next()`                       |      4 |      3 |        3 |
| rich               | `call: modclass.method()`                    |      4 |      0 |        0 |
| rich               | `call: other.method()`                       |      4 |      3 |        2 |
| rich               | `call: builtin divmod()`                     |      3 |      3 |        3 |
| rich               | `subscript: imported[...]`                   |      3 |      2 |        2 |
| rich               | `DictComp (unknown elements)`                |      3 |      2 |        2 |
| rich               | `GeneratorExp (unknown elements)`            |      3 |      3 |        3 |
| rich               | `call: builtin tuple()`                      |      3 |      2 |        2 |
| rich               | `call: module function (annotated)`          |      2 |      1 |        1 |
| rich               | `call: builtin sum()`                        |      2 |      2 |        2 |
| rich               | `copy: global`                               |      2 |      1 |        0 |
| rich               | `call: builtin type()`                       |      2 |      1 |        0 |
| rich               | `call: param name`                           |      1 |      1 |        1 |
| rich               | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| rich               | `call: builtin min()`                        |      1 |      1 |        1 |
| rich               | `subscript: self[...]`                       |      1 |      1 |        1 |
| rich               | `None literal`                               |      1 |      1 |        1 |
| rich               | `attr: modclass.x`                           |      1 |      1 |        1 |
| rich               | `subscript: param[...]`                      |      1 |      0 |        0 |
| rich               | `Yield`                                      |      1 |      1 |        1 |
| rich               | `call: cls name`                             |      1 |      1 |        0 |
| rich               | `attr: cls.x`                                |      1 |      1 |        1 |
| rich               | `empty dict`                                 |      1 |      0 |        0 |
| rich               | `attr: module.x`                             |      1 |      1 |        1 |
| urllib3            | `call: chained .method()`                    |     37 |     22 |       17 |
| urllib3            | `call: local.method()`                       |     24 |      7 |        6 |
| urllib3            | `call: module.func()`                        |     21 |      7 |        5 |
| urllib3            | `None literal`                               |     20 |     17 |       17 |
| urllib3            | `call: param.method()`                       |     20 |     11 |        7 |
| urllib3            | `attr: self.x`                               |     12 |     12 |        9 |
| urllib3            | `copy: local`                                |      9 |      6 |        5 |
| urllib3            | `dict (mixed/unknown elements)`              |      8 |      2 |        1 |
| urllib3            | `attr: local.x`                              |      8 |      7 |        5 |
| urllib3            | `copy: param (annotated)`                    |      7 |      7 |        4 |
| urllib3            | `subscript: other`                           |      7 |      4 |        4 |
| urllib3            | `call: imported function`                    |      7 |      6 |        5 |
| urllib3            | `call: self.method()`                        |      6 |      3 |        1 |
| urllib3            | `subscript: param[...]`                      |      6 |      3 |        3 |
| urllib3            | `attr: chained`                              |      5 |      2 |        2 |
| urllib3            | `copy: other`                                |      4 |      0 |        0 |
| urllib3            | `subscript: local[...]`                      |      4 |      2 |        2 |
| urllib3            | `attr: module.x`                             |      4 |      2 |        2 |
| urllib3            | `call: builtin getattr()`                    |      4 |      4 |        1 |
| urllib3            | `call: module function (annotated)`          |      4 |      2 |        2 |
| urllib3            | `copy: modclass`                             |      4 |      0 |        0 |
| urllib3            | `other constant`                             |      4 |      2 |        2 |
| urllib3            | `tuple (mixed/unknown elements)`             |      4 |      3 |        3 |
| urllib3            | `attr: param.x`                              |      4 |      2 |        2 |
| urllib3            | `ListComp (unknown elements)`                |      4 |      2 |        2 |
| urllib3            | `call: local name`                           |      4 |      3 |        3 |
| urllib3            | `call: global.method()`                      |      4 |      4 |        2 |
| urllib3            | `copy: global`                               |      3 |      0 |        0 |
| urllib3            | `call: builtin min()`                        |      3 |      0 |        0 |
| urllib3            | `list (mixed/unknown elements)`              |      3 |      1 |        1 |
| urllib3            | `empty list`                                 |      3 |      0 |        0 |
| urllib3            | `copy: self`                                 |      2 |      2 |        2 |
| urllib3            | `call: builtin enumerate()`                  |      2 |      2 |        2 |
| urllib3            | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| urllib3            | `binop: literal % formatting`                |      2 |      0 |        0 |
| urllib3            | `compare`                                    |      2 |      2 |        2 |
| urllib3            | `boolop (and)`                               |      2 |      2 |        0 |
| urllib3            | `call: builtin dict()`                       |      2 |      0 |        0 |
| urllib3            | `DictComp (unknown elements)`                |      2 |      0 |        0 |
| urllib3            | `copy: imported`                             |      2 |      0 |        0 |
| urllib3            | `attr: global.x`                             |      2 |      0 |        0 |
| urllib3            | `call: builtin bytearray()`                  |      2 |      1 |        1 |
| urllib3            | `call: builtin memoryview()`                 |      2 |      1 |        1 |
| urllib3            | `boolop (or)`                                |      2 |      2 |        2 |
| urllib3            | `conditional`                                |      1 |      1 |        0 |
| urllib3            | `subscript: global[...]`                     |      1 |      0 |        0 |
| urllib3            | `subscript: imported[...]`                   |      1 |      0 |        0 |
| urllib3            | `call: other name`                           |      1 |      1 |        1 |
| urllib3            | `attr: other.x`                              |      1 |      1 |        0 |
| urllib3            | `JoinedStr`                                  |      1 |      0 |        0 |
| urllib3            | `call: imported.attr()`                      |      1 |      1 |        1 |
| urllib3            | `binop (one side literal)`                   |      1 |      0 |        0 |
| urllib3            | `GeneratorExp (unknown elements)`            |      1 |      1 |        1 |
| urllib3            | `call: other.method()`                       |      1 |      1 |        0 |
| urllib3            | `binop (unknown operands)`                   |      1 |      1 |        1 |
| urllib3            | `call: imported class`                       |      1 |      1 |        0 |
| urllib3            | `call: builtin len()`                        |      1 |      1 |        1 |
| sqlmodel           | `call: chained .method()`                    |     19 |     17 |       12 |
| sqlmodel           | `call: imported function`                    |     14 |     11 |        3 |
| sqlmodel           | `call: param.method()`                       |     12 |     11 |        7 |
| sqlmodel           | `call: module function (annotated)`          |     12 |     11 |        7 |
| sqlmodel           | `other constant`                             |      6 |      0 |        0 |
| sqlmodel           | `call: builtin getattr()`                    |      5 |      3 |        2 |
| sqlmodel           | `copy: param (annotated)`                    |      5 |      5 |        0 |
| sqlmodel           | `copy: local`                                |      4 |      4 |        3 |
| sqlmodel           | `copy: imported`                             |      3 |      1 |        1 |
| sqlmodel           | `call: local.method()`                       |      3 |      3 |        3 |
| sqlmodel           | `empty dict`                                 |      3 |      0 |        0 |
| sqlmodel           | `await: call: imported function`             |      2 |      2 |        0 |
| sqlmodel           | `dict (mixed/unknown elements)`              |      2 |      1 |        0 |
| sqlmodel           | `call: other name`                           |      2 |      2 |        0 |
| sqlmodel           | `subscript: other`                           |      2 |      0 |        0 |
| sqlmodel           | `attr: imported.x`                           |      2 |      0 |        0 |
| sqlmodel           | `call: builtin type()`                       |      1 |      0 |        0 |
| sqlmodel           | `conditional`                                |      1 |      1 |        0 |
| sqlmodel           | `attr: param.x`                              |      1 |      1 |        1 |
| sqlmodel           | `boolop (or)`                                |      1 |      0 |        0 |
| sqlmodel           | `DictComp (unknown elements)`                |      1 |      0 |        0 |
| sqlmodel           | `call: other.method()`                       |      1 |      1 |        0 |
| sqlmodel           | `empty list`                                 |      1 |      0 |        0 |
| sqlmodel           | `call: imported class`                       |      1 |      0 |        0 |
| marshmallow        | `dict (mixed/unknown elements)`              |     28 |      0 |        0 |
| marshmallow        | `call: self.method()`                        |     14 |      9 |        3 |
| marshmallow        | `call: param.method()`                       |     12 |      9 |        2 |
| marshmallow        | `call: chained .method()`                    |     11 |     11 |        6 |
| marshmallow        | `subscript: other`                           |      9 |      9 |        7 |
| marshmallow        | `attr: self.x`                               |      9 |      5 |        4 |
| marshmallow        | `conditional`                                |      7 |      6 |        6 |
| marshmallow        | `call: module.func()`                        |      7 |      5 |        2 |
| marshmallow        | `boolop (or)`                                |      6 |      6 |        4 |
| marshmallow        | `empty list`                                 |      6 |      0 |        0 |
| marshmallow        | `call: builtin enumerate()`                  |      6 |      5 |        2 |
| marshmallow        | `copy: local`                                |      6 |      6 |        5 |
| marshmallow        | `other constant`                             |      6 |      0 |        0 |
| marshmallow        | `empty dict`                                 |      5 |      0 |        0 |
| marshmallow        | `attr: module.x`                             |      5 |      0 |        0 |
| marshmallow        | `copy: modclass`                             |      5 |      0 |        0 |
| marshmallow        | `subscript: local[...]`                      |      5 |      3 |        3 |
| marshmallow        | `call: local.method()`                       |      5 |      4 |        3 |
| marshmallow        | `call: builtin getattr()`                    |      5 |      5 |        4 |
| marshmallow        | `ListComp (unknown elements)`                |      4 |      3 |        3 |
| marshmallow        | `copy: builtin`                              |      3 |      0 |        0 |
| marshmallow        | `SetComp (unknown elements)`                 |      3 |      1 |        1 |
| marshmallow        | `call: builtin reversed()`                   |      2 |      2 |        0 |
| marshmallow        | `set (mixed/unknown elements)`               |      2 |      0 |        0 |
| marshmallow        | `DictComp (unknown elements)`                |      2 |      1 |        1 |
| marshmallow        | `call: imported.attr()`                      |      2 |      2 |        2 |
| marshmallow        | `call: imported function`                    |      2 |      1 |        1 |
| marshmallow        | `call: builtin iter()`                       |      2 |      2 |        2 |
| marshmallow        | `tuple (mixed/unknown elements)`             |      2 |      0 |        0 |
| marshmallow        | `call: builtin tuple()`                      |      2 |      2 |        2 |
| marshmallow        | `copy: param (annotated)`                    |      2 |      2 |        1 |
| marshmallow        | `attr: cls.x`                                |      1 |      1 |        1 |
| marshmallow        | `subscript: global[...]`                     |      1 |      1 |        0 |
| marshmallow        | `attr: local.x`                              |      1 |      0 |        0 |
| marshmallow        | `attr: chained`                              |      1 |      0 |        0 |
| marshmallow        | `copy: param (unannotated)`                  |      1 |      1 |        0 |
| marshmallow        | `attr: param.x`                              |      1 |      1 |        0 |
| marshmallow        | `call: module function (annotated)`          |      1 |      1 |        0 |
| marshmallow        | `call: module function (unannotated)`        |      1 |      1 |        0 |
| marshmallow        | `copy: imported`                             |      1 |      0 |        0 |
| marshmallow        | `call: builtin type()`                       |      1 |      1 |        1 |
| marshmallow        | `call: param name`                           |      1 |      1 |        0 |
| marshmallow        | `attr: other.x`                              |      1 |      1 |        1 |
| marshmallow        | `call: capitalised`                          |      1 |      0 |        0 |
| marshmallow        | `binop (unknown operands)`                   |      1 |      1 |        1 |
| pdm                | `call: chained .method()`                    |    144 |    119 |       96 |
| pdm                | `call: local.method()`                       |    107 |     86 |       75 |
| pdm                | `attr: chained`                              |     66 |     53 |       38 |
| pdm                | `call: module.func()`                        |     60 |     41 |       37 |
| pdm                | `call: imported function`                    |     56 |     50 |       48 |
| pdm                | `call: param.method()`                       |     54 |     48 |       37 |
| pdm                | `conditional`                                |     50 |     44 |       25 |
| pdm                | `tuple (mixed/unknown elements)`             |     40 |     12 |        8 |
| pdm                | `call: imported.attr()`                      |     35 |     32 |       27 |
| pdm                | `copy: local`                                |     33 |     28 |       23 |
| pdm                | `attr: local.x`                              |     30 |     25 |       11 |
| pdm                | `boolop (or)`                                |     30 |     27 |       22 |
| pdm                | `subscript: other`                           |     28 |     22 |       20 |
| pdm                | `attr: param.x`                              |     26 |     20 |       15 |
| pdm                | `dict (mixed/unknown elements)`              |     19 |     11 |       10 |
| pdm                | `attr: self.x`                               |     19 |     17 |        9 |
| pdm                | `ListComp (unknown elements)`                |     18 |     11 |       10 |
| pdm                | `other constant`                             |     17 |      3 |        3 |
| pdm                | `binop (unknown operands)`                   |     16 |      9 |        8 |
| pdm                | `copy: param (annotated)`                    |     16 |     13 |        4 |
| pdm                | `call: builtin list()`                       |     16 |     10 |        8 |
| pdm                | `call: builtin sorted()`                     |     15 |     10 |        9 |
| pdm                | `list (mixed/unknown elements)`              |     14 |     11 |       11 |
| pdm                | `call: module function (annotated)`          |     14 |     11 |        9 |
| pdm                | `call: builtin next()`                       |     13 |     11 |        9 |
| pdm                | `empty dict`                                 |     13 |      0 |        0 |
| pdm                | `empty list`                                 |     13 |      0 |        0 |
| pdm                | `call: cls.method()`                         |     12 |     12 |        0 |
| pdm                | `call: self.method()`                        |     11 |     11 |        9 |
| pdm                | `call: other name`                           |      9 |      7 |        6 |
| pdm                | `DictComp (unknown elements)`                |      8 |      4 |        4 |
| pdm                | `call: builtin getattr()`                    |      7 |      7 |        5 |
| pdm                | `call: builtin zip()`                        |      7 |      3 |        3 |
| pdm                | `call: builtin enumerate()`                  |      6 |      6 |        5 |
| pdm                | `subscript: local[...]`                      |      6 |      4 |        4 |
| pdm                | `binop (one side literal)`                   |      5 |      5 |        5 |
| pdm                | `None literal`                               |      5 |      3 |        3 |
| pdm                | `compare`                                    |      4 |      3 |        3 |
| pdm                | `call: imported class`                       |      4 |      4 |        4 |
| pdm                | `subscript: param[...]`                      |      4 |      2 |        2 |
| pdm                | `SetComp (unknown elements)`                 |      4 |      4 |        4 |
| pdm                | `call: moddef.method()`                      |      4 |      0 |        0 |
| pdm                | `call: builtin set()`                        |      3 |      1 |        0 |
| pdm                | `boolop (and)`                               |      3 |      3 |        1 |
| pdm                | `call: module function (unannotated)`        |      3 |      0 |        0 |
| pdm                | `call: local name`                           |      3 |      3 |        1 |
| pdm                | `call: other.method()`                       |      3 |      2 |        2 |
| pdm                | `empty tuple`                                |      2 |      0 |        0 |
| pdm                | `copy: imported`                             |      2 |      1 |        1 |
| pdm                | `call: builtin iter()`                       |      2 |      2 |        2 |
| pdm                | `call: other callee`                         |      2 |      2 |        1 |
| pdm                | `call: builtin dict()`                       |      2 |      2 |        2 |
| pdm                | `call: builtin object()`                     |      2 |      1 |        1 |
| pdm                | `call: global.method()`                      |      2 |      2 |        2 |
| pdm                | `call: str-literal.method()`                 |      2 |      2 |        2 |
| pdm                | `call: builtin frozenset()`                  |      2 |      0 |        0 |
| pdm                | `call: module class`                         |      2 |      2 |        2 |
| pdm                | `JoinedStr`                                  |      1 |      1 |        1 |
| pdm                | `copy: global`                               |      1 |      1 |        1 |
| pdm                | `call: builtin filter()`                     |      1 |      1 |        1 |
| pdm                | `subscript: imported[...]`                   |      1 |      0 |        0 |
| pdm                | `attr: other.x`                              |      1 |      0 |        0 |
| pdm                | `call: builtin open()`                       |      1 |      0 |        0 |
| pdm                | `set (mixed/unknown elements)`               |      1 |      1 |        1 |
| pdm                | `call: builtin reversed()`                   |      1 |      1 |        1 |
| pdm                | `attr: imported.x`                           |      1 |      0 |        0 |
| pdm                | `call: builtin min()`                        |      1 |      1 |        1 |
| strawberry-graphql | `call: chained .method()`                    |     67 |     45 |       24 |
| strawberry-graphql | `call: imported function`                    |     64 |     48 |       13 |
| strawberry-graphql | `attr: chained`                              |     56 |     43 |       31 |
| strawberry-graphql | `call: builtin getattr()`                    |     43 |     32 |       14 |
| strawberry-graphql | `attr: param.x`                              |     42 |     34 |       21 |
| strawberry-graphql | `conditional`                                |     41 |     33 |       10 |
| strawberry-graphql | `call: self.method()`                        |     39 |     20 |       15 |
| strawberry-graphql | `call: local.method()`                       |     39 |     23 |       11 |
| strawberry-graphql | `attr: local.x`                              |     39 |     33 |       19 |
| strawberry-graphql | `subscript: other`                           |     35 |     22 |       18 |
| strawberry-graphql | `copy: local`                                |     28 |     19 |       14 |
| strawberry-graphql | `call: module function (annotated)`          |     23 |     18 |        3 |
| strawberry-graphql | `call: module.func()`                        |     23 |     18 |       12 |
| strawberry-graphql | `call: param.method()`                       |     21 |     11 |        4 |
| strawberry-graphql | `ListComp (unknown elements)`                |     17 |      9 |        5 |
| strawberry-graphql | `empty list`                                 |     17 |      0 |        0 |
| strawberry-graphql | `copy: imported`                             |     16 |      1 |        1 |
| strawberry-graphql | `attr: self.x`                               |     15 |     13 |        5 |
| strawberry-graphql | `tuple (mixed/unknown elements)`             |     14 |      4 |        2 |
| strawberry-graphql | `boolop (or)`                                |     14 |     12 |        9 |
| strawberry-graphql | `copy: param (annotated)`                    |     14 |      8 |        4 |
| strawberry-graphql | `empty dict`                                 |     13 |      0 |        0 |
| strawberry-graphql | `await: call: self.method()`                 |     12 |      0 |        0 |
| strawberry-graphql | `call: param name`                           |     12 |      9 |        6 |
| strawberry-graphql | `None literal`                               |     12 |     12 |       12 |
| strawberry-graphql | `subscript: local[...]`                      |     11 |      4 |        3 |
| strawberry-graphql | `DictComp (unknown elements)`                |     11 |      8 |        5 |
| strawberry-graphql | `GeneratorExp (unknown elements)`            |     10 |     10 |       10 |
| strawberry-graphql | `binop (unknown operands)`                   |      9 |      4 |        3 |
| strawberry-graphql | `other constant`                             |      8 |      1 |        1 |
| strawberry-graphql | `copy: modclass`                             |      8 |      0 |        0 |
| strawberry-graphql | `call: imported class`                       |      8 |      5 |        5 |
| strawberry-graphql | `dict (mixed/unknown elements)`              |      8 |      1 |        1 |
| strawberry-graphql | `call: builtin enumerate()`                  |      8 |      8 |        6 |
| strawberry-graphql | `call: other name`                           |      8 |      6 |        3 |
| strawberry-graphql | `call: builtin sorted()`                     |      7 |      2 |        0 |
| strawberry-graphql | `await: call: chained .method()`             |      6 |      0 |        0 |
| strawberry-graphql | `subscript: param[...]`                      |      6 |      2 |        1 |
| strawberry-graphql | `call: builtin list()`                       |      6 |      3 |        1 |
| strawberry-graphql | `attr: module.x`                             |      6 |      0 |        0 |
| strawberry-graphql | `SetComp (unknown elements)`                 |      6 |      5 |        5 |
| strawberry-graphql | `call: builtin tuple()`                      |      5 |      5 |        1 |
| strawberry-graphql | `await: call: imported function`             |      5 |      5 |        2 |
| strawberry-graphql | `boolop (and)`                               |      4 |      4 |        4 |
| strawberry-graphql | `call: local name`                           |      3 |      2 |        1 |
| strawberry-graphql | `call: other callee`                         |      3 |      2 |        2 |
| strawberry-graphql | `call: builtin type()`                       |      3 |      3 |        1 |
| strawberry-graphql | `call: builtin zip()`                        |      3 |      3 |        1 |
| strawberry-graphql | `copy: other`                                |      3 |      2 |        0 |
| strawberry-graphql | `call: builtin next()`                       |      3 |      1 |        0 |
| strawberry-graphql | `await: call: local.method()`                |      2 |      1 |        1 |
| strawberry-graphql | `call: builtin object()`                     |      2 |      0 |        0 |
| strawberry-graphql | `subscript: imported[...]`                   |      2 |      1 |        0 |
| strawberry-graphql | `await: call: other.method()`                |      2 |      0 |        0 |
| strawberry-graphql | `copy: moddef`                               |      2 |      0 |        0 |
| strawberry-graphql | `call: global.method()`                      |      2 |      2 |        2 |
| strawberry-graphql | `attr: cls.x`                                |      2 |      2 |        0 |
| strawberry-graphql | `compare`                                    |      2 |      1 |        1 |
| strawberry-graphql | `call: builtin eval()`                       |      2 |      1 |        1 |
| strawberry-graphql | `await: copy: local`                         |      1 |      0 |        0 |
| strawberry-graphql | `list (mixed/unknown elements)`              |      1 |      0 |        0 |
| strawberry-graphql | `call: builtin min()`                        |      1 |      0 |        0 |
| strawberry-graphql | `JoinedStr`                                  |      1 |      1 |        1 |
| strawberry-graphql | `call: str-literal.method()`                 |      1 |      1 |        1 |
| strawberry-graphql | `await: call: param.method()`                |      1 |      1 |        0 |
| strawberry-graphql | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| strawberry-graphql | `call: builtin set()`                        |      1 |      0 |        0 |
| strawberry-graphql | `attr: other.x`                              |      1 |      0 |        0 |
| strawberry-graphql | `call: cls.method()`                         |      1 |      1 |        0 |
| strawberry-graphql | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| strawberry-graphql | `call: module class`                         |      1 |      0 |        0 |
| strawberry-graphql | `call: builtin dict()`                       |      1 |      1 |        0 |
| strawberry-graphql | `copy: cls`                                  |      1 |      1 |        0 |
| strawberry-graphql | `copy: self`                                 |      1 |      1 |        1 |
| strawberry-graphql | `attr: imported.x`                           |      1 |      0 |        0 |
| pygments           | `dict (mixed/unknown elements)`              |    560 |      2 |        2 |
| pygments           | `empty list`                                 |    159 |      0 |        0 |
| pygments           | `binop (unknown operands)`                   |    124 |      6 |        6 |
| pygments           | `call: imported.attr()`                      |    108 |    100 |       98 |
| pygments           | `binop (one side literal)`                   |    102 |     20 |       20 |
| pygments           | `copy: param (unannotated)`                  |     97 |     88 |       88 |
| pygments           | `call: imported function`                    |     91 |     25 |       19 |
| pygments           | `call: local.method()`                       |     90 |     69 |       66 |
| pygments           | `call: param.method()`                       |     78 |     74 |       71 |
| pygments           | `attr: module.x`                             |     64 |      0 |        0 |
| pygments           | `call: chained .method()`                    |     63 |     49 |       38 |
| pygments           | `copy: local`                                |     60 |     45 |       41 |
| pygments           | `call: self.method()`                        |     52 |     42 |       37 |
| pygments           | `tuple (mixed/unknown elements)`             |     51 |     11 |       10 |
| pygments           | `attr: self.x`                               |     42 |     35 |       25 |
| pygments           | `empty dict`                                 |     38 |      0 |        0 |
| pygments           | `call: module.func()`                        |     35 |      8 |        8 |
| pygments           | `subscript: local[...]`                      |     29 |     23 |       23 |
| pygments           | `copy: global`                               |     27 |      1 |        1 |
| pygments           | `call: builtin set()`                        |     26 |      0 |        0 |
| pygments           | `None literal`                               |     26 |     17 |       17 |
| pygments           | `other constant`                             |     26 |      0 |        0 |
| pygments           | `list (mixed/unknown elements)`              |     24 |      6 |        6 |
| pygments           | `call: other name`                           |     23 |      3 |        1 |
| pygments           | `call: module function (unannotated)`        |     22 |     14 |        9 |
| pygments           | `subscript: other`                           |     19 |     13 |       13 |
| pygments           | `subscript: global[...]`                     |     17 |      5 |        3 |
| pygments           | `attr: imported.x`                           |     16 |      5 |        5 |
| pygments           | `call: modclass.method()`                    |     16 |     16 |       16 |
| pygments           | `attr: chained`                              |     15 |      8 |        8 |
| pygments           | `attr: param.x`                              |     14 |     14 |        9 |
| pygments           | `attr: global.x`                             |     14 |      0 |        0 |
| pygments           | `call: builtin enumerate()`                  |     13 |      9 |        9 |
| pygments           | `copy: modclass`                             |     13 |      2 |        2 |
| pygments           | `empty tuple`                                |     13 |      0 |        0 |
| pygments           | `call: builtin sorted()`                     |     12 |      2 |        2 |
| pygments           | `boolop (or)`                                |     11 |      9 |        8 |
| pygments           | `call: other.method()`                       |     10 |      5 |        5 |
| pygments           | `attr: local.x`                              |      9 |      4 |        4 |
| pygments           | `call: global.method()`                      |      9 |      3 |        1 |
| pygments           | `subscript: param[...]`                      |      8 |      7 |        6 |
| pygments           | `copy: other`                                |      8 |      2 |        2 |
| pygments           | `copy: imported`                             |      8 |      2 |        2 |
| pygments           | `conditional`                                |      7 |      6 |        6 |
| pygments           | `call: builtin getattr()`                    |      6 |      3 |        1 |
| pygments           | `JoinedStr`                                  |      5 |      0 |        0 |
| pygments           | `DictComp (unknown elements)`                |      5 |      0 |        0 |
| pygments           | `ListComp (unknown elements)`                |      4 |      3 |        3 |
| pygments           | `call: builtin __import__()`                 |      4 |      2 |        2 |
| pygments           | `call: builtin list()`                       |      4 |      3 |        3 |
| pygments           | `call: local name`                           |      4 |      3 |        1 |
| pygments           | `attr: modclass.x`                           |      4 |      0 |        0 |
| pygments           | `set (mixed/unknown elements)`               |      4 |      0 |        0 |
| pygments           | `attr: cls.x`                                |      3 |      3 |        2 |
| pygments           | `call: cls.method()`                         |      3 |      2 |        1 |
| pygments           | `boolop (and)`                               |      2 |      2 |        2 |
| pygments           | `call: imported class`                       |      2 |      0 |        0 |
| pygments           | `call: builtin dict()`                       |      2 |      0 |        0 |
| pygments           | `call: builtin next()`                       |      2 |      2 |        2 |
| pygments           | `call: builtin max()`                        |      2 |      1 |        1 |
| pygments           | `call: builtin zip()`                        |      2 |      0 |        0 |
| pygments           | `call: builtin open()`                       |      1 |      1 |        1 |
| pygments           | `subscript: imported[...]`                   |      1 |      1 |        1 |
| pygments           | `call: builtin staticmethod()`               |      1 |      0 |        0 |
| pygments           | `call: module class`                         |      1 |      1 |        1 |
| pygments           | `call: builtin sum()`                        |      1 |      0 |        0 |
| pygments           | `call: builtin min()`                        |      1 |      1 |        1 |
| streamlink         | `call: chained .method()`                    |    440 |     58 |       49 |
| streamlink         | `copy: local`                                |    198 |     27 |       23 |
| streamlink         | `call: self.method()`                        |    182 |     34 |       30 |
| streamlink         | `Yield`                                      |    118 |      6 |        5 |
| streamlink         | `call: local.method()`                       |    117 |     31 |       27 |
| streamlink         | `call: imported function`                    |     73 |     40 |       37 |
| streamlink         | `call: imported.attr()`                      |     62 |      7 |        7 |
| streamlink         | `call: param.method()`                       |     38 |     23 |        7 |
| streamlink         | `boolop (or)`                                |     37 |     19 |       17 |
| streamlink         | `subscript: other`                           |     35 |      6 |        3 |
| streamlink         | `subscript: local[...]`                      |     31 |      5 |        4 |
| streamlink         | `call: module.func()`                        |     29 |     14 |       13 |
| streamlink         | `other constant`                             |     29 |      6 |        6 |
| streamlink         | `attr: chained`                              |     28 |     17 |       16 |
| streamlink         | `dict (mixed/unknown elements)`              |     26 |      2 |        2 |
| streamlink         | `copy: param (unannotated)`                  |     20 |      6 |        5 |
| streamlink         | `tuple (mixed/unknown elements)`             |     19 |     16 |       14 |
| streamlink         | `attr: param.x`                              |     16 |     13 |        6 |
| streamlink         | `conditional`                                |     15 |     11 |        5 |
| streamlink         | `attr: self.x`                               |     15 |      9 |        8 |
| streamlink         | `empty dict`                                 |     14 |      0 |        0 |
| streamlink         | `binop (unknown operands)`                   |     14 |     14 |       11 |
| streamlink         | `None literal`                               |     13 |      3 |        3 |
| streamlink         | `call: builtin next()`                       |     13 |      1 |        0 |
| streamlink         | `empty list`                                 |     11 |      0 |        0 |
| streamlink         | `boolop (and)`                               |      9 |      0 |        0 |
| streamlink         | `await: call: chained .method()`             |      9 |      9 |        7 |
| streamlink         | `attr: local.x`                              |      8 |      7 |        7 |
| streamlink         | `list (mixed/unknown elements)`              |      8 |      3 |        3 |
| streamlink         | `call: builtin sorted()`                     |      8 |      2 |        1 |
| streamlink         | `call: builtin getattr()`                    |      8 |      8 |        5 |
| streamlink         | `call: other callee`                         |      7 |      2 |        1 |
| streamlink         | `ListComp (unknown elements)`                |      6 |      3 |        1 |
| streamlink         | `call: builtin dict()`                       |      6 |      2 |        2 |
| streamlink         | `binop (one side literal)`                   |      5 |      1 |        1 |
| streamlink         | `DictComp (unknown elements)`                |      5 |      0 |        0 |
| streamlink         | `call: other.method()`                       |      5 |      5 |        3 |
| streamlink         | `call: builtin list()`                       |      4 |      3 |        3 |
| streamlink         | `call: builtin enumerate()`                  |      4 |      2 |        1 |
| streamlink         | `call: module function (unannotated)`        |      4 |      2 |        0 |
| streamlink         | `call: builtin type()`                       |      4 |      4 |        1 |
| streamlink         | `call: modclass.method()`                    |      3 |      1 |        1 |
| streamlink         | `subscript: other[...]`                      |      3 |      3 |        0 |
| streamlink         | `set (mixed/unknown elements)`               |      3 |      2 |        2 |
| streamlink         | `call: imported class`                       |      3 |      1 |        1 |
| streamlink         | `call: local name`                           |      3 |      2 |        1 |
| streamlink         | `call: cls.method()`                         |      3 |      3 |        2 |
| streamlink         | `call: builtin set()`                        |      3 |      0 |        0 |
| streamlink         | `attr: module.x`                             |      2 |      0 |        0 |
| streamlink         | `attr: global.x`                             |      2 |      0 |        0 |
| streamlink         | `call: global.method()`                      |      2 |      0 |        0 |
| streamlink         | `call: builtin max()`                        |      2 |      2 |        2 |
| streamlink         | `attr: other.x`                              |      2 |      1 |        0 |
| streamlink         | `call: param name`                           |      2 |      2 |        1 |
| streamlink         | `call: builtin reversed()`                   |      2 |      2 |        2 |
| streamlink         | `call: builtin divmod()`                     |      2 |      2 |        0 |
| streamlink         | `await: call: self.method()`                 |      2 |      2 |        2 |
| streamlink         | `call: builtin len()`                        |      1 |      1 |        1 |
| streamlink         | `call: builtin min()`                        |      1 |      1 |        1 |
| streamlink         | `copy: param (annotated)`                    |      1 |      1 |        1 |
| streamlink         | `call: builtin memoryview()`                 |      1 |      1 |        1 |
| streamlink         | `-`                                          |      1 |      0 |        0 |
| streamlink         | `call: other name`                           |      1 |      0 |        0 |
| streamlink         | `compare`                                    |      1 |      1 |        1 |
| streamlink         | `call: builtin super()`                      |      1 |      1 |        1 |
| streamlink         | `attr: modclass.x`                           |      1 |      1 |        1 |
| streamlink         | `attr: cls.x`                                |      1 |      1 |        1 |
| streamlink         | `call: builtin filter()`                     |      1 |      1 |        1 |
| streamlink         | `copy: other`                                |      1 |      1 |        1 |
| streamlink         | `await: call: param.method()`                |      1 |      1 |        1 |
| streamlink         | `await: call: module.func()`                 |      1 |      0 |        0 |
| streamlink         | `attr: imported.x`                           |      1 |      0 |        0 |
| streamlink         | `call: module class`                         |      1 |      1 |        1 |
| streamlink         | `call: cls name`                             |      1 |      1 |        1 |
| sphinx             | `call: chained .method()`                    |    428 |    320 |      253 |
| sphinx             | `other constant`                             |    356 |      4 |        4 |
| sphinx             | `call: imported function`                    |    242 |    112 |       92 |
| sphinx             | `call: local.method()`                       |    228 |    162 |      134 |
| sphinx             | `attr: chained`                              |    178 |    136 |      121 |
| sphinx             | `copy: local`                                |    160 |    124 |      107 |
| sphinx             | `call: imported.attr()`                      |    113 |     77 |       66 |
| sphinx             | `call: param.method()`                       |    112 |     93 |       59 |
| sphinx             | `subscript: other`                           |    109 |     86 |       74 |
| sphinx             | `empty list`                                 |    104 |      0 |        0 |
| sphinx             | `binop (unknown operands)`                   |     98 |     64 |       63 |
| sphinx             | `list (mixed/unknown elements)`              |     89 |     50 |       50 |
| sphinx             | `attr: self.x`                               |     83 |     65 |       63 |
| sphinx             | `subscript: local[...]`                      |     76 |     61 |       58 |
| sphinx             | `attr: local.x`                              |     73 |     63 |       48 |
| sphinx             | `copy: other`                                |     69 |      2 |        2 |
| sphinx             | `subscript: param[...]`                      |     66 |     59 |       55 |
| sphinx             | `tuple (mixed/unknown elements)`             |     66 |     25 |       20 |
| sphinx             | `dict (mixed/unknown elements)`              |     64 |     19 |       17 |
| sphinx             | `attr: param.x`                              |     62 |     46 |       33 |
| sphinx             | `call: self.method()`                        |     60 |     37 |       27 |
| sphinx             | `call: module.func()`                        |     59 |     49 |       46 |
| sphinx             | `call: builtin list()`                       |     53 |     35 |       33 |
| sphinx             | `call: builtin getattr()`                    |     42 |     30 |       13 |
| sphinx             | `None literal`                               |     42 |     32 |       32 |
| sphinx             | `call: module function (annotated)`          |     41 |     36 |       14 |
| sphinx             | `boolop (or)`                                |     34 |     25 |       22 |
| sphinx             | `copy: imported`                             |     34 |      9 |        8 |
| sphinx             | `ListComp (unknown elements)`                |     32 |     24 |       22 |
| sphinx             | `binop (one side literal)`                   |     32 |     21 |       21 |
| sphinx             | `copy: param (annotated)`                    |     29 |     22 |       12 |
| sphinx             | `conditional`                                |     28 |     24 |       20 |
| sphinx             | `call: other name`                           |     24 |     17 |        9 |
| sphinx             | `call: param name`                           |     24 |     20 |       18 |
| sphinx             | `empty dict`                                 |     21 |      0 |        0 |
| sphinx             | `call: imported class`                       |     19 |     17 |       17 |
| sphinx             | `attr: imported.x`                           |     18 |      5 |        5 |
| sphinx             | `call: local name`                           |     17 |      9 |        9 |
| sphinx             | `call: global.method()`                      |     15 |     13 |       10 |
| sphinx             | `call: builtin sorted()`                     |     14 |     13 |       11 |
| sphinx             | `call: builtin enumerate()`                  |     13 |     10 |        7 |
| sphinx             | `copy: global`                               |     13 |      3 |        3 |
| sphinx             | `call: builtin object()`                     |     13 |      5 |        5 |
| sphinx             | `compare`                                    |     12 |     10 |       10 |
| sphinx             | `DictComp (unknown elements)`                |     12 |      8 |        8 |
| sphinx             | `call: builtin zip()`                        |     12 |      7 |        7 |
| sphinx             | `call: builtin frozenset()`                  |     12 |      6 |        6 |
| sphinx             | `call: builtin set()`                        |     10 |      4 |        4 |
| sphinx             | `boolop (and)`                               |     10 |      9 |        9 |
| sphinx             | `GeneratorExp (unknown elements)`            |      9 |      8 |        8 |
| sphinx             | `subscript: imported[...]`                   |      9 |      6 |        6 |
| sphinx             | `subscript: global[...]`                     |      7 |      4 |        4 |
| sphinx             | `call: builtin reversed()`                   |      6 |      1 |        0 |
| sphinx             | `subscript: self[...]`                       |      5 |      5 |        4 |
| sphinx             | `copy: modclass`                             |      5 |      0 |        0 |
| sphinx             | `attr: cls.x`                                |      5 |      3 |        1 |
| sphinx             | `call: builtin next()`                       |      5 |      3 |        1 |
| sphinx             | `call: builtin type()`                       |      5 |      4 |        2 |
| sphinx             | `call: builtin dict()`                       |      5 |      3 |        2 |
| sphinx             | `call: other.method()`                       |      5 |      5 |        3 |
| sphinx             | `call: module class`                         |      5 |      3 |        3 |
| sphinx             | `call: builtin tuple()`                      |      5 |      3 |        3 |
| sphinx             | `SetComp (unknown elements)`                 |      4 |      3 |        3 |
| sphinx             | `attr: module.x`                             |      4 |      2 |        2 |
| sphinx             | `JoinedStr`                                  |      4 |      2 |        2 |
| sphinx             | `attr: modclass.x`                           |      4 |      4 |        2 |
| sphinx             | `call: str-literal.method()`                 |      3 |      2 |        2 |
| sphinx             | `call: builtin max()`                        |      2 |      2 |        2 |
| sphinx             | `call: builtin divmod()`                     |      2 |      2 |        2 |
| sphinx             | `set (mixed/unknown elements)`               |      2 |      1 |        1 |
| sphinx             | `unaryop USub`                               |      2 |      0 |        0 |
| sphinx             | `call: builtin eval()`                       |      2 |      1 |        1 |
| sphinx             | `copy: builtin`                              |      2 |      0 |        0 |
| sphinx             | `call: builtin round()`                      |      1 |      0 |        0 |
| sphinx             | `call: builtin vars()`                       |      1 |      1 |        1 |
| sphinx             | `call: builtin compile()`                    |      1 |      1 |        1 |
| sphinx             | `call: builtin filter()`                     |      1 |      1 |        1 |
| sphinx             | `call: builtin dir()`                        |      1 |      1 |        1 |
| sphinx             | `copy: moddef`                               |      1 |      1 |        1 |
| sphinx             | `call: cls.method()`                         |      1 |      0 |        0 |
| sphinx             | `call: other callee`                         |      1 |      1 |        0 |
| sphinx             | `call: builtin map()`                        |      1 |      1 |        1 |
| sphinx             | `call: builtin bool()`                       |      1 |      1 |        1 |
| tox                | `call: chained .method()`                    |    117 |    102 |       85 |
| tox                | `call: local.method()`                       |     40 |     32 |       24 |
| tox                | `call: param.method()`                       |     30 |     28 |       16 |
| tox                | `conditional`                                |     30 |     27 |       22 |
| tox                | `tuple (mixed/unknown elements)`             |     29 |     20 |       16 |
| tox                | `subscript: other`                           |     27 |     22 |       21 |
| tox                | `attr: chained`                              |     27 |     23 |       22 |
| tox                | `call: imported function`                    |     24 |     19 |       16 |
| tox                | `copy: local`                                |     24 |     20 |       18 |
| tox                | `call: builtin getattr()`                    |     22 |     16 |       12 |
| tox                | `call: self.method()`                        |     18 |     17 |       12 |
| tox                | `call: module.func()`                        |     17 |     12 |        6 |
| tox                | `attr: self.x`                               |     16 |     15 |        6 |
| tox                | `copy: param (annotated)`                    |     16 |     14 |        8 |
| tox                | `boolop (or)`                                |     13 |     12 |        8 |
| tox                | `call: builtin set()`                        |     13 |     10 |       10 |
| tox                | `ListComp (unknown elements)`                |     10 |      8 |        8 |
| tox                | `subscript: local[...]`                      |     10 |      8 |        3 |
| tox                | `attr: local.x`                              |     10 |     10 |        9 |
| tox                | `dict (mixed/unknown elements)`              |      7 |      4 |        4 |
| tox                | `empty list`                                 |      6 |      0 |        0 |
| tox                | `DictComp (unknown elements)`                |      6 |      3 |        3 |
| tox                | `attr: imported.x`                           |      6 |      4 |        4 |
| tox                | `binop (unknown operands)`                   |      6 |      6 |        6 |
| tox                | `call: builtin sorted()`                     |      5 |      4 |        4 |
| tox                | `call: imported class`                       |      5 |      4 |        4 |
| tox                | `binop (one side literal)`                   |      5 |      5 |        5 |
| tox                | `attr: module.x`                             |      5 |      1 |        1 |
| tox                | `call: global.method()`                      |      4 |      2 |        1 |
| tox                | `call: builtin enumerate()`                  |      4 |      4 |        2 |
| tox                | `None literal`                               |      4 |      2 |        2 |
| tox                | `call: other name`                           |      4 |      2 |        1 |
| tox                | `call: builtin.method()`                     |      4 |      3 |        2 |
| tox                | `attr: param.x`                              |      4 |      4 |        4 |
| tox                | `other constant`                             |      4 |      0 |        0 |
| tox                | `call: builtin list()`                       |      3 |      2 |        2 |
| tox                | `GeneratorExp (unknown elements)`            |      3 |      3 |        3 |
| tox                | `subscript: param[...]`                      |      3 |      3 |        1 |
| tox                | `Yield`                                      |      3 |      3 |        3 |
| tox                | `compare`                                    |      3 |      3 |        3 |
| tox                | `call: module function (annotated)`          |      3 |      3 |        2 |
| tox                | `call: imported.attr()`                      |      3 |      3 |        2 |
| tox                | `call: builtin object()`                     |      2 |      0 |        0 |
| tox                | `call: builtin next()`                       |      2 |      0 |        0 |
| tox                | `call: str-literal.method()`                 |      2 |      1 |        1 |
| tox                | `empty dict`                                 |      2 |      0 |        0 |
| tox                | `call: builtin reversed()`                   |      2 |      0 |        0 |
| tox                | `call: module class`                         |      2 |      0 |        0 |
| tox                | `SetComp (unknown elements)`                 |      1 |      1 |        1 |
| tox                | `call: builtin type()`                       |      1 |      0 |        0 |
| tox                | `copy: imported`                             |      1 |      0 |        0 |
| tox                | `empty tuple`                                |      1 |      0 |        0 |
| tox                | `copy: modclass`                             |      1 |      0 |        0 |
| tox                | `call: builtin max()`                        |      1 |      0 |        0 |
| tox                | `subscript: other[...]`                      |      1 |      1 |        1 |
| tox                | `boolop (and)`                               |      1 |      1 |        1 |
| tox                | `call: local name`                           |      1 |      1 |        1 |
| tox                | `call: builtin id()`                         |      1 |      1 |        1 |
| tox                | `JoinedStr`                                  |      1 |      0 |        0 |
| tox                | `call: builtin vars()`                       |      1 |      0 |        0 |
| tox                | `call: cls.method()`                         |      1 |      1 |        1 |
| tox                | `call: other.method()`                       |      1 |      1 |        1 |
| trio               | `call: imported.attr()`                      |    317 |    293 |      292 |
| trio               | `call: module.func()`                        |    222 |    187 |      183 |
| trio               | `call: module function (annotated)`          |     84 |     44 |       42 |
| trio               | `empty list`                                 |     61 |      0 |        0 |
| trio               | `call: imported class`                       |     48 |     38 |       38 |
| trio               | `call: other callee`                         |     47 |     43 |       43 |
| trio               | `call: imported function`                    |     46 |     30 |       29 |
| trio               | `await: call: local.method()`                |     45 |     40 |       38 |
| trio               | `call: local.method()`                       |     44 |     43 |       35 |
| trio               | `call: other name`                           |     38 |     36 |       35 |
| trio               | `await: call: module function (annotated)`   |     36 |     36 |       36 |
| trio               | `call: chained .method()`                    |     35 |     28 |       18 |
| trio               | `call: param.method()`                       |     29 |     28 |       27 |
| trio               | `await: call: imported function`             |     29 |     29 |       29 |
| trio               | `attr: chained`                              |     27 |     23 |       21 |
| trio               | `copy: local`                                |     25 |     21 |       21 |
| trio               | `subscript: other`                           |     24 |     20 |       18 |
| trio               | `tuple (mixed/unknown elements)`             |     24 |     21 |       15 |
| trio               | `attr: local.x`                              |     21 |     16 |       13 |
| trio               | `call: param name`                           |     18 |     18 |       13 |
| trio               | `copy: param (annotated)`                    |     17 |     16 |       14 |
| trio               | `binop (unknown operands)`                   |     16 |     11 |       10 |
| trio               | `await: call: param.method()`                |     15 |      8 |        6 |
| trio               | `call: builtin set()`                        |     14 |      4 |        2 |
| trio               | `list (mixed/unknown elements)`              |     14 |     13 |        9 |
| trio               | `ListComp (unknown elements)`                |     14 |      5 |        5 |
| trio               | `None literal`                               |     13 |     11 |       11 |
| trio               | `attr: self.x`                               |     12 |     11 |       10 |
| trio               | `call: global.method()`                      |     12 |      9 |        9 |
| trio               | `call: other.method()`                       |     11 |     11 |        9 |
| trio               | `call: builtin getattr()`                    |     11 |     10 |        8 |
| trio               | `call: module class`                         |     10 |     10 |        4 |
| trio               | `subscript: local[...]`                      |     10 |      5 |        5 |
| trio               | `other constant`                             |      9 |      4 |        4 |
| trio               | `await: call: chained .method()`             |      9 |      8 |        7 |
| trio               | `await: call: module.func()`                 |      9 |      9 |        7 |
| trio               | `call: builtin list()`                       |      8 |      7 |        3 |
| trio               | `call: capitalised`                          |      7 |      7 |        7 |
| trio               | `await: call: other.method()`                |      7 |      7 |        6 |
| trio               | `copy: other`                                |      7 |      3 |        3 |
| trio               | `await: call: other name`                    |      7 |      7 |        7 |
| trio               | `copy: imported`                             |      6 |      5 |        5 |
| trio               | `call: self.method()`                        |      5 |      5 |        3 |
| trio               | `await: call: imported.attr()`               |      5 |      2 |        2 |
| trio               | `attr: imported.x`                           |      5 |      3 |        3 |
| trio               | `attr: other.x`                              |      5 |      5 |        5 |
| trio               | `attr: module.x`                             |      5 |      3 |        3 |
| trio               | `attr: param.x`                              |      5 |      5 |        3 |
| trio               | `call: modclass.method()`                    |      4 |      4 |        4 |
| trio               | `call: builtin memoryview()`                 |      4 |      3 |        3 |
| trio               | `await: call: self.method()`                 |      4 |      4 |        3 |
| trio               | `call: builtin next()`                       |      3 |      2 |        2 |
| trio               | `dict (mixed/unknown elements)`              |      3 |      2 |        2 |
| trio               | `subscript: other[...]`                      |      3 |      3 |        3 |
| trio               | `subscript: param[...]`                      |      3 |      3 |        3 |
| trio               | `conditional`                                |      3 |      3 |        3 |
| trio               | `await: call: local name`                    |      3 |      3 |        3 |
| trio               | `call: local name`                           |      3 |      3 |        3 |
| trio               | `set (mixed/unknown elements)`               |      3 |      3 |        3 |
| trio               | `subscript: imported[...]`                   |      2 |      0 |        0 |
| trio               | `subscript: global[...]`                     |      2 |      2 |        2 |
| trio               | `call: builtin enumerate()`                  |      2 |      2 |        1 |
| trio               | `empty dict`                                 |      2 |      0 |        0 |
| trio               | `call: builtin bytearray()`                  |      2 |      2 |        2 |
| trio               | `call: builtin open()`                       |      2 |      2 |        2 |
| trio               | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| trio               | `call: builtin reversed()`                   |      1 |      1 |        1 |
| trio               | `Yield`                                      |      1 |      1 |        1 |
| trio               | `await: call: global name`                   |      1 |      1 |        1 |
| trio               | `unaryop Invert`                             |      1 |      0 |        0 |
| trio               | `compare`                                    |      1 |      1 |        1 |
| trio               | `call: moddef.method()`                      |      1 |      1 |        1 |
| trio               | `call: builtin eval()`                       |      1 |      1 |        1 |
| trio               | `call: builtin object()`                     |      1 |      1 |        1 |
| trio               | `copy: modclass`                             |      1 |      0 |        0 |
| langchain-core     | `call: local.method()`                       |    187 |    160 |      107 |
| langchain-core     | `call: param.method()`                       |    125 |    109 |       66 |
| langchain-core     | `call: imported function`                    |    115 |     94 |       47 |
| langchain-core     | `call: chained .method()`                    |    113 |     75 |       45 |
| langchain-core     | `copy: local`                                |     87 |     71 |       38 |
| langchain-core     | `call: self.method()`                        |     69 |     39 |       19 |
| langchain-core     | `boolop (or)`                                |     56 |     46 |       29 |
| langchain-core     | `dict (mixed/unknown elements)`              |     54 |     37 |       18 |
| langchain-core     | `conditional`                                |     52 |     43 |       22 |
| langchain-core     | `copy: param (annotated)`                    |     50 |     34 |       18 |
| langchain-core     | `call: module function (annotated)`          |     46 |     33 |       12 |
| langchain-core     | `DictComp (unknown elements)`                |     43 |     32 |       19 |
| langchain-core     | `subscript: other`                           |     41 |     37 |       29 |
| langchain-core     | `ListComp (unknown elements)`                |     38 |     29 |       26 |
| langchain-core     | `empty list`                                 |     36 |      0 |        0 |
| langchain-core     | `attr: self.x`                               |     33 |     29 |       13 |
| langchain-core     | `call: module.func()`                        |     31 |     24 |       22 |
| langchain-core     | `call: imported class`                       |     31 |      6 |        6 |
| langchain-core     | `None literal`                               |     29 |     26 |       26 |
| langchain-core     | `list (mixed/unknown elements)`              |     28 |     20 |       16 |
| langchain-core     | `subscript: param[...]`                      |     28 |     23 |       14 |
| langchain-core     | `attr: local.x`                              |     26 |     19 |       13 |
| langchain-core     | `call: builtin enumerate()`                  |     24 |     17 |        4 |
| langchain-core     | `JoinedStr`                                  |     23 |      2 |        2 |
| langchain-core     | `binop (unknown operands)`                   |     22 |      9 |        7 |
| langchain-core     | `attr: chained`                              |     20 |     17 |       14 |
| langchain-core     | `call: builtin getattr()`                    |     19 |     15 |       10 |
| langchain-core     | `other constant`                             |     19 |      7 |        7 |
| langchain-core     | `call: builtin dict()`                       |     17 |     15 |        7 |
| langchain-core     | `subscript: local[...]`                      |     17 |     15 |        8 |
| langchain-core     | `empty dict`                                 |     15 |      0 |        0 |
| langchain-core     | `call: builtin list()`                       |     14 |     11 |       11 |
| langchain-core     | `await: call: imported function`             |     13 |      6 |        3 |
| langchain-core     | `attr: param.x`                              |     12 |     10 |        6 |
| langchain-core     | `await: call: local.method()`                |     11 |      8 |        5 |
| langchain-core     | `call: other name`                           |     10 |      5 |        5 |
| langchain-core     | `call: other.method()`                       |     10 |      5 |        5 |
| langchain-core     | `call: builtin object()`                     |      8 |      5 |        5 |
| langchain-core     | `call: builtin next()`                       |      8 |      7 |        5 |
| langchain-core     | `call: builtin set()`                        |      8 |      4 |        4 |
| langchain-core     | `call: builtin zip()`                        |      8 |      8 |        2 |
| langchain-core     | `call: global.method()`                      |      7 |      7 |        5 |
| langchain-core     | `copy: other`                                |      7 |      5 |        2 |
| langchain-core     | `await: call: module.func()`                 |      6 |      2 |        2 |
| langchain-core     | `copy: imported`                             |      6 |      5 |        5 |
| langchain-core     | `await: call: chained .method()`             |      6 |      5 |        4 |
| langchain-core     | `await: call: self.method()`                 |      6 |      6 |        5 |
| langchain-core     | `SetComp (unknown elements)`                 |      6 |      5 |        5 |
| langchain-core     | `call: other callee`                         |      5 |      4 |        3 |
| langchain-core     | `call: imported.attr()`                      |      4 |      2 |        1 |
| langchain-core     | `await: call: param.method()`                |      4 |      3 |        2 |
| langchain-core     | `compare`                                    |      4 |      3 |        3 |
| langchain-core     | `tuple (mixed/unknown elements)`             |      4 |      4 |        2 |
| langchain-core     | `call: builtin tuple()`                      |      4 |      4 |        2 |
| langchain-core     | `attr: other.x`                              |      4 |      3 |        2 |
| langchain-core     | `copy: modclass`                             |      4 |      0 |        0 |
| langchain-core     | `call: builtin round()`                      |      4 |      4 |        4 |
| langchain-core     | `copy: self`                                 |      3 |      3 |        2 |
| langchain-core     | `boolop (and)`                               |      3 |      3 |        2 |
| langchain-core     | `call: builtin map()`                        |      3 |      2 |        2 |
| langchain-core     | `call: local name`                           |      2 |      1 |        0 |
| langchain-core     | `call: param name`                           |      2 |      2 |        1 |
| langchain-core     | `call: builtin frozenset()`                  |      2 |      1 |        1 |
| langchain-core     | `call: builtin sorted()`                     |      2 |      2 |        2 |
| langchain-core     | `call: module class`                         |      2 |      2 |        2 |
| langchain-core     | `attr: cls.x`                                |      2 |      2 |        2 |
| langchain-core     | `call: builtin type()`                       |      2 |      2 |        0 |
| langchain-core     | `await: call: builtin anext()`               |      2 |      0 |        0 |
| langchain-core     | `call: cls name`                             |      2 |      2 |        2 |
| langchain-core     | `await: call: module function (annotated)`   |      1 |      1 |        1 |
| langchain-core     | `subscript: global[...]`                     |      1 |      1 |        1 |
| langchain-core     | `call: builtin repr()`                       |      1 |      0 |        0 |
| langchain-core     | `subscript: imported[...]`                   |      1 |      1 |        1 |
| langchain-core     | `copy: builtin`                              |      1 |      0 |        0 |
| langchain-core     | `await: call: param name`                    |      1 |      1 |        0 |
| langchain-core     | `GeneratorExp (unknown elements)`            |      1 |      0 |        0 |
| langchain-core     | `subscript: other[...]`                      |      1 |      1 |        1 |
| langchain-core     | `call: builtin min()`                        |      1 |      1 |        1 |
| langchain-core     | `call: str-literal.method()`                 |      1 |      0 |        0 |
| langchain-core     | `call: builtin.method()`                     |      1 |      0 |        0 |
| langchain-core     | `await: copy: local`                         |      1 |      0 |        0 |
| langchain-core     | `call: builtin reversed()`                   |      1 |      1 |        1 |
| langchain-core     | `await: call: other.method()`                |      1 |      0 |        0 |
| langchain-core     | `attr: module.x`                             |      1 |      0 |        0 |
| langchain-core     | `unaryop USub`                               |      1 |      1 |        1 |
| langchain-core     | `call: builtin max()`                        |      1 |      1 |        1 |

Each package's own tests, as released and after each fix: the failures every fixed run has and no
released run, those gone, and the differences in tests its catalog entry names:

| corpus             | run                                   | same as released | summary                                                              | new failures | gone | named | skipped anew | skipped no more |
| ------------------ | ------------------------------------- | ---------------- | -------------------------------------------------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| django             | released                              |                  | 5 expected failures, 1 failures, 17,585 ran, 1,149 skipped           |              |      |       |              |                 |
| django             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| django             | infer-union                           | True             | 5 expected failures, 1 failures, 17,585 ran, 1,149 skipped           |            0 |    0 |     0 |              |                 |
| sqlalchemy         | released (from mega-11-06-2026-0441)  |                  | 29,521 passed, 975 skipped                                           |              |      |       |              |                 |
| sqlalchemy         | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-union                           | True             | 29,521 passed, 975 skipped                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | released (from super-10-26-2026-0545) |                  | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                     |              |      |       |              |                 |
| pydantic           | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-union                           | True             | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                     |            0 |    0 |     0 |            0 |               0 |
| pandas             | released (from super-10-26-2026-0545) |                  | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed              |              |      |       |              |                 |
| pandas             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-union                           | True             | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed              |            0 |    0 |     0 |            0 |               0 |
| structlog          | released (from super-10-26-2026-0545) |                  | 24 failed, 860 passed, 37 skipped                                    |              |      |       |              |                 |
| structlog          | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-union                           | True             | 24 failed, 860 passed, 37 skipped                                    |            0 |    0 |     0 |            0 |               0 |
| attrs              | released (from super-10-26-2026-0545) |                  | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                         |              |      |       |              |                 |
| attrs              | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-union                           | True             | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                         |            0 |    0 |     0 |            0 |               0 |
| click              | released (from super-10-26-2026-0545) |                  | 1,991 passed, 24 skipped, 1 xfailed                                  |              |      |       |              |                 |
| click              | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| click              | infer-union                           | True             | 1,991 passed, 24 skipped, 1 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | released (from super-10-26-2026-0545) |                  | 2 failed, 194 passed                                                 |              |      |       |              |                 |
| hypercorn          | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-union                           | True             | 2 failed, 194 passed                                                 |            0 |    0 |     0 |            0 |               0 |
| starlette          | released (from super-10-26-2026-0545) |                  | 1,271 passed, 2 skipped, 2 xfailed                                   |              |      |       |              |                 |
| starlette          | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-union                           | True             | 1,271 passed, 2 skipped, 2 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | released (from super-10-26-2026-0545) |                  | 1 failed, 979 passed, 1 skipped                                      |              |      |       |              |                 |
| werkzeug           | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-union                           | True             | 1 failed, 979 passed, 1 skipped                                      |            0 |    0 |     0 |            0 |               0 |
| mkdocs             | released (from super-10-26-2026-0545) |                  | 2 errors, 2 failures, 724 ran, 4 skipped                             |              |      |       |              |                 |
| mkdocs             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-union                           | True             | 2 errors, 2 failures, 724 ran, 4 skipped                             |            0 |    0 |     0 |              |                 |
| httpx              | released (from super-10-26-2026-0545) |                  | 1 failed, 1,416 passed, 1 skipped                                    |              |      |       |              |                 |
| httpx              | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-union                           | True             | 1 failed, 1,416 passed, 1 skipped                                    |            0 |    0 |     0 |            0 |               0 |
| black              | released (from super-10-26-2026-0545) |                  | 519 passed, 1 skipped                                                |              |      |       |              |                 |
| black              | fix-certain                           | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | fix-likely                            | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | fix-unsafe                            | True             | as infer-trace's (implied)                                           |            0 |    0 |     1 |            0 |               0 |
| black              | infer-basedpyright                    | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | infer-pyrefly                         | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | infer-trace                           | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | infer-ty                              | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| black              | infer-union                           | True             | 1 failed, 518 passed, 1 skipped                                      |            0 |    0 |     1 |            0 |               0 |
| fastapi            | released (from super-10-26-2026-0545) |                  | 3,551 passed, 17 skipped, 4 xfailed                                  |              |      |       |              |                 |
| fastapi            | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-union                           | True             | 3,551 passed, 17 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| cattrs             | released (from super-10-26-2026-0545) |                  | 994 passed, 15 xfailed                                               |              |      |       |              |                 |
| cattrs             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-union                           | True             | 994 passed, 15 xfailed                                               |            0 |    0 |     0 |            0 |               0 |
| pytest             | released (from super-10-26-2026-0545) |                  | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed |              |      |       |              |                 |
| pytest             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-union                           | True             | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed |            0 |    0 |     0 |            0 |               0 |
| botocore           | released (from super-10-26-2026-0545) |                  | 7 failed, 4,593 passed, 96 skipped                                   |              |      |       |              |                 |
| botocore           | fix-certain                           | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | fix-likely                            | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | fix-unsafe                            | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | infer-basedpyright                    | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | infer-pyrefly                         | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | infer-trace                           | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | infer-ty                              | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| botocore           | infer-union                           | False            | 13 failed, 4,587 passed, 96 skipped                                  |            6 |    0 |     0 |            0 |               0 |
| uvicorn            | released (from super-10-26-2026-0545) |                  | 1,350 passed, 12 skipped                                             |              |      |       |              |                 |
| uvicorn            | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-union                           | True             | 1,350 passed, 12 skipped                                             |            0 |    0 |     0 |            0 |               0 |
| mcp                | released                              |                  | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                         |              |      |       |              |                 |
| mcp                | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-union                           | True             | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                         |            0 |    0 |     0 |            0 |               0 |
| requests           | released (from alt-11-08-2026-1133)   |                  | 617 passed, 15 skipped, 1 xpassed                                    |              |      |       |              |                 |
| requests           | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-union                           | True             | 617 passed, 15 skipped, 1 xpassed                                    |            0 |    0 |     0 |            0 |               0 |
| rich               | released (from mega-11-20-2026-1208)  |                  | 956 passed, 25 skipped                                               |              |      |       |              |                 |
| rich               | fix-certain                           | True             | as fix-unsafe's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-likely                            | True             | as fix-unsafe's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-unsafe                            | True             | 956 passed, 25 skipped                                               |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-basedpyright                    | True             | 956 passed, 25 skipped                                               |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-pyrefly                         | True             | 956 passed, 25 skipped                                               |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-trace                           | True             | 956 passed, 25 skipped                                               |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-ty                              | True             | 956 passed, 25 skipped                                               |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-union                           | False            | 1 failed, 955 passed, 25 skipped                                     |            1 |    0 |     0 |            0 |               0 |
| urllib3            | released (from alt-11-08-2026-1157)   |                  | 2,418 passed, 288 skipped, 4 xfailed                                 |              |      |       |              |                 |
| urllib3            | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-union                           | True             | 2,418 passed, 288 skipped, 4 xfailed                                 |            0 |    0 |     0 |            0 |               0 |
| sqlmodel           | released (from alt-11-08-2026-1157)   |                  | 1 failed, 267 passed                                                 |              |      |       |              |                 |
| sqlmodel           | fix-certain                           | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-likely                            | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-unsafe                            | True             | as infer-trace's (implied)                                           |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-basedpyright                    | True             | as infer-ty's (implied)                                              |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-pyrefly                         | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-trace                           | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-ty                              | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-union                           | True             | 2 failed, 266 passed                                                 |            0 |    0 |     1 |            0 |               0 |
| marshmallow        | released (from alt-11-08-2026-1133)   |                  | 1,188 passed                                                         |              |      |       |              |                 |
| marshmallow        | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-union                           | True             | 1,188 passed                                                         |            0 |    0 |     0 |            0 |               0 |
| pdm                | released (from super-10-26-2026-0545) |                  | 1,472 passed, 1 skipped                                              |              |      |       |              |                 |
| pdm                | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-union                           | True             | 1,472 passed, 1 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | released                              |                  | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed          |              |      |       |              |                 |
| strawberry-graphql | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-union                           | True             | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed          |            0 |    0 |     0 |            0 |               0 |
| pygments           | released (from mega-11-04-2026-1810)  |                  | 5,330 passed, 16 skipped                                             |              |      |       |              |                 |
| pygments           | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-union                           | True             | 5,330 passed, 16 skipped                                             |            0 |    0 |     0 |            0 |               0 |
| streamlink         | released (from super-10-26-2026-0545) |                  | 9 error, 15 failed, 7,233 passed, 36 skipped                         |              |      |       |              |                 |
| streamlink         | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-union                           | True             | 9 error, 15 failed, 7,233 passed, 36 skipped                         |            0 |    0 |     0 |            0 |               0 |
| sphinx             | released                              |                  | 7 failed, 2,394 passed, 23 skipped                                   |              |      |       |              |                 |
| sphinx             | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-union                           | True             | 7 failed, 2,394 passed, 23 skipped                                   |            0 |    0 |     0 |            0 |               0 |
| tox                | released (from super-10-26-2026-0545) |                  | 6 error, 17 failed, 8,525 passed, 31 skipped                         |              |      |       |              |                 |
| tox                | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-union                           | True             | 6 error, 17 failed, 8,525 passed, 31 skipped                         |            0 |    0 |     0 |            0 |               0 |
| trio               | released (from alt-11-08-2026-1133)   |                  | 871 passed, 23 skipped, 3 xfailed                                    |              |      |       |              |                 |
| trio               | fix-certain                           | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-likely                            | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-unsafe                            | True             | as infer-trace's (implied)                                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-basedpyright                    | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-pyrefly                         | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-trace                           | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-ty                              | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-union                           | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                          |            0 |    0 |     1 |            0 |               0 |
| langchain-core     | released                              |                  | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed             |              |      |       |              |                 |
| langchain-core     | fix-certain                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-likely                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-unsafe                            | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-basedpyright                    | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-pyrefly                         | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-trace                           | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-ty                              | True             | as infer-union's (implied)                                           |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-union                           | True             | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed             |            0 |    0 |     0 |            0 |               0 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus             | run                | errors | new | gone |                                                      change |
| ------------------ | ------------------ | -----: | --: | ---: | ----------------------------------------------------------: |
| sqlalchemy         | released           |      0 |     |      |                                                             |
| sqlalchemy         | fix-certain        |      1 |   1 |    0 |    183 files changed, 2267 insertions(+), 1723 deletions(-) |
| sqlalchemy         | fix-likely         |      1 |   1 |    0 |    193 files changed, 2732 insertions(+), 2143 deletions(-) |
| sqlalchemy         | fix-unsafe         |      1 |   1 |    0 |    206 files changed, 3446 insertions(+), 2819 deletions(-) |
| sqlalchemy         | infer-basedpyright |      4 |   4 |    0 |    210 files changed, 4191 insertions(+), 3518 deletions(-) |
| sqlalchemy         | infer-pyrefly      |      4 |   4 |    0 |    211 files changed, 4456 insertions(+), 3562 deletions(-) |
| sqlalchemy         | infer-trace        |      7 |   7 |    0 |    208 files changed, 3649 insertions(+), 2959 deletions(-) |
| sqlalchemy         | infer-ty           |      3 |   3 |    0 |    208 files changed, 4142 insertions(+), 3363 deletions(-) |
| sqlalchemy         | infer-union        |     11 |  11 |    0 |    214 files changed, 4829 insertions(+), 3840 deletions(-) |
| pydantic           | released           |      0 |     |      |                                                             |
| pydantic           | fix-certain        |      0 |   0 |    0 |     79 files changed, 1699 insertions(+), 1285 deletions(-) |
| pydantic           | fix-likely         |      0 |   0 |    0 |     79 files changed, 1699 insertions(+), 1285 deletions(-) |
| pydantic           | fix-unsafe         |      0 |   0 |    0 |     79 files changed, 1699 insertions(+), 1285 deletions(-) |
| pydantic           | infer-basedpyright |      0 |   0 |    0 |     79 files changed, 1932 insertions(+), 1500 deletions(-) |
| pydantic           | infer-pyrefly      |      0 |   0 |    0 |     79 files changed, 2021 insertions(+), 1461 deletions(-) |
| pydantic           | infer-trace        |      0 |   0 |    0 |     79 files changed, 1699 insertions(+), 1285 deletions(-) |
| pydantic           | infer-ty           |      3 |   3 |    0 |     79 files changed, 1876 insertions(+), 1445 deletions(-) |
| pydantic           | infer-union        |      3 |   3 |    0 |     79 files changed, 2031 insertions(+), 1527 deletions(-) |
| pandas             | released           |    259 |     |      |                                                             |
| pandas             | fix-certain        |    261 |   3 |    1 | 1078 files changed, 19366 insertions(+), 15962 deletions(-) |
| pandas             | fix-likely         |    261 |   3 |    1 | 1205 files changed, 44004 insertions(+), 39925 deletions(-) |
| pandas             | fix-unsafe         |    268 |  10 |    1 | 1209 files changed, 45202 insertions(+), 40937 deletions(-) |
| pandas             | infer-basedpyright |    290 |  32 |    1 | 1217 files changed, 50895 insertions(+), 46128 deletions(-) |
| pandas             | infer-pyrefly      |    292 |  34 |    1 | 1221 files changed, 53202 insertions(+), 48029 deletions(-) |
| pandas             | infer-trace        |    268 |  10 |    1 | 1213 files changed, 46724 insertions(+), 42335 deletions(-) |
| pandas             | infer-ty           |    274 |  16 |    1 | 1219 files changed, 50904 insertions(+), 46033 deletions(-) |
| pandas             | infer-union        |    308 |  50 |    1 | 1226 files changed, 55223 insertions(+), 49874 deletions(-) |
| structlog          | released           |      8 |     |      |                                                             |
| structlog          | fix-certain        |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | fix-likely         |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | fix-unsafe         |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | infer-basedpyright |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-pyrefly      |      8 |   0 |    0 |       16 files changed, 161 insertions(+), 118 deletions(-) |
| structlog          | infer-trace        |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | infer-ty           |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-union        |      8 |   0 |    0 |       16 files changed, 174 insertions(+), 130 deletions(-) |
| click              | released           |      0 |     |      |                                                             |
| click              | fix-certain        |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | fix-likely         |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | fix-unsafe         |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-basedpyright |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | infer-pyrefly      |      0 |   0 |    0 |       15 files changed, 468 insertions(+), 365 deletions(-) |
| click              | infer-trace        |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-ty           |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-union        |      0 |   0 |    0 |       15 files changed, 473 insertions(+), 369 deletions(-) |
| hypercorn          | released           |     12 |     |      |                                                             |
| hypercorn          | fix-certain        |     12 |   0 |    0 |       25 files changed, 212 insertions(+), 146 deletions(-) |
| hypercorn          | fix-likely         |     12 |   0 |    0 |       25 files changed, 212 insertions(+), 146 deletions(-) |
| hypercorn          | fix-unsafe         |     12 |   0 |    0 |       25 files changed, 212 insertions(+), 146 deletions(-) |
| hypercorn          | infer-basedpyright |     12 |   0 |    0 |       25 files changed, 244 insertions(+), 172 deletions(-) |
| hypercorn          | infer-pyrefly      |     14 |   2 |    0 |       26 files changed, 268 insertions(+), 174 deletions(-) |
| hypercorn          | infer-trace        |     12 |   0 |    0 |       25 files changed, 212 insertions(+), 146 deletions(-) |
| hypercorn          | infer-ty           |     14 |   2 |    0 |       25 files changed, 252 insertions(+), 173 deletions(-) |
| hypercorn          | infer-union        |     14 |   2 |    0 |       26 files changed, 273 insertions(+), 178 deletions(-) |
| starlette          | released           |      0 |     |      |                                                             |
| starlette          | fix-certain        |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | fix-likely         |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | fix-unsafe         |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-basedpyright |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-pyrefly      |      0 |   0 |    0 |       33 files changed, 536 insertions(+), 413 deletions(-) |
| starlette          | infer-trace        |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-ty           |      0 |   0 |    0 |       33 files changed, 534 insertions(+), 415 deletions(-) |
| starlette          | infer-union        |      0 |   0 |    0 |       33 files changed, 571 insertions(+), 439 deletions(-) |
| werkzeug           | released           |      0 |     |      |                                                             |
| werkzeug           | fix-certain        |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | fix-likely         |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | fix-unsafe         |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | infer-basedpyright |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | infer-pyrefly      |      0 |   0 |    0 |       45 files changed, 906 insertions(+), 595 deletions(-) |
| werkzeug           | infer-trace        |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | infer-ty           |      0 |   0 |    0 |       45 files changed, 849 insertions(+), 582 deletions(-) |
| werkzeug           | infer-union        |      0 |   0 |    0 |       45 files changed, 916 insertions(+), 604 deletions(-) |
| httpx              | released           |      0 |     |      |                                                             |
| httpx              | fix-certain        |      0 |   0 |    0 |       16 files changed, 325 insertions(+), 268 deletions(-) |
| httpx              | fix-likely         |      0 |   0 |    0 |       16 files changed, 325 insertions(+), 268 deletions(-) |
| httpx              | fix-unsafe         |      0 |   0 |    0 |       16 files changed, 325 insertions(+), 268 deletions(-) |
| httpx              | infer-basedpyright |      1 |   1 |    0 |       17 files changed, 418 insertions(+), 347 deletions(-) |
| httpx              | infer-pyrefly      |      1 |   1 |    0 |       17 files changed, 415 insertions(+), 325 deletions(-) |
| httpx              | infer-trace        |      0 |   0 |    0 |       16 files changed, 325 insertions(+), 268 deletions(-) |
| httpx              | infer-ty           |      1 |   1 |    0 |       17 files changed, 401 insertions(+), 322 deletions(-) |
| httpx              | infer-union        |      1 |   1 |    0 |       17 files changed, 451 insertions(+), 353 deletions(-) |
| uvicorn            | released           |      0 |     |      |                                                             |
| uvicorn            | fix-certain        |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | fix-likely         |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | fix-unsafe         |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | infer-basedpyright |      4 |   4 |    0 |       29 files changed, 405 insertions(+), 312 deletions(-) |
| uvicorn            | infer-pyrefly      |      0 |   0 |    0 |       29 files changed, 409 insertions(+), 305 deletions(-) |
| uvicorn            | infer-trace        |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | infer-ty           |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | infer-union        |      4 |   4 |    0 |       29 files changed, 420 insertions(+), 315 deletions(-) |
| mcp                | released           |      0 |     |      |                                                             |
| mcp                | fix-certain        |      0 |   0 |    0 |       80 files changed, 808 insertions(+), 540 deletions(-) |
| mcp                | fix-likely         |      0 |   0 |    0 |       80 files changed, 974 insertions(+), 693 deletions(-) |
| mcp                | fix-unsafe         |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-basedpyright |      1 |   1 |    0 |      84 files changed, 1290 insertions(+), 965 deletions(-) |
| mcp                | infer-pyrefly      |      1 |   1 |    0 |      85 files changed, 1350 insertions(+), 967 deletions(-) |
| mcp                | infer-trace        |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-ty           |      1 |   1 |    0 |      84 files changed, 1308 insertions(+), 936 deletions(-) |
| mcp                | infer-union        |      1 |   1 |    0 |      85 files changed, 1366 insertions(+), 979 deletions(-) |
| requests           | released           |      0 |     |      |                                                             |
| requests           | fix-certain        |      0 |   0 |    0 |        13 files changed, 119 insertions(+), 77 deletions(-) |
| requests           | fix-likely         |      0 |   0 |    0 |        13 files changed, 119 insertions(+), 77 deletions(-) |
| requests           | fix-unsafe         |      0 |   0 |    0 |        13 files changed, 119 insertions(+), 77 deletions(-) |
| requests           | infer-basedpyright |     17 |  17 |    0 |       13 files changed, 233 insertions(+), 176 deletions(-) |
| requests           | infer-pyrefly      |     10 |  10 |    0 |       13 files changed, 254 insertions(+), 174 deletions(-) |
| requests           | infer-trace        |      0 |   0 |    0 |        13 files changed, 119 insertions(+), 77 deletions(-) |
| requests           | infer-ty           |     10 |  10 |    0 |       13 files changed, 235 insertions(+), 162 deletions(-) |
| requests           | infer-union        |     17 |  17 |    0 |       13 files changed, 259 insertions(+), 179 deletions(-) |
| rich               | released           |      0 |     |      |                                                             |
| rich               | fix-certain        |      2 |   2 |    0 |      62 files changed, 1077 insertions(+), 680 deletions(-) |
| rich               | fix-likely         |      5 |   5 |    0 |      92 files changed, 1389 insertions(+), 971 deletions(-) |
| rich               | fix-unsafe         |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-basedpyright |      6 |   6 |    0 |     93 files changed, 1873 insertions(+), 1390 deletions(-) |
| rich               | infer-pyrefly      |      7 |   7 |    0 |     93 files changed, 1920 insertions(+), 1311 deletions(-) |
| rich               | infer-trace        |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-ty           |      7 |   7 |    0 |     93 files changed, 1830 insertions(+), 1284 deletions(-) |
| rich               | infer-union        |     10 |  10 |    0 |     93 files changed, 2021 insertions(+), 1403 deletions(-) |
| urllib3            | released           |      6 |     |      |                                                             |
| urllib3            | fix-certain        |      6 |   0 |    0 |       28 files changed, 265 insertions(+), 225 deletions(-) |
| urllib3            | fix-likely         |      6 |   0 |    0 |       28 files changed, 310 insertions(+), 249 deletions(-) |
| urllib3            | fix-unsafe         |      7 |   1 |    0 |       28 files changed, 348 insertions(+), 282 deletions(-) |
| urllib3            | infer-basedpyright |      9 |   3 |    0 |       29 files changed, 429 insertions(+), 350 deletions(-) |
| urllib3            | infer-pyrefly      |     19 |  13 |    0 |       29 files changed, 450 insertions(+), 351 deletions(-) |
| urllib3            | infer-trace        |      7 |   1 |    0 |       28 files changed, 348 insertions(+), 282 deletions(-) |
| urllib3            | infer-ty           |     12 |   6 |    0 |       29 files changed, 433 insertions(+), 346 deletions(-) |
| urllib3            | infer-union        |     14 |   8 |    0 |       29 files changed, 460 insertions(+), 360 deletions(-) |
| marshmallow        | released           |      0 |     |      |                                                             |
| marshmallow        | fix-certain        |      0 |   0 |    0 |         9 files changed, 103 insertions(+), 83 deletions(-) |
| marshmallow        | fix-likely         |      0 |   0 |    0 |         9 files changed, 103 insertions(+), 83 deletions(-) |
| marshmallow        | fix-unsafe         |      0 |   0 |    0 |         9 files changed, 103 insertions(+), 83 deletions(-) |
| marshmallow        | infer-basedpyright |      2 |   2 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | infer-pyrefly      |      0 |   0 |    0 |        9 files changed, 125 insertions(+), 104 deletions(-) |
| marshmallow        | infer-trace        |      0 |   0 |    0 |         9 files changed, 103 insertions(+), 83 deletions(-) |
| marshmallow        | infer-ty           |      0 |   0 |    0 |         9 files changed, 118 insertions(+), 98 deletions(-) |
| marshmallow        | infer-union        |      2 |   2 |    0 |        9 files changed, 126 insertions(+), 105 deletions(-) |
| strawberry-graphql | released           |     10 |     |      |                                                             |
| strawberry-graphql | fix-certain        |     10 |   0 |    0 |     153 files changed, 1002 insertions(+), 743 deletions(-) |
| strawberry-graphql | fix-likely         |     10 |   0 |    0 |     153 files changed, 1002 insertions(+), 743 deletions(-) |
| strawberry-graphql | fix-unsafe         |     10 |   0 |    0 |     153 files changed, 1002 insertions(+), 743 deletions(-) |
| strawberry-graphql | infer-basedpyright |     12 |   2 |    0 |     156 files changed, 1173 insertions(+), 884 deletions(-) |
| strawberry-graphql | infer-pyrefly      |     12 |   2 |    0 |     155 files changed, 1172 insertions(+), 878 deletions(-) |
| strawberry-graphql | infer-trace        |     10 |   0 |    0 |     153 files changed, 1002 insertions(+), 743 deletions(-) |
| strawberry-graphql | infer-ty           |     10 |   0 |    0 |     156 files changed, 1176 insertions(+), 882 deletions(-) |
| strawberry-graphql | infer-union        |     13 |   3 |    0 |     156 files changed, 1217 insertions(+), 909 deletions(-) |
| streamlink         | released           |      0 |     |      |                                                             |
| streamlink         | fix-certain        |      0 |   0 |    0 |    177 files changed, 1669 insertions(+), 1103 deletions(-) |
| streamlink         | fix-likely         |      0 |   0 |    0 |    177 files changed, 1669 insertions(+), 1103 deletions(-) |
| streamlink         | fix-unsafe         |      0 |   0 |    0 |    177 files changed, 1669 insertions(+), 1103 deletions(-) |
| streamlink         | infer-basedpyright |      0 |   0 |    0 |    190 files changed, 2063 insertions(+), 1431 deletions(-) |
| streamlink         | infer-pyrefly      |      0 |   0 |    0 |    179 files changed, 1986 insertions(+), 1307 deletions(-) |
| streamlink         | infer-trace        |      0 |   0 |    0 |    177 files changed, 1669 insertions(+), 1103 deletions(-) |
| streamlink         | infer-ty           |      0 |   0 |    0 |    178 files changed, 1950 insertions(+), 1285 deletions(-) |
| streamlink         | infer-union        |      0 |   0 |    0 |    190 files changed, 2166 insertions(+), 1457 deletions(-) |
| sphinx             | released           |      3 |     |      |                                                             |
| sphinx             | fix-certain        |      4 |   1 |    0 |    196 files changed, 3475 insertions(+), 2361 deletions(-) |
| sphinx             | fix-likely         |      4 |   1 |    0 |    198 files changed, 4018 insertions(+), 2792 deletions(-) |
| sphinx             | fix-unsafe         |      4 |   1 |    0 |    213 files changed, 4440 insertions(+), 3143 deletions(-) |
| sphinx             | infer-basedpyright |      4 |   1 |    0 |    216 files changed, 5230 insertions(+), 3851 deletions(-) |
| sphinx             | infer-pyrefly      |      5 |   2 |    0 |    217 files changed, 5468 insertions(+), 3903 deletions(-) |
| sphinx             | infer-trace        |      4 |   1 |    0 |    213 files changed, 4440 insertions(+), 3143 deletions(-) |
| sphinx             | infer-ty           |      4 |   1 |    0 |    217 files changed, 5341 insertions(+), 3869 deletions(-) |
| sphinx             | infer-union        |      4 |   1 |    0 |    217 files changed, 5520 insertions(+), 3950 deletions(-) |
| trio               | released           |      1 |     |      |                                                             |
| trio               | fix-certain        |      1 |   0 |    0 |    107 files changed, 1513 insertions(+), 1050 deletions(-) |
| trio               | fix-likely         |      1 |   0 |    0 |     107 files changed, 1441 insertions(+), 996 deletions(-) |
| trio               | fix-unsafe         |      1 |   0 |    0 |    107 files changed, 1513 insertions(+), 1050 deletions(-) |
| trio               | infer-basedpyright |      1 |   0 |    0 |    114 files changed, 1807 insertions(+), 1301 deletions(-) |
| trio               | infer-pyrefly      |      1 |   0 |    0 |    114 files changed, 2043 insertions(+), 1346 deletions(-) |
| trio               | infer-trace        |      1 |   0 |    0 |    107 files changed, 1513 insertions(+), 1050 deletions(-) |
| trio               | infer-ty           |      1 |   0 |    0 |    114 files changed, 1932 insertions(+), 1282 deletions(-) |
| trio               | infer-union        |      1 |   0 |    0 |    115 files changed, 2076 insertions(+), 1374 deletions(-) |
| langchain-core     | released           |      0 |     |      |                                                             |
| langchain-core     | fix-certain        |      1 |   1 |    0 |    147 files changed, 1787 insertions(+), 1335 deletions(-) |
| langchain-core     | fix-likely         |      1 |   1 |    0 |    150 files changed, 1994 insertions(+), 1503 deletions(-) |
| langchain-core     | fix-unsafe         |      1 |   1 |    0 |    150 files changed, 2108 insertions(+), 1594 deletions(-) |
| langchain-core     | infer-basedpyright |      2 |   2 |    0 |    152 files changed, 2371 insertions(+), 1824 deletions(-) |
| langchain-core     | infer-pyrefly      |      7 |   7 |    0 |    152 files changed, 2474 insertions(+), 1846 deletions(-) |
| langchain-core     | infer-trace        |      1 |   1 |    0 |    150 files changed, 2108 insertions(+), 1594 deletions(-) |
| langchain-core     | infer-ty           |      1 |   1 |    0 |    151 files changed, 2381 insertions(+), 1804 deletions(-) |
| langchain-core     | infer-union        |      7 |   7 |    0 |    152 files changed, 2514 insertions(+), 1873 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus             | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| ------------------ | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| standard library   | check                    |    54.7 |       131.3 |  2.4 |    3.69 |          3 |     4.36 | False |
| standard library   | fix-certain              |   152.9 |       361.8 |  2.4 |    5.06 |          3 |     5.82 | False |
| standard library   | fix-likely               |   182.7 |       449.8 |  2.5 |    6.98 |          3 |     8.57 | False |
| standard library   | fix-unsafe               |   155.7 |       420.3 |  2.7 |    6.93 |          3 |     7.89 | False |
| standard library   | infer-basedpyright       |   200.2 |       496.0 |  2.5 |    7.18 |          2 |    14.79 | False |
| standard library   | infer-ty                 |   198.6 |       504.4 |  2.5 |    7.62 |          1 |      5.2 | False |
| standard library   | infer-pyrefly            |   183.1 |       488.6 |  2.7 |     7.6 |          2 |    12.39 | False |
| standard library   | census                   |    34.6 |        32.4 |  0.9 |    0.48 |          3 |     4.36 | False |
| standard library   | coverage                 |    12.7 |        43.8 |  3.4 |    1.48 |          4 |     0.92 | False |
| standard library   | timing                   |    99.6 |       147.3 |  1.5 |    3.69 |          2 |      4.3 | False |
| django             | check                    |    12.3 |        27.6 |  2.2 |    1.08 |          2 |     1.09 | False |
| django             | fix-certain              |    34.1 |        68.8 |  2.0 |     1.4 |          2 |      1.4 | False |
| django             | fix-likely               |    32.5 |        78.8 |  2.4 |    1.79 |          2 |     1.84 | False |
| django             | fix-unsafe               |    32.2 |        78.5 |  2.4 |    1.69 |          3 |     1.77 | False |
| django             | infer-basedpyright       |    53.7 |       103.5 |  1.9 |    1.92 |          1 |     1.76 | False |
| django             | infer-ty                 |    52.1 |        97.7 |  1.9 |    1.87 |          1 |     2.16 | False |
| django             | infer-pyrefly            |    51.7 |       106.0 |  2.1 |    1.93 |          2 |     4.85 | False |
| django             | census                   |     4.8 |         4.1 |  0.9 |     0.1 |          2 |     1.09 | False |
| django             | coverage                 |     2.2 |         6.4 |  2.9 |    0.36 |          3 |     0.41 | False |
| django             | timing                   |    21.8 |        30.9 |  1.4 |    1.08 |          2 |     1.09 | False |
| django             | traced                   |    98.8 |       592.8 |  6.0 |    6.93 |          8 |     8.89 | False |
| django             | tests-released           |    59.1 |       462.4 |  7.8 |    4.83 |          8 |     7.01 | False |
| django             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.09 | False |
| django             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     4.13 | False |
| django             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          8 |      5.5 | False |
| django             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.04 |          8 |     7.52 | False |
| django             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.86 | False |
| django             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     4.22 | False |
| django             | tests-infer-trace        |     0.2 |         0.2 |  1.0 |    0.04 |          8 |     4.52 | False |
| django             | infer-union              |   146.4 |       431.8 |  2.9 |    5.66 |          1 |     2.21 | False |
| django             | tests-infer-union        |    68.9 |       446.9 |  6.5 |    4.54 |          8 |     5.48 | False |
| django             | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          1 |     0.15 | False |
| sqlalchemy         | check                    |    13.0 |        22.5 |  1.7 |    0.89 |          2 |     1.01 | False |
| sqlalchemy         | fix-certain              |    27.6 |        56.4 |  2.0 |    1.02 |          2 |     1.17 | False |
| sqlalchemy         | fix-likely               |    36.9 |        75.6 |  2.0 |    1.33 |          3 |     1.54 | False |
| sqlalchemy         | fix-unsafe               |    41.9 |        73.0 |  1.7 |    1.24 |          2 |     1.42 | False |
| sqlalchemy         | infer-basedpyright       |    55.7 |        88.0 |  1.6 |    1.36 |          1 |     2.74 | False |
| sqlalchemy         | infer-ty                 |    55.9 |        87.3 |  1.6 |    1.36 |          2 |     3.71 | False |
| sqlalchemy         | infer-pyrefly            |    53.7 |        86.8 |  1.6 |    1.36 |          1 |     2.09 | False |
| sqlalchemy         | census                   |     7.2 |         4.6 |  0.6 |    0.09 |          2 |     1.01 | False |
| sqlalchemy         | coverage                 |     3.6 |         7.8 |  2.2 |    0.41 |          2 |     0.44 | False |
| sqlalchemy         | timing                   |    22.0 |        31.2 |  1.4 |    0.89 |          2 |     1.01 | False |
| sqlalchemy         | traced                   |   131.5 |      1167.3 |  8.9 |    6.37 |          9 |     8.06 | False |
| sqlalchemy         | tests-released           |   127.7 |       914.7 |  7.2 |     5.2 |          8 |     7.06 | False |
| sqlalchemy         | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     8.11 | False |
| sqlalchemy         | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          9 |     7.86 | False |
| sqlalchemy         | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |         12 |     7.26 | False |
| sqlalchemy         | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |         10 |     7.34 | False |
| sqlalchemy         | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |         13 |     7.24 | False |
| sqlalchemy         | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |         14 |     7.25 | False |
| sqlalchemy         | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |         11 |      7.4 | False |
| sqlalchemy         | infer-union              |   103.5 |       318.9 |  3.1 |    6.12 |          4 |     7.17 | False |
| sqlalchemy         | tests-infer-union        |    98.9 |       691.2 |  7.0 |    4.24 |          8 |     5.24 | False |
| sqlalchemy         | tests                    |     1.8 |         1.6 |  0.9 |    0.17 |          1 |     0.15 | False |
| sqlalchemy         | types-released           |     4.0 |         3.8 |  0.9 |    0.32 |          1 |     0.41 | False |
| sqlalchemy         | types-fix-certain        |     4.1 |         4.1 |  1.0 |    0.33 |          1 |     0.41 | False |
| sqlalchemy         | types-fix-likely         |     4.8 |         4.7 |  1.0 |    0.33 |          1 |     0.39 | False |
| sqlalchemy         | types-fix-unsafe         |     5.3 |         4.9 |  0.9 |    0.32 |          1 |     0.37 | False |
| sqlalchemy         | types-infer-basedpyright |     4.5 |         4.5 |  1.0 |    0.33 |          1 |     0.39 | False |
| sqlalchemy         | types-infer-ty           |     4.7 |         4.7 |  1.0 |    0.32 |          1 |     0.39 | False |
| sqlalchemy         | types-infer-pyrefly      |     4.5 |         4.4 |  1.0 |    0.33 |          1 |     0.44 | False |
| sqlalchemy         | types-infer-trace        |     5.0 |         4.9 |  1.0 |    0.32 |          1 |     0.41 | False |
| sqlalchemy         | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pydantic           | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.37 | False |
| pydantic           | fix-certain              |    10.0 |        14.1 |  1.4 |    0.43 |          2 |     0.59 | False |
| pydantic           | fix-likely               |    10.4 |        17.8 |  1.7 |    0.51 |          3 |     0.59 | False |
| pydantic           | fix-unsafe               |     8.2 |        16.3 |  2.0 |    0.45 |          3 |     0.52 | False |
| pydantic           | infer-basedpyright       |    11.4 |        20.3 |  1.8 |    0.52 |          1 |     1.56 | False |
| pydantic           | infer-ty                 |     8.5 |        17.6 |  2.1 |    0.46 |          1 |     0.74 | False |
| pydantic           | infer-pyrefly            |    14.4 |        20.8 |  1.4 |    0.51 |          2 |     2.35 | False |
| pydantic           | census                   |     3.4 |         5.8 |  1.7 |    0.32 |          2 |     0.37 | False |
| pydantic           | coverage                 |     1.5 |         2.4 |  1.6 |    0.23 |          1 |     0.26 | False |
| pydantic           | timing                   |     4.9 |         7.4 |  1.5 |    0.32 |          2 |     0.37 | False |
| pydantic           | traced                   |    61.7 |        53.1 |  0.9 |    0.47 |          1 |     0.55 | False |
| pydantic           | tests-released           |    69.1 |        44.1 |  0.6 |    0.29 |          1 |      0.4 | False |
| pydantic           | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.44 | False |
| pydantic           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.35 | False |
| pydantic           | infer-union              |     7.6 |        17.7 |  2.3 |    0.47 |          1 |      1.0 | False |
| pydantic           | tests-infer-union        |    37.2 |        35.2 |  0.9 |    0.28 |          1 |     0.44 | False |
| pydantic           | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          1 |      0.2 | False |
| pydantic           | types-released           |     7.2 |        10.9 |  1.5 |    0.53 |          2 |     0.66 | False |
| pydantic           | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.69 | False |
| pydantic           | types-fix-likely         |     0.5 |         0.1 |  0.2 |    0.04 |          2 |     0.69 | False |
| pydantic           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.67 | False |
| pydantic           | types-infer-basedpyright |     9.1 |        13.1 |  1.4 |    0.55 |          2 |     0.69 | False |
| pydantic           | types-infer-ty           |     8.4 |        12.3 |  1.5 |    0.55 |          2 |     0.66 | False |
| pydantic           | types-infer-pyrefly      |     9.2 |        14.1 |  1.5 |    0.54 |          2 |     0.66 | False |
| pydantic           | types-infer-trace        |     7.8 |        12.3 |  1.6 |    0.54 |          1 |     0.66 | False |
| pydantic           | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pandas             | check                    |    17.0 |         1.2 |  0.1 |    0.21 |          3 |     4.07 | False |
| pandas             | fix-certain              |   116.5 |       337.9 |  2.9 |    4.48 |          4 |     4.81 | False |
| pandas             | fix-likely               |   174.4 |       529.6 |  3.0 |    7.09 |          3 |      8.2 | False |
| pandas             | fix-unsafe               |   259.4 |       654.3 |  2.5 |     7.0 |          3 |     8.05 | False |
| pandas             | infer-basedpyright       |   283.0 |       727.4 |  2.6 |    7.22 |          2 |    17.01 | False |
| pandas             | infer-ty                 |   269.2 |       697.0 |  2.6 |    7.23 |          1 |     4.65 | False |
| pandas             | infer-pyrefly            |   227.7 |       774.3 |  3.4 |    12.8 |          2 |    12.82 | False |
| pandas             | census                   |    67.3 |       163.7 |  2.4 |    3.81 |          3 |     4.07 | False |
| pandas             | coverage                 |     7.0 |        23.0 |  3.3 |    0.86 |          3 |     0.97 | False |
| pandas             | timing                   |   109.2 |       169.3 |  1.6 |    3.79 |          2 |     4.07 | False |
| pandas             | traced                   |   356.4 |      1594.8 |  4.5 |   15.73 |          6 |    19.92 | False |
| pandas             | tests-released           |   111.0 |       673.0 |  6.1 |   11.49 |          9 |    14.08 | False |
| pandas             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    17.44 | False |
| pandas             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     17.4 | False |
| pandas             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |    17.29 | False |
| pandas             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.48 | False |
| pandas             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |    14.48 | False |
| pandas             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          8 |    14.48 | False |
| pandas             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.48 | False |
| pandas             | infer-union              |   439.1 |      1509.2 |  3.4 |   12.74 |          4 |     18.2 | False |
| pandas             | tests-infer-union        |   112.7 |       754.7 |  6.7 |   13.38 |          8 |    16.99 | False |
| pandas             | tests                    |     2.8 |         2.7 |  1.0 |    0.17 |          1 |     0.18 | False |
| pandas             | types-released           |    41.0 |        67.4 |  1.6 |    2.17 |          2 |     2.69 | False |
| pandas             | types-fix-certain        |    51.0 |        81.6 |  1.6 |    2.27 |          2 |     3.02 | False |
| pandas             | types-fix-likely         |    60.1 |        89.0 |  1.5 |    2.16 |          2 |     2.85 | False |
| pandas             | types-fix-unsafe         |    56.4 |        88.3 |  1.6 |     2.3 |          2 |     2.84 | False |
| pandas             | types-infer-basedpyright |    39.5 |        62.3 |  1.6 |    2.26 |          2 |     2.85 | False |
| pandas             | types-infer-ty           |    61.1 |        91.8 |  1.5 |    2.43 |          2 |     2.82 | False |
| pandas             | types-infer-pyrefly      |    64.5 |        94.9 |  1.5 |    2.19 |          2 |     2.85 | False |
| pandas             | types-infer-trace        |    35.2 |        56.3 |  1.6 |    2.33 |          2 |     2.87 | False |
| pandas             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| twisted            | check                    |     7.8 |        18.1 |  2.3 |    0.83 |          3 |     0.97 | False |
| twisted            | fix-certain              |    17.7 |        45.4 |  2.6 |    0.97 |          3 |     1.12 | False |
| twisted            | fix-likely               |    23.7 |        61.6 |  2.6 |     1.3 |          3 |     1.59 | False |
| twisted            | fix-unsafe               |    22.0 |        58.9 |  2.7 |    1.24 |          3 |     1.46 | False |
| twisted            | infer-basedpyright       |    31.5 |        75.2 |  2.4 |     1.5 |          2 |      5.0 | False |
| twisted            | infer-ty                 |    28.6 |        69.3 |  2.4 |    1.36 |          1 |     1.79 | False |
| twisted            | infer-pyrefly            |    29.6 |        70.2 |  2.4 |    1.38 |          2 |     4.24 | False |
| twisted            | census                   |     4.7 |         3.8 |  0.8 |    0.11 |          3 |     0.97 | False |
| twisted            | coverage                 |     2.9 |         6.9 |  2.4 |    0.39 |          2 |     0.45 | False |
| twisted            | timing                   |    14.6 |        21.8 |  1.5 |    0.83 |          2 |     0.97 | False |
| pip                | check                    |     7.0 |        13.4 |  1.9 |    0.66 |          3 |     0.67 | False |
| pip                | fix-certain              |    16.9 |        34.7 |  2.1 |     0.8 |          2 |     0.89 | False |
| pip                | fix-likely               |    16.4 |        40.9 |  2.5 |    1.01 |          3 |     1.12 | False |
| pip                | fix-unsafe               |    18.0 |        39.8 |  2.2 |    0.96 |          2 |     1.05 | False |
| pip                | infer-basedpyright       |    34.5 |        69.2 |  2.0 |    1.09 |          2 |     3.19 | False |
| pip                | infer-ty                 |    23.0 |        52.2 |  2.3 |    1.04 |          2 |     3.27 | False |
| pip                | infer-pyrefly            |    21.4 |        49.3 |  2.3 |    1.05 |          2 |     2.55 | False |
| pip                | census                   |     2.6 |         2.4 |  0.9 |     0.1 |          3 |     0.67 | False |
| pip                | coverage                 |     2.0 |         4.7 |  2.4 |    0.35 |          3 |     0.37 | False |
| pip                | timing                   |    10.7 |        15.1 |  1.4 |    0.66 |          2 |     0.69 | False |
| structlog          | check                    |     1.2 |         1.1 |  0.9 |    0.17 |          1 |      0.2 | False |
| structlog          | fix-certain              |     2.4 |         3.0 |  1.2 |    0.26 |          2 |     0.31 | False |
| structlog          | fix-likely               |     3.0 |         3.5 |  1.2 |    0.26 |          2 |     0.31 | False |
| structlog          | fix-unsafe               |     1.8 |         3.1 |  1.7 |    0.26 |          2 |     0.31 | False |
| structlog          | infer-basedpyright       |     4.1 |         4.1 |  1.0 |    0.24 |          1 |     0.37 | False |
| structlog          | infer-ty                 |     3.8 |         3.8 |  1.0 |    0.27 |          1 |     0.25 | False |
| structlog          | infer-pyrefly            |     2.2 |         3.3 |  1.5 |    0.27 |          1 |     0.54 | False |
| structlog          | census                   |     0.6 |         0.3 |  0.5 |    0.04 |          1 |      0.2 | False |
| structlog          | coverage                 |     0.6 |         0.7 |  1.2 |    0.15 |          1 |     0.19 | False |
| structlog          | timing                   |     1.4 |         1.4 |  1.0 |    0.18 |          1 |      0.2 | False |
| structlog          | traced                   |     4.2 |         5.3 |  1.3 |    0.26 |          1 |     0.35 | False |
| structlog          | tests-released           |     3.6 |         2.0 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog          | tests-fix-certain        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-fix-unsafe         |     0.3 |         0.2 |  0.7 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-basedpyright |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-ty           |     0.9 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.09 | False |
| structlog          | infer-union              |     3.0 |         4.4 |  1.5 |    0.26 |          1 |     0.65 | False |
| structlog          | tests-infer-union        |     2.4 |         1.7 |  0.7 |    0.07 |          1 |      0.1 | False |
| structlog          | tests                    |     3.5 |         3.3 |  0.9 |    0.17 |          1 |     0.15 | False |
| structlog          | types-released           |     0.5 |         0.3 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog          | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog          | types-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog          | types-infer-basedpyright |     0.6 |         0.3 |  0.5 |    0.08 |          1 |      0.1 | False |
| structlog          | types-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types-infer-pyrefly      |     0.8 |         0.3 |  0.4 |    0.08 |          1 |      0.1 | False |
| structlog          | types-infer-trace        |     0.5 |         0.3 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog          | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| attrs              | check                    |     1.3 |         1.1 |  0.8 |    0.17 |          1 |     0.19 | False |
| attrs              | fix-certain              |     2.8 |         2.8 |  1.0 |    0.26 |          1 |     0.32 | False |
| attrs              | fix-likely               |     2.6 |         3.0 |  1.2 |    0.28 |          2 |     0.32 | False |
| attrs              | fix-unsafe               |     2.8 |         2.9 |  1.0 |    0.28 |          2 |     0.31 | False |
| attrs              | infer-basedpyright       |     3.6 |         3.7 |  1.0 |    0.25 |          1 |     0.36 | False |
| attrs              | infer-ty                 |     3.6 |         3.6 |  1.0 |    0.27 |          1 |     0.34 | False |
| attrs              | infer-pyrefly            |     4.2 |         3.6 |  0.9 |    0.29 |          1 |     0.27 | False |
| attrs              | census                   |     0.4 |         0.3 |  0.7 |    0.04 |          1 |     0.19 | False |
| attrs              | coverage                 |     0.8 |         0.7 |  0.9 |    0.16 |          1 |     0.17 | False |
| attrs              | timing                   |     1.4 |         1.3 |  0.9 |    0.17 |          1 |     0.19 | False |
| attrs              | traced                   |    11.4 |        28.4 |  2.5 |    0.74 |          5 |     0.94 | False |
| attrs              | tests-released           |     2.8 |        13.6 |  4.9 |     0.6 |          6 |     0.77 | False |
| attrs              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.74 | False |
| attrs              | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.74 | False |
| attrs              | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.74 | False |
| attrs              | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.74 | False |
| attrs              | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| attrs              | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     0.75 | False |
| attrs              | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.72 | False |
| attrs              | infer-union              |     3.8 |         3.6 |  0.9 |    0.27 |          2 |     0.67 | False |
| attrs              | tests-infer-union        |     3.4 |        13.9 |  4.1 |    0.58 |          7 |     0.74 | False |
| attrs              | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          2 |     0.15 | False |
| click              | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| click              | fix-certain              |     2.8 |         4.0 |  1.4 |    0.32 |          2 |     0.37 | False |
| click              | fix-likely               |     3.2 |         4.7 |  1.5 |     0.3 |          2 |     0.37 | False |
| click              | fix-unsafe               |     3.2 |         4.7 |  1.5 |    0.32 |          1 |     0.39 | False |
| click              | infer-basedpyright       |     5.4 |         5.9 |  1.1 |    0.24 |          1 |     0.42 | False |
| click              | infer-ty                 |     4.4 |         5.2 |  1.2 |    0.32 |          1 |     0.27 | False |
| click              | infer-pyrefly            |     3.8 |         5.1 |  1.3 |    0.32 |          1 |     0.25 | False |
| click              | census                   |     1.4 |         1.6 |  1.1 |    0.18 |          1 |     0.22 | False |
| click              | coverage                 |     0.9 |         1.0 |  1.1 |    0.17 |          1 |      0.2 | False |
| click              | timing                   |     1.6 |         1.9 |  1.2 |    0.19 |          1 |     0.22 | False |
| click              | traced                   |     7.2 |         9.0 |  1.2 |    0.32 |          1 |     0.36 | False |
| click              | tests-released           |     8.6 |         6.2 |  0.7 |    0.17 |          1 |     0.21 | False |
| click              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.21 | False |
| click              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-pyrefly      |     0.2 |         0.2 |  1.0 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | infer-union              |     3.4 |         5.5 |  1.6 |    0.27 |          1 |     0.37 | False |
| click              | tests-infer-union        |     5.7 |         5.4 |  0.9 |    0.17 |          1 |     0.21 | False |
| click              | tests                    |     3.0 |         2.7 |  0.9 |    0.17 |          1 |     0.15 | False |
| click              | types-released           |     1.3 |         0.5 |  0.4 |     0.1 |          1 |     0.14 | False |
| click              | types-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.14 | False |
| click              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| click              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click              | types-infer-basedpyright |     0.8 |         0.5 |  0.6 |     0.1 |          1 |     0.15 | False |
| click              | types-infer-ty           |     1.2 |         0.5 |  0.4 |     0.1 |          1 |     0.12 | False |
| click              | types-infer-pyrefly      |     1.0 |         0.6 |  0.6 |     0.1 |          1 |     0.12 | False |
| click              | types-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.16 | False |
| click              | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| hypercorn          | check                    |     1.2 |         1.3 |  1.1 |    0.19 |          1 |     0.24 | False |
| hypercorn          | fix-certain              |     2.8 |         3.5 |  1.2 |    0.27 |          2 |     0.31 | False |
| hypercorn          | fix-likely               |     2.2 |         3.7 |  1.7 |    0.27 |          2 |     0.31 | False |
| hypercorn          | fix-unsafe               |     2.6 |         3.9 |  1.5 |    0.27 |          2 |     0.32 | False |
| hypercorn          | infer-basedpyright       |     4.1 |         4.7 |  1.1 |    0.25 |          1 |     0.55 | False |
| hypercorn          | infer-ty                 |     3.4 |         4.3 |  1.3 |    0.27 |          1 |     0.38 | False |
| hypercorn          | infer-pyrefly            |     3.6 |         4.4 |  1.2 |    0.27 |          2 |     0.76 | False |
| hypercorn          | census                   |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     0.24 | False |
| hypercorn          | coverage                 |     1.3 |         0.8 |  0.6 |    0.16 |          1 |     0.19 | False |
| hypercorn          | timing                   |     1.0 |         1.3 |  1.3 |    0.19 |          2 |     0.22 | False |
| hypercorn          | traced                   |    12.2 |         6.0 |  0.5 |    0.27 |          1 |     0.34 | False |
| hypercorn          | tests-released           |     9.2 |         1.6 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-ty           |     1.1 |         0.2 |  0.2 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-trace        |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.11 | False |
| hypercorn          | infer-union              |     2.6 |         4.6 |  1.8 |    0.26 |          1 |     0.49 | False |
| hypercorn          | tests-infer-union        |     7.4 |         1.5 |  0.2 |    0.09 |          1 |     0.12 | False |
| hypercorn          | tests                    |     3.2 |         2.9 |  0.9 |    0.17 |          1 |     0.15 | False |
| hypercorn          | types-released           |     0.7 |         0.6 |  0.9 |    0.11 |          1 |     0.15 | False |
| hypercorn          | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| hypercorn          | types-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.15 | False |
| hypercorn          | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn          | types-infer-basedpyright |     0.5 |         0.4 |  0.8 |     0.1 |          1 |     0.14 | False |
| hypercorn          | types-infer-ty           |     0.7 |         0.6 |  0.9 |    0.11 |          1 |     0.12 | False |
| hypercorn          | types-infer-pyrefly      |     1.1 |         0.6 |  0.5 |    0.11 |          1 |     0.12 | False |
| hypercorn          | types-infer-trace        |     0.7 |         0.4 |  0.6 |     0.1 |          1 |     0.15 | False |
| hypercorn          | types                    |     0.5 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| starlette          | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| starlette          | fix-certain              |     2.6 |         4.0 |  1.5 |    0.28 |          2 |     0.32 | False |
| starlette          | fix-likely               |     5.4 |         5.3 |  1.0 |    0.28 |          2 |     0.36 | False |
| starlette          | fix-unsafe               |     3.4 |         4.7 |  1.4 |    0.28 |          2 |     0.37 | False |
| starlette          | infer-basedpyright       |     4.2 |         5.8 |  1.4 |    0.25 |          1 |     0.56 | False |
| starlette          | infer-ty                 |     3.8 |         5.4 |  1.4 |    0.28 |          1 |     0.24 | False |
| starlette          | infer-pyrefly            |     3.0 |         5.0 |  1.7 |    0.28 |          1 |     0.39 | False |
| starlette          | census                   |     1.2 |         1.7 |  1.4 |     0.2 |          1 |     0.22 | False |
| starlette          | coverage                 |     1.4 |         1.1 |  0.8 |    0.16 |          2 |     0.19 | False |
| starlette          | timing                   |     1.9 |         2.1 |  1.1 |     0.2 |          2 |     0.24 | False |
| starlette          | traced                   |     9.4 |        10.0 |  1.1 |    0.28 |          1 |     0.35 | False |
| starlette          | tests-released           |    19.9 |         7.6 |  0.4 |    0.22 |          1 |     0.29 | False |
| starlette          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.27 | False |
| starlette          | infer-union              |     2.8 |         5.3 |  1.9 |    0.27 |          1 |      0.5 | False |
| starlette          | tests-infer-union        |     9.2 |         6.2 |  0.7 |    0.22 |          1 |     0.29 | False |
| starlette          | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.15 | False |
| starlette          | types-released           |     1.2 |         1.0 |  0.8 |    0.13 |          1 |     0.17 | False |
| starlette          | types-fix-certain        |     0.7 |         0.1 |  0.1 |    0.03 |          1 |     0.17 | False |
| starlette          | types-fix-likely         |     0.3 |         0.1 |  0.3 |    0.03 |          1 |     0.17 | False |
| starlette          | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| starlette          | types-infer-basedpyright |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.15 | False |
| starlette          | types-infer-ty           |     1.2 |         1.1 |  0.9 |    0.13 |          1 |     0.16 | False |
| starlette          | types-infer-pyrefly      |     1.2 |         1.0 |  0.8 |    0.13 |          1 |     0.16 | False |
| starlette          | types-infer-trace        |     0.3 |         0.1 |  0.3 |    0.03 |          1 |     0.17 | False |
| starlette          | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| werkzeug           | check                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.26 | False |
| werkzeug           | fix-certain              |     5.6 |         7.0 |  1.2 |     0.3 |          3 |     0.41 | False |
| werkzeug           | fix-likely               |     5.6 |         8.0 |  1.4 |    0.32 |          2 |     0.41 | False |
| werkzeug           | fix-unsafe               |     4.4 |         7.5 |  1.7 |    0.32 |          2 |     0.44 | False |
| werkzeug           | infer-basedpyright       |     6.4 |         9.1 |  1.4 |    0.27 |          1 |     0.74 | False |
| werkzeug           | infer-ty                 |     6.3 |         8.8 |  1.4 |    0.33 |          1 |     0.46 | False |
| werkzeug           | infer-pyrefly            |     5.4 |         8.5 |  1.6 |    0.32 |          1 |     0.46 | False |
| werkzeug           | census                   |     2.0 |         2.7 |  1.4 |    0.21 |          1 |     0.26 | False |
| werkzeug           | coverage                 |     1.4 |         1.4 |  1.0 |    0.18 |          1 |     0.21 | False |
| werkzeug           | timing                   |     2.4 |         3.2 |  1.3 |    0.22 |          2 |     0.25 | False |
| werkzeug           | traced                   |    18.0 |        14.0 |  0.8 |    0.32 |          1 |     0.39 | False |
| werkzeug           | tests-released           |    11.0 |         7.2 |  0.7 |    0.17 |          1 |     0.21 | False |
| werkzeug           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | infer-union              |     4.0 |         8.8 |  2.2 |     0.3 |          1 |     0.69 | False |
| werkzeug           | tests-infer-union        |    11.0 |         6.0 |  0.5 |    0.17 |          1 |     0.21 | False |
| werkzeug           | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          1 |     0.15 | False |
| werkzeug           | types-released           |     0.6 |         0.6 |  1.0 |     0.1 |          1 |     0.14 | False |
| werkzeug           | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-infer-basedpyright |     0.9 |         0.6 |  0.7 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-infer-ty           |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| werkzeug           | types-infer-pyrefly      |     0.7 |         0.6 |  0.9 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| mkdocs             | check                    |     0.8 |         0.2 |  0.2 |    0.04 |          2 |     0.36 | False |
| mkdocs             | fix-certain              |     5.0 |         7.8 |  1.6 |    0.35 |          3 |     0.45 | False |
| mkdocs             | fix-likely               |     7.2 |        10.1 |  1.4 |    0.38 |          2 |     0.46 | False |
| mkdocs             | fix-unsafe               |     8.6 |        10.1 |  1.2 |    0.35 |          2 |     0.47 | False |
| mkdocs             | infer-basedpyright       |    10.4 |        11.5 |  1.1 |    0.36 |          1 |     0.86 | False |
| mkdocs             | infer-ty                 |     7.0 |        10.5 |  1.5 |    0.38 |          1 |     0.54 | False |
| mkdocs             | infer-pyrefly            |     6.8 |        10.5 |  1.5 |    0.35 |          1 |     0.61 | False |
| mkdocs             | census                   |     2.4 |         3.4 |  1.4 |    0.29 |          2 |     0.36 | False |
| mkdocs             | coverage                 |     1.4 |         1.6 |  1.1 |     0.2 |          2 |     0.22 | False |
| mkdocs             | timing                   |     3.4 |         4.3 |  1.3 |    0.29 |          2 |     0.31 | False |
| mkdocs             | traced                   |    13.6 |         9.8 |  0.7 |    0.36 |          1 |     0.46 | False |
| mkdocs             | tests-released           |    11.2 |         2.7 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-fix-unsafe         |     1.0 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-trace        |     0.9 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| mkdocs             | infer-union              |    11.8 |        12.8 |  1.1 |    0.36 |          1 |     0.49 | False |
| mkdocs             | tests-infer-union        |    10.2 |         2.4 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs             | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.15 | False |
| httpx              | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| httpx              | fix-certain              |     2.3 |         3.6 |  1.6 |    0.27 |          2 |     0.32 | False |
| httpx              | fix-likely               |     2.8 |         4.4 |  1.6 |    0.27 |          2 |     0.32 | False |
| httpx              | fix-unsafe               |     4.0 |         4.4 |  1.1 |    0.27 |          1 |     0.36 | False |
| httpx              | infer-basedpyright       |     3.7 |         5.0 |  1.4 |    0.25 |          1 |     0.46 | False |
| httpx              | infer-ty                 |     4.2 |         5.0 |  1.2 |    0.28 |          1 |     0.46 | False |
| httpx              | infer-pyrefly            |     3.6 |         4.8 |  1.3 |    0.27 |          1 |     0.39 | False |
| httpx              | census                   |     1.8 |         1.7 |  0.9 |    0.19 |          1 |     0.22 | False |
| httpx              | coverage                 |     1.3 |         0.9 |  0.7 |    0.16 |          1 |     0.19 | False |
| httpx              | timing                   |     1.6 |         1.9 |  1.2 |    0.19 |          2 |     0.22 | False |
| httpx              | traced                   |     7.6 |         8.2 |  1.1 |    0.27 |          1 |     0.39 | False |
| httpx              | tests-released           |    11.0 |         6.4 |  0.6 |    0.23 |          1 |     0.27 | False |
| httpx              | tests-fix-certain        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-infer-basedpyright |     0.9 |         0.2 |  0.2 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.27 | False |
| httpx              | tests-infer-trace        |     1.0 |         0.2 |  0.2 |    0.03 |          1 |     0.26 | False |
| httpx              | infer-union              |     2.8 |         4.8 |  1.7 |    0.27 |          1 |     0.79 | False |
| httpx              | tests-infer-union        |     5.6 |         4.5 |  0.8 |    0.21 |          1 |     0.27 | False |
| httpx              | tests                    |     3.7 |         3.4 |  0.9 |    0.17 |          1 |     0.15 | False |
| httpx              | types-released           |     4.0 |         3.9 |  1.0 |     0.2 |          1 |      0.3 | False |
| httpx              | types-fix-certain        |     0.7 |         0.1 |  0.1 |    0.03 |          1 |      0.3 | False |
| httpx              | types-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.3 | False |
| httpx              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| httpx              | types-infer-basedpyright |     4.8 |         4.4 |  0.9 |     0.2 |          1 |      0.3 | False |
| httpx              | types-infer-ty           |     4.1 |         4.0 |  1.0 |     0.2 |          1 |     0.29 | False |
| httpx              | types-infer-pyrefly      |     4.8 |         4.1 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx              | types-infer-trace        |     4.8 |         4.4 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx              | types                    |     1.0 |         0.1 |  0.1 |    0.03 |          1 |     0.04 | False |
| black              | check                    |     1.2 |         1.8 |  1.5 |     0.2 |          1 |     0.26 | False |
| black              | fix-certain              |     2.4 |         5.1 |  2.1 |    0.31 |          2 |     0.37 | False |
| black              | fix-likely               |     4.0 |         6.3 |  1.6 |    0.31 |          2 |      0.4 | False |
| black              | fix-unsafe               |     2.8 |         5.8 |  2.1 |    0.31 |          3 |     0.37 | False |
| black              | infer-basedpyright       |     4.0 |         7.0 |  1.8 |    0.25 |          1 |     0.47 | False |
| black              | infer-ty                 |     3.4 |         6.6 |  1.9 |    0.32 |          1 |     0.21 | False |
| black              | infer-pyrefly            |     4.1 |         6.4 |  1.6 |    0.31 |          1 |     0.22 | False |
| black              | census                   |     0.6 |         0.4 |  0.7 |    0.04 |          1 |     0.26 | False |
| black              | coverage                 |     1.0 |         1.2 |  1.2 |    0.18 |          2 |     0.21 | False |
| black              | timing                   |     1.6 |         2.1 |  1.3 |     0.2 |          2 |     0.24 | False |
| black              | traced                   |     9.2 |        53.8 |  5.8 |     0.9 |          8 |     1.12 | False |
| black              | tests-released           |     6.2 |        37.8 |  6.1 |     0.8 |          8 |     0.94 | False |
| black              | tests-fix-certain        |     8.0 |        45.3 |  5.7 |    0.79 |          8 |     0.95 | False |
| black              | tests-fix-likely         |     7.6 |        46.3 |  6.1 |    0.76 |          8 |     0.94 | False |
| black              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     0.97 | False |
| black              | tests-infer-basedpyright |     5.4 |        35.6 |  6.6 |    0.78 |          8 |     0.99 | False |
| black              | tests-infer-ty           |     5.0 |        35.5 |  7.1 |    0.75 |          8 |     0.97 | False |
| black              | tests-infer-pyrefly      |     8.2 |        46.1 |  5.6 |    0.77 |          8 |     0.95 | False |
| black              | tests-infer-trace        |     4.8 |        32.4 |  6.8 |    0.77 |          8 |     0.95 | False |
| black              | infer-union              |     5.4 |         8.7 |  1.6 |    0.28 |          3 |     0.84 | False |
| black              | tests-infer-union        |     5.6 |        38.7 |  6.9 |    0.78 |          8 |     0.92 | False |
| black              | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          2 |     0.15 | False |
| fastapi            | check                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.27 | False |
| fastapi            | fix-certain              |     5.2 |         6.6 |  1.3 |    0.37 |          2 |     0.44 | False |
| fastapi            | fix-likely               |     7.6 |         8.6 |  1.1 |    0.44 |          1 |     0.56 | False |
| fastapi            | fix-unsafe               |     6.4 |         7.7 |  1.2 |    0.36 |          2 |     0.39 | False |
| fastapi            | infer-basedpyright       |     5.8 |         8.0 |  1.4 |    0.36 |          1 |     0.76 | False |
| fastapi            | infer-ty                 |     8.0 |         8.3 |  1.0 |    0.36 |          1 |     0.35 | False |
| fastapi            | infer-pyrefly            |     8.2 |         8.3 |  1.0 |    0.36 |          1 |     0.71 | False |
| fastapi            | census                   |     2.2 |         2.5 |  1.1 |    0.25 |          1 |     0.27 | False |
| fastapi            | coverage                 |     1.0 |         1.2 |  1.2 |    0.18 |          1 |     0.21 | False |
| fastapi            | timing                   |     2.9 |         3.3 |  1.1 |    0.25 |          2 |     0.27 | False |
| fastapi            | traced                   |    23.4 |       121.3 |  5.2 |    2.28 |          8 |     2.94 | False |
| fastapi            | tests-released           |    14.8 |        92.6 |  6.3 |    2.11 |          8 |     2.62 | False |
| fastapi            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | infer-union              |    10.4 |        10.5 |  1.0 |    0.37 |          3 |     1.14 | False |
| fastapi            | tests-infer-union        |    14.0 |        91.1 |  6.5 |    2.05 |          8 |     2.54 | False |
| fastapi            | tests                    |     2.6 |         2.5 |  1.0 |    0.17 |          1 |     0.15 | False |
| cattrs             | check                    |     1.5 |         1.5 |  1.0 |     0.2 |          1 |     0.22 | False |
| cattrs             | fix-certain              |     2.5 |         3.6 |  1.4 |    0.27 |          2 |     0.31 | False |
| cattrs             | fix-likely               |     2.9 |         4.3 |  1.5 |    0.27 |          2 |     0.34 | False |
| cattrs             | fix-unsafe               |     4.0 |         4.4 |  1.1 |    0.26 |          2 |     0.35 | False |
| cattrs             | infer-basedpyright       |     3.4 |         5.1 |  1.5 |    0.23 |          1 |      0.6 | False |
| cattrs             | infer-ty                 |     4.6 |         4.9 |  1.1 |    0.27 |          1 |     0.77 | False |
| cattrs             | infer-pyrefly            |     2.9 |         4.6 |  1.6 |    0.27 |          1 |     0.43 | False |
| cattrs             | census                   |     0.8 |         0.3 |  0.4 |    0.04 |          1 |     0.22 | False |
| cattrs             | coverage                 |     0.8 |         0.9 |  1.1 |    0.15 |          1 |     0.19 | False |
| cattrs             | timing                   |     1.7 |         2.0 |  1.2 |     0.2 |          1 |     0.22 | False |
| cattrs             | traced                   |    24.4 |       142.2 |  5.8 |    1.27 |          8 |     1.64 | False |
| cattrs             | tests-released           |    20.8 |       126.5 |  6.1 |    1.01 |          8 |     1.26 | False |
| cattrs             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| cattrs             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.24 | False |
| cattrs             | infer-union              |     3.4 |         5.4 |  1.6 |    0.26 |          3 |     0.97 | False |
| cattrs             | tests-infer-union        |    15.2 |       103.1 |  6.8 |    0.95 |          8 |     1.25 | False |
| cattrs             | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          1 |     0.15 | False |
| pytest             | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.35 | False |
| pytest             | fix-certain              |    10.2 |        12.7 |  1.2 |     0.4 |          2 |     0.45 | False |
| pytest             | fix-likely               |    11.6 |        15.7 |  1.4 |    0.46 |          2 |     0.51 | False |
| pytest             | fix-unsafe               |     7.5 |        14.0 |  1.9 |    0.41 |          2 |     0.47 | False |
| pytest             | infer-basedpyright       |    14.1 |        17.8 |  1.3 |    0.45 |          1 |     1.24 | False |
| pytest             | infer-ty                 |    10.8 |        16.0 |  1.5 |    0.42 |          1 |     0.66 | False |
| pytest             | infer-pyrefly            |    12.8 |        17.1 |  1.3 |    0.45 |          1 |      1.1 | False |
| pytest             | census                   |     5.4 |         5.6 |  1.0 |    0.31 |          2 |     0.35 | False |
| pytest             | coverage                 |     2.2 |         2.4 |  1.1 |    0.22 |          2 |     0.25 | False |
| pytest             | timing                   |     5.0 |         6.6 |  1.3 |    0.31 |          2 |     0.34 | False |
| pytest             | traced                   |    43.2 |       308.2 |  7.1 |    1.82 |          8 |     2.17 | False |
| pytest             | tests-released           |    22.6 |       160.2 |  7.1 |    1.41 |          8 |     1.71 | False |
| pytest             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | infer-union              |     9.6 |        18.0 |  1.9 |    0.46 |          3 |     2.24 | False |
| pytest             | tests-infer-union        |    21.8 |       161.3 |  7.4 |    1.33 |          8 |     1.69 | False |
| pytest             | tests                    |     2.6 |         2.4 |  0.9 |    0.17 |          1 |     0.15 | False |
| botocore           | check                    |     4.2 |         6.1 |  1.5 |    0.34 |          3 |     0.37 | False |
| botocore           | fix-certain              |    10.2 |        15.3 |  1.5 |    0.43 |          2 |     0.47 | False |
| botocore           | fix-likely               |    11.0 |        18.1 |  1.6 |    0.52 |          2 |     0.59 | False |
| botocore           | fix-unsafe               |    10.2 |        17.7 |  1.7 |     0.5 |          2 |     0.57 | False |
| botocore           | infer-basedpyright       |    14.3 |        22.5 |  1.6 |    0.55 |          1 |     1.36 | False |
| botocore           | infer-ty                 |    11.4 |        20.1 |  1.8 |    0.52 |          1 |     0.77 | False |
| botocore           | infer-pyrefly            |    12.0 |        20.4 |  1.7 |    0.53 |          1 |     0.81 | False |
| botocore           | census                   |     1.6 |         1.1 |  0.7 |    0.06 |          3 |     0.37 | False |
| botocore           | coverage                 |     1.4 |         1.9 |  1.4 |    0.21 |          2 |     0.25 | False |
| botocore           | timing                   |     5.8 |         8.6 |  1.5 |    0.34 |          2 |     0.37 | False |
| botocore           | traced                   |    45.1 |       109.7 |  2.4 |    5.02 |          5 |     6.39 | False |
| botocore           | tests-released           |    29.7 |        93.5 |  3.1 |    4.92 |          4 |     6.15 | False |
| botocore           | tests-fix-certain        |    30.8 |        86.0 |  2.8 |    4.82 |          4 |     6.15 | False |
| botocore           | tests-fix-likely         |    28.2 |        90.1 |  3.2 |    4.82 |          4 |     6.15 | False |
| botocore           | tests-fix-unsafe         |    34.2 |        89.5 |  2.6 |    4.83 |          4 |     6.15 | False |
| botocore           | tests-infer-basedpyright |    27.4 |        83.3 |  3.0 |    4.85 |          4 |     6.15 | False |
| botocore           | tests-infer-ty           |    26.0 |        77.3 |  3.0 |    4.83 |          4 |     6.15 | False |
| botocore           | tests-infer-pyrefly      |    29.2 |        84.7 |  2.9 |    4.82 |          4 |     6.15 | False |
| botocore           | tests-infer-trace        |    26.4 |        90.5 |  3.4 |    4.84 |          4 |     6.01 | False |
| botocore           | infer-union              |    52.9 |        84.9 |  1.6 |    1.94 |          2 |     1.56 | False |
| botocore           | tests-infer-union        |    26.0 |        81.3 |  3.1 |    4.84 |          5 |      6.0 | False |
| botocore           | tests                    |    24.4 |        68.6 |  2.8 |     4.9 |          1 |     0.15 | False |
| uvicorn            | check                    |     1.6 |         1.7 |  1.1 |     0.2 |          2 |     0.22 | False |
| uvicorn            | fix-certain              |     3.4 |         4.5 |  1.3 |    0.28 |          2 |     0.32 | False |
| uvicorn            | fix-likely               |     3.8 |         4.9 |  1.3 |    0.28 |          2 |     0.37 | False |
| uvicorn            | fix-unsafe               |     4.2 |         4.9 |  1.2 |    0.28 |          2 |     0.37 | False |
| uvicorn            | infer-basedpyright       |     4.2 |         5.9 |  1.4 |    0.24 |          1 |     0.62 | False |
| uvicorn            | infer-ty                 |     4.6 |         5.6 |  1.2 |    0.28 |          1 |     0.46 | False |
| uvicorn            | infer-pyrefly            |     4.2 |         5.5 |  1.3 |    0.28 |          1 |     0.32 | False |
| uvicorn            | census                   |     1.4 |         0.3 |  0.2 |    0.04 |          2 |     0.22 | False |
| uvicorn            | coverage                 |     1.0 |         1.0 |  1.0 |    0.16 |          1 |     0.19 | False |
| uvicorn            | timing                   |     1.7 |         2.2 |  1.3 |     0.2 |          2 |     0.22 | False |
| uvicorn            | traced                   |    43.9 |        29.8 |  0.7 |    0.99 |          1 |      1.2 | False |
| uvicorn            | tests-released           |    30.9 |        21.3 |  0.7 |    0.83 |          1 |     1.05 | False |
| uvicorn            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.01 | False |
| uvicorn            | infer-union              |     3.2 |         6.0 |  1.9 |    0.25 |          2 |     1.19 | False |
| uvicorn            | tests-infer-union        |    29.0 |        20.8 |  0.7 |     0.8 |          1 |     1.06 | False |
| uvicorn            | tests                    |     2.6 |         2.5 |  1.0 |    0.17 |          1 |     0.15 | False |
| uvicorn            | types-released           |     1.1 |         0.9 |  0.8 |    0.12 |          1 |     0.16 | False |
| uvicorn            | types-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.15 | False |
| uvicorn            | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn            | types-fix-unsafe         |     0.5 |         0.1 |  0.2 |    0.03 |          1 |     0.15 | False |
| uvicorn            | types-infer-basedpyright |     1.0 |         0.8 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn            | types-infer-ty           |     1.3 |         0.9 |  0.7 |    0.12 |          1 |     0.16 | False |
| uvicorn            | types-infer-pyrefly      |     1.3 |         0.9 |  0.7 |    0.12 |          1 |     0.16 | False |
| uvicorn            | types-infer-trace        |     0.5 |         0.1 |  0.2 |    0.03 |          1 |     0.16 | False |
| uvicorn            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| mcp                | check                    |     2.0 |         3.5 |  1.8 |    0.28 |          2 |     0.31 | False |
| mcp                | fix-certain              |     4.4 |         9.2 |  2.1 |    0.35 |          3 |     0.41 | False |
| mcp                | fix-likely               |     8.8 |        13.2 |  1.5 |    0.45 |          2 |      0.5 | False |
| mcp                | fix-unsafe               |     8.3 |        12.1 |  1.5 |    0.39 |          2 |     0.54 | False |
| mcp                | infer-basedpyright       |     9.2 |        13.9 |  1.5 |    0.45 |          1 |     0.97 | False |
| mcp                | infer-ty                 |     9.6 |        13.9 |  1.4 |    0.45 |          1 |     0.51 | False |
| mcp                | infer-pyrefly            |     8.8 |        13.6 |  1.5 |    0.45 |          1 |     1.04 | False |
| mcp                | census                   |     1.0 |         0.7 |  0.7 |    0.04 |          2 |     0.31 | False |
| mcp                | coverage                 |     1.6 |         1.8 |  1.1 |    0.19 |          2 |     0.22 | False |
| mcp                | timing                   |     3.7 |         5.2 |  1.4 |    0.28 |          2 |     0.31 | False |
| mcp                | traced                   |    23.4 |       103.8 |  4.4 |    1.99 |          6 |     2.57 | False |
| mcp                | tests-released           |    14.2 |        65.7 |  4.6 |    1.79 |          6 |     2.29 | False |
| mcp                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.25 | False |
| mcp                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.25 | False |
| mcp                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     2.25 | False |
| mcp                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     2.25 | False |
| mcp                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.25 | False |
| mcp                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.24 | False |
| mcp                | infer-union              |     5.6 |        12.5 |  2.2 |    0.46 |          3 |     1.88 | False |
| mcp                | tests-infer-union        |    11.8 |        54.2 |  4.6 |    1.79 |          4 |     2.25 | False |
| mcp                | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          1 |     0.19 | False |
| mcp                | types-released           |    12.1 |        19.0 |  1.6 |    1.27 |          2 |     1.51 | False |
| mcp                | types-fix-certain        |    10.1 |        15.9 |  1.6 |    1.29 |          2 |      1.6 | False |
| mcp                | types-fix-likely         |     9.5 |        15.3 |  1.6 |    1.26 |          2 |     1.57 | False |
| mcp                | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          2 |      1.6 | False |
| mcp                | types-infer-basedpyright |    11.5 |        18.6 |  1.6 |    1.27 |          2 |      1.6 | False |
| mcp                | types-infer-ty           |     9.6 |        15.5 |  1.6 |    1.29 |          2 |      1.6 | False |
| mcp                | types-infer-pyrefly      |    10.3 |        16.5 |  1.6 |    1.26 |          2 |     1.57 | False |
| mcp                | types-infer-trace        |    10.2 |        16.2 |  1.6 |    1.27 |          2 |     1.54 | False |
| mcp                | types                    |     0.3 |         0.1 |  0.3 |    0.03 |          1 |     0.04 | False |
| requests           | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.21 | False |
| requests           | fix-certain              |     3.1 |         3.2 |  1.0 |    0.26 |          2 |     0.32 | False |
| requests           | fix-likely               |     2.4 |         3.4 |  1.4 |    0.26 |          2 |     0.36 | False |
| requests           | fix-unsafe               |     3.0 |         3.4 |  1.1 |    0.26 |          2 |     0.32 | False |
| requests           | infer-basedpyright       |     2.8 |         4.0 |  1.4 |    0.25 |          1 |     0.32 | False |
| requests           | infer-ty                 |     2.4 |         3.7 |  1.5 |    0.27 |          1 |     0.16 | False |
| requests           | infer-pyrefly            |     3.2 |         3.9 |  1.2 |    0.26 |          1 |     0.32 | False |
| requests           | census                   |     1.4 |         1.3 |  0.9 |    0.17 |          2 |     0.21 | False |
| requests           | coverage                 |     0.6 |         0.7 |  1.2 |    0.15 |          1 |     0.19 | False |
| requests           | timing                   |     1.1 |         1.3 |  1.2 |    0.17 |          1 |     0.21 | False |
| requests           | traced                   |    24.0 |        12.6 |  0.5 |    0.63 |          1 |     0.79 | False |
| requests           | tests-released           |    24.6 |        10.6 |  0.4 |    0.57 |          8 |      8.0 | False |
| requests           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.71 | False |
| requests           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.71 | False |
| requests           | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.71 | False |
| requests           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.71 | False |
| requests           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.71 | False |
| requests           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.71 | False |
| requests           | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.71 | False |
| requests           | infer-union              |     2.8 |         4.3 |  1.5 |    0.24 |          1 |     0.16 | False |
| requests           | tests-infer-union        |    22.1 |         7.4 |  0.3 |    0.49 |          1 |     0.61 | False |
| requests           | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          2 |     0.21 | False |
| requests           | types-released           |     1.8 |         3.1 |  1.7 |    0.35 |          2 |     0.46 | False |
| requests           | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     0.46 | False |
| requests           | types-fix-likely         |     0.5 |         0.1 |  0.2 |    0.03 |          2 |     0.46 | False |
| requests           | types-fix-unsafe         |     0.6 |         0.1 |  0.2 |    0.03 |          2 |     0.46 | False |
| requests           | types-infer-basedpyright |     2.3 |         3.0 |  1.3 |    0.37 |          2 |     0.44 | False |
| requests           | types-infer-ty           |     2.2 |         3.0 |  1.4 |    0.36 |          2 |     0.45 | False |
| requests           | types-infer-pyrefly      |     1.8 |         2.8 |  1.6 |    0.36 |          2 |     0.45 | False |
| requests           | types-infer-trace        |     2.0 |         3.3 |  1.6 |    0.36 |          2 |     0.46 | False |
| requests           | types                    |     0.6 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| rich               | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.31 | False |
| rich               | fix-certain              |     4.6 |         9.6 |  2.1 |     0.4 |          3 |     0.51 | False |
| rich               | fix-likely               |     8.4 |        12.5 |  1.5 |     0.4 |          3 |     0.51 | False |
| rich               | fix-unsafe               |     4.0 |         9.7 |  2.4 |    0.41 |          3 |     0.47 | False |
| rich               | infer-basedpyright       |     7.8 |        13.9 |  1.8 |    0.38 |          1 |     0.16 | False |
| rich               | infer-ty                 |     8.9 |        13.6 |  1.5 |    0.42 |          1 |     0.16 | False |
| rich               | infer-pyrefly            |     6.6 |        12.9 |  2.0 |    0.39 |          1 |     0.24 | False |
| rich               | census                   |     2.6 |         4.2 |  1.6 |    0.24 |          2 |     0.31 | False |
| rich               | coverage                 |     1.6 |         1.9 |  1.2 |    0.21 |          2 |     0.26 | False |
| rich               | timing                   |     3.4 |         4.8 |  1.4 |    0.25 |          2 |     0.31 | False |
| rich               | traced                   |    10.0 |        13.3 |  1.3 |    0.41 |          1 |     0.49 | False |
| rich               | tests-released           |     5.1 |         2.3 |  0.5 |    0.11 |          1 |     0.14 | False |
| rich               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.12 | False |
| rich               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich               | tests-fix-unsafe         |     5.0 |         2.3 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-basedpyright |     4.8 |         2.2 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-ty           |     5.0 |         2.2 |  0.4 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-pyrefly      |     4.8 |         2.2 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-trace        |     4.9 |         2.2 |  0.4 |     0.1 |          1 |     0.12 | False |
| rich               | infer-union              |    11.2 |        15.8 |  1.4 |    0.39 |          2 |     0.32 | False |
| rich               | tests-infer-union        |     5.4 |         2.4 |  0.4 |     0.1 |          1 |     0.12 | False |
| rich               | tests                    |     3.6 |         3.3 |  0.9 |    0.17 |          1 |     0.21 | False |
| rich               | types-released           |     1.5 |         1.3 |  0.9 |    0.14 |          1 |     0.17 | False |
| rich               | types-fix-certain        |     1.7 |         1.5 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-fix-likely         |     2.3 |         1.6 |  0.7 |    0.15 |          1 |     0.19 | False |
| rich               | types-fix-unsafe         |     2.0 |         1.8 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-basedpyright |     2.1 |         1.9 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-ty           |     1.8 |         1.5 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-pyrefly      |     1.6 |         1.5 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-trace        |     2.0 |         1.8 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| urllib3            | check                    |     0.6 |         0.2 |  0.3 |    0.03 |          2 |     0.24 | False |
| urllib3            | fix-certain              |     2.6 |         4.2 |  1.6 |    0.28 |          2 |     0.37 | False |
| urllib3            | fix-likely               |     2.6 |         5.0 |  1.9 |    0.29 |          3 |     0.37 | False |
| urllib3            | fix-unsafe               |     4.6 |         5.3 |  1.2 |    0.28 |          2 |     0.36 | False |
| urllib3            | infer-basedpyright       |     5.6 |         6.5 |  1.2 |    0.24 |          1 |     0.61 | False |
| urllib3            | infer-ty                 |     4.4 |         5.7 |  1.3 |    0.29 |          1 |     0.42 | False |
| urllib3            | infer-pyrefly            |     4.8 |         5.7 |  1.2 |    0.32 |          1 |     0.18 | False |
| urllib3            | census                   |     1.8 |         1.9 |  1.1 |    0.19 |          2 |     0.24 | False |
| urllib3            | coverage                 |     1.4 |         1.1 |  0.8 |    0.16 |          2 |      0.2 | False |
| urllib3            | timing                   |     1.8 |         2.4 |  1.3 |    0.19 |          2 |     0.24 | False |
| urllib3            | traced                   |    70.9 |        18.2 |  0.3 |    0.29 |          1 |     0.36 | False |
| urllib3            | tests-released           |    55.2 |         6.0 |  0.1 |    0.19 |          1 |     0.29 | False |
| urllib3            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| urllib3            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| urllib3            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.24 | False |
| urllib3            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.24 | False |
| urllib3            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.24 | False |
| urllib3            | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.24 | False |
| urllib3            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.24 | False |
| urllib3            | infer-union              |     7.2 |         7.3 |  1.0 |    0.27 |          1 |     0.57 | False |
| urllib3            | tests-infer-union        |    59.6 |         9.9 |  0.2 |    0.19 |          1 |     0.24 | False |
| urllib3            | tests                    |     3.0 |         2.7 |  0.9 |    0.17 |          1 |     0.21 | False |
| urllib3            | types-released           |     1.7 |         1.5 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3            | types-fix-certain        |     1.4 |         1.4 |  1.0 |    0.21 |          1 |     0.26 | False |
| urllib3            | types-fix-likely         |     2.4 |         1.5 |  0.6 |     0.2 |          1 |     0.26 | False |
| urllib3            | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3            | types-infer-basedpyright |     1.7 |         1.5 |  0.9 |    0.21 |          1 |     0.25 | False |
| urllib3            | types-infer-ty           |     1.6 |         1.0 |  0.6 |    0.19 |          1 |     0.25 | False |
| urllib3            | types-infer-pyrefly      |     1.7 |         1.5 |  0.9 |     0.2 |          1 |     0.25 | False |
| urllib3            | types-infer-trace        |     1.6 |         1.4 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| sqlmodel           | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.29 | False |
| sqlmodel           | fix-certain              |     3.4 |         3.7 |  1.1 |    0.23 |          2 |     0.31 | False |
| sqlmodel           | fix-likely               |     4.4 |         4.5 |  1.0 |    0.29 |          2 |     0.36 | False |
| sqlmodel           | fix-unsafe               |     3.2 |         4.3 |  1.3 |    0.29 |          1 |     0.36 | False |
| sqlmodel           | infer-basedpyright       |     3.8 |         4.8 |  1.3 |    0.29 |          1 |     0.18 | False |
| sqlmodel           | infer-ty                 |     4.2 |         4.6 |  1.1 |    0.29 |          1 |     0.18 | False |
| sqlmodel           | infer-pyrefly            |     4.6 |         5.3 |  1.2 |    0.35 |          1 |     0.22 | False |
| sqlmodel           | census                   |     1.4 |         1.6 |  1.1 |    0.23 |          2 |     0.29 | False |
| sqlmodel           | coverage                 |     0.8 |         0.7 |  0.9 |    0.14 |          1 |     0.17 | False |
| sqlmodel           | timing                   |     1.3 |         1.4 |  1.1 |    0.23 |          2 |     0.29 | False |
| sqlmodel           | traced                   |    10.2 |        11.3 |  1.1 |    0.29 |          1 |     0.36 | False |
| sqlmodel           | tests-released           |     7.6 |         7.2 |  0.9 |    0.24 |          1 |      0.2 | False |
| sqlmodel           | tests-fix-certain        |     6.8 |         6.4 |  0.9 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-fix-likely         |     8.2 |         7.8 |  1.0 |    0.23 |          1 |     0.29 | False |
| sqlmodel           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-ty           |     6.2 |         5.9 |  1.0 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-pyrefly      |     6.8 |         6.6 |  1.0 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-trace        |     8.0 |         7.8 |  1.0 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | infer-union              |     6.8 |         6.1 |  0.9 |    0.35 |          2 |     0.44 | False |
| sqlmodel           | tests-infer-union        |     7.2 |         6.9 |  1.0 |    0.23 |          1 |     0.29 | False |
| sqlmodel           | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| marshmallow        | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| marshmallow        | fix-certain              |     2.0 |         2.6 |  1.3 |    0.28 |          2 |     0.35 | False |
| marshmallow        | fix-likely               |     2.2 |         2.7 |  1.2 |    0.27 |          2 |     0.35 | False |
| marshmallow        | fix-unsafe               |     3.4 |         3.1 |  0.9 |    0.27 |          1 |     0.36 | False |
| marshmallow        | infer-basedpyright       |     2.6 |         3.4 |  1.3 |    0.24 |          1 |      0.3 | False |
| marshmallow        | infer-ty                 |     3.6 |         3.3 |  0.9 |    0.28 |          1 |     0.18 | False |
| marshmallow        | infer-pyrefly            |     3.2 |         3.3 |  1.0 |    0.29 |          1 |     0.18 | False |
| marshmallow        | census                   |     1.4 |         1.1 |  0.8 |    0.17 |          1 |     0.21 | False |
| marshmallow        | coverage                 |     0.8 |         0.7 |  0.9 |    0.16 |          1 |      0.2 | False |
| marshmallow        | timing                   |     1.2 |         1.2 |  1.0 |    0.17 |          1 |     0.21 | False |
| marshmallow        | traced                   |     3.2 |         3.8 |  1.2 |    0.28 |          1 |     0.35 | False |
| marshmallow        | tests-released           |     2.7 |         2.2 |  0.8 |    0.09 |          1 |      1.0 | False |
| marshmallow        | tests-fix-certain        |     1.0 |         0.1 |  0.1 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-infer-ty           |     1.0 |         0.2 |  0.2 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.11 | False |
| marshmallow        | tests-infer-trace        |     0.3 |         0.2 |  0.7 |    0.03 |          1 |     0.11 | False |
| marshmallow        | infer-union              |     7.8 |         4.7 |  0.6 |    0.26 |          1 |     0.17 | False |
| marshmallow        | tests-infer-union        |     1.7 |         1.4 |  0.8 |    0.07 |          1 |     0.09 | False |
| marshmallow        | tests                    |     3.6 |         3.4 |  0.9 |    0.17 |          1 |     0.21 | False |
| marshmallow        | types-released           |     0.7 |         0.6 |  0.9 |     0.1 |          1 |     0.12 | False |
| marshmallow        | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-fix-likely         |     0.3 |         0.1 |  0.3 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-infer-basedpyright |     0.7 |         0.3 |  0.4 |    0.08 |          1 |      0.1 | False |
| marshmallow        | types-infer-ty           |     0.5 |         0.3 |  0.6 |    0.07 |          1 |     0.09 | False |
| marshmallow        | types-infer-pyrefly      |     0.5 |         0.3 |  0.6 |    0.07 |          1 |      0.1 | False |
| marshmallow        | types-infer-trace        |     1.1 |         0.6 |  0.5 |     0.1 |          1 |     0.12 | False |
| marshmallow        | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| textual            | check                    |     1.0 |         0.3 |  0.3 |    0.05 |          3 |      0.5 | False |
| textual            | fix-certain              |     9.1 |        19.4 |  2.1 |    0.56 |          3 |     0.67 | False |
| textual            | fix-likely               |    13.0 |        26.9 |  2.1 |    0.58 |          3 |     0.67 | False |
| textual            | fix-unsafe               |    14.7 |        26.2 |  1.8 |    0.58 |          3 |     0.66 | False |
| textual            | infer-basedpyright       |    11.5 |        29.3 |  2.5 |    0.58 |          3 |     3.02 | False |
| textual            | infer-ty                 |    15.5 |        29.9 |  1.9 |    0.59 |          3 |     2.35 | False |
| textual            | infer-pyrefly            |    12.4 |        29.0 |  2.3 |    0.58 |          2 |     1.25 | False |
| textual            | census                   |     6.1 |         9.3 |  1.5 |    0.43 |          3 |      0.5 | False |
| textual            | coverage                 |     2.5 |         3.5 |  1.4 |    0.26 |          3 |      0.3 | False |
| textual            | timing                   |     6.3 |         9.0 |  1.4 |    0.43 |          2 |      0.5 | False |
| pdm                | check                    |     4.6 |         5.9 |  1.3 |    0.49 |          2 |     0.52 | False |
| pdm                | fix-certain              |    10.0 |        14.5 |  1.4 |    0.53 |          3 |     0.57 | False |
| pdm                | fix-likely               |    11.3 |        18.2 |  1.6 |    0.58 |          3 |     0.64 | False |
| pdm                | fix-unsafe               |    11.8 |        17.6 |  1.5 |    0.57 |          2 |     0.62 | False |
| pdm                | infer-basedpyright       |    15.0 |        20.1 |  1.3 |    0.59 |          1 |     1.03 | False |
| pdm                | infer-ty                 |    16.2 |        20.3 |  1.3 |    0.59 |          2 |     1.91 | False |
| pdm                | infer-pyrefly            |    14.6 |        20.0 |  1.4 |    0.59 |          1 |     1.18 | False |
| pdm                | census                   |     1.0 |         0.8 |  0.8 |    0.05 |          2 |     0.52 | False |
| pdm                | coverage                 |     2.4 |         2.1 |  0.9 |     0.2 |          2 |     0.24 | False |
| pdm                | timing                   |     4.7 |         6.1 |  1.3 |    0.49 |          2 |     0.52 | False |
| pdm                | traced                   |    21.8 |       113.5 |  5.2 |    1.36 |          7 |     1.91 | False |
| pdm                | tests-released           |    20.4 |       101.5 |  5.0 |    1.22 |          8 |     1.51 | False |
| pdm                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.51 | False |
| pdm                | infer-union              |     9.8 |        19.6 |  2.0 |    0.59 |          4 |      2.9 | False |
| pdm                | tests-infer-union        |    20.0 |       108.1 |  5.4 |    1.19 |          7 |     1.51 | False |
| pdm                | tests                    |     3.2 |         3.0 |  0.9 |    0.17 |          1 |     0.15 | False |
| strawberry-graphql | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.41 | False |
| strawberry-graphql | fix-certain              |    11.2 |        15.0 |  1.3 |    0.52 |          2 |     0.52 | False |
| strawberry-graphql | fix-likely               |     7.8 |        17.5 |  2.2 |    0.67 |          3 |     0.66 | False |
| strawberry-graphql | fix-unsafe               |     9.8 |        16.9 |  1.7 |    0.56 |          2 |     0.57 | False |
| strawberry-graphql | infer-basedpyright       |    14.0 |        21.3 |  1.5 |    0.67 |          1 |     1.21 | False |
| strawberry-graphql | infer-ty                 |    14.0 |        21.1 |  1.5 |    0.67 |          1 |      1.0 | False |
| strawberry-graphql | infer-pyrefly            |    12.4 |        18.6 |  1.5 |    0.56 |          1 |     1.26 | False |
| strawberry-graphql | census                   |     3.9 |         6.0 |  1.5 |     0.4 |          2 |     0.41 | False |
| strawberry-graphql | coverage                 |     1.3 |         1.8 |  1.4 |     0.2 |          2 |     0.22 | False |
| strawberry-graphql | timing                   |     5.4 |         7.9 |  1.5 |     0.4 |          2 |     0.41 | False |
| strawberry-graphql | traced                   |    20.0 |       105.9 |  5.3 |    1.47 |          7 |     1.88 | False |
| strawberry-graphql | tests-released           |    12.2 |        75.7 |  6.2 |    1.24 |          8 |     1.59 | False |
| strawberry-graphql | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.55 | False |
| strawberry-graphql | infer-union              |     9.8 |        21.6 |  2.2 |    0.68 |          4 |     2.77 | False |
| strawberry-graphql | tests-infer-union        |    12.8 |        70.2 |  5.5 |    1.25 |          6 |     1.59 | False |
| strawberry-graphql | tests                    |     2.4 |         2.2 |  0.9 |    0.17 |          2 |     0.15 | False |
| strawberry-graphql | types-released           |     2.1 |         1.4 |  0.7 |     0.2 |          1 |     0.27 | False |
| strawberry-graphql | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          1 |     0.25 | False |
| strawberry-graphql | types-fix-likely         |     0.6 |         0.1 |  0.2 |    0.04 |          1 |     0.25 | False |
| strawberry-graphql | types-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.31 | False |
| strawberry-graphql | types-infer-basedpyright |     1.2 |         1.0 |  0.8 |    0.19 |          1 |     0.24 | False |
| strawberry-graphql | types-infer-ty           |     1.3 |         1.3 |  1.0 |    0.21 |          1 |      0.3 | False |
| strawberry-graphql | types-infer-pyrefly      |     1.3 |         1.1 |  0.8 |    0.19 |          1 |     0.24 | False |
| strawberry-graphql | types-infer-trace        |     1.7 |         1.4 |  0.8 |     0.2 |          1 |      0.3 | False |
| strawberry-graphql | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pygments           | check                    |     6.6 |         9.0 |  1.4 |    0.45 |          2 |     0.47 | False |
| pygments           | fix-certain              |    11.2 |        21.5 |  1.9 |    0.59 |          2 |     0.62 | False |
| pygments           | fix-likely               |    14.8 |        28.1 |  1.9 |    0.66 |          3 |     0.69 | False |
| pygments           | fix-unsafe               |    15.0 |        28.8 |  1.9 |    0.65 |          3 |     0.67 | False |
| pygments           | infer-basedpyright       |    22.9 |        37.4 |  1.6 |    0.67 |          1 |     1.39 | False |
| pygments           | infer-ty                 |    16.4 |        32.5 |  2.0 |    0.69 |          1 |     0.89 | False |
| pygments           | infer-pyrefly            |    20.2 |        35.5 |  1.8 |     0.7 |          2 |     2.05 | False |
| pygments           | census                   |     3.8 |         2.7 |  0.7 |    0.07 |          2 |     0.47 | False |
| pygments           | coverage                 |     2.8 |         4.0 |  1.4 |     0.3 |          2 |     0.25 | False |
| pygments           | timing                   |     8.1 |        12.3 |  1.5 |    0.45 |          2 |     0.47 | False |
| pygments           | traced                   |    35.3 |        44.3 |  1.3 |    0.69 |          1 |     0.79 | False |
| pygments           | tests-released           |    21.8 |        15.8 |  0.7 |     0.3 |          1 |     0.35 | False |
| pygments           | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-ty           |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.32 | False |
| pygments           | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.32 | False |
| pygments           | infer-union              |    58.1 |       173.5 |  3.0 |    2.72 |          2 |     3.19 | False |
| pygments           | tests-infer-union        |    15.2 |        14.4 |  0.9 |    0.25 |          1 |     0.36 | False |
| pygments           | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.15 | False |
| streamlink         | check                    |     3.2 |         6.2 |  1.9 |    0.35 |          2 |     0.39 | False |
| streamlink         | fix-certain              |     9.8 |        16.3 |  1.7 |    0.44 |          3 |     0.51 | False |
| streamlink         | fix-likely               |    12.6 |        20.2 |  1.6 |    0.51 |          2 |     0.61 | False |
| streamlink         | fix-unsafe               |    11.2 |        19.2 |  1.7 |    0.49 |          2 |     0.56 | False |
| streamlink         | infer-basedpyright       |    14.0 |        23.3 |  1.7 |    0.55 |          1 |     0.85 | False |
| streamlink         | infer-ty                 |    11.6 |        21.4 |  1.8 |    0.53 |          1 |     0.58 | False |
| streamlink         | infer-pyrefly            |    12.8 |        21.7 |  1.7 |    0.53 |          1 |     1.01 | False |
| streamlink         | census                   |     1.4 |         1.2 |  0.9 |    0.06 |          2 |     0.39 | False |
| streamlink         | coverage                 |     1.6 |         2.5 |  1.6 |    0.24 |          2 |     0.26 | False |
| streamlink         | timing                   |     5.8 |         9.1 |  1.6 |    0.35 |          2 |      0.4 | False |
| streamlink         | traced                   |    16.2 |        23.4 |  1.4 |    0.53 |          1 |     0.57 | False |
| streamlink         | tests-released           |    22.3 |        14.0 |  0.6 |    0.18 |          1 |     0.25 | False |
| streamlink         | tests-fix-certain        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-infer-ty           |     0.9 |         0.1 |  0.1 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.25 | False |
| streamlink         | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.22 | False |
| streamlink         | infer-union              |    17.0 |        25.3 |  1.5 |    0.56 |          1 |     0.73 | False |
| streamlink         | tests-infer-union        |    12.6 |        12.1 |  1.0 |    0.18 |          1 |     0.25 | False |
| streamlink         | tests                    |     4.0 |         3.7 |  0.9 |    0.17 |          1 |     0.19 | False |
| streamlink         | types-released           |     4.0 |         3.9 |  1.0 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.49 | False |
| streamlink         | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| streamlink         | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          1 |     0.49 | False |
| streamlink         | types-infer-basedpyright |     5.0 |         4.4 |  0.9 |    0.36 |          1 |     0.47 | False |
| streamlink         | types-infer-ty           |     5.5 |         4.9 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-infer-pyrefly      |     4.6 |         4.2 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-infer-trace        |     4.3 |         4.1 |  1.0 |    0.36 |          1 |      0.5 | False |
| streamlink         | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| sphinx             | check                    |     0.4 |         0.3 |  0.7 |    0.05 |          3 |     0.54 | False |
| sphinx             | fix-certain              |    15.6 |        31.9 |  2.0 |     0.7 |          3 |     0.79 | False |
| sphinx             | fix-likely               |    17.7 |        43.1 |  2.4 |    0.83 |          2 |     0.95 | False |
| sphinx             | fix-unsafe               |    17.0 |        39.4 |  2.3 |    0.73 |          3 |     0.91 | False |
| sphinx             | infer-basedpyright       |    21.7 |        46.6 |  2.1 |    0.83 |          1 |     1.64 | False |
| sphinx             | infer-ty                 |    18.4 |        45.5 |  2.5 |    0.84 |          1 |     0.97 | False |
| sphinx             | infer-pyrefly            |    18.9 |        45.6 |  2.4 |    0.85 |          1 |     1.44 | False |
| sphinx             | census                   |     8.6 |        14.3 |  1.7 |    0.47 |          3 |     0.54 | False |
| sphinx             | coverage                 |     2.0 |         4.5 |  2.2 |    0.29 |          2 |     0.32 | False |
| sphinx             | timing                   |     9.8 |        14.1 |  1.4 |    0.47 |          2 |     0.54 | False |
| sphinx             | traced                   |    50.5 |       202.1 |  4.0 |    1.64 |          7 |      2.1 | False |
| sphinx             | tests-released           |    15.5 |       111.5 |  7.2 |    1.31 |          8 |     1.71 | False |
| sphinx             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| sphinx             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.71 | False |
| sphinx             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | infer-union              |    20.0 |        49.2 |  2.5 |    0.86 |          2 |     1.93 | False |
| sphinx             | tests-infer-union        |    15.6 |       111.5 |  7.1 |    1.32 |          8 |     1.65 | False |
| sphinx             | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          1 |     0.15 | False |
| sphinx             | types-released           |     3.6 |         3.3 |  0.9 |    0.27 |          1 |      0.4 | False |
| sphinx             | types-fix-certain        |     5.2 |         4.8 |  0.9 |    0.27 |          1 |     0.34 | False |
| sphinx             | types-fix-likely         |     5.1 |         4.8 |  0.9 |    0.27 |          1 |     0.32 | False |
| sphinx             | types-fix-unsafe         |     0.6 |         0.3 |  0.5 |    0.04 |          1 |     0.41 | False |
| sphinx             | types-infer-basedpyright |     3.6 |         3.5 |  1.0 |    0.26 |          1 |     0.34 | False |
| sphinx             | types-infer-ty           |     4.6 |         4.3 |  0.9 |    0.27 |          1 |     0.36 | False |
| sphinx             | types-infer-pyrefly      |     3.9 |         3.8 |  1.0 |    0.29 |          1 |     0.32 | False |
| sphinx             | types-infer-trace        |     4.6 |         4.3 |  0.9 |    0.27 |          1 |      0.4 | False |
| sphinx             | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| tox                | check                    |     2.4 |         3.3 |  1.4 |    0.26 |          2 |     0.29 | False |
| tox                | fix-certain              |     6.0 |         9.1 |  1.5 |    0.33 |          2 |     0.42 | False |
| tox                | fix-likely               |     7.8 |        11.5 |  1.5 |     0.4 |          2 |     0.46 | False |
| tox                | fix-unsafe               |     4.2 |         9.8 |  2.3 |    0.36 |          3 |      0.4 | False |
| tox                | infer-basedpyright       |     7.6 |        11.8 |  1.6 |    0.36 |          1 |     0.91 | False |
| tox                | infer-ty                 |     9.7 |        12.3 |  1.3 |    0.36 |          1 |     0.72 | False |
| tox                | infer-pyrefly            |     5.6 |        11.6 |  2.1 |    0.41 |          1 |     1.25 | False |
| tox                | census                   |     1.0 |         0.6 |  0.6 |    0.04 |          2 |     0.29 | False |
| tox                | coverage                 |     1.2 |         1.6 |  1.3 |    0.19 |          2 |     0.21 | False |
| tox                | timing                   |     3.1 |         4.4 |  1.4 |    0.26 |          2 |     0.29 | False |
| tox                | traced                   |    36.2 |       159.3 |  4.4 |    1.46 |          6 |     1.96 | False |
| tox                | tests-released           |    17.8 |       104.5 |  5.9 |    1.36 |          8 |     1.67 | False |
| tox                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | infer-union              |     5.0 |        11.6 |  2.3 |    0.41 |          3 |     2.42 | False |
| tox                | tests-infer-union        |    19.8 |       109.8 |  5.5 |    1.32 |          7 |     1.71 | False |
| tox                | tests                    |     2.0 |         1.8 |  0.9 |    0.17 |          1 |     0.15 | False |
| trio               | check                    |     3.2 |         5.1 |  1.6 |    0.33 |          2 |     0.41 | False |
| trio               | fix-certain              |     6.6 |        13.5 |  2.0 |    0.48 |          3 |     0.59 | False |
| trio               | fix-likely               |     8.2 |        17.3 |  2.1 |    0.68 |          3 |     0.84 | False |
| trio               | fix-unsafe               |    10.0 |        17.3 |  1.7 |    0.54 |          2 |     0.66 | False |
| trio               | infer-basedpyright       |     7.2 |        17.1 |  2.4 |    0.54 |          1 |     0.34 | False |
| trio               | infer-ty                 |    10.2 |        20.3 |  2.0 |    0.68 |          1 |     0.42 | False |
| trio               | infer-pyrefly            |     6.8 |        16.6 |  2.4 |    0.54 |          1 |     0.34 | False |
| trio               | census                   |     1.6 |         1.1 |  0.7 |    0.05 |          2 |     0.41 | False |
| trio               | coverage                 |     1.4 |         2.1 |  1.5 |    0.22 |          2 |     0.27 | False |
| trio               | timing                   |     4.8 |         7.0 |  1.5 |    0.33 |          2 |     0.41 | False |
| trio               | traced                   |    72.1 |        58.6 |  0.8 |    0.58 |          1 |     0.72 | False |
| trio               | tests-released           |    65.7 |        48.0 |  0.7 |    0.66 |          1 |      1.0 | False |
| trio               | tests-fix-certain        |    53.5 |        35.4 |  0.7 |    0.57 |          1 |     0.75 | False |
| trio               | tests-fix-likely         |    52.3 |        37.0 |  0.7 |    0.57 |          1 |     0.75 | False |
| trio               | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.04 |          1 |     0.82 | False |
| trio               | tests-infer-basedpyright |    45.0 |        33.6 |  0.7 |    0.57 |          1 |     0.75 | False |
| trio               | tests-infer-ty           |    47.2 |        35.0 |  0.7 |    0.57 |          1 |     0.76 | False |
| trio               | tests-infer-pyrefly      |    48.4 |        35.4 |  0.7 |    0.57 |          1 |     0.76 | False |
| trio               | tests-infer-trace        |    46.2 |        34.6 |  0.7 |    0.57 |          1 |     0.71 | False |
| trio               | infer-union              |    15.6 |        21.7 |  1.4 |    0.55 |          1 |     0.34 | False |
| trio               | tests-infer-union        |    47.1 |        35.7 |  0.8 |    0.58 |          1 |     0.71 | False |
| trio               | tests                    |     5.0 |         3.8 |  0.8 |    0.17 |          1 |     0.21 | False |
| trio               | types-released           |     1.2 |         1.6 |  1.3 |    0.23 |          2 |      0.3 | False |
| trio               | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.37 | False |
| trio               | types-fix-likely         |     1.3 |         1.6 |  1.2 |    0.24 |          2 |      0.3 | False |
| trio               | types-fix-unsafe         |     0.7 |         0.1 |  0.1 |    0.04 |          2 |     0.37 | False |
| trio               | types-infer-basedpyright |     0.9 |         1.6 |  1.8 |    0.25 |          2 |     0.32 | False |
| trio               | types-infer-ty           |     1.0 |         1.6 |  1.6 |    0.24 |          2 |      0.3 | False |
| trio               | types-infer-pyrefly      |     0.9 |         1.6 |  1.8 |    0.24 |          2 |     0.31 | False |
| trio               | types-infer-trace        |     1.0 |         1.6 |  1.6 |    0.24 |          2 |      0.3 | False |
| trio               | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| langchain-core     | check                    |     4.7 |         6.6 |  1.4 |     0.4 |          2 |      0.5 | False |
| langchain-core     | fix-certain              |     9.7 |        17.3 |  1.8 |    0.59 |          3 |     0.75 | False |
| langchain-core     | fix-likely               |     8.6 |        20.6 |  2.4 |    0.85 |          3 |     1.06 | False |
| langchain-core     | fix-unsafe               |    12.8 |        22.3 |  1.7 |    0.66 |          2 |     0.82 | False |
| langchain-core     | infer-basedpyright       |    20.6 |        31.4 |  1.5 |    0.85 |          1 |     1.43 | False |
| langchain-core     | infer-ty                 |    18.3 |        30.7 |  1.7 |    0.85 |          1 |     1.36 | False |
| langchain-core     | infer-pyrefly            |    18.2 |        30.7 |  1.7 |    0.85 |          1 |     1.38 | False |
| langchain-core     | census                   |     1.6 |         1.4 |  0.9 |    0.06 |          2 |      0.5 | False |
| langchain-core     | coverage                 |     1.2 |         2.7 |  2.3 |    0.24 |          3 |      0.3 | False |
| langchain-core     | timing                   |     6.2 |         9.1 |  1.5 |     0.4 |          2 |      0.5 | False |
| langchain-core     | traced                   |    35.0 |        86.1 |  2.5 |    1.41 |          5 |     1.76 | False |
| langchain-core     | tests-released           |    10.2 |        38.6 |  3.8 |    1.15 |          6 |     1.45 | False |
| langchain-core     | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.44 | False |
| langchain-core     | infer-union              |    17.2 |        34.6 |  2.0 |    0.87 |          3 |     3.76 | False |
| langchain-core     | tests-infer-union        |     8.0 |        34.4 |  4.3 |    1.15 |          5 |     1.44 | False |
| langchain-core     | tests                    |     2.6 |         2.3 |  0.9 |    0.17 |          2 |     0.21 | False |
| langchain-core     | types-released           |     2.6 |         2.5 |  1.0 |    0.25 |          1 |     0.31 | False |
| langchain-core     | types-fix-certain        |     3.3 |         2.7 |  0.8 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-fix-likely         |     3.0 |         2.8 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.04 |          1 |     0.32 | False |
| langchain-core     | types-infer-basedpyright |     2.8 |         2.5 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-infer-ty           |     3.1 |         2.7 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-infer-pyrefly      |     3.4 |         3.1 |  0.9 |    0.27 |          1 |     0.31 | False |
| langchain-core     | types-infer-trace        |     2.6 |         2.3 |  0.9 |    0.25 |          1 |     0.34 | False |
| langchain-core     | types                    |     0.8 |         0.1 |  0.1 |    0.03 |          1 |     0.04 | False |
| matplotlib         | check                    |    32.4 |        68.8 |  2.1 |    1.68 |          3 |     2.11 | False |
| matplotlib         | fix-certain              |    71.3 |       173.6 |  2.4 |    2.89 |          3 |     3.65 | False |
| matplotlib         | fix-likely               |    81.5 |       198.1 |  2.4 |    3.28 |          3 |     4.11 | False |
| matplotlib         | fix-unsafe               |    80.5 |       199.8 |  2.5 |    3.31 |          3 |     4.14 | False |
| matplotlib         | infer-basedpyright       |   113.8 |       238.7 |  2.1 |    3.53 |          2 |     2.95 | False |
| matplotlib         | infer-ty                 |   113.7 |       235.0 |  2.1 |    3.66 |          1 |     1.52 | False |
| matplotlib         | infer-pyrefly            |   117.4 |       248.2 |  2.1 |    3.71 |          1 |     1.55 | False |
| matplotlib         | census                   |     6.8 |         5.8 |  0.9 |    0.15 |          3 |     2.11 | False |
| matplotlib         | coverage                 |     4.0 |         8.1 |  2.0 |    0.48 |          3 |      0.6 | False |
| matplotlib         | timing                   |    53.0 |        77.4 |  1.5 |    1.69 |          2 |     2.11 | False |

The likely fixes the unsafe fixes leave out or write otherwise, where there are any (the fixes
interact, so unsafe isn't likely with more):

| corpus     | likely | absent from unsafe | annotated otherwise |
| ---------- | -----: | -----------------: | ------------------: |
| matplotlib |  9,605 |                  0 |                   1 |

The fixes whose bindings typed after aren't those typed before and those fixed, where they differ (a
fix that didn't make its binding typed):

| corpus | fix                | typed before | fixed | typed after | short |
| ------ | ------------------ | -----------: | ----: | ----------: | ----: |
| sphinx | certain            |          929 | 3,392 |       4,320 |     1 |
| sphinx | likely             |          929 | 3,931 |       4,859 |     1 |
| sphinx | unsafe             |          929 | 4,335 |       5,263 |     1 |
| sphinx | infer-basedpyright |          929 | 5,090 |       6,018 |     1 |
| sphinx | infer-ty           |          929 | 5,204 |       6,132 |     1 |
| sphinx | infer-pyrefly      |          929 | 5,326 |       6,254 |     1 |
| sphinx | infer-trace        |          929 | 4,335 |       5,263 |     1 |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus             | released                                                             | traced                                                               | same failures |
| ------------------ | -------------------------------------------------------------------- | -------------------------------------------------------------------- | ------------- |
| django             | 5 expected failures, 1 failures, 17,585 ran, 1,149 skipped           | 5 expected failures, 5 failures, 17,585 ran, 1,149 skipped           | False         |
| sqlalchemy         | 29,521 passed, 975 skipped                                           | 29,521 passed, 975 skipped                                           | True          |
| pydantic           | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                     | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                     | True          |
| pandas             | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed              | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed              | True          |
| structlog          | 24 failed, 860 passed, 37 skipped                                    | 24 failed, 860 passed, 37 skipped                                    | True          |
| attrs              | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                         | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                         | True          |
| click              | 1,991 passed, 24 skipped, 1 xfailed                                  | 1,991 passed, 24 skipped, 1 xfailed                                  | True          |
| hypercorn          | 2 failed, 194 passed                                                 | 2 failed, 194 passed                                                 | True          |
| starlette          | 1,271 passed, 2 skipped, 2 xfailed                                   | 1,271 passed, 2 skipped, 2 xfailed                                   | True          |
| werkzeug           | 1 failed, 979 passed, 1 skipped                                      | 1 failed, 979 passed, 1 skipped                                      | True          |
| mkdocs             | 2 errors, 2 failures, 724 ran, 4 skipped                             | 2 errors, 2 failures, 724 ran, 4 skipped                             | True          |
| httpx              | 1 failed, 1,416 passed, 1 skipped                                    | 1 failed, 1,416 passed, 1 skipped                                    | True          |
| black              | 519 passed, 1 skipped                                                | 519 passed, 1 skipped                                                | True          |
| fastapi            | 3,551 passed, 17 skipped, 4 xfailed                                  | 3,551 passed, 17 skipped, 4 xfailed                                  | True          |
| cattrs             | 994 passed, 15 xfailed                                               | 994 passed, 15 xfailed                                               | True          |
| pytest             | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed | True          |
| botocore           | 7 failed, 4,593 passed, 96 skipped                                   | 7 failed, 4,593 passed, 96 skipped                                   | True          |
| uvicorn            | 1,350 passed, 12 skipped                                             | 1,350 passed, 12 skipped                                             | True          |
| mcp                | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                         | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                         | False         |
| requests           | 617 passed, 15 skipped, 1 xpassed                                    | 617 passed, 15 skipped, 1 xpassed                                    | True          |
| rich               | 956 passed, 25 skipped                                               | 956 passed, 25 skipped                                               | True          |
| urllib3            | 2,418 passed, 288 skipped, 4 xfailed                                 | 2,418 passed, 288 skipped, 4 xfailed                                 | True          |
| sqlmodel           | 1 failed, 267 passed                                                 | 1 failed, 267 passed                                                 | True          |
| marshmallow        | 1,188 passed                                                         | 1,188 passed                                                         | True          |
| pdm                | 1,472 passed, 1 skipped                                              | 1,472 passed, 1 skipped                                              | True          |
| strawberry-graphql | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed          | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed          | False         |
| pygments           | 5,330 passed, 16 skipped                                             | 5,330 passed, 16 skipped                                             | True          |
| streamlink         | 9 error, 15 failed, 7,233 passed, 36 skipped                         | 9 error, 15 failed, 7,233 passed, 36 skipped                         | True          |
| sphinx             | 7 failed, 2,394 passed, 23 skipped                                   | 8 failed, 2,393 passed, 23 skipped                                   | False         |
| tox                | 6 error, 17 failed, 8,525 passed, 31 skipped                         | 6 error, 17 failed, 8,525 passed, 31 skipped                         | True          |
| trio               | 871 passed, 23 skipped, 3 xfailed                                    | 871 passed, 23 skipped, 3 xfailed                                    | True          |
| langchain-core     | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed             | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed             | False         |

- botocore, super+dev, tests: the tests differ after fix-certain: 6 new
- botocore, super+dev, tests: the tests differ after fix-likely: 6 new
- botocore, super+dev, tests: the tests differ after fix-unsafe: 6 new
- botocore, super+dev, tests: the tests differ after infer-basedpyright: 6 new
- botocore, super+dev, tests: the tests differ after infer-pyrefly: 6 new
- botocore, super+dev, tests: the tests differ after infer-trace: 6 new
- botocore, super+dev, tests: the tests differ after infer-ty: 6 new
- standard library, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from
  the store, so its seconds measure less of the checker
- standard library, super+dev, infer-ty: ty's hints for 6 of 6 rounds came from the store, so its
  seconds measure less of the checker
- standard library, super+dev, infer-pyrefly: pyrefly's hints for 6 of 6 rounds came from the store,
  so its seconds measure less of the checker
- django, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- django, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- django, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, super+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, super+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, super+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- sqlalchemy, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- sqlalchemy, super+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- sqlalchemy, super+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, super+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- pydantic, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pydantic, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- pydantic, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pandas, super+dev, infer-basedpyright: basedpyright's hints for 6 of 6 rounds came from the store,
  so its seconds measure less of the checker
- pandas, super+dev, infer-ty: ty's hints for 6 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, super+dev, infer-pyrefly: held 12.8 GB beside other steps
- pandas, super+dev, infer-pyrefly: pyrefly's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, super+dev, traced: held 15.73 GB beside other steps
- pandas, super+dev, tests-released: held 11.49 GB beside other steps
- pandas, super+dev, infer-union: held 12.74 GB beside other steps
- pandas, super+dev, infer-union: basedpyright's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, super+dev, infer-union: pyrefly's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, super+dev, infer-union: ty's hints for 3 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, super+dev, tests-infer-union: held 13.38 GB beside other steps
- twisted, super+dev, infer-basedpyright: basedpyright's hints for 6 of 6 rounds came from the
  store, so its seconds measure less of the checker
- twisted, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- twisted, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pip, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pip, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pip, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- structlog, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- structlog, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- structlog, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- structlog, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- structlog, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- structlog, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- attrs, super+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- attrs, super+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- attrs, super+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, super+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, super+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, super+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- click, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- click, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- click, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- hypercorn, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- hypercorn, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- starlette, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- starlette, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- werkzeug, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- werkzeug, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, super+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- mkdocs, super+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, super+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, super+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, super+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, super+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- httpx, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- httpx, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- httpx, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- httpx, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- black, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- black, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- black, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- black, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- fastapi, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- fastapi, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- cattrs, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- cattrs, super+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- cattrs, super+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, super+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, super+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, super+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- pytest, super+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- pytest, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pytest, super+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, super+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, super+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, super+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- botocore, super+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, super+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- botocore, super+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so
  its seconds measure less of the checker
- botocore, super+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- botocore, super+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- uvicorn, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- uvicorn, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- uvicorn, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- uvicorn, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mcp, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- mcp, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- mcp, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mcp, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- requests, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- requests, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- requests, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- requests, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- rich, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- rich, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- urllib3, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- urllib3, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- sqlmodel, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- sqlmodel, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- marshmallow, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- marshmallow, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- marshmallow, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- textual, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- textual, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- textual, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pdm, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pdm, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, super+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, super+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pdm, super+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- strawberry-graphql, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came
  from the store, so its seconds measure less of the checker
- strawberry-graphql, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- strawberry-graphql, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- strawberry-graphql, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- pygments, super+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the
  store, so its seconds measure less of the checker
- pygments, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pygments, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pygments, super+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so
  its seconds measure less of the checker
- pygments, super+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pygments, super+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- streamlink, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- streamlink, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- streamlink, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- streamlink, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- streamlink, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- streamlink, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- sphinx, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- sphinx, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- tox, super+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds measure
  less of the checker
- tox, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- tox, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- tox, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- trio, super+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- trio, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- trio, super+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, super+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, super+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, super+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- langchain-core, super+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from
  the store, so its seconds measure less of the checker
- langchain-core, super+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- langchain-core, super+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- langchain-core, super+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- langchain-core, super+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, super+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- matplotlib, super+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- matplotlib, super+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- matplotlib, super+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
