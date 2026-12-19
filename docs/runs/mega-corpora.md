# Mega corpora

The run `mega` (`python -m tests.corpus`) on mega: constricter 0.4.7.dev1+gfa6079225.d20261118
(`78506decee1b`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 105 minutes. Timings don't compare across machines, nor their seconds across runs, taken
beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus             | Version  | constricter |  Files |        `LVA001` |      `LVA002` | `LVA003` |       `LVA004` |     `LVA005` |     `LVA006` |  `LVA009` | `LVA010` | `LVA011` |   Total |
| ------------------ | -------- | ----------- | -----: | --------------: | ------------: | -------: | -------------: | -----------: | -----------: | --------: | -------: | -------: | ------: |
| standard library   | 3.14.7   | mega+dev    |  1,867 |          88,565 |        12,334 |        0 |         12,772 |           57 |           14 |         8 |        0 |        0 | 113,750 |
| django             | 5.2.20   | mega+dev    |    885 |           9,951 |         2,172 |        0 |          5,093 |            0 |            0 |         1 |        0 |        0 |  17,217 |
| sqlalchemy         | 2.1.4    | mega+dev    |    258 |           8,825 |         1,636 |        0 |          2,471 |          572 |          128 |         2 |        0 |        1 |  13,635 |
| pydantic           | 2.14.0   | mega+dev    |    105 |           2,072 |           440 |        0 |            605 |          184 |           15 |         0 |        0 |        0 |   3,316 |
| pandas             | 3.0.6    | mega+dev    |  1,420 |          73,367 |         2,778 |        0 |          1,648 |          134 |            2 |         1 |        0 |        1 |  77,931 |
| twisted            | 12.3.0   | mega+dev    |    819 |          13,310 |         1,349 |        0 |          3,215 |            0 |            0 |         0 |        0 |        0 |  17,874 |
| pip                | 20.3.4   | mega+dev    |    366 |           5,902 |         1,150 |        0 |          1,871 |            0 |            0 |         0 |        0 |        0 |   8,923 |
| structlog          | 26.1.0   | mega+dev    |     21 |             156 |            47 |        0 |            113 |           12 |            1 |         0 |        0 |        0 |     329 |
| attrs              | 26.1.0   | mega+dev    |     13 |             285 |            50 |        0 |             58 |            2 |            0 |         1 |        0 |        0 |     396 |
| click              | 8.5.0    | mega+dev    |     17 |             481 |            58 |        0 |             68 |           28 |            1 |         0 |        0 |        0 |     636 |
| hypercorn          | 0.18.0   | mega+dev    |     39 |             220 |            67 |        0 |             68 |            8 |            0 |         0 |        0 |        0 |     363 |
| starlette          | 1.7.0    | mega+dev    |     36 |             499 |            99 |        0 |            146 |           18 |            0 |         0 |        0 |        0 |     762 |
| werkzeug           | 3.1.9    | mega+dev    |     52 |             835 |           235 |        0 |            223 |           15 |            1 |         0 |        0 |        0 |   1,309 |
| mkdocs             | 1.6.1    | mega+dev    |     61 |           1,674 |           198 |        0 |            459 |            8 |            0 |         0 |        0 |        0 |   2,339 |
| httpx              | 0.28.1   | mega+dev    |     23 |             395 |           112 |        0 |             62 |            1 |            0 |         0 |        0 |        0 |     570 |
| black              | 26.10.0  | mega+dev    |     25 |             996 |           232 |        0 |             45 |            5 |            4 |         0 |        0 |        0 |   1,282 |
| fastapi            | 0.142.2  | mega+dev    |     52 |             586 |           105 |        0 |             51 |           98 |            5 |         0 |        0 |        0 |     845 |
| cattrs             | 26.2.1   | mega+dev    |     36 |             420 |            70 |        0 |             30 |            9 |            1 |         0 |        0 |        0 |     530 |
| pytest             | 9.1.1    | mega+dev    |     78 |           2,363 |           470 |        0 |            167 |           33 |            9 |         0 |        0 |        0 |   3,042 |
| botocore           | 1.43.108 | mega+dev    |     76 |           2,825 |           367 |        0 |            594 |            2 |            0 |         0 |        0 |        0 |   3,788 |
| uvicorn            | 0.54.0   | mega+dev    |     45 |             363 |            71 |        0 |             55 |           11 |            4 |         0 |        0 |        0 |     504 |
| mcp                | 2.3.0    | mega+dev    |    124 |           1,356 |           173 |        0 |            191 |          105 |            8 |         0 |        0 |        0 |   1,833 |
| requests           | 2.34.2   | mega+dev    |     19 |             305 |            62 |        0 |             32 |           10 |            0 |         0 |        0 |        0 |     409 |
| rich               | 15.0.0   | mega+dev    |    100 |           1,612 |           258 |        0 |            308 |            6 |            7 |         0 |        0 |        0 |   2,191 |
| urllib3            | 2.8.0    | mega+dev    |     36 |             443 |            57 |        0 |            134 |            5 |            1 |         2 |        0 |        0 |     642 |
| sqlmodel           | 0.0.48   | mega+dev    |     16 |              86 |            18 |        0 |             21 |           17 |            0 |         0 |        0 |        0 |     142 |
| marshmallow        | 4.3.1    | mega+dev    |     14 |             147 |            50 |        0 |            105 |           20 |            3 |         0 |        0 |        0 |     325 |
| textual            | 8.2.8    | mega+dev    |    247 |           4,979 |           718 |        0 |            786 |           31 |           26 |         0 |        0 |        0 |   6,540 |
| pdm                | 2.29.2   | mega+dev    |    128 |           2,114 |           417 |        0 |            182 |           37 |            2 |         0 |        0 |        0 |   2,752 |
| strawberry-graphql | 0.332.0  | mega+dev    |    244 |           1,436 |           243 |        0 |            127 |          137 |            2 |         0 |        0 |        0 |   1,945 |
| pygments           | 2.21.0   | mega+dev    |    343 |           1,124 |           539 |        0 |          6,003 |            0 |            0 |         0 |        0 |        0 |   7,666 |
| streamlink         | 8.6.1    | mega+dev    |    227 |           2,080 |           310 |        0 |            639 |           37 |           11 |         0 |        0 |        0 |   3,077 |
| sphinx             | 9.1.0    | mega+dev    |    243 |           5,505 |         1,336 |        1 |          1,131 |           73 |           29 |         5 |        0 |        3 |   8,083 |
| tox                | 4.64.9   | mega+dev    |    129 |           1,369 |           286 |        0 |            107 |           18 |            5 |         0 |        0 |        0 |   1,785 |
| trio               | 0.34.0   | mega+dev    |    144 |           2,540 |           245 |        0 |            199 |           39 |            2 |         0 |        0 |        0 |   3,025 |
| langchain-core     | 1.7.0    | mega+dev    |    182 |           2,872 |           632 |        0 |            226 |          182 |           10 |         0 |        0 |        0 |   3,922 |
| matplotlib         | 3.11.2   | mega+dev    |    256 |          20,464 |         2,224 |        0 |          1,392 |            7 |            4 |         3 |        0 |        1 |  24,095 |
| pint               | 0.26.1   | mega+dev    |    109 |           2,591 |           297 |        0 |            190 |           14 |            2 |         0 |        0 |        0 |   3,094 |
| altair             | 6.3.0    | mega+dev    |     55 |             814 |           130 |        0 |            756 |           60 |            8 |         0 |        0 |        0 |   1,768 |
| seaborn            | 0.13.2   | mega+dev    |     54 |           2,361 |           370 |        0 |            164 |           23 |            3 |         0 |        0 |        0 |   2,921 |
| aiohttp            | 3.14.4   | mega+dev    |     54 |           1,307 |           195 |        0 |            355 |           13 |            5 |         2 |        0 |        0 |   1,877 |
| websockets         | 17.2     | mega+dev    |     52 |             605 |            85 |        0 |            101 |            0 |            0 |         0 |        0 |        0 |     791 |
| anyio              | 4.15.1   | mega+dev    |     46 |             615 |            77 |        0 |             23 |           26 |            6 |         0 |        0 |        0 |     747 |
| zarr               | 3.4.0    | mega+dev    |     98 |           1,874 |           370 |        0 |            167 |           26 |           35 |         0 |        0 |        0 |   2,472 |
| joblib             | 1.6.0    | mega+dev    |     73 |           1,842 |           158 |        0 |            239 |            1 |            0 |         0 |        0 |        0 |   2,240 |
| networkx           | 3.7      | mega+dev    |    583 |          18,854 |         3,221 |        0 |            381 |            7 |            0 |         0 |        0 |        0 |  22,463 |
| nibabel            | 5.4.2    | mega+dev    |    229 |           6,504 |         1,032 |        0 |            930 |            5 |            1 |         0 |        0 |        0 |   8,472 |
| narwhals           | 2.26.0   | mega+dev    |    162 |           2,775 |           106 |        0 |            231 |           62 |            5 |         0 |        0 |        0 |   3,179 |
| xarray             | 2026.9.0 | mega+dev    |    199 |          18,968 |         1,599 |        0 |            777 |          255 |           20 |         0 |        0 |        0 |  21,619 |
| litestar           | 2.24.0   | mega+dev    |    374 |           1,474 |           306 |        0 |            125 |          166 |           12 |         4 |        0 |        0 |   2,087 |
| stripe             | 16.0.0   | mega+dev    |  1,460 |           1,772 |            49 |        0 |          1,536 |           16 |          854 |         0 |        0 |        0 |   4,227 |
| celery             | 5.6.3    | mega+dev    |    161 |           2,202 |           331 |        0 |          1,214 |            0 |            0 |         2 |        0 |        0 |   3,749 |
| optuna             | 5.0.0    | mega+dev    |    220 |           2,740 |           446 |        0 |            409 |           28 |            4 |         0 |        0 |        0 |   3,627 |
| dask               | 2026.8.0 | mega+dev    |    361 |          20,748 |         1,691 |        0 |          1,732 |           75 |            5 |         2 |        0 |        1 |  24,254 |
| mypy               | 2.4.0    | mega+dev    |    195 |           9,008 |         2,197 |        0 |            196 |           58 |           45 |         0 |        1 |        1 |  11,506 |
| **Total**          |          | mega+dev    | 13,231 | 359,576 (78.4%) | 44,268 (9.6%) | 1 (0.0%) | 50,923 (11.1%) | 2,756 (0.6%) | 1,300 (0.3%) | 33 (0.0%) | 1 (0.0%) | 8 (0.0%) | 458,866 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus             | constricter |   `relaxed` |         `strict` |     `constrict` | `suffocate` |           Fixed |         Likely |        Guessed | Broken | Left | Left, likely |
| ------------------ | ----------- | ----------: | ---------------: | --------------: | ----------: | --------------: | -------------: | -------------: | -----: | ---: | -----------: |
| standard library   | mega+dev    | 0 / 113,679 | 101,337 / 12,413 |    113,679 / 71 | 113,750 / 0 |  37,451 (32.9%) |   7,379 (6.5%) | 14,294 (12.6%) |      0 |    0 |            0 |
| django             | mega+dev    |  0 / 17,217 |   15,044 / 2,173 |      17,217 / 0 |  17,217 / 0 |   2,628 (15.3%) |     791 (4.6%) |  2,895 (16.8%) |      0 |    0 |            1 |
| sqlalchemy         | mega+dev    |  0 / 12,934 |   11,296 / 2,339 |    12,934 / 701 |  13,635 / 0 |   2,193 (16.1%) |     470 (3.4%) |   1,153 (8.5%) |      0 |    0 |            0 |
| pydantic           | mega+dev    |   0 / 3,117 |      2,677 / 639 |     3,117 / 199 |   3,316 / 0 |   1,203 (36.3%) |     165 (5.0%) |    414 (12.5%) |      0 |    0 |            0 |
| pandas             | mega+dev    |  0 / 77,794 |   75,015 / 2,916 |    77,794 / 137 |  77,931 / 0 |  18,212 (23.4%) | 27,492 (35.3%) | 28,739 (36.9%) |      0 |    0 |            0 |
| twisted            | mega+dev    |  0 / 17,874 |   16,525 / 1,349 |      17,874 / 0 |  17,874 / 0 |   2,435 (13.6%) |  3,735 (20.9%) |  4,830 (27.0%) |      0 |    0 |            0 |
| pip                | mega+dev    |   0 / 8,923 |    7,773 / 1,150 |       8,923 / 0 |   8,923 / 0 |   2,243 (25.1%) |     591 (6.6%) |  1,344 (15.1%) |      0 |    0 |            0 |
| structlog          | mega+dev    |     0 / 316 |         269 / 60 |        316 / 13 |     329 / 0 |      98 (29.8%) |      18 (5.5%) |      28 (8.5%) |      0 |    0 |            0 |
| attrs              | mega+dev    |     0 / 394 |         343 / 53 |         394 / 2 |     396 / 0 |      93 (23.5%) |       9 (2.3%) |      14 (3.5%) |      0 |    0 |            0 |
| click              | mega+dev    |     0 / 607 |         549 / 87 |        607 / 29 |     636 / 0 |     311 (48.9%) |      35 (5.5%) |     64 (10.1%) |      0 |    0 |            0 |
| hypercorn          | mega+dev    |     0 / 355 |         288 / 75 |         355 / 8 |     363 / 0 |     137 (37.7%) |      25 (6.9%) |     59 (16.3%) |      0 |    0 |            0 |
| starlette          | mega+dev    |     0 / 744 |        645 / 117 |        744 / 18 |     762 / 0 |     322 (42.3%) |     78 (10.2%) |    117 (15.4%) |      0 |    0 |            0 |
| werkzeug           | mega+dev    |   0 / 1,293 |      1,058 / 251 |      1,293 / 16 |   1,309 / 0 |     545 (41.6%) |      78 (6.0%) |    138 (10.5%) |      0 |    0 |            0 |
| mkdocs             | mega+dev    |   0 / 2,331 |      2,133 / 206 |       2,331 / 8 |   2,339 / 0 |     828 (35.4%) |    437 (18.7%) |    564 (24.1%) |      0 |    0 |            0 |
| httpx              | mega+dev    |     0 / 569 |        457 / 113 |         569 / 1 |     570 / 0 |     240 (42.1%) |     70 (12.3%) |     84 (14.7%) |      0 |    0 |            0 |
| black              | mega+dev    |   0 / 1,273 |      1,041 / 241 |       1,273 / 9 |   1,282 / 0 |     714 (55.7%) |     125 (9.8%) |    169 (13.2%) |      0 |    0 |            0 |
| fastapi            | mega+dev    |     0 / 742 |        637 / 208 |       742 / 103 |     845 / 0 |     265 (31.4%) |      45 (5.3%) |      71 (8.4%) |      0 |    0 |            0 |
| cattrs             | mega+dev    |     0 / 520 |         450 / 80 |        520 / 10 |     530 / 0 |     114 (21.5%) |      39 (7.4%) |     53 (10.0%) |      0 |    0 |            0 |
| pytest             | mega+dev    |   0 / 3,000 |      2,530 / 512 |      3,000 / 42 |   3,042 / 0 |   1,381 (45.4%) |     170 (5.6%) |    312 (10.3%) |      0 |    0 |            0 |
| botocore           | mega+dev    |   0 / 3,786 |      3,419 / 369 |       3,786 / 2 |   3,788 / 0 |     548 (14.5%) |     199 (5.3%) |    651 (17.2%) |      0 |    0 |            0 |
| uvicorn            | mega+dev    |     0 / 489 |         418 / 86 |        489 / 15 |     504 / 0 |     236 (46.8%) |      33 (6.5%) |     57 (11.3%) |      0 |    0 |            0 |
| mcp                | mega+dev    |   0 / 1,720 |      1,547 / 286 |     1,720 / 113 |   1,833 / 0 |     720 (39.3%) |     167 (9.1%) |    248 (13.5%) |      0 |    0 |            0 |
| requests           | mega+dev    |     0 / 399 |         337 / 72 |        399 / 10 |     409 / 0 |      96 (23.5%) |      11 (2.7%) |      16 (3.9%) |      0 |    0 |            0 |
| rich               | mega+dev    |   0 / 2,178 |      1,920 / 271 |      2,178 / 13 |   2,191 / 0 |   1,022 (46.6%) |    311 (14.2%) |    433 (19.8%) |      0 |    0 |            0 |
| urllib3            | mega+dev    |     0 / 636 |         577 / 65 |         636 / 6 |     642 / 0 |     259 (40.3%) |      43 (6.7%) |     79 (12.3%) |      0 |    0 |            0 |
| sqlmodel           | mega+dev    |     0 / 125 |         107 / 35 |        125 / 17 |     142 / 0 |       11 (7.7%) |       5 (3.5%) |      10 (7.0%) |      0 |    0 |            0 |
| marshmallow        | mega+dev    |     0 / 302 |         252 / 73 |        302 / 23 |     325 / 0 |      51 (15.7%) |       5 (1.5%) |     52 (16.0%) |      0 |    0 |            0 |
| textual            | mega+dev    |   0 / 6,483 |      5,765 / 775 |      6,483 / 57 |   6,540 / 0 |   2,834 (43.3%) |     544 (8.3%) |    779 (11.9%) |      0 |    0 |            0 |
| pdm                | mega+dev    |   0 / 2,713 |      2,296 / 456 |      2,713 / 39 |   2,752 / 0 |   1,246 (45.3%) |     228 (8.3%) |    365 (13.3%) |      0 |    0 |            0 |
| strawberry-graphql | mega+dev    |   0 / 1,806 |      1,563 / 382 |     1,806 / 139 |   1,945 / 0 |     662 (34.0%) |     186 (9.6%) |    241 (12.4%) |      0 |    0 |            0 |
| pygments           | mega+dev    |   0 / 7,666 |      7,127 / 539 |       7,666 / 0 |   7,666 / 0 |      736 (9.6%) |     122 (1.6%) |  4,617 (60.2%) |      0 |    0 |            0 |
| streamlink         | mega+dev    |   0 / 3,029 |      2,719 / 358 |      3,029 / 48 |   3,077 / 0 |     706 (22.9%) |     139 (4.5%) |    579 (18.8%) |      0 |    0 |            0 |
| sphinx             | mega+dev    |   0 / 7,978 |    6,636 / 1,447 |     7,977 / 106 |   8,083 / 0 |   3,417 (42.3%) |     563 (7.0%) |    947 (11.7%) |      0 |    0 |            0 |
| tox                | mega+dev    |   0 / 1,762 |      1,476 / 309 |      1,762 / 23 |   1,785 / 0 |     995 (55.7%) |     105 (5.9%) |     159 (8.9%) |      0 |    0 |            0 |
| trio               | mega+dev    |   0 / 2,984 |      2,739 / 286 |      2,984 / 41 |   3,025 / 0 |   1,117 (36.9%) |    331 (10.9%) |    392 (13.0%) |      0 |    0 |            0 |
| langchain-core     | mega+dev    |   0 / 3,730 |      3,098 / 824 |     3,730 / 192 |   3,922 / 0 |   1,702 (43.4%) |     173 (4.4%) |     307 (7.8%) |      0 |    0 |            0 |
| matplotlib         | mega+dev    |  0 / 24,083 |   21,856 / 2,239 |     24,083 / 12 |  24,095 / 0 |   7,665 (31.8%) |   2,141 (8.9%) |  2,752 (11.4%) |      0 |    0 |            0 |
| pint               | mega+dev    |   0 / 3,078 |      2,781 / 313 |      3,078 / 16 |   3,094 / 0 |     650 (21.0%) |     279 (9.0%) |    328 (10.6%) |      0 |    0 |            0 |
| altair             | mega+dev    |   0 / 1,700 |      1,570 / 198 |      1,700 / 68 |   1,768 / 0 |     389 (22.0%) |      52 (2.9%) |      65 (3.7%) |      0 |    0 |            0 |
| seaborn            | mega+dev    |   0 / 2,895 |      2,525 / 396 |      2,895 / 26 |   2,921 / 0 |     658 (22.5%) |     149 (5.1%) |     241 (8.3%) |      0 |    0 |            0 |
| aiohttp            | mega+dev    |   0 / 1,859 |      1,662 / 215 |      1,859 / 18 |   1,877 / 0 |     722 (38.5%) |     164 (8.7%) |    274 (14.6%) |      0 |    0 |            0 |
| websockets         | mega+dev    |     0 / 791 |         706 / 85 |         791 / 0 |     791 / 0 |     364 (46.0%) |     85 (10.7%) |    130 (16.4%) |      0 |    0 |            0 |
| anyio              | mega+dev    |     0 / 715 |        638 / 109 |        715 / 32 |     747 / 0 |     230 (30.8%) |      41 (5.5%) |      69 (9.2%) |      0 |    0 |            0 |
| zarr               | mega+dev    |   0 / 2,411 |      2,041 / 431 |      2,411 / 61 |   2,472 / 0 |   1,169 (47.3%) |      75 (3.0%) |     118 (4.8%) |      0 |    0 |            0 |
| joblib             | mega+dev    |   0 / 2,239 |      2,081 / 159 |       2,239 / 1 |   2,240 / 0 |     525 (23.4%) |     180 (8.0%) |    308 (13.8%) |      0 |    0 |            0 |
| networkx           | mega+dev    |  0 / 22,456 |   19,235 / 3,228 |      22,456 / 7 |  22,463 / 0 |   3,975 (17.7%) |  2,260 (10.1%) |  2,560 (11.4%) |      0 |    0 |            0 |
| nibabel            | mega+dev    |   0 / 8,466 |    7,434 / 1,038 |       8,466 / 6 |   8,472 / 0 |   1,878 (22.2%) |    859 (10.1%) |  1,182 (14.0%) |      0 |    0 |            0 |
| narwhals           | mega+dev    |   0 / 3,112 |      3,006 / 173 |      3,112 / 67 |   3,179 / 0 |   1,082 (34.0%) |      82 (2.6%) |     131 (4.1%) |      0 |    0 |            0 |
| xarray             | mega+dev    |  0 / 21,344 |   19,745 / 1,874 |    21,344 / 275 |  21,619 / 0 |   4,815 (22.3%) |  5,622 (26.0%) |  6,179 (28.6%) |      0 |    0 |            0 |
| litestar           | mega+dev    |   0 / 1,909 |      1,599 / 488 |     1,909 / 178 |   2,087 / 0 |     653 (31.3%) |     126 (6.0%) |     203 (9.7%) |      0 |    0 |            0 |
| stripe             | mega+dev    |   0 / 3,357 |      3,308 / 919 |     3,357 / 870 |   4,227 / 0 |     781 (18.5%) |     167 (4.0%) |    671 (15.9%) |      0 |    0 |            0 |
| celery             | mega+dev    |   0 / 3,749 |      3,416 / 333 |       3,749 / 0 |   3,749 / 0 |     508 (13.6%) |     149 (4.0%) |     372 (9.9%) |      0 |    0 |            0 |
| optuna             | mega+dev    |   0 / 3,595 |      3,149 / 478 |      3,595 / 32 |   3,627 / 0 |   1,585 (43.7%) |     224 (6.2%) |     325 (9.0%) |      0 |    0 |            0 |
| dask               | mega+dev    |  0 / 24,173 |   22,480 / 1,774 |     24,173 / 81 |  24,254 / 0 |   3,278 (13.5%) |   2,028 (8.4%) |  2,957 (12.2%) |      0 |    0 |            0 |
| mypy               | mega+dev    |  0 / 11,401 |    9,204 / 2,301 |    11,401 / 105 |  11,506 / 0 |   5,778 (50.2%) |  1,285 (11.2%) |  1,724 (15.0%) |      0 |    0 |            0 |
| **Total**          | mega+dev    | 0 / 454,801 | 410,499 / 48,366 | 454,800 / 4,066 | 458,866 / 0 | 124,476 (27.1%) | 60,885 (13.3%) | 85,863 (18.7%) |      0 |    0 |            1 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus             | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| ------------------ | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| standard library   | mega+dev    |              1.2% |         33.7% |            40.1% |                  46.2% | +32.6 pts, 32.9% of untyped | +45.0 pts, 45.5% of untyped |
| django             | mega+dev    |              0.0% |         15.3% |            19.9% |                  32.1% | +15.3 pts, 15.3% of untyped | +32.1 pts, 32.1% of untyped |
| sqlalchemy         | mega+dev    |             15.3% |         29.6% |            32.7% |                  37.1% | +14.3 pts, 16.9% of untyped | +21.9 pts, 25.8% of untyped |
| pydantic           | mega+dev    |             22.4% |         52.4% |            56.5% |                  62.7% | +29.9 pts, 38.6% of untyped | +40.2 pts, 51.9% of untyped |
| pandas             | mega+dev    |              1.6% |         24.6% |            59.4% |                  61.0% | +23.0 pts, 23.4% of untyped | +59.4 pts, 60.4% of untyped |
| twisted            | mega+dev    |              0.0% |         13.6% |            34.5% |                  40.6% | +13.6 pts, 13.6% of untyped | +40.6 pts, 40.6% of untyped |
| pip                | mega+dev    |              1.5% |         26.3% |            32.8% |                  41.1% | +24.7 pts, 25.1% of untyped | +39.6 pts, 40.2% of untyped |
| structlog          | mega+dev    |             25.6% |         48.7% |            52.9% |                  55.3% | +23.1 pts, 31.0% of untyped | +29.6 pts, 39.9% of untyped |
| attrs              | mega+dev    |              0.8% |         24.2% |            26.5% |                  27.8% | +23.5 pts, 23.7% of untyped | +27.0 pts, 27.2% of untyped |
| click              | mega+dev    |             31.5% |         66.5% |            70.5% |                  73.7% | +35.1 pts, 51.2% of untyped | +42.3 pts, 61.7% of untyped |
| hypercorn          | mega+dev    |             32.4% |         58.5% |            63.2% |                  69.7% | +26.1 pts, 38.6% of untyped | +37.3 pts, 55.2% of untyped |
| starlette          | mega+dev    |             10.3% |         49.1% |            58.5% |                  63.2% | +38.8 pts, 43.3% of untyped | +53.0 pts, 59.0% of untyped |
| werkzeug           | mega+dev    |             14.3% |         50.4% |            55.6% |                  59.6% | +36.1 pts, 42.2% of untyped | +45.3 pts, 52.8% of untyped |
| mkdocs             | mega+dev    |              4.5% |         38.4% |            56.3% |                  61.5% | +33.9 pts, 35.5% of untyped | +57.0 pts, 59.7% of untyped |
| httpx              | mega+dev    |              6.3% |         45.8% |            57.3% |                  59.6% | +39.5 pts, 42.2% of untyped | +53.4 pts, 56.9% of untyped |
| black              | mega+dev    |             15.9% |         63.1% |            71.3% |                  74.2% | +47.2 pts, 56.1% of untyped | +58.4 pts, 69.4% of untyped |
| fastapi            | mega+dev    |             42.0% |         62.7% |            66.2% |                  68.3% | +20.7 pts, 35.7% of untyped | +26.3 pts, 45.3% of untyped |
| cattrs             | mega+dev    |              7.0% |         27.4% |            34.3% |                  36.9% | +20.4 pts, 21.9% of untyped | +29.9 pts, 32.1% of untyped |
| pytest             | mega+dev    |             12.1% |         52.5% |            57.5% |                  61.7% | +40.4 pts, 46.0% of untyped | +49.5 pts, 56.4% of untyped |
| botocore           | mega+dev    |              0.5% |         14.9% |            20.1% |                  32.0% | +14.4 pts, 14.5% of untyped | +31.5 pts, 31.7% of untyped |
| uvicorn            | mega+dev    |             23.6% |         60.5% |            65.6% |                  69.4% | +36.9 pts, 48.3% of untyped | +45.8 pts, 59.9% of untyped |
| mcp                | mega+dev    |             30.7% |         59.7% |            66.5% |                  69.7% | +29.0 pts, 41.9% of untyped | +39.0 pts, 56.3% of untyped |
| requests           | mega+dev    |             28.6% |         45.8% |            47.8% |                  48.7% | +17.2 pts, 24.1% of untyped | +20.0 pts, 28.1% of untyped |
| rich               | mega+dev    |             13.4% |         54.1% |            66.4% |                  71.3% | +40.6 pts, 46.9% of untyped | +57.8 pts, 66.8% of untyped |
| urllib3            | mega+dev    |             25.8% |         56.1% |            61.2% |                  65.4% | +30.3 pts, 40.9% of untyped | +39.5 pts, 53.3% of untyped |
| sqlmodel           | mega+dev    |             23.8% |         30.5% |            33.5% |                  36.6% |   +6.7 pts, 8.8% of untyped | +12.8 pts, 16.8% of untyped |
| marshmallow        | mega+dev    |             20.1% |         33.6% |            34.9% |                  47.4% | +13.5 pts, 16.9% of untyped | +27.2 pts, 34.1% of untyped |
| textual            | mega+dev    |             15.6% |         52.5% |            59.6% |                  62.6% | +36.9 pts, 43.7% of untyped | +47.1 pts, 55.7% of untyped |
| pdm                | mega+dev    |             11.7% |         52.2% |            59.6% |                  64.0% | +40.5 pts, 45.8% of untyped | +52.3 pts, 59.3% of untyped |
| strawberry-graphql | mega+dev    |             30.1% |         55.7% |            62.9% |                  65.0% | +25.6 pts, 36.7% of untyped | +35.0 pts, 50.0% of untyped |
| pygments           | mega+dev    |              0.0% |          9.6% |            11.2% |                  69.8% |   +9.6 pts, 9.6% of untyped | +69.8 pts, 69.8% of untyped |
| streamlink         | mega+dev    |             42.8% |         56.1% |            58.7% |                  67.0% | +13.3 pts, 23.3% of untyped | +24.3 pts, 42.4% of untyped |
| sphinx             | mega+dev    |             10.4% |         48.8% |            55.1% |                  59.5% | +38.4 pts, 42.8% of untyped | +49.0 pts, 54.7% of untyped |
| tox                | mega+dev    |             16.0% |         63.4% |            68.4% |                  71.0% | +47.4 pts, 56.5% of untyped | +55.0 pts, 65.5% of untyped |
| trio               | mega+dev    |             15.0% |         46.7% |            56.0% |                  57.8% | +31.6 pts, 37.2% of untyped | +42.7 pts, 50.3% of untyped |
| langchain-core     | mega+dev    |             20.6% |         56.8% |            60.5% |                  63.4% | +36.2 pts, 45.6% of untyped | +42.8 pts, 53.9% of untyped |
| matplotlib         | mega+dev    |              0.7% |         32.3% |            41.2% |                  43.7% | +31.6 pts, 31.8% of untyped | +42.9 pts, 43.3% of untyped |
| pint               | mega+dev    |              5.1% |         25.1% |            33.7% |                  35.2% | +20.0 pts, 21.1% of untyped | +30.2 pts, 31.8% of untyped |
| altair             | mega+dev    |             49.7% |         61.2% |            62.8% |                  63.1% | +11.5 pts, 22.9% of untyped | +13.4 pts, 26.7% of untyped |
| seaborn            | mega+dev    |              6.9% |         28.1% |            32.9% |                  35.8% | +21.2 pts, 22.7% of untyped | +28.9 pts, 31.1% of untyped |
| aiohttp            | mega+dev    |             23.7% |         53.3% |            60.1% |                  64.6% | +29.7 pts, 38.9% of untyped | +40.9 pts, 53.6% of untyped |
| websockets         | mega+dev    |             13.8% |         53.5% |            62.7% |                  67.6% | +39.7 pts, 46.0% of untyped | +53.8 pts, 62.5% of untyped |
| anyio              | mega+dev    |             27.8% |         51.0% |            55.2% |                  58.0% | +23.2 pts, 32.2% of untyped | +30.2 pts, 41.8% of untyped |
| zarr               | mega+dev    |             21.7% |         59.7% |            62.1% |                  63.5% | +38.0 pts, 48.5% of untyped | +41.8 pts, 53.4% of untyped |
| joblib             | mega+dev    |              0.0% |         23.5% |            31.5% |                  37.2% | +23.4 pts, 23.4% of untyped | +37.2 pts, 37.2% of untyped |
| networkx           | mega+dev    |              0.3% |         17.9% |            28.0% |                  29.3% | +17.7 pts, 17.7% of untyped | +29.0 pts, 29.1% of untyped |
| nibabel            | mega+dev    |              1.0% |         22.9% |            33.0% |                  36.7% | +22.0 pts, 22.2% of untyped | +35.8 pts, 36.1% of untyped |
| narwhals           | mega+dev    |             21.7% |         48.9% |            50.9% |                  52.1% | +27.2 pts, 34.7% of untyped | +30.4 pts, 38.9% of untyped |
| xarray             | mega+dev    |              4.6% |         26.1% |            51.2% |                  53.7% | +21.5 pts, 22.6% of untyped | +49.1 pts, 51.5% of untyped |
| litestar           | mega+dev    |             44.9% |         63.8% |            67.4% |                  69.7% | +18.9 pts, 34.3% of untyped | +24.7 pts, 44.9% of untyped |
| stripe             | mega+dev    |             89.5% |         92.0% |            92.5% |                  94.1% |  +2.4 pts, 23.3% of untyped |  +4.5 pts, 43.3% of untyped |
| celery             | mega+dev    |              0.4% |         13.9% |            17.9% |                  23.8% | +13.5 pts, 13.6% of untyped | +23.4 pts, 23.5% of untyped |
| optuna             | mega+dev    |              7.5% |         48.2% |            54.0% |                  56.6% | +40.8 pts, 44.1% of untyped | +49.1 pts, 53.1% of untyped |
| dask               | mega+dev    |              1.1% |         14.5% |            22.8% |                  26.6% | +13.4 pts, 13.6% of untyped | +25.5 pts, 25.8% of untyped |
| mypy               | mega+dev    |             16.8% |         59.0% |            68.3% |                  71.5% | +42.2 pts, 50.7% of untyped | +54.7 pts, 65.8% of untyped |
| **Total**          | mega+dev    |             11.0% |         35.4% |            47.3% |                  52.2% | +24.3 pts, 27.4% of untyped | +41.1 pts, 46.2% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus             | fix                |  fixed | certain | likely |  guess | broken | left |  typed | bindings | seconds |
| ------------------ | ------------------ | -----: | ------: | -----: | -----: | -----: | ---: | -----: | -------: | ------: |
| standard library   | certain            | 37,451 |  37,451 |        |        |      0 |    0 | 38,780 |  115,001 |   115.5 |
| standard library   | likely             | 44,830 |  37,982 |  6,848 |        |      0 |    0 | 46,159 |  115,001 |   170.0 |
| standard library   | unsafe             | 51,745 |  37,458 |  6,836 |  7,451 |      0 |    0 | 53,074 |  115,001 |   120.1 |
| standard library   | infer-basedpyright | 59,397 |  37,460 |  6,960 | 14,977 |      0 |    4 | 60,726 |  115,001 |   701.6 |
| standard library   | infer-ty           | 57,564 |  37,490 |  6,994 | 13,080 |      0 |    9 | 58,893 |  115,001 |   245.7 |
| standard library   | infer-pyrefly      | 59,854 |  37,449 |  7,011 | 15,394 |      0 |    9 | 61,183 |  115,001 |   267.6 |
| django             | certain            |  2,628 |   2,628 |        |        |      0 |    0 |  2,633 |   17,221 |    14.0 |
| django             | likely             |  3,419 |   2,641 |    778 |        |      0 |    1 |  3,424 |   17,221 |    25.9 |
| django             | unsafe             |  5,523 |   2,629 |    775 |  2,119 |      0 |    0 |  5,528 |   17,221 |    43.3 |
| django             | infer-basedpyright |  5,912 |   2,622 |    768 |  2,522 |      0 |    0 |  5,917 |   17,221 |    94.8 |
| django             | infer-ty           |  5,735 |   2,629 |    775 |  2,331 |      0 |    0 |  5,740 |   17,221 |    76.7 |
| django             | infer-pyrefly      |  6,203 |   2,617 |    772 |  2,814 |      0 |    0 |  6,208 |   17,221 |    77.4 |
| django             | infer-trace        |  6,067 |   2,629 |    786 |  2,652 |      0 |    0 |  6,072 |   17,221 |    13.9 |
| sqlalchemy         | certain            |  2,193 |   2,193 |        |        |      0 |    0 |  4,528 |   15,304 |    23.4 |
| sqlalchemy         | likely             |  2,663 |   2,199 |    464 |        |      0 |    0 |  4,998 |   15,304 |    41.0 |
| sqlalchemy         | unsafe             |  3,346 |   2,193 |    464 |    689 |      0 |    0 |  5,681 |   15,304 |    33.5 |
| sqlalchemy         | infer-basedpyright |  4,053 |   2,195 |    485 |  1,373 |      0 |    0 |  6,388 |   15,304 |   158.7 |
| sqlalchemy         | infer-ty           |  3,997 |   2,196 |    477 |  1,324 |      0 |    0 |  6,332 |   15,304 |    72.8 |
| sqlalchemy         | infer-pyrefly      |  4,324 |   2,195 |    483 |  1,646 |      0 |    0 |  6,659 |   15,304 |    65.4 |
| sqlalchemy         | infer-trace        |  3,499 |   2,193 |    465 |    841 |      0 |    0 |  5,834 |   15,304 |    23.5 |
| pydantic           | certain            |  1,203 |   1,203 |        |        |      0 |    0 |  2,105 |    4,019 |     2.1 |
| pydantic           | likely             |  1,368 |   1,209 |    159 |        |      0 |    0 |  2,270 |    4,019 |     3.7 |
| pydantic           | unsafe             |  1,617 |   1,203 |    158 |    256 |      0 |    0 |  2,519 |    4,019 |     4.1 |
| pydantic           | infer-basedpyright |  1,835 |   1,204 |    157 |    474 |      0 |    0 |  2,737 |    4,019 |    50.8 |
| pydantic           | infer-ty           |  1,784 |   1,204 |    154 |    426 |      0 |    0 |  2,686 |    4,019 |    17.2 |
| pydantic           | infer-pyrefly      |  1,867 |   1,204 |    153 |    510 |      0 |    0 |  2,769 |    4,019 |    18.9 |
| pydantic           | infer-trace        |  1,618 |   1,203 |    158 |    257 |      0 |    0 |  2,520 |    4,019 |     5.0 |
| pandas             | certain            | 18,212 |  18,212 |        |        |      0 |    0 | 19,481 |   79,062 |    59.5 |
| pandas             | likely             | 45,704 |  18,526 | 27,178 |        |      0 |    0 | 46,973 |   79,062 |   136.4 |
| pandas             | unsafe             | 46,951 |  18,210 | 27,136 |  1,605 |      0 |    0 | 48,220 |   79,062 |   214.9 |
| pandas             | infer-basedpyright | 49,394 |  18,198 | 27,147 |  4,049 |      0 |    9 | 50,663 |   79,062 |   651.8 |
| pandas             | infer-ty           | 49,417 |  18,210 | 27,140 |  4,067 |      0 |    0 | 50,686 |   79,062 |   419.3 |
| pandas             | infer-pyrefly      | 51,603 |  18,196 | 27,062 |  6,345 |      0 |    0 | 52,872 |   79,062 |   304.2 |
| pandas             | infer-trace        | 48,217 |  18,212 | 27,007 |  2,998 |      0 |    0 | 49,486 |   79,062 |   141.1 |
| twisted            | certain            |  2,435 |   2,435 |        |        |      0 |    0 |  2,435 |   17,874 |     8.6 |
| twisted            | likely             |  6,170 |   2,588 |  3,582 |        |      0 |    0 |  6,170 |   17,874 |    16.6 |
| twisted            | unsafe             |  7,265 |   2,434 |  3,581 |  1,250 |      0 |    0 |  7,265 |   17,874 |    12.5 |
| twisted            | infer-basedpyright |  8,604 |   2,435 |  3,581 |  2,588 |      0 |    0 |  8,604 |   17,874 |    94.4 |
| twisted            | infer-ty           |  7,647 |   2,434 |  3,583 |  1,630 |      0 |    0 |  7,647 |   17,874 |    41.2 |
| twisted            | infer-pyrefly      |  8,467 |   2,434 |  3,580 |  2,453 |      0 |    0 |  8,467 |   17,874 |    42.5 |
| pip                | certain            |  2,243 |   2,243 |        |        |      0 |    0 |  2,380 |    9,064 |     8.2 |
| pip                | likely             |  2,834 |   2,265 |    569 |        |      0 |    0 |  2,971 |    9,064 |    10.0 |
| pip                | unsafe             |  3,587 |   2,243 |    569 |    775 |      0 |    0 |  3,724 |    9,064 |     9.4 |
| pip                | infer-basedpyright |  4,303 |   2,244 |    564 |  1,495 |      0 |    2 |  4,440 |    9,064 |    71.4 |
| pip                | infer-ty           |  3,875 |   2,244 |    572 |  1,059 |      0 |    5 |  4,012 |    9,064 |    24.3 |
| pip                | infer-pyrefly      |  4,198 |   2,242 |    574 |  1,382 |      0 |    0 |  4,335 |    9,064 |    32.3 |
| structlog          | certain            |     98 |      98 |        |        |      0 |    0 |    207 |      425 |     0.6 |
| structlog          | likely             |    116 |      98 |     18 |        |      0 |    0 |    225 |      425 |     0.8 |
| structlog          | unsafe             |    126 |      98 |     18 |     10 |      0 |    0 |    235 |      425 |     0.9 |
| structlog          | infer-basedpyright |    150 |      98 |     18 |     34 |      0 |    0 |    259 |      425 |     5.3 |
| structlog          | infer-ty           |    137 |      98 |     18 |     21 |      0 |    0 |    246 |      425 |     1.8 |
| structlog          | infer-pyrefly      |    147 |      98 |     18 |     31 |      0 |    0 |    256 |      425 |     2.0 |
| structlog          | infer-trace        |    126 |      98 |     18 |     10 |      0 |    0 |    235 |      425 |     1.3 |
| attrs              | certain            |     93 |      93 |        |        |      0 |    0 |     96 |      396 |     0.8 |
| attrs              | likely             |    102 |      93 |      9 |        |      0 |    0 |    105 |      396 |     1.2 |
| attrs              | unsafe             |    107 |      93 |      9 |      5 |      0 |    0 |    110 |      396 |     1.3 |
| attrs              | infer-basedpyright |    126 |      93 |      9 |     24 |      0 |    0 |    129 |      396 |     6.1 |
| attrs              | infer-ty           |    118 |      93 |      9 |     16 |      0 |    0 |    121 |      396 |     2.3 |
| attrs              | infer-pyrefly      |    123 |      93 |      9 |     21 |      0 |    0 |    126 |      396 |     8.0 |
| attrs              | infer-trace        |    110 |      93 |      9 |      8 |      0 |    0 |    113 |      396 |     0.8 |
| click              | certain            |    311 |     311 |        |        |      0 |    0 |    590 |      887 |     0.9 |
| click              | likely             |    346 |     311 |     35 |        |      0 |    0 |    625 |      887 |     1.3 |
| click              | unsafe             |    375 |     311 |     35 |     29 |      0 |    0 |    654 |      887 |     1.1 |
| click              | infer-basedpyright |    437 |     311 |     32 |     94 |      0 |    0 |    716 |      887 |     9.8 |
| click              | infer-ty           |    453 |     311 |     29 |    113 |      0 |    0 |    732 |      887 |     3.6 |
| click              | infer-pyrefly      |    460 |     311 |     32 |    117 |      0 |    0 |    739 |      887 |     3.2 |
| click              | infer-trace        |    375 |     311 |     35 |     29 |      0 |    0 |    654 |      887 |     1.6 |
| hypercorn          | certain            |    137 |     137 |        |        |      0 |    0 |    307 |      525 |     0.9 |
| hypercorn          | likely             |    162 |     137 |     25 |        |      0 |    0 |    332 |      525 |     0.8 |
| hypercorn          | unsafe             |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     0.9 |
| hypercorn          | infer-basedpyright |    223 |     137 |     20 |     66 |      0 |    0 |    393 |      525 |     7.1 |
| hypercorn          | infer-ty           |    232 |     137 |     20 |     75 |      0 |    0 |    402 |      525 |     2.3 |
| hypercorn          | infer-pyrefly      |    248 |     138 |     25 |     85 |      0 |    0 |    418 |      525 |     2.4 |
| hypercorn          | infer-trace        |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     2.2 |
| starlette          | certain            |    322 |     322 |        |        |      0 |    0 |    407 |      829 |     0.7 |
| starlette          | likely             |    400 |     324 |     76 |        |      0 |    0 |    485 |      829 |     1.3 |
| starlette          | unsafe             |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     1.0 |
| starlette          | infer-basedpyright |    522 |     322 |     75 |    125 |      0 |    0 |    607 |      829 |    10.4 |
| starlette          | infer-ty           |    508 |     322 |     75 |    111 |      0 |    0 |    593 |      829 |     3.4 |
| starlette          | infer-pyrefly      |    510 |     322 |     75 |    113 |      0 |    0 |    595 |      829 |     3.3 |
| starlette          | infer-trace        |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     1.4 |
| werkzeug           | certain            |    545 |     545 |        |        |      0 |    0 |    761 |    1,509 |     1.0 |
| werkzeug           | likely             |    623 |     546 |     77 |        |      0 |    0 |    839 |    1,509 |     1.8 |
| werkzeug           | unsafe             |    683 |     545 |     77 |     61 |      0 |    0 |    899 |    1,509 |     1.4 |
| werkzeug           | infer-basedpyright |    798 |     545 |     73 |    180 |      0 |    0 |  1,014 |    1,509 |     9.8 |
| werkzeug           | infer-ty           |    824 |     545 |     75 |    204 |      0 |    0 |  1,040 |    1,509 |     5.0 |
| werkzeug           | infer-pyrefly      |    880 |     546 |     73 |    261 |      0 |    0 |  1,096 |    1,509 |     4.9 |
| werkzeug           | infer-trace        |    683 |     545 |     77 |     61 |      0 |    0 |    899 |    1,509 |     2.4 |
| mkdocs             | certain            |    828 |     828 |        |        |      0 |    0 |    939 |    2,443 |     1.4 |
| mkdocs             | likely             |  1,265 |     863 |    402 |        |      0 |    0 |  1,376 |    2,443 |     2.4 |
| mkdocs             | unsafe             |  1,392 |     828 |    402 |    162 |      0 |    0 |  1,503 |    2,443 |     3.4 |
| mkdocs             | infer-basedpyright |  1,484 |     828 |    400 |    256 |      0 |    0 |  1,595 |    2,443 |    21.3 |
| mkdocs             | infer-ty           |  1,500 |     828 |    403 |    269 |      0 |    0 |  1,611 |    2,443 |     8.4 |
| mkdocs             | infer-pyrefly      |  1,561 |     828 |    403 |    330 |      0 |    0 |  1,672 |    2,443 |     8.7 |
| mkdocs             | infer-trace        |  1,404 |     829 |    402 |    173 |      0 |    0 |  1,515 |    2,443 |     3.2 |
| httpx              | certain            |    240 |     240 |        |        |      0 |    0 |    278 |      607 |     0.6 |
| httpx              | likely             |    310 |     250 |     60 |        |      0 |    0 |    348 |      607 |     1.2 |
| httpx              | unsafe             |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     1.9 |
| httpx              | infer-basedpyright |    411 |     240 |     59 |    112 |      0 |    0 |    449 |      607 |    11.8 |
| httpx              | infer-ty           |    394 |     241 |     59 |     94 |      0 |    0 |    432 |      607 |     7.5 |
| httpx              | infer-pyrefly      |    408 |     241 |     60 |    107 |      0 |    0 |    446 |      607 |     3.4 |
| httpx              | infer-trace        |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     2.0 |
| black              | certain            |    714 |     714 |        |        |      0 |    0 |    954 |    1,513 |     0.9 |
| black              | likely             |    839 |     726 |    113 |        |      0 |    0 |  1,079 |    1,513 |     1.3 |
| black              | unsafe             |    883 |     714 |    113 |     56 |      0 |    0 |  1,123 |    1,513 |     1.2 |
| black              | infer-basedpyright |  1,042 |     714 |    112 |    216 |      0 |    0 |  1,282 |    1,513 |     9.3 |
| black              | infer-ty           |  1,072 |     714 |    111 |    247 |      0 |    0 |  1,312 |    1,513 |     4.7 |
| black              | infer-pyrefly      |  1,084 |     714 |    110 |    260 |      0 |    0 |  1,324 |    1,513 |     2.5 |
| black              | infer-trace        |    883 |     714 |    113 |     56 |      0 |    0 |  1,123 |    1,513 |     0.9 |
| fastapi            | certain            |    265 |     265 |        |        |      0 |    0 |    802 |    1,279 |     1.7 |
| fastapi            | likely             |    310 |     271 |     39 |        |      0 |    0 |    847 |    1,279 |     4.5 |
| fastapi            | unsafe             |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     3.1 |
| fastapi            | infer-basedpyright |    379 |     265 |     37 |     77 |      0 |    0 |    916 |    1,279 |    17.8 |
| fastapi            | infer-ty           |    379 |     265 |     37 |     77 |      0 |    0 |    916 |    1,279 |    11.2 |
| fastapi            | infer-pyrefly      |    402 |     265 |     38 |     99 |      0 |    0 |    939 |    1,279 |     9.2 |
| fastapi            | infer-trace        |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     2.1 |
| cattrs             | certain            |    114 |     114 |        |        |      0 |    0 |    153 |      559 |     0.8 |
| cattrs             | likely             |    153 |     119 |     34 |        |      0 |    0 |    192 |      559 |     1.4 |
| cattrs             | unsafe             |    167 |     117 |     32 |     18 |      0 |    0 |    206 |      559 |     1.6 |
| cattrs             | infer-basedpyright |    200 |     116 |     31 |     53 |      0 |    0 |    239 |      559 |    12.0 |
| cattrs             | infer-ty           |    203 |     114 |     31 |     58 |      0 |    0 |    242 |      559 |     3.7 |
| cattrs             | infer-pyrefly      |    211 |     114 |     31 |     66 |      0 |    0 |    250 |      559 |     7.0 |
| cattrs             | infer-trace        |    167 |     117 |     32 |     18 |      0 |    0 |    206 |      559 |     1.0 |
| pytest             | certain            |  1,381 |   1,381 |        |        |      0 |    0 |  1,796 |    3,418 |     2.4 |
| pytest             | likely             |  1,551 |   1,385 |    166 |        |      0 |    0 |  1,966 |    3,418 |     3.3 |
| pytest             | unsafe             |  1,693 |   1,381 |    166 |    146 |      0 |    0 |  2,108 |    3,418 |     3.5 |
| pytest             | infer-basedpyright |  2,019 |   1,381 |    178 |    460 |      0 |    0 |  2,434 |    3,418 |    28.7 |
| pytest             | infer-ty           |  2,026 |   1,381 |    179 |    466 |      0 |    0 |  2,441 |    3,418 |     6.4 |
| pytest             | infer-pyrefly      |  2,096 |   1,381 |    180 |    535 |      0 |    0 |  2,511 |    3,418 |    13.6 |
| pytest             | infer-trace        |  1,710 |   1,381 |    166 |    163 |      0 |    0 |  2,125 |    3,418 |     3.1 |
| botocore           | certain            |    548 |     548 |        |        |      0 |    0 |    566 |    3,806 |     3.6 |
| botocore           | likely             |    747 |     555 |    192 |        |      0 |    0 |    765 |    3,806 |     6.5 |
| botocore           | unsafe             |  1,199 |     546 |    192 |    461 |      0 |    0 |  1,217 |    3,806 |     5.5 |
| botocore           | infer-basedpyright |  1,334 |     541 |    192 |    601 |      0 |    0 |  1,352 |    3,806 |    33.2 |
| botocore           | infer-ty           |  1,256 |     546 |    191 |    519 |      0 |    0 |  1,274 |    3,806 |    15.8 |
| botocore           | infer-pyrefly      |  1,320 |     541 |    192 |    587 |      0 |    0 |  1,338 |    3,806 |    17.3 |
| botocore           | infer-trace        |  1,531 |     546 |    203 |    782 |      0 |    0 |  1,549 |    3,806 |     6.3 |
| uvicorn            | certain            |    236 |     236 |        |        |      0 |    0 |    387 |      640 |     0.9 |
| uvicorn            | likely             |    269 |     236 |     33 |        |      0 |    0 |    420 |      640 |     1.0 |
| uvicorn            | unsafe             |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     1.2 |
| uvicorn            | infer-basedpyright |    378 |     236 |     33 |    109 |      0 |    0 |    529 |      640 |     8.1 |
| uvicorn            | infer-ty           |    362 |     237 |     33 |     92 |      0 |    0 |    513 |      640 |     2.6 |
| uvicorn            | infer-pyrefly      |    383 |     237 |     33 |    113 |      0 |    0 |    534 |      640 |     2.9 |
| uvicorn            | infer-trace        |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     2.5 |
| mcp                | certain            |    720 |     720 |        |        |      0 |    0 |  1,483 |    2,483 |     2.0 |
| mcp                | likely             |    887 |     725 |    162 |        |      0 |    0 |  1,650 |    2,483 |     3.2 |
| mcp                | unsafe             |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     3.8 |
| mcp                | infer-basedpyright |  1,170 |     721 |    165 |    284 |      0 |    0 |  1,933 |    2,483 |    21.5 |
| mcp                | infer-ty           |  1,165 |     721 |    163 |    281 |      0 |    0 |  1,928 |    2,483 |    13.8 |
| mcp                | infer-pyrefly      |  1,211 |     721 |    158 |    332 |      0 |    0 |  1,974 |    2,483 |    15.2 |
| mcp                | infer-trace        |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     2.9 |
| requests           | certain            |     96 |      96 |        |        |      0 |    0 |    256 |      559 |     0.8 |
| requests           | likely             |    107 |      96 |     11 |        |      0 |    0 |    267 |      559 |     0.9 |
| requests           | unsafe             |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     1.2 |
| requests           | infer-basedpyright |    220 |      96 |      9 |    115 |      0 |    0 |    380 |      559 |     9.4 |
| requests           | infer-ty           |    223 |      96 |      9 |    118 |      0 |    0 |    383 |      559 |     4.0 |
| requests           | infer-pyrefly      |    241 |      96 |      9 |    136 |      0 |    0 |    401 |      559 |     3.8 |
| requests           | infer-trace        |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     1.6 |
| rich               | certain            |  1,022 |   1,022 |        |        |      0 |    0 |  1,360 |    2,516 |     1.2 |
| rich               | likely             |  1,333 |   1,033 |    300 |        |      0 |    0 |  1,671 |    2,516 |     2.5 |
| rich               | unsafe             |  1,455 |   1,022 |    298 |    135 |      0 |    0 |  1,793 |    2,516 |     1.9 |
| rich               | infer-basedpyright |  1,773 |   1,022 |    292 |    459 |      0 |    0 |  2,111 |    2,516 |    16.8 |
| rich               | infer-ty           |  1,739 |   1,022 |    301 |    416 |      0 |    0 |  2,077 |    2,516 |     7.1 |
| rich               | infer-pyrefly      |  1,823 |   1,022 |    306 |    495 |      0 |    0 |  2,161 |    2,516 |     5.7 |
| rich               | infer-trace        |  1,455 |   1,022 |    298 |    135 |      0 |    0 |  1,793 |    2,516 |     2.5 |
| urllib3            | certain            |    259 |     259 |        |        |      0 |    0 |    480 |      855 |     1.0 |
| urllib3            | likely             |    302 |     263 |     39 |        |      0 |    0 |    523 |      855 |     1.1 |
| urllib3            | unsafe             |    338 |     259 |     39 |     40 |      0 |    0 |    559 |      855 |     2.8 |
| urllib3            | infer-basedpyright |    412 |     259 |     37 |    116 |      0 |    0 |    633 |      855 |    13.1 |
| urllib3            | infer-ty           |    417 |     259 |     37 |    121 |      0 |    0 |    638 |      855 |     4.2 |
| urllib3            | infer-pyrefly      |    434 |     259 |     37 |    138 |      0 |    0 |    655 |      855 |     3.1 |
| urllib3            | infer-trace        |    338 |     259 |     39 |     40 |      0 |    0 |    559 |      855 |     2.2 |
| sqlmodel           | certain            |     11 |      11 |        |        |      0 |    0 |     50 |      164 |     0.9 |
| sqlmodel           | likely             |     16 |      11 |      5 |        |      0 |    0 |     55 |      164 |     1.3 |
| sqlmodel           | unsafe             |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     4.7 |
| sqlmodel           | infer-basedpyright |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     8.7 |
| sqlmodel           | infer-ty           |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     3.4 |
| sqlmodel           | infer-pyrefly      |     30 |      11 |      5 |     14 |      0 |    0 |     69 |      164 |     6.6 |
| sqlmodel           | infer-trace        |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     1.7 |
| marshmallow        | certain            |     51 |      51 |        |        |      0 |    0 |    127 |      378 |     1.2 |
| marshmallow        | likely             |     56 |      51 |      5 |        |      0 |    0 |    132 |      378 |     0.7 |
| marshmallow        | unsafe             |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     4.8 |
| marshmallow        | infer-basedpyright |    119 |      51 |      5 |     63 |      0 |    0 |    195 |      378 |    19.3 |
| marshmallow        | infer-ty           |    118 |      51 |      5 |     62 |      0 |    0 |    194 |      378 |     2.1 |
| marshmallow        | infer-pyrefly      |    125 |      51 |      5 |     69 |      0 |    0 |    201 |      378 |     6.9 |
| marshmallow        | infer-trace        |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     1.4 |
| textual            | certain            |  2,834 |   2,834 |        |        |      0 |    0 |  4,028 |    7,677 |     3.0 |
| textual            | likely             |  3,378 |   2,861 |    517 |        |      0 |    0 |  4,572 |    7,677 |     4.7 |
| textual            | unsafe             |  3,613 |   2,834 |    514 |    265 |      0 |    0 |  4,807 |    7,677 |     4.5 |
| textual            | infer-basedpyright |  4,700 |   2,834 |    556 |  1,310 |      0 |    0 |  5,894 |    7,677 |    35.5 |
| textual            | infer-ty           |  4,831 |   2,834 |    565 |  1,432 |      0 |    0 |  6,025 |    7,677 |    16.4 |
| textual            | infer-pyrefly      |  4,939 |   2,834 |    565 |  1,540 |      0 |    0 |  6,133 |    7,677 |    15.6 |
| pdm                | certain            |  1,246 |   1,246 |        |        |      0 |    0 |  1,607 |    3,079 |     3.6 |
| pdm                | likely             |  1,474 |   1,262 |    212 |        |      0 |    0 |  1,835 |    3,079 |     3.8 |
| pdm                | unsafe             |  1,611 |   1,246 |    210 |    155 |      0 |    0 |  1,972 |    3,079 |     5.8 |
| pdm                | infer-basedpyright |  1,939 |   1,251 |    212 |    476 |      0 |    0 |  2,300 |    3,079 |    24.2 |
| pdm                | infer-ty           |  1,984 |   1,251 |    212 |    521 |      0 |    0 |  2,345 |    3,079 |    13.8 |
| pdm                | infer-pyrefly      |  2,044 |   1,251 |    213 |    580 |      0 |    0 |  2,405 |    3,079 |    16.6 |
| pdm                | infer-trace        |  1,611 |   1,246 |    210 |    155 |      0 |    0 |  1,972 |    3,079 |     5.7 |
| strawberry-graphql | certain            |    662 |     662 |        |        |      0 |    0 |  1,438 |    2,582 |     4.4 |
| strawberry-graphql | likely             |    848 |     663 |    185 |        |      0 |    0 |  1,624 |    2,582 |     4.7 |
| strawberry-graphql | unsafe             |    903 |     662 |    185 |     56 |      0 |    0 |  1,679 |    2,582 |     7.3 |
| strawberry-graphql | infer-basedpyright |  1,044 |     664 |    183 |    197 |      0 |    0 |  1,820 |    2,582 |    33.0 |
| strawberry-graphql | infer-ty           |  1,047 |     664 |    182 |    201 |      0 |    0 |  1,823 |    2,582 |    21.2 |
| strawberry-graphql | infer-pyrefly      |  1,045 |     663 |    181 |    201 |      0 |    0 |  1,821 |    2,582 |    13.6 |
| strawberry-graphql | infer-trace        |    903 |     662 |    185 |     56 |      0 |    0 |  1,679 |    2,582 |     4.3 |
| pygments           | certain            |    736 |     736 |        |        |      0 |    0 |    736 |    7,666 |     3.1 |
| pygments           | likely             |    858 |     739 |    119 |        |      0 |    0 |    858 |    7,666 |     5.4 |
| pygments           | unsafe             |  5,353 |     736 |    119 |  4,498 |      0 |    0 |  5,353 |    7,666 |    11.9 |
| pygments           | infer-basedpyright |  5,446 |     736 |    121 |  4,589 |      0 |    0 |  5,446 |    7,666 |    48.5 |
| pygments           | infer-ty           |  5,450 |     736 |    121 |  4,593 |      0 |    0 |  5,450 |    7,666 |    22.3 |
| pygments           | infer-pyrefly      |  5,518 |     736 |    122 |  4,660 |      0 |    0 |  5,518 |    7,666 |    22.2 |
| pygments           | infer-trace        |  5,463 |     731 |    129 |  4,603 |      0 |    0 |  5,463 |    7,666 |    15.3 |
| streamlink         | certain            |    706 |     706 |        |        |      0 |    0 |  2,968 |    5,291 |     4.1 |
| streamlink         | likely             |    845 |     710 |    135 |        |      0 |    0 |  3,107 |    5,291 |     3.6 |
| streamlink         | unsafe             |  1,285 |     706 |    135 |    444 |      0 |    0 |  3,547 |    5,291 |     3.2 |
| streamlink         | infer-basedpyright |  1,630 |     709 |    148 |    773 |      0 |    0 |  3,892 |    5,291 |    29.4 |
| streamlink         | infer-ty           |  1,526 |     708 |    144 |    674 |      0 |    0 |  3,788 |    5,291 |    13.3 |
| streamlink         | infer-pyrefly      |  1,558 |     709 |    144 |    705 |      0 |    0 |  3,820 |    5,291 |    14.8 |
| streamlink         | infer-trace        |  1,293 |     706 |    135 |    452 |      0 |    0 |  3,555 |    5,291 |     4.9 |
| sphinx             | certain            |  3,417 |   3,417 |        |        |      0 |    0 |  4,345 |    8,901 |     5.0 |
| sphinx             | likely             |  3,980 |   3,435 |    545 |        |      0 |    0 |  4,908 |    8,901 |     7.3 |
| sphinx             | unsafe             |  4,364 |   3,417 |    543 |    404 |      0 |    0 |  5,292 |    8,901 |     8.6 |
| sphinx             | infer-basedpyright |  5,099 |   3,418 |    541 |  1,140 |      0 |    0 |  6,027 |    8,901 |    56.5 |
| sphinx             | infer-ty           |  5,213 |   3,417 |    534 |  1,262 |      0 |    0 |  6,141 |    8,901 |    23.6 |
| sphinx             | infer-pyrefly      |  5,329 |   3,418 |    535 |  1,376 |      0 |    0 |  6,257 |    8,901 |    22.7 |
| sphinx             | infer-trace        |  4,364 |   3,417 |    543 |    404 |      0 |    0 |  5,292 |    8,901 |    10.8 |
| tox                | certain            |    995 |     995 |        |        |      0 |    0 |  1,331 |    2,098 |     2.0 |
| tox                | likely             |  1,100 |     998 |    102 |        |      0 |    0 |  1,436 |    2,098 |     2.1 |
| tox                | unsafe             |  1,154 |     995 |    102 |     57 |      0 |    0 |  1,490 |    2,098 |     5.1 |
| tox                | infer-basedpyright |  1,360 |     997 |    107 |    256 |      0 |    0 |  1,696 |    2,098 |    12.9 |
| tox                | infer-ty           |  1,392 |     997 |    104 |    291 |      0 |    0 |  1,728 |    2,098 |     9.8 |
| tox                | infer-pyrefly      |  1,432 |     997 |    104 |    331 |      0 |    0 |  1,768 |    2,098 |     9.1 |
| tox                | infer-trace        |  1,154 |     995 |    102 |     57 |      0 |    0 |  1,490 |    2,098 |     1.7 |
| trio               | certain            |  1,117 |   1,117 |        |        |      0 |    0 |  1,648 |    3,531 |     2.9 |
| trio               | likely             |  1,448 |   1,122 |    326 |        |      0 |    0 |  1,979 |    3,531 |     4.5 |
| trio               | unsafe             |  1,509 |   1,117 |    326 |     66 |      0 |    0 |  2,040 |    3,531 |     5.3 |
| trio               | infer-basedpyright |  1,767 |   1,118 |    333 |    316 |      0 |    0 |  2,298 |    3,531 |    28.2 |
| trio               | infer-ty           |  1,893 |   1,118 |    333 |    442 |      0 |    0 |  2,424 |    3,531 |    18.3 |
| trio               | infer-pyrefly      |  1,998 |   1,118 |    333 |    547 |      0 |    0 |  2,529 |    3,531 |     9.8 |
| trio               | infer-trace        |  1,509 |   1,117 |    326 |     66 |      0 |    0 |  2,040 |    3,531 |    12.4 |
| langchain-core     | certain            |  1,702 |   1,702 |        |        |      0 |    0 |  2,668 |    4,696 |     6.4 |
| langchain-core     | likely             |  1,875 |   1,709 |    166 |        |      0 |    0 |  2,841 |    4,696 |     8.0 |
| langchain-core     | unsafe             |  2,009 |   1,702 |    166 |    141 |      0 |    0 |  2,975 |    4,696 |    11.9 |
| langchain-core     | infer-basedpyright |  2,245 |   1,702 |    166 |    377 |      0 |    0 |  3,211 |    4,696 |    35.2 |
| langchain-core     | infer-ty           |  2,259 |   1,702 |    171 |    386 |      0 |    0 |  3,225 |    4,696 |    19.7 |
| langchain-core     | infer-pyrefly      |  2,353 |   1,702 |    174 |    477 |      0 |    0 |  3,319 |    4,696 |    19.4 |
| langchain-core     | infer-trace        |  2,009 |   1,702 |    166 |    141 |      0 |    0 |  2,975 |    4,696 |     5.7 |
| matplotlib         | certain            |  7,665 |   7,665 |        |        |      0 |    0 |  7,843 |   24,261 |    41.3 |
| matplotlib         | likely             |  9,806 |   7,742 |  2,064 |        |      0 |    0 |  9,984 |   24,261 |    70.2 |
| matplotlib         | unsafe             | 10,417 |   7,674 |  2,060 |    683 |      0 |    0 | 10,595 |   24,261 |    69.2 |
| matplotlib         | infer-basedpyright | 11,914 |   7,684 |  2,122 |  2,108 |      0 |    0 | 12,092 |   24,261 |   262.0 |
| matplotlib         | infer-ty           | 11,923 |   7,674 |  2,123 |  2,126 |      0 |    0 | 12,101 |   24,261 |   154.8 |
| matplotlib         | infer-pyrefly      | 12,993 |   7,670 |  2,109 |  3,214 |      0 |    0 | 13,171 |   24,261 |   156.6 |
| pint               | certain            |    650 |     650 |        |        |      0 |    0 |    815 |    3,243 |     4.8 |
| pint               | likely             |    929 |     656 |    273 |        |      0 |    0 |  1,094 |    3,243 |     4.5 |
| pint               | unsafe             |    978 |     650 |    273 |     55 |      0 |    0 |  1,143 |    3,243 |    13.2 |
| pint               | infer-basedpyright |  1,225 |     651 |    277 |    297 |      0 |    0 |  1,390 |    3,243 |    67.4 |
| pint               | infer-ty           |  1,134 |     651 |    274 |    209 |      0 |    0 |  1,299 |    3,243 |    23.3 |
| pint               | infer-pyrefly      |  1,369 |     651 |    278 |    440 |      0 |    0 |  1,534 |    3,243 |    16.6 |
| pint               | infer-trace        |    985 |     650 |    273 |     62 |      0 |    0 |  1,150 |    3,243 |    10.2 |
| altair             | certain            |    389 |     389 |        |        |      0 |    0 |  2,071 |    3,383 |    11.3 |
| altair             | likely             |    441 |     389 |     52 |        |      0 |    0 |  2,123 |    3,383 |     9.2 |
| altair             | unsafe             |    454 |     389 |     52 |     13 |      0 |    0 |  2,136 |    3,383 |    38.4 |
| altair             | infer-basedpyright |    531 |     389 |     53 |     89 |      0 |    0 |  2,213 |    3,383 |    60.8 |
| altair             | infer-ty           |    517 |     389 |     52 |     76 |      0 |    0 |  2,199 |    3,383 |    25.0 |
| altair             | infer-pyrefly      |    555 |     389 |     52 |    114 |      0 |    0 |  2,237 |    3,383 |    36.4 |
| altair             | infer-trace        |    460 |     389 |     53 |     18 |      0 |    0 |  2,142 |    3,383 |    10.9 |
| seaborn            | certain            |    658 |     658 |        |        |      0 |    0 |    873 |    3,110 |     6.6 |
| seaborn            | likely             |    807 |     667 |    140 |        |      0 |    0 |  1,022 |    3,110 |    10.3 |
| seaborn            | unsafe             |    899 |     658 |    140 |    101 |      0 |    0 |  1,114 |    3,110 |    13.2 |
| seaborn            | infer-basedpyright |  1,050 |     658 |    139 |    253 |      0 |    0 |  1,265 |    3,110 |    90.4 |
| seaborn            | infer-ty           |    987 |     657 |    141 |    189 |      0 |    0 |  1,202 |    3,110 |    27.0 |
| seaborn            | infer-pyrefly      |  1,092 |     658 |    139 |    295 |      0 |    0 |  1,307 |    3,110 |    38.8 |
| seaborn            | infer-trace        |    953 |     662 |    140 |    151 |      0 |    0 |  1,168 |    3,110 |    10.5 |
| aiohttp            | certain            |    722 |     722 |        |        |      0 |    0 |  1,298 |    2,433 |     2.3 |
| aiohttp            | likely             |    886 |     730 |    156 |        |      0 |    0 |  1,462 |    2,433 |     3.2 |
| aiohttp            | unsafe             |    996 |     722 |    156 |    118 |      0 |    0 |  1,572 |    2,433 |     3.9 |
| aiohttp            | infer-basedpyright |  1,253 |     724 |    153 |    376 |      0 |    0 |  1,829 |    2,433 |    23.5 |
| aiohttp            | infer-ty           |  1,276 |     724 |    152 |    400 |      0 |    0 |  1,852 |    2,433 |    15.9 |
| aiohttp            | infer-pyrefly      |  1,300 |     724 |    150 |    426 |      0 |    0 |  1,876 |    2,433 |    11.7 |
| aiohttp            | infer-trace        |    996 |     722 |    156 |    118 |      0 |    0 |  1,572 |    2,433 |     4.7 |
| websockets         | certain            |    364 |     364 |        |        |      0 |    0 |    491 |      918 |     0.8 |
| websockets         | likely             |    449 |     367 |     82 |        |      0 |    0 |    576 |      918 |     1.6 |
| websockets         | unsafe             |    494 |     364 |     82 |     48 |      0 |    0 |    621 |      918 |     2.1 |
| websockets         | infer-basedpyright |    607 |     366 |     80 |    161 |      0 |    0 |    734 |      918 |    12.4 |
| websockets         | infer-ty           |    613 |     366 |     82 |    165 |      0 |    0 |    740 |      918 |     4.7 |
| websockets         | infer-pyrefly      |    604 |     366 |     82 |    156 |      0 |    0 |    731 |      918 |     3.9 |
| websockets         | infer-trace        |    494 |     364 |     82 |     48 |      0 |    0 |    621 |      918 |     4.9 |
| anyio              | certain            |    230 |     230 |        |        |      0 |    0 |    505 |      990 |     2.0 |
| anyio              | likely             |    271 |     230 |     41 |        |      0 |    0 |    546 |      990 |     2.7 |
| anyio              | unsafe             |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     2.7 |
| anyio              | infer-basedpyright |    385 |     230 |     44 |    111 |      0 |    0 |    660 |      990 |    14.8 |
| anyio              | infer-ty           |    408 |     230 |     44 |    134 |      0 |    0 |    683 |      990 |     7.7 |
| anyio              | infer-pyrefly      |    444 |     230 |     44 |    170 |      0 |    0 |    719 |      990 |     6.7 |
| anyio              | infer-trace        |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     2.8 |
| zarr               | certain            |  1,169 |   1,169 |        |        |      0 |    0 |  1,837 |    3,079 |     2.2 |
| zarr               | likely             |  1,244 |   1,169 |     75 |        |      0 |    0 |  1,912 |    3,079 |     3.2 |
| zarr               | unsafe             |  1,287 |   1,169 |     75 |     43 |      0 |    0 |  1,955 |    3,079 |     3.9 |
| zarr               | infer-basedpyright |  1,664 |   1,169 |     84 |    411 |      0 |    0 |  2,332 |    3,079 |    40.3 |
| zarr               | infer-ty           |  1,641 |   1,169 |     83 |    389 |      0 |    0 |  2,309 |    3,079 |     8.8 |
| zarr               | infer-pyrefly      |  1,753 |   1,169 |     85 |    499 |      0 |    0 |  2,421 |    3,079 |     9.2 |
| zarr               | infer-trace        |  1,287 |   1,169 |     75 |     43 |      0 |    0 |  1,955 |    3,079 |     5.7 |
| joblib             | certain            |    525 |     525 |        |        |      0 |    0 |    526 |    2,241 |     2.8 |
| joblib             | likely             |    705 |     530 |    175 |        |      0 |    0 |    706 |    2,241 |     2.8 |
| joblib             | unsafe             |    833 |     524 |    175 |    134 |      0 |    0 |    834 |    2,241 |     9.6 |
| joblib             | infer-basedpyright |    944 |     524 |    174 |    246 |      0 |    0 |    945 |    2,241 |    33.8 |
| joblib             | infer-ty           |    891 |     524 |    175 |    192 |      0 |    0 |    892 |    2,241 |    15.4 |
| joblib             | infer-pyrefly      |    943 |     522 |    174 |    247 |      0 |    0 |    944 |    2,241 |    12.4 |
| joblib             | infer-trace        |    845 |     524 |    177 |    144 |      0 |    0 |    846 |    2,241 |     6.4 |
| networkx           | certain            |  3,975 |   3,975 |        |        |      0 |    0 |  4,037 |   22,518 |    16.1 |
| networkx           | likely             |  6,235 |   4,035 |  2,200 |        |      0 |    0 |  6,297 |   22,518 |    25.5 |
| networkx           | unsafe             |  6,535 |   3,980 |  2,197 |    358 |      0 |    0 |  6,597 |   22,518 |    47.5 |
| networkx           | infer-basedpyright |  7,547 |   3,980 |  2,224 |  1,343 |      0 |    0 |  7,609 |   22,518 |   232.4 |
| networkx           | infer-ty           |  6,979 |   3,980 |  2,201 |    798 |      0 |    0 |  7,041 |   22,518 |    65.4 |
| networkx           | infer-pyrefly      |  7,254 |   3,977 |  2,202 |  1,075 |      0 |    0 |  7,316 |   22,518 |   137.0 |
| networkx           | infer-trace        |  6,955 |   3,980 |  2,207 |    768 |      0 |    0 |  7,017 |   22,518 |    21.2 |
| nibabel            | certain            |  1,878 |   1,878 |        |        |      0 |    0 |  1,960 |    8,550 |     5.2 |
| nibabel            | likely             |  2,737 |   1,905 |    832 |        |      0 |    0 |  2,819 |    8,550 |     9.4 |
| nibabel            | unsafe             |  3,060 |   1,878 |    828 |    354 |      0 |    0 |  3,142 |    8,550 |    11.4 |
| nibabel            | infer-basedpyright |  3,620 |   1,878 |    851 |    891 |      0 |    0 |  3,702 |    8,550 |    97.2 |
| nibabel            | infer-ty           |  3,583 |   1,878 |    874 |    831 |      0 |    0 |  3,665 |    8,550 |    86.3 |
| nibabel            | infer-pyrefly      |  4,309 |   1,876 |    877 |  1,556 |      0 |    0 |  4,391 |    8,550 |    38.6 |
| nibabel            | infer-trace        |  3,137 |   1,879 |    831 |    427 |      0 |    0 |  3,219 |    8,550 |     8.3 |
| narwhals           | certain            |  1,082 |   1,082 |        |        |      0 |    0 |  1,947 |    3,985 |     3.0 |
| narwhals           | likely             |  1,164 |   1,083 |     81 |        |      0 |    0 |  2,029 |    3,985 |    10.5 |
| narwhals           | unsafe             |  1,213 |   1,082 |     81 |     50 |      0 |    0 |  2,078 |    3,985 |    18.7 |
| narwhals           | infer-basedpyright |  1,740 |   1,083 |     85 |    572 |      0 |    0 |  2,605 |    3,985 |    56.6 |
| narwhals           | infer-ty           |  1,674 |   1,083 |     97 |    494 |      0 |    0 |  2,539 |    3,985 |    31.9 |
| narwhals           | infer-pyrefly      |  1,724 |   1,082 |     89 |    553 |      0 |    0 |  2,589 |    3,985 |    31.9 |
| narwhals           | infer-trace        |  1,213 |   1,082 |     81 |     50 |      0 |    0 |  2,078 |    3,985 |    14.6 |
| xarray             | certain            |  4,815 |   4,815 |        |        |      0 |    0 |  5,844 |   22,373 |    29.3 |
| xarray             | likely             | 10,437 |   4,884 |  5,553 |        |      0 |    0 | 11,466 |   22,373 |    42.8 |
| xarray             | unsafe             | 10,994 |   4,815 |  5,546 |    633 |      0 |    0 | 12,023 |   22,373 |    95.8 |
| xarray             | infer-basedpyright | 12,962 |   4,815 |  5,560 |  2,587 |      0 |    0 | 13,991 |   22,373 |   288.5 |
| xarray             | infer-ty           | 13,028 |   4,815 |  5,545 |  2,668 |      0 |    0 | 14,057 |   22,373 |   156.8 |
| xarray             | infer-pyrefly      | 13,793 |   4,816 |  5,547 |  3,430 |      0 |    0 | 14,822 |   22,373 |   134.5 |
| xarray             | infer-trace        | 11,013 |   4,815 |  5,546 |    652 |      0 |    0 | 12,042 |   22,373 |    36.9 |
| litestar           | certain            |    653 |     653 |        |        |      0 |    0 |  2,207 |    3,459 |     4.8 |
| litestar           | likely             |    779 |     655 |    124 |        |      0 |    0 |  2,333 |    3,459 |     6.9 |
| litestar           | unsafe             |    856 |     653 |    124 |     79 |      0 |    0 |  2,410 |    3,459 |    21.3 |
| litestar           | infer-basedpyright |  1,060 |     654 |    128 |    278 |      0 |    0 |  2,614 |    3,459 |    60.6 |
| litestar           | infer-ty           |  1,073 |     653 |    131 |    289 |      0 |    0 |  2,627 |    3,459 |    16.3 |
| litestar           | infer-pyrefly      |  1,125 |     654 |    131 |    340 |      0 |    0 |  2,679 |    3,459 |    37.0 |
| litestar           | infer-trace        |    856 |     653 |    124 |     79 |      0 |    0 |  2,410 |    3,459 |     5.3 |
| stripe             | certain            |    781 |     781 |        |        |      0 |    0 | 29,531 |   32,107 |    10.0 |
| stripe             | likely             |    948 |     781 |    167 |        |      0 |    0 | 29,698 |   32,107 |    13.4 |
| stripe             | unsafe             |  1,452 |     781 |    167 |    504 |      0 |    0 | 30,202 |   32,107 |    17.4 |
| stripe             | infer-basedpyright |  2,158 |     781 |    162 |  1,215 |      0 |    0 | 30,908 |   32,107 |  1651.0 |
| stripe             | infer-ty           |  1,499 |     781 |    162 |    556 |      0 |    0 | 30,249 |   32,107 |    32.2 |
| stripe             | infer-pyrefly      |  2,191 |     781 |    162 |  1,248 |      0 |    0 | 30,941 |   32,107 |    33.1 |
| celery             | certain            |    508 |     508 |        |        |      0 |    0 |    524 |    3,764 |    11.4 |
| celery             | likely             |    657 |     515 |    142 |        |      0 |    0 |    673 |    3,764 |    11.7 |
| celery             | unsafe             |    880 |     508 |    142 |    230 |      0 |    0 |    896 |    3,764 |    18.8 |
| celery             | infer-basedpyright |  1,114 |     508 |    144 |    462 |      0 |    6 |  1,130 |    3,764 |    36.6 |
| celery             | infer-ty           |    953 |     508 |    140 |    305 |      0 |    0 |    969 |    3,764 |    15.3 |
| celery             | infer-pyrefly      |  1,107 |     508 |    138 |    461 |      0 |    0 |  1,123 |    3,764 |    16.3 |
| celery             | infer-trace        |    946 |     508 |    141 |    297 |      0 |    0 |    962 |    3,764 |    17.0 |
| optuna             | certain            |  1,585 |   1,585 |        |        |      0 |    0 |  1,876 |    3,889 |     8.9 |
| optuna             | likely             |  1,809 |   1,594 |    215 |        |      0 |    0 |  2,100 |    3,889 |    16.3 |
| optuna             | unsafe             |  1,910 |   1,585 |    215 |    110 |      0 |    0 |  2,201 |    3,889 |    13.6 |
| optuna             | infer-basedpyright |  2,243 |   1,593 |    215 |    435 |      0 |    0 |  2,534 |    3,889 |    94.7 |
| optuna             | infer-ty           |  2,274 |   1,586 |    216 |    472 |      0 |    0 |  2,565 |    3,889 |    79.0 |
| optuna             | infer-pyrefly      |  2,500 |   1,587 |    217 |    696 |      0 |    0 |  2,791 |    3,889 |    78.9 |
| optuna             | infer-trace        |  1,910 |   1,585 |    215 |    110 |      0 |    0 |  2,201 |    3,889 |     8.8 |
| dask               | certain            |  3,278 |   3,278 |        |        |      0 |    0 |  3,536 |   24,430 |    35.7 |
| dask               | likely             |  5,306 |   3,358 |  1,948 |        |      0 |    0 |  5,564 |   24,430 |    94.4 |
| dask               | unsafe             |  6,235 |   3,286 |  1,934 |  1,015 |      0 |    0 |  6,493 |   24,430 |    62.4 |
| dask               | infer-basedpyright |  6,971 |   3,285 |  1,931 |  1,755 |      0 |    5 |  7,229 |   24,430 |   212.2 |
| dask               | infer-ty           |  6,619 |   3,286 |  1,939 |  1,394 |      0 |    0 |  6,877 |   24,430 |   134.1 |
| dask               | infer-pyrefly      |  7,514 |   3,290 |  1,931 |  2,293 |      0 |    0 |  7,772 |   24,430 |   127.6 |
| dask               | infer-trace        |  6,399 |   3,283 |  1,934 |  1,182 |      0 |    0 |  6,657 |   24,430 |    30.1 |
| mypy               | certain            |  5,778 |   5,778 |        |        |      0 |    0 |  8,078 |   13,701 |     6.8 |
| mypy               | likely             |  7,063 |   5,811 |  1,252 |        |      0 |    0 |  9,363 |   13,701 |    20.3 |
| mypy               | unsafe             |  7,502 |   5,779 |  1,251 |    472 |      0 |    0 |  9,801 |   13,701 |    25.1 |
| mypy               | infer-basedpyright |  9,138 |   5,781 |  1,277 |  2,080 |      0 |    0 | 11,436 |   13,701 |    44.8 |
| mypy               | infer-ty           |  9,445 |   5,780 |  1,273 |  2,392 |      0 |    0 | 11,743 |   13,701 |    28.7 |
| mypy               | infer-pyrefly      |  9,662 |   5,777 |  1,274 |  2,611 |      0 |    0 | 11,960 |   13,701 |    24.7 |
| mypy               | infer-trace        |  7,502 |   5,779 |  1,251 |    472 |      0 |    0 |  9,801 |   13,701 |     8.5 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               |  fixed | certain | likely |  guess |
| ------------------ | ------------------------ | -----: | ------: | -----: | -----: |
| certain            | literal                  | 25,399 |  25,399 |        |        |
| certain            | stdlib                   | 16,913 |  16,913 |        |        |
| certain            | call                     | 12,675 |  12,675 |        |        |
| certain            | container+literal        |  7,650 |   7,650 |        |        |
| certain            | method                   |  5,675 |   5,675 |        |        |
| certain            | builtin                  |  4,722 |   4,722 |        |        |
| certain            | loop                     |  4,331 |   4,331 |        |        |
| certain            | copy+loop                |  4,144 |   4,144 |        |        |
| certain            | call+unpack              |  3,929 |   3,929 |        |        |
| certain            | container+literal+loop   |  2,260 |   2,260 |        |        |
| certain            | literal+method           |  1,696 |   1,696 |        |        |
| certain            | method+unpack            |  1,541 |   1,541 |        |        |
| likely             | constructor              | 40,263 |     281 | 39,982 |        |
| likely             | literal                  | 25,408 |  25,408 |        |        |
| likely             | stdlib                   | 16,983 |  16,983 |        |        |
| likely             | call                     | 13,373 |  12,716 |    657 |        |
| likely             | method                   | 10,094 |   5,764 |  4,330 |        |
| likely             | container+literal        |  7,650 |   7,650 |        |        |
| likely             | builtin                  |  4,723 |   4,723 |        |        |
| likely             | copy+loop                |  4,339 |   4,339 |        |        |
| likely             | loop                     |  4,331 |   4,331 |        |        |
| likely             | call+unpack              |  3,929 |   3,929 |        |        |
| likely             | container+literal+loop   |  2,260 |   2,260 |        |        |
| likely             | constructor+method       |  1,957 |         |  1,957 |        |
| unsafe             | constructor              | 40,253 |     281 | 39,972 |        |
| unsafe             | literal                  | 25,402 |  25,397 |        |      5 |
| unsafe             | stdlib                   | 17,486 |  16,915 |        |    571 |
| unsafe             | call                     | 13,331 |  12,675 |    656 |        |
| unsafe             | method                   | 10,005 |   5,679 |  4,326 |        |
| unsafe             | literal+member           |  7,963 |         |        |  7,963 |
| unsafe             | container+literal        |  7,650 |   7,650 |        |        |
| unsafe             | copy+loop                |  4,785 |   4,144 |        |    641 |
| unsafe             | builtin                  |  4,724 |   4,722 |        |      2 |
| unsafe             | loop                     |  4,331 |   4,331 |        |        |
| unsafe             | call+unpack              |  3,932 |   3,929 |        |      3 |
| unsafe             | returned                 |  3,892 |   1,234 |        |  2,658 |
| infer-basedpyright | constructor              | 40,186 |     280 | 39,906 |        |
| infer-basedpyright | literal                  | 25,404 |  25,399 |        |      5 |
| infer-basedpyright | checker                  | 25,128 |         |        | 25,128 |
| infer-basedpyright | stdlib                   | 17,605 |  16,858 |        |    747 |
| infer-basedpyright | call                     | 13,458 |  12,672 |    786 |        |
| infer-basedpyright | method                   | 10,344 |   5,688 |  4,656 |        |
| infer-basedpyright | literal+member           |  7,962 |         |        |  7,962 |
| infer-basedpyright | container+literal        |  7,652 |   7,652 |        |        |
| infer-basedpyright | copy+loop                |  5,392 |   4,145 |        |  1,247 |
| infer-basedpyright | builtin                  |  4,724 |   4,722 |        |      2 |
| infer-basedpyright | loop                     |  4,331 |   4,331 |        |        |
| infer-basedpyright | returned                 |  4,090 |   1,215 |        |  2,875 |
| infer-ty           | constructor              | 40,192 |     281 | 39,911 |        |
| infer-ty           | literal                  | 25,403 |  25,398 |        |      5 |
| infer-ty           | checker                  | 20,839 |         |        | 20,839 |
| infer-ty           | stdlib                   | 17,607 |  16,873 |        |    734 |
| infer-ty           | call                     | 13,399 |  12,673 |    726 |        |
| infer-ty           | method                   | 10,296 |   5,682 |  4,614 |        |
| infer-ty           | literal+member           |  7,963 |         |        |  7,963 |
| infer-ty           | container+literal        |  7,652 |   7,652 |        |        |
| infer-ty           | copy+loop                |  5,331 |   4,145 |        |  1,186 |
| infer-ty           | builtin                  |  4,724 |   4,722 |        |      2 |
| infer-ty           | loop                     |  4,331 |   4,331 |        |        |
| infer-ty           | returned                 |  4,048 |   1,235 |        |  2,813 |
| infer-pyrefly      | constructor              | 40,101 |     280 | 39,821 |        |
| infer-pyrefly      | checker                  | 33,133 |         |        | 33,133 |
| infer-pyrefly      | literal                  | 25,403 |  25,398 |        |      5 |
| infer-pyrefly      | stdlib                   | 17,608 |  16,859 |        |    749 |
| infer-pyrefly      | call                     | 13,405 |  12,673 |    732 |        |
| infer-pyrefly      | method                   | 10,366 |   5,680 |  4,686 |        |
| infer-pyrefly      | literal+member           |  7,962 |         |        |  7,962 |
| infer-pyrefly      | container+literal        |  7,659 |   7,659 |        |        |
| infer-pyrefly      | copy+loop                |  5,467 |   4,144 |        |  1,323 |
| infer-pyrefly      | builtin                  |  4,724 |   4,722 |        |      2 |
| infer-pyrefly      | loop                     |  4,331 |   4,331 |        |        |
| infer-pyrefly      | returned                 |  4,088 |   1,217 |        |  2,871 |
| infer-trace        | constructor              | 31,338 |      27 | 31,311 |        |
| infer-trace        | literal                  | 14,618 |  14,616 |        |      2 |
| infer-trace        | call                     | 11,787 |  11,186 |    601 |        |
| infer-trace        | method                   |  8,635 |   4,507 |  4,128 |        |
| infer-trace        | literal+member           |  5,641 |         |        |  5,641 |
| infer-trace        | stdlib                   |  4,442 |   4,224 |        |    218 |
| infer-trace        | container+literal        |  4,436 |   4,436 |        |        |
| infer-trace        | copy+loop                |  3,096 |   2,681 |        |    415 |
| infer-trace        | traced                   |  3,037 |         |        |  3,037 |
| infer-trace        | builtin                  |  2,749 |   2,747 |        |      2 |
| infer-trace        | container+literal+member |  2,653 |         |        |  2,653 |
| infer-trace        | loop                     |  2,151 |   2,151 |        |        |
| infer-union        | constructor              | 31,211 |      27 | 31,184 |        |
| infer-union        | literal                  | 14,619 |  14,617 |        |      2 |
| infer-union        | agreed+checker           | 14,511 |         |        | 14,511 |
| infer-union        | call                     | 11,869 |  11,183 |    686 |        |
| infer-union        | checker                  |  9,591 |         |        |  9,591 |
| infer-union        | method                   |  8,934 |   4,509 |  4,425 |        |
| infer-union        | literal+member           |  5,641 |         |        |  5,641 |
| infer-union        | container+literal        |  4,444 |   4,444 |        |        |
| infer-union        | stdlib                   |  4,435 |   4,207 |        |    228 |
| infer-union        | copy+loop                |  3,533 |   2,681 |        |    852 |
| infer-union        | traced                   |  3,030 |         |        |  3,030 |
| infer-union        | builtin                  |  2,749 |   2,747 |        |      2 |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus             | untyped | guessed | unfixed | unparsed |
| ------------------ | ------: | ------: | ------: | -------: |
| standard library   | 113,671 |  14,285 |  61,936 |        0 |
| django             |  17,216 |   2,894 |  11,694 |        0 |
| sqlalchemy         |  12,932 |   1,153 |   9,586 |        0 |
| pydantic           |   3,117 |     414 |   1,500 |        0 |
| pandas             |  77,793 |  28,384 |  31,197 |        0 |
| twisted            |  17,874 |   4,827 |  10,612 |        0 |
| pip                |   8,923 |   1,344 |   5,336 |        0 |
| structlog          |     316 |      28 |     190 |        0 |
| attrs              |     393 |      14 |     286 |        0 |
| click              |     607 |      64 |     232 |        0 |
| hypercorn          |     355 |      59 |     159 |        0 |
| starlette          |     744 |     117 |     305 |        0 |
| werkzeug           |   1,293 |     138 |     610 |        0 |
| mkdocs             |   2,331 |     564 |     939 |        0 |
| httpx              |     569 |      84 |     245 |        0 |
| black              |   1,273 |     169 |     390 |        0 |
| fastapi            |     742 |      71 |     406 |        0 |
| cattrs             |     520 |      44 |     364 |        0 |
| pytest             |   3,000 |     312 |   1,307 |        0 |
| botocore           |   3,786 |     651 |   2,587 |        0 |
| uvicorn            |     489 |      57 |     196 |        0 |
| mcp                |   1,720 |     248 |     752 |        0 |
| requests           |     399 |      16 |     287 |        0 |
| rich               |   2,178 |     433 |     723 |        0 |
| urllib3            |     634 |      79 |     296 |        0 |
| sqlmodel           |     125 |      10 |     104 |        0 |
| marshmallow        |     302 |      52 |     199 |        0 |
| textual            |   6,483 |     779 |   2,870 |        0 |
| pdm                |   2,713 |     365 |   1,102 |        0 |
| strawberry-graphql |   1,806 |     241 |     903 |        0 |
| pygments           |   7,666 |   4,617 |   2,313 |        0 |
| streamlink         |   3,029 |     579 |   1,744 |        0 |
| sphinx             |   7,972 |     947 |   3,609 |        0 |
| tox                |   1,762 |     159 |     608 |        0 |
| trio               |   2,984 |     392 |   1,475 |        0 |
| langchain-core     |   3,730 |     307 |   1,721 |        0 |
| matplotlib         |  24,080 |   2,734 |  13,684 |        0 |
| pint               |   3,078 |     323 |   2,105 |        0 |
| altair             |   1,700 |      65 |   1,246 |        0 |
| seaborn            |   2,895 |     241 |   1,996 |        0 |
| aiohttp            |   1,857 |     274 |     861 |        0 |
| websockets         |     791 |     130 |     297 |        0 |
| anyio              |     715 |      69 |     416 |        0 |
| zarr               |   2,411 |     118 |   1,124 |        0 |
| joblib             |   2,239 |     308 |   1,406 |        0 |
| networkx           |  22,456 |   2,501 |  15,980 |        0 |
| nibabel            |   8,466 |   1,182 |   5,406 |        0 |
| narwhals           |   3,112 |     130 |   1,900 |        0 |
| xarray             |  21,344 |   6,175 |  10,354 |        0 |
| litestar           |   1,905 |     203 |   1,049 |        0 |
| stripe             |   3,357 |     671 |   1,905 |        0 |
| celery             |   3,747 |     372 |   2,867 |        0 |
| optuna             |   3,595 |     325 |   1,685 |        0 |
| dask               |  24,171 |   2,822 |  18,071 |        0 |
| mypy               |  11,401 |   1,722 |   3,901 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus             | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| ------------------ | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| standard library   |    4 |      198.39 |     78.29 |    1 |                      1080.5 |    1133.9 | hyperfine |                yes |
| django             |    4 |       22.65 |      13.7 |    1 |                       219.4 |     234.6 | hyperfine |                yes |
| sqlalchemy         |    4 |       19.67 |     13.62 |    1 |                       202.8 |     212.9 | hyperfine |                yes |
| pydantic           |    4 |        3.45 |      1.72 |    1 |                        39.0 |      42.1 | hyperfine |                yes |
| pandas             |    4 |      256.71 |     63.23 |    1 |                      1482.6 |    1522.9 | hyperfine |                yes |
| twisted            |    4 |       22.46 |     12.79 |    1 |                       154.1 |     164.8 | hyperfine |                yes |
| pip                |    4 |       16.25 |     11.68 |    1 |                       110.7 |     117.2 | hyperfine |                yes |
| structlog          |    4 |        0.49 |      0.47 |    1 |                         5.7 |       7.1 | hyperfine |                yes |
| attrs              |    4 |        0.72 |      1.16 |    1 |                         4.6 |       5.8 | hyperfine |                yes |
| click              |    4 |        0.69 |      0.64 |    1 |                         8.8 |      10.0 | hyperfine |                yes |
| hypercorn          |    4 |        0.64 |      0.48 |    1 |                         6.6 |       8.1 | hyperfine |                yes |
| starlette          |    4 |        0.81 |      0.55 |    1 |                         8.8 |      10.4 | hyperfine |                yes |
| werkzeug           |    4 |        1.61 |      1.07 |    1 |                        16.9 |      18.5 | hyperfine |                yes |
| mkdocs             |    4 |        1.85 |      1.31 |    1 |                        19.9 |      22.6 | hyperfine |                yes |
| httpx              |    4 |        1.29 |      0.93 |    1 |                         8.5 |       9.8 | hyperfine |                yes |
| black              |    4 |        1.07 |      0.98 |    1 |                        13.1 |      14.5 | hyperfine |                yes |
| fastapi            |    4 |         1.4 |       1.1 |    1 |                        15.4 |      17.4 | hyperfine |                yes |
| cattrs             |    4 |        1.13 |      1.17 |    1 |                         8.3 |      10.0 | hyperfine |                yes |
| pytest             |    4 |        3.08 |      1.86 |    1 |                        33.8 |      36.5 | hyperfine |                yes |
| botocore           |    4 |        3.58 |      2.22 |    1 |                        43.4 |      46.6 | hyperfine |                yes |
| uvicorn            |    4 |        0.88 |      0.58 |    1 |                         9.7 |      11.3 | hyperfine |                yes |
| mcp                |    4 |        2.51 |      1.36 |    1 |                        25.5 |      28.3 | hyperfine |                yes |
| requests           |    4 |        1.04 |      0.71 |    1 |                         7.1 |       6.8 | hyperfine |                yes |
| rich               |    4 |        2.04 |       1.2 |    1 |                        28.7 |      30.4 | hyperfine |                yes |
| urllib3            |    4 |         1.0 |      0.58 |    1 |                         9.6 |      11.1 | hyperfine |                yes |
| sqlmodel           |    4 |        0.91 |      0.89 |    1 |                         7.1 |      10.1 | hyperfine |                yes |
| marshmallow        |    4 |        0.73 |      1.35 |    1 |                         4.3 |       5.5 | hyperfine |                yes |
| textual            |    4 |       11.83 |      4.18 |    1 |                        65.1 |      65.4 | hyperfine |                yes |
| pdm                |    4 |        3.79 |      2.46 |    1 |                        39.9 |      44.0 | hyperfine |                yes |
| strawberry-graphql |    4 |        3.47 |      2.41 |    1 |                        38.7 |      43.3 | hyperfine |                yes |
| pygments           |    4 |        6.39 |      2.89 |    1 |                        78.3 |      82.2 | hyperfine |                yes |
| streamlink         |    4 |        5.09 |      1.95 |    1 |                        48.6 |      51.9 | hyperfine |                yes |
| sphinx             |    4 |        8.32 |      3.66 |    1 |                        99.5 |     103.0 | hyperfine |                yes |
| tox                |    4 |        2.66 |      1.13 |    1 |                        23.1 |      24.6 | hyperfine |                yes |
| trio               |    4 |        3.24 |      1.87 |    1 |                        37.3 |      39.0 | hyperfine |                yes |
| langchain-core     |    4 |        4.62 |      2.25 |    1 |                        47.8 |      51.9 | hyperfine |                yes |
| matplotlib         |    4 |      102.47 |     37.91 |    1 |                       728.4 |     752.5 | hyperfine |                yes |
| pint               |    4 |        3.25 |      2.99 |    1 |                        40.4 |      45.8 | hyperfine |                yes |
| altair             |    4 |        6.62 |      6.12 |    1 |                        79.0 |      87.9 | hyperfine |                yes |
| seaborn            |    4 |        5.28 |      4.75 |    1 |                        66.9 |      79.8 | hyperfine |                yes |
| aiohttp            |    4 |        2.69 |      1.48 |    1 |                        27.9 |      30.0 | hyperfine |                yes |
| websockets         |    4 |        1.07 |       0.7 |    1 |                        12.7 |      14.8 | hyperfine |                yes |
| anyio              |    4 |        1.29 |       1.0 |    1 |                        14.6 |      16.3 | hyperfine |                yes |
| zarr               |    4 |        3.06 |      1.91 |    1 |                        35.3 |      38.8 | hyperfine |                yes |
| joblib             |    4 |        2.42 |      2.38 |    1 |                        30.5 |      34.8 | hyperfine |                yes |
| networkx           |    4 |       30.19 |      11.7 |    1 |                       288.1 |     288.8 | hyperfine |                yes |
| nibabel            |    4 |         9.2 |      5.56 |    1 |                        90.1 |     102.3 | hyperfine |                yes |
| narwhals           |    4 |        6.98 |      3.09 |    1 |                        72.5 |      82.5 | hyperfine |                yes |
| xarray             |    4 |       38.21 |      21.9 |    1 |                       375.6 |     395.7 | hyperfine |                yes |
| litestar           |    4 |        4.44 |      2.66 |    1 |                        47.4 |      52.2 | hyperfine |                yes |
| stripe             |    4 |       23.05 |     10.91 |    1 |                       197.3 |     205.6 | hyperfine |                yes |
| celery             |    4 |       36.12 |     12.33 |    1 |                       143.1 |      97.6 | hyperfine |                yes |
| optuna             |    4 |        7.99 |      4.18 |    1 |                        83.9 |      90.3 | hyperfine |                yes |
| dask               |    4 |       52.19 |     27.06 |    1 |                       520.9 |     544.8 | hyperfine |                yes |
| mypy               |    4 |       13.17 |      4.26 |    1 |                       140.1 |     143.3 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus             | tier                |   told |   held | differed | resting on the trace |                                                                            tests | seconds | untraced |
| ------------------ | ------------------- | -----: | -----: | -------: | -------------------: | -------------------------------------------------------------------------------: | ------: | -------: |
| django             |                     |        |        |          |                  485 |          Ran 17595 tests: FAILED (failures=5, skipped=1149, expected failures=5) |    67.3 |     61.3 |
| django             | certain             |    980 |    979 |        1 |                      |                                                                                  |         |          |
| django             | likely              |    363 |    362 |        1 |                      |                                                                                  |         |          |
| django             | guess               |    372 |    355 |       17 |                      |                                                                                  |         |          |
| django             | infer-union certain |    964 |    963 |        1 |                      |                                                                                  |         |          |
| django             | infer-union likely  |    349 |    348 |        1 |                      |                                                                                  |         |          |
| django             | infer-union guess   |    950 |    915 |       35 |                      |                                                                                  |         |          |
| sqlalchemy         |                     |        |        |          |                  151 |                                             29521 passed, 975 skipped, 1 warning |   121.2 |    117.3 |
| sqlalchemy         | certain             |  1,208 |  1,181 |       27 |                      |                                                                                  |         |          |
| sqlalchemy         | likely              |    209 |    204 |        5 |                      |                                                                                  |         |          |
| sqlalchemy         | guess               |    112 |    110 |        2 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union certain |  1,209 |  1,182 |       27 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union likely  |    223 |    218 |        5 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union guess   |    742 |    718 |       24 |                      |                                                                                  |         |          |
| pydantic           |                     |        |        |          |                    1 |                                  65 failed, 6900 passed, 350 skipped, 29 xfailed |    73.7 |     93.0 |
| pydantic           | certain             |    535 |    530 |        5 |                      |                                                                                  |         |          |
| pydantic           | likely              |     54 |     54 |        0 |                      |                                                                                  |         |          |
| pydantic           | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union certain |    535 |    530 |        5 |                      |                                                                                  |         |          |
| pydantic           | infer-union likely  |     53 |     53 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union guess   |    150 |    150 |        0 |                      |                                                                                  |         |          |
| pandas             |                     |        |        |          |                1,412 |                            165411 passed, 24659 skipped, 753 xfailed, 84 xpassed |   146.1 |    118.3 |
| pandas             | certain             | 13,944 | 13,821 |      123 |                      |                                                                                  |         |          |
| pandas             | likely              | 23,294 | 23,173 |      121 |                      |                                                                                  |         |          |
| pandas             | guess               |  1,142 |  1,098 |       44 |                      |                                                                                  |         |          |
| pandas             | infer-union certain | 13,939 | 13,816 |      123 |                      |                                                                                  |         |          |
| pandas             | infer-union likely  | 23,052 | 22,927 |      125 |                      |                                                                                  |         |          |
| pandas             | infer-union guess   |  5,262 |  5,099 |      163 |                      |                                                                                  |         |          |
| structlog          |                     |        |        |          |                    0 |                                    24 failed, 860 passed, 37 skipped, 2 warnings |     2.8 |      2.0 |
| structlog          | certain             |     64 |     64 |        0 |                      |                                                                                  |         |          |
| structlog          | likely              |      8 |      8 |        0 |                      |                                                                                  |         |          |
| structlog          | guess               |      4 |      4 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union certain |     64 |     64 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union likely  |      8 |      8 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union guess   |     24 |     24 |        0 |                      |                                                                                  |         |          |
| attrs              |                     |        |        |          |                    2 |                                      1 failed, 1382 passed, 2 skipped, 2 xfailed |     3.8 |      2.7 |
| attrs              | certain             |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | likely              |      9 |      9 |        0 |                      |                                                                                  |         |          |
| attrs              | guess               |      3 |      3 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union certain |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union likely  |      9 |      9 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union guess   |     20 |     18 |        2 |                      |                                                                                  |         |          |
| click              |                     |        |        |          |                    0 |                             1991 passed, 24 skipped, 31000 deselected, 1 xfailed |     5.5 |      5.6 |
| click              | certain             |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | likely              |     27 |     26 |        1 |                      |                                                                                  |         |          |
| click              | guess               |     17 |     17 |        0 |                      |                                                                                  |         |          |
| click              | infer-union certain |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | infer-union likely  |     24 |     23 |        1 |                      |                                                                                  |         |          |
| click              | infer-union guess   |     90 |     90 |        0 |                      |                                                                                  |         |          |
| hypercorn          |                     |        |        |          |                    0 |                                                             2 failed, 194 passed |     7.4 |     10.7 |
| hypercorn          | certain             |     63 |     63 |        0 |                      |                                                                                  |         |          |
| hypercorn          | likely              |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | guess               |      7 |      7 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union certain |     64 |     64 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union likely  |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union guess   |     41 |     40 |        1 |                      |                                                                                  |         |          |
| starlette          |                     |        |        |          |                    0 |                                                1271 passed, 2 skipped, 2 xfailed |     7.8 |     13.6 |
| starlette          | certain             |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | likely              |     65 |     65 |        0 |                      |                                                                                  |         |          |
| starlette          | guess               |     30 |     30 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union certain |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | infer-union likely  |     64 |     64 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union guess   |    120 |    120 |        0 |                      |                                                                                  |         |          |
| werkzeug           |                     |        |        |          |                    0 |                                       1 failed, 979 passed, 1 skipped, 1 warning |     7.9 |     16.9 |
| werkzeug           | certain             |    366 |    362 |        4 |                      |                                                                                  |         |          |
| werkzeug           | likely              |     55 |     55 |        0 |                      |                                                                                  |         |          |
| werkzeug           | guess               |     28 |     28 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union certain |    367 |    363 |        4 |                      |                                                                                  |         |          |
| werkzeug           | infer-union likely  |     49 |     49 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union guess   |    172 |    172 |        0 |                      |                                                                                  |         |          |
| mkdocs             |                     |        |        |          |                   12 |                          Ran 724 tests: FAILED (failures=2, errors=2, skipped=4) |    10.4 |     13.2 |
| mkdocs             | certain             |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | likely              |    383 |    383 |        0 |                      |                                                                                  |         |          |
| mkdocs             | guess               |    136 |    136 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union certain |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | infer-union likely  |    384 |    384 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union guess   |    286 |    285 |        1 |                      |                                                                                  |         |          |
| httpx              |                     |        |        |          |                    0 |                                                 1 failed, 1416 passed, 1 skipped |     8.6 |      9.2 |
| httpx              | certain             |    187 |    187 |        0 |                      |                                                                                  |         |          |
| httpx              | likely              |     51 |     51 |        0 |                      |                                                                                  |         |          |
| httpx              | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union certain |    188 |    188 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union likely  |     52 |     52 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union guess   |    106 |    105 |        1 |                      |                                                                                  |         |          |
| black              |                     |        |        |          |                    0 |                                         519 passed, 1 skipped, 9 subtests passed |     6.4 |      7.1 |
| black              | certain             |    603 |    603 |        0 |                      |                                                                                  |         |          |
| black              | likely              |    101 |    101 |        0 |                      |                                                                                  |         |          |
| black              | guess               |     44 |     44 |        0 |                      |                                                                                  |         |          |
| black              | infer-union certain |    603 |    603 |        0 |                      |                                                                                  |         |          |
| black              | infer-union likely  |     98 |     98 |        0 |                      |                                                                                  |         |          |
| black              | infer-union guess   |    232 |    232 |        0 |                      |                                                                                  |         |          |
| fastapi            |                     |        |        |          |                    0 |                                               3551 passed, 17 skipped, 4 xfailed |    13.3 |     14.3 |
| fastapi            | certain             |    227 |    227 |        0 |                      |                                                                                  |         |          |
| fastapi            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| fastapi            | guess               |     23 |     23 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union certain |    227 |    227 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union likely  |     32 |     32 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union guess   |     87 |     86 |        1 |                      |                                                                                  |         |          |
| cattrs             |                     |        |        |          |                    0 |                                                           994 passed, 15 xfailed |    19.9 |     23.5 |
| cattrs             | certain             |    105 |    103 |        2 |                      |                                                                                  |         |          |
| cattrs             | likely              |     28 |     28 |        0 |                      |                                                                                  |         |          |
| cattrs             | guess               |     14 |     14 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union certain |    102 |    100 |        2 |                      |                                                                                  |         |          |
| cattrs             | infer-union likely  |     27 |     27 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union guess   |     71 |     67 |        4 |                      |                                                                                  |         |          |
| pytest             |                     |        |        |          |                   14 |              46 failed, 4059 passed, 110 skipped, 14 xfailed, 1 xpassed, 1 error |    40.2 |     18.8 |
| pytest             | certain             |  1,117 |  1,106 |       11 |                      |                                                                                  |         |          |
| pytest             | likely              |    134 |    134 |        0 |                      |                                                                                  |         |          |
| pytest             | guess               |    109 |    109 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union certain |  1,117 |  1,106 |       11 |                      |                                                                                  |         |          |
| pytest             | infer-union likely  |    147 |    147 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union guess   |    437 |    436 |        1 |                      |                                                                                  |         |          |
| botocore           |                     |        |        |          |                  289 |                                                          4600 passed, 96 skipped |    66.0 |     58.7 |
| botocore           | certain             |    330 |    329 |        1 |                      |                                                                                  |         |          |
| botocore           | likely              |    152 |    152 |        0 |                      |                                                                                  |         |          |
| botocore           | guess               |    126 |    119 |        7 |                      |                                                                                  |         |          |
| botocore           | infer-union certain |    327 |    326 |        1 |                      |                                                                                  |         |          |
| botocore           | infer-union likely  |    153 |    152 |        1 |                      |                                                                                  |         |          |
| botocore           | infer-union guess   |    289 |    281 |        8 |                      |                                                                                  |         |          |
| uvicorn            |                     |        |        |          |                    0 |                                                          1350 passed, 12 skipped |    35.9 |     29.6 |
| uvicorn            | certain             |    171 |    167 |        4 |                      |                                                                                  |         |          |
| uvicorn            | likely              |     28 |     28 |        0 |                      |                                                                                  |         |          |
| uvicorn            | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union certain |    172 |    168 |        4 |                      |                                                                                  |         |          |
| uvicorn            | infer-union likely  |     28 |     28 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union guess   |     98 |     94 |        4 |                      |                                                                                  |         |          |
| mcp                |                     |        |        |          |                    0 |                                      3 failed, 6092 passed, 8 skipped, 1 xfailed |    19.4 |     13.8 |
| mcp                | certain             |    531 |    531 |        0 |                      |                                                                                  |         |          |
| mcp                | likely              |    141 |    140 |        1 |                      |                                                                                  |         |          |
| mcp                | guess               |     53 |     53 |        0 |                      |                                                                                  |         |          |
| mcp                | infer-union certain |    531 |    531 |        0 |                      |                                                                                  |         |          |
| mcp                | infer-union likely  |    142 |    141 |        1 |                      |                                                                                  |         |          |
| mcp                | infer-union guess   |    277 |    273 |        4 |                      |                                                                                  |         |          |
| requests           |                     |        |        |          |                    0 |                                   617 passed, 15 skipped, 1 xpassed, 18 warnings |    23.3 |     22.3 |
| requests           | certain             |     62 |     61 |        1 |                      |                                                                                  |         |          |
| requests           | likely              |     10 |     10 |        0 |                      |                                                                                  |         |          |
| requests           | guess               |      2 |      2 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union certain |     62 |     61 |        1 |                      |                                                                                  |         |          |
| requests           | infer-union likely  |      9 |      9 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union guess   |    116 |    116 |        0 |                      |                                                                                  |         |          |
| rich               |                     |        |        |          |                    0 |                                                           956 passed, 25 skipped |     5.6 |      7.1 |
| rich               | certain             |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | likely              |    152 |    152 |        0 |                      |                                                                                  |         |          |
| rich               | guess               |     67 |     66 |        1 |                      |                                                                                  |         |          |
| rich               | infer-union certain |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union likely  |    159 |    159 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union guess   |    426 |    425 |        1 |                      |                                                                                  |         |          |
| urllib3            |                     |        |        |          |                    0 |                                 2418 passed, 288 skipped, 4 xfailed, 71 warnings |    70.5 |     66.7 |
| urllib3            | certain             |    151 |    150 |        1 |                      |                                                                                  |         |          |
| urllib3            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| urllib3            | guess               |     13 |     12 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union certain |    151 |    150 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union likely  |     31 |     31 |        0 |                      |                                                                                  |         |          |
| urllib3            | infer-union guess   |     90 |     87 |        3 |                      |                                                                                  |         |          |
| sqlmodel           |                     |        |        |          |                    0 |                                                1 failed, 267 passed, 41 warnings |    12.2 |     22.0 |
| sqlmodel           | certain             |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | likely              |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | guess               |      1 |      1 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union certain |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union likely  |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union guess   |      8 |      8 |        0 |                      |                                                                                  |         |          |
| marshmallow        |                     |        |        |          |                    0 |                                                                      1188 passed |     2.2 |      1.4 |
| marshmallow        | certain             |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | likely              |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union certain |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | infer-union likely  |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union guess   |     21 |     20 |        1 |                      |                                                                                  |         |          |
| pdm                |                     |        |        |          |                    0 |                                    1 failed, 1471 passed, 1 skipped, 60 warnings |    14.5 |     11.3 |
| pdm                | certain             |    938 |    935 |        3 |                      |                                                                                  |         |          |
| pdm                | likely              |    138 |    138 |        0 |                      |                                                                                  |         |          |
| pdm                | guess               |     99 |     98 |        1 |                      |                                                                                  |         |          |
| pdm                | infer-union certain |    939 |    936 |        3 |                      |                                                                                  |         |          |
| pdm                | infer-union likely  |    143 |    143 |        0 |                      |                                                                                  |         |          |
| pdm                | infer-union guess   |    430 |    427 |        3 |                      |                                                                                  |         |          |
| strawberry-graphql |                     |        |        |          |                    0 |          51 failed, 2521 passed, 3293 skipped, 7 xfailed, 35 warnings, 25 errors |    20.5 |     12.8 |
| strawberry-graphql | certain             |    422 |    416 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | likely              |    114 |    113 |        1 |                      |                                                                                  |         |          |
| strawberry-graphql | guess               |     27 |     27 |        0 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union certain |    424 |    418 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union likely  |    113 |    111 |        2 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union guess   |    127 |    123 |        4 |                      |                                                                                  |         |          |
| pygments           |                     |        |        |          |                   89 |                                                          5330 passed, 16 skipped |    34.7 |     13.7 |
| pygments           | certain             |    290 |    290 |        0 |                      |                                                                                  |         |          |
| pygments           | likely              |     89 |     89 |        0 |                      |                                                                                  |         |          |
| pygments           | guess               |     60 |     60 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union certain |    285 |    285 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union likely  |     92 |     92 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union guess   |    178 |    178 |        0 |                      |                                                                                  |         |          |
| streamlink         |                     |        |        |          |                    8 |                                     15 failed, 7233 passed, 36 skipped, 9 errors |    11.9 |     30.0 |
| streamlink         | certain             |    291 |    290 |        1 |                      |                                                                                  |         |          |
| streamlink         | likely              |     42 |     42 |        0 |                      |                                                                                  |         |          |
| streamlink         | guess               |     51 |     51 |        0 |                      |                                                                                  |         |          |
| streamlink         | infer-union certain |    293 |    292 |        1 |                      |                                                                                  |         |          |
| streamlink         | infer-union likely  |     55 |     50 |        5 |                      |                                                                                  |         |          |
| streamlink         | infer-union guess   |    210 |    208 |        2 |                      |                                                                                  |         |          |
| sphinx             |                     |        |        |          |                    0 |                                   8 failed, 2393 passed, 23 skipped, 35 warnings |    24.2 |     11.8 |
| sphinx             | certain             |  2,166 |  2,134 |       32 |                      |                                                                                  |         |          |
| sphinx             | likely              |    433 |    433 |        0 |                      |                                                                                  |         |          |
| sphinx             | guess               |    214 |    209 |        5 |                      |                                                                                  |         |          |
| sphinx             | infer-union certain |  2,167 |  2,135 |       32 |                      |                                                                                  |         |          |
| sphinx             | infer-union likely  |    423 |    421 |        2 |                      |                                                                                  |         |          |
| sphinx             | infer-union guess   |    942 |    905 |       37 |                      |                                                                                  |         |          |
| tox                |                     |        |        |          |                    0 |                                     17 failed, 8525 passed, 31 skipped, 6 errors |    15.9 |     16.5 |
| tox                | certain             |    762 |    759 |        3 |                      |                                                                                  |         |          |
| tox                | likely              |     76 |     76 |        0 |                      |                                                                                  |         |          |
| tox                | guess               |     29 |     28 |        1 |                      |                                                                                  |         |          |
| tox                | infer-union certain |    764 |    761 |        3 |                      |                                                                                  |         |          |
| tox                | infer-union likely  |     77 |     77 |        0 |                      |                                                                                  |         |          |
| tox                | infer-union guess   |    263 |    260 |        3 |                      |                                                                                  |         |          |
| trio               |                     |        |        |          |                    0 |                                                871 passed, 23 skipped, 3 xfailed |    92.4 |     91.5 |
| trio               | certain             |    889 |    887 |        2 |                      |                                                                                  |         |          |
| trio               | likely              |    285 |    285 |        0 |                      |                                                                                  |         |          |
| trio               | guess               |     39 |     39 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union certain |    890 |    888 |        2 |                      |                                                                                  |         |          |
| trio               | infer-union likely  |    291 |    291 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union guess   |    472 |    466 |        6 |                      |                                                                                  |         |          |
| langchain-core     |                     |        |        |          |                    0 |              1 failed, 2409 passed, 20 skipped, 9 xfailed, 1 xpassed, 9 warnings |    10.8 |      9.6 |
| langchain-core     | certain             |  1,021 |  1,016 |        5 |                      |                                                                                  |         |          |
| langchain-core     | likely              |    115 |    115 |        0 |                      |                                                                                  |         |          |
| langchain-core     | guess               |     91 |     88 |        3 |                      |                                                                                  |         |          |
| langchain-core     | infer-union certain |  1,021 |  1,016 |        5 |                      |                                                                                  |         |          |
| langchain-core     | infer-union likely  |    124 |    124 |        0 |                      |                                                                                  |         |          |
| langchain-core     | infer-union guess   |    351 |    344 |        7 |                      |                                                                                  |         |          |
| pint               |                     |        |        |          |                    5 | 1 failed, 2289 passed, 590 skipped, 11 xfailed, 14 warnings, 298 subtests passed |    47.0 |     42.7 |
| pint               | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| pint               | likely              |     13 |     12 |        1 |                      |                                                                                  |         |          |
| pint               | guess               |     23 |     22 |        1 |                      |                                                                                  |         |          |
| pint               | infer-union certain |    219 |    216 |        3 |                      |                                                                                  |         |          |
| pint               | infer-union likely  |     12 |     11 |        1 |                      |                                                                                  |         |          |
| pint               | infer-union guess   |    128 |    126 |        2 |                      |                                                                                  |         |          |
| altair             |                     |        |        |          |                    5 |            28 failed, 1866 passed, 12 skipped, 6 xfailed, 4 xpassed, 89 warnings |    26.0 |     18.8 |
| altair             | certain             |    207 |    206 |        1 |                      |                                                                                  |         |          |
| altair             | likely              |     35 |     35 |        0 |                      |                                                                                  |         |          |
| altair             | guess               |      6 |      5 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union certain |    207 |    206 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union likely  |     36 |     36 |        0 |                      |                                                                                  |         |          |
| altair             | infer-union guess   |     79 |     77 |        2 |                      |                                                                                  |         |          |
| seaborn            |                     |        |        |          |                   46 |            20 failed, 2178 passed, 11 skipped, 6 xfailed, 958 warnings, 8 errors |    52.0 |     51.0 |
| seaborn            | certain             |    505 |    503 |        2 |                      |                                                                                  |         |          |
| seaborn            | likely              |    124 |    124 |        0 |                      |                                                                                  |         |          |
| seaborn            | guess               |     54 |     50 |        4 |                      |                                                                                  |         |          |
| seaborn            | infer-union certain |    504 |    502 |        2 |                      |                                                                                  |         |          |
| seaborn            | infer-union likely  |    122 |    121 |        1 |                      |                                                                                  |         |          |
| seaborn            | infer-union guess   |    294 |    285 |        9 |                      |                                                                                  |         |          |
| aiohttp            |                     |        |        |          |                    0 |                 3 failed, 4840 passed, 535 skipped, 2 xfailed, 4 subtests passed |   112.5 |     87.7 |
| aiohttp            | certain             |    537 |    520 |       17 |                      |                                                                                  |         |          |
| aiohttp            | likely              |    124 |    121 |        3 |                      |                                                                                  |         |          |
| aiohttp            | guess               |     76 |     72 |        4 |                      |                                                                                  |         |          |
| aiohttp            | infer-union certain |    539 |    522 |       17 |                      |                                                                                  |         |          |
| aiohttp            | infer-union likely  |    118 |    115 |        3 |                      |                                                                                  |         |          |
| aiohttp            | infer-union guess   |    365 |    358 |        7 |                      |                                                                                  |         |          |
| websockets         |                     |        |        |          |                    0 |                                                   Ran 2589 tests: OK (skipped=8) |    45.1 |     27.6 |
| websockets         | certain             |    260 |    259 |        1 |                      |                                                                                  |         |          |
| websockets         | likely              |     75 |     75 |        0 |                      |                                                                                  |         |          |
| websockets         | guess               |     29 |     29 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union certain |    262 |    261 |        1 |                      |                                                                                  |         |          |
| websockets         | infer-union likely  |     71 |     71 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union guess   |    124 |    124 |        0 |                      |                                                                                  |         |          |
| anyio              |                     |        |        |          |                    0 |                               3824 passed, 19 skipped, 388 deselected, 5 xfailed |   150.1 |    123.6 |
| anyio              | certain             |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | likely              |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union certain |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union likely  |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union guess   |      0 |      0 |        0 |                      |                                                                                  |         |          |
| zarr               |                     |        |        |          |                    0 |                                             8422 passed, 1205 skipped, 4 xfailed |   171.4 |    175.9 |
| zarr               | certain             |    781 |    768 |       13 |                      |                                                                                  |         |          |
| zarr               | likely              |     55 |     55 |        0 |                      |                                                                                  |         |          |
| zarr               | guess               |     21 |     19 |        2 |                      |                                                                                  |         |          |
| zarr               | infer-union certain |    781 |    768 |       13 |                      |                                                                                  |         |          |
| zarr               | infer-union likely  |     64 |     64 |        0 |                      |                                                                                  |         |          |
| zarr               | infer-union guess   |    361 |    352 |        9 |                      |                                                                                  |         |          |
| joblib             |                     |        |        |          |                   10 |                       10 failed, 1482 passed, 45 skipped, 4 xpassed, 86 warnings |   171.2 |    230.1 |
| joblib             | certain             |    127 |    127 |        0 |                      |                                                                                  |         |          |
| joblib             | likely              |     23 |     23 |        0 |                      |                                                                                  |         |          |
| joblib             | guess               |     22 |     22 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union certain |    125 |    125 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union likely  |     23 |     23 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union guess   |     79 |     76 |        3 |                      |                                                                                  |         |          |
| networkx           |                     |        |        |          |                  362 |                                            10083 passed, 62 skipped, 741 xfailed |    22.4 |     20.8 |
| networkx           | certain             |    933 |    932 |        1 |                      |                                                                                  |         |          |
| networkx           | likely              |    217 |    217 |        0 |                      |                                                                                  |         |          |
| networkx           | guess               |    128 |    124 |        4 |                      |                                                                                  |         |          |
| networkx           | infer-union certain |    930 |    929 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union likely  |    218 |    217 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union guess   |    724 |    674 |       50 |                      |                                                                                  |         |          |
| nibabel            |                     |        |        |          |                   75 |                      110 failed, 5167 passed, 303 skipped, 40 xfailed, 19 errors |    14.1 |     12.2 |
| nibabel            | certain             |    419 |    416 |        3 |                      |                                                                                  |         |          |
| nibabel            | likely              |    193 |    193 |        0 |                      |                                                                                  |         |          |
| nibabel            | guess               |     86 |     85 |        1 |                      |                                                                                  |         |          |
| nibabel            | infer-union certain |    419 |    416 |        3 |                      |                                                                                  |         |          |
| nibabel            | infer-union likely  |    197 |    195 |        2 |                      |                                                                                  |         |          |
| nibabel            | infer-union guess   |    388 |    366 |       22 |                      |                                                                                  |         |          |
| narwhals           |                     |        |        |          |                    0 |                               972 failed, 11116 passed, 235 skipped, 699 xfailed |    34.2 |     37.2 |
| narwhals           | certain             |    570 |    569 |        1 |                      |                                                                                  |         |          |
| narwhals           | likely              |     41 |     41 |        0 |                      |                                                                                  |         |          |
| narwhals           | guess               |     25 |     25 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union certain |    570 |    569 |        1 |                      |                                                                                  |         |          |
| narwhals           | infer-union likely  |     54 |     54 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union guess   |    327 |    314 |       13 |                      |                                                                                  |         |          |
| xarray             |                     |        |        |          |                   20 |  3 failed, 6333 passed, 9626 skipped, 11 xfailed, 4 xpassed, 1 warning, 3 errors |    17.4 |     15.7 |
| xarray             | certain             |    975 |    964 |       11 |                      |                                                                                  |         |          |
| xarray             | likely              |    136 |    134 |        2 |                      |                                                                                  |         |          |
| xarray             | guess               |    103 |    102 |        1 |                      |                                                                                  |         |          |
| xarray             | infer-union certain |    976 |    965 |       11 |                      |                                                                                  |         |          |
| xarray             | infer-union likely  |    143 |    140 |        3 |                      |                                                                                  |         |          |
| xarray             | infer-union guess   |    723 |    714 |        9 |                      |                                                                                  |         |          |
| litestar           |                     |        |        |          |                    0 |           5 failed, 5646 passed, 256 skipped, 13 xfailed, 30 xpassed, 3 warnings |    32.2 |     40.7 |
| litestar           | certain             |    501 |    500 |        1 |                      |                                                                                  |         |          |
| litestar           | likely              |     93 |     93 |        0 |                      |                                                                                  |         |          |
| litestar           | guess               |     55 |     55 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union certain |    502 |    501 |        1 |                      |                                                                                  |         |          |
| litestar           | infer-union likely  |     98 |     98 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union guess   |    278 |    277 |        1 |                      |                                                                                  |         |          |
| celery             |                     |        |        |          |                   66 |                                     3 failed, 3521 passed, 36 skipped, 3 xfailed |    58.2 |     50.2 |
| celery             | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | likely              |     50 |     49 |        1 |                      |                                                                                  |         |          |
| celery             | guess               |     25 |     21 |        4 |                      |                                                                                  |         |          |
| celery             | infer-union certain |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | infer-union likely  |     49 |     48 |        1 |                      |                                                                                  |         |          |
| celery             | infer-union guess   |    166 |    146 |       20 |                      |                                                                                  |         |          |
| optuna             |                     |        |        |          |                    0 |                     263 failed, 4207 passed, 43 skipped, 327 warnings, 12 errors |   153.1 |    188.2 |
| optuna             | certain             |    696 |    696 |        0 |                      |                                                                                  |         |          |
| optuna             | likely              |    127 |    127 |        0 |                      |                                                                                  |         |          |
| optuna             | guess               |     48 |     48 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union certain |    698 |    698 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union likely  |    129 |    129 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union guess   |    495 |    491 |        4 |                      |                                                                                  |         |          |
| dask               |                     |        |        |          |                  155 |         5 failed, 16196 passed, 1089 skipped, 513 xfailed, 2 xpassed, 6 warnings |   147.8 |    185.6 |
| dask               | certain             |  1,078 |  1,071 |        7 |                      |                                                                                  |         |          |
| dask               | likely              |    174 |    172 |        2 |                      |                                                                                  |         |          |
| dask               | guess               |    130 |    126 |        4 |                      |                                                                                  |         |          |
| dask               | infer-union certain |  1,076 |  1,069 |        7 |                      |                                                                                  |         |          |
| dask               | infer-union likely  |    172 |    169 |        3 |                      |                                                                                  |         |          |
| dask               | infer-union guess   |    675 |    646 |       29 |                      |                                                                                  |         |          |
| mypy               |                     |        |        |          |                    0 |                        14464 passed, 366 skipped, 12 xfailed, 46 subtests passed |   355.9 |    261.6 |
| mypy               | certain             |  3,825 |  3,825 |        0 |                      |                                                                                  |         |          |
| mypy               | likely              |    782 |    782 |        0 |                      |                                                                                  |         |          |
| mypy               | guess               |    288 |    288 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union certain |  3,825 |  3,825 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union likely  |    796 |    796 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union guess   |  1,845 |  1,845 |        0 |                      |                                                                                  |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus             | shape                                        | no fix | traced | one type |
| ------------------ | -------------------------------------------- | -----: | -----: | -------: |
| django             | `call: chained .method()`                    |  1,353 |    955 |      602 |
| django             | `call: self.method()`                        |    978 |    658 |      420 |
| django             | `call: imported function`                    |    658 |    272 |      196 |
| django             | `call: param.method()`                       |    656 |    472 |      372 |
| django             | `call: local.method()`                       |    551 |    388 |      264 |
| django             | `empty list`                                 |    451 |      0 |        0 |
| django             | `copy: local`                                |    436 |    322 |      225 |
| django             | `attr: chained`                              |    406 |    280 |      183 |
| django             | `copy: param (unannotated)`                  |    350 |    239 |      144 |
| django             | `attr: self.x`                               |    342 |    270 |      141 |
| django             | `other constant`                             |    330 |     22 |       22 |
| django             | `None literal`                               |    319 |    104 |      104 |
| django             | `call: imported.attr()`                      |    301 |    146 |      100 |
| django             | `subscript: other`                           |    265 |    197 |      160 |
| django             | `dict (mixed/unknown elements)`              |    237 |    105 |       74 |
| django             | `empty dict`                                 |    202 |      0 |        0 |
| django             | `call: module function (unannotated)`        |    185 |    133 |       96 |
| django             | `tuple (mixed/unknown elements)`             |    176 |     95 |       72 |
| django             | `copy: imported`                             |    175 |      8 |        7 |
| django             | `call: builtin getattr()`                    |    174 |    153 |       72 |
| django             | `subscript: local[...]`                      |    173 |    107 |       90 |
| django             | `attr: local.x`                              |    170 |    130 |       93 |
| django             | `ListComp (unknown elements)`                |    165 |    119 |       83 |
| django             | `list (mixed/unknown elements)`              |    160 |     55 |       43 |
| django             | `conditional`                                |    157 |    127 |       65 |
| django             | `subscript: param[...]`                      |    136 |    111 |       93 |
| django             | `binop (unknown operands)`                   |    131 |     86 |       78 |
| django             | `attr: param.x`                              |    124 |    102 |       73 |
| django             | `boolop (or)`                                |    112 |     95 |       71 |
| django             | `call: builtin set()`                        |    109 |     16 |       12 |
| django             | `attr: imported.x`                           |    105 |     21 |       17 |
| django             | `call: imported class`                       |     95 |     14 |       14 |
| django             | `call: module.func()`                        |     95 |     69 |       59 |
| django             | `call: builtin enumerate()`                  |     85 |     67 |       38 |
| django             | `call: builtin sorted()`                     |     77 |     64 |       58 |
| django             | `call: builtin list()`                       |     62 |     48 |       35 |
| django             | `subscript: imported[...]`                   |     59 |     40 |       36 |
| django             | `DictComp (unknown elements)`                |     57 |     37 |       20 |
| django             | `call: builtin zip()`                        |     56 |     36 |       14 |
| django             | `call: other name`                           |     52 |     36 |       21 |
| django             | `call: local name`                           |     51 |     35 |       16 |
| django             | `call: builtin property()`                   |     49 |      0 |        0 |
| django             | `boolop (and)`                               |     42 |     29 |       22 |
| django             | `call: global.method()`                      |     42 |     29 |       19 |
| django             | `SetComp (unknown elements)`                 |     40 |     21 |       17 |
| django             | `copy: other`                                |     40 |      8 |        6 |
| django             | `empty tuple`                                |     39 |      0 |        0 |
| django             | `compare`                                    |     35 |     20 |       20 |
| django             | `call: builtin next()`                       |     34 |     31 |       27 |
| django             | `call: module class`                         |     31 |      7 |        7 |
| django             | `GeneratorExp (unknown elements)`            |     29 |     26 |       25 |
| django             | `binop (one side literal)`                   |     29 |      6 |        6 |
| django             | `copy: modclass`                             |     27 |      0 |        0 |
| django             | `copy: moddef`                               |     26 |      0 |        0 |
| django             | `call: other callee`                         |     25 |     17 |       13 |
| django             | `copy: global`                               |     25 |      4 |        4 |
| django             | `attr: module.x`                             |     21 |      5 |        4 |
| django             | `call: builtin iter()`                       |     21 |     17 |       16 |
| django             | `call: builtin reversed()`                   |     19 |     16 |        6 |
| django             | `call: builtin tuple()`                      |     19 |     13 |        7 |
| django             | `await: call: self.method()`                 |     18 |     14 |        6 |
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
| django             | `call: cls.method()`                         |     11 |      6 |        4 |
| django             | `call: builtin max()`                        |     11 |      7 |        7 |
| django             | `copy: self`                                 |      9 |      7 |        4 |
| django             | `call: capitalised`                          |      9 |      6 |        3 |
| django             | `await: call: other name`                    |      9 |      9 |        8 |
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
| django             | `subscript: self[...]`                       |      2 |      1 |        1 |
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
| sqlalchemy         | `call: chained .method()`                    |    932 |    450 |      303 |
| sqlalchemy         | `other constant`                             |    602 |      8 |        8 |
| sqlalchemy         | `attr: chained`                              |    569 |    282 |      212 |
| sqlalchemy         | `call: self.method()`                        |    537 |    291 |      153 |
| sqlalchemy         | `call: local.method()`                       |    520 |    284 |      178 |
| sqlalchemy         | `call: param.method()`                       |    446 |    272 |      163 |
| sqlalchemy         | `subscript: other`                           |    354 |    215 |      136 |
| sqlalchemy         | `copy: local`                                |    351 |    219 |      134 |
| sqlalchemy         | `attr: self.x`                               |    348 |    274 |      152 |
| sqlalchemy         | `call: imported function`                    |    334 |    160 |       89 |
| sqlalchemy         | `call: imported.attr()`                      |    317 |    169 |      111 |
| sqlalchemy         | `attr: param.x`                              |    312 |    249 |      150 |
| sqlalchemy         | `attr: local.x`                              |    258 |    201 |      124 |
| sqlalchemy         | `tuple (mixed/unknown elements)`             |    202 |    135 |       91 |
| sqlalchemy         | `copy: param (unannotated)`                  |    183 |    135 |       92 |
| sqlalchemy         | `subscript: local[...]`                      |    173 |     94 |       55 |
| sqlalchemy         | `None literal`                               |    172 |     73 |       73 |
| sqlalchemy         | `ListComp (unknown elements)`                |    156 |    119 |       70 |
| sqlalchemy         | `copy: modclass`                             |    147 |      1 |        1 |
| sqlalchemy         | `attr: imported.x`                           |    145 |     17 |       17 |
| sqlalchemy         | `copy: imported`                             |    118 |      1 |        1 |
| sqlalchemy         | `call: builtin list()`                       |    117 |     75 |       45 |
| sqlalchemy         | `empty list`                                 |    115 |      0 |        0 |
| sqlalchemy         | `call: module.func()`                        |    107 |     52 |       44 |
| sqlalchemy         | `copy: param (annotated)`                    |    106 |     87 |       51 |
| sqlalchemy         | `dict (mixed/unknown elements)`              |    103 |     16 |       14 |
| sqlalchemy         | `call: builtin getattr()`                    |    100 |     81 |       36 |
| sqlalchemy         | `call: param name`                           |     90 |     36 |       14 |
| sqlalchemy         | `empty dict`                                 |     82 |      0 |        0 |
| sqlalchemy         | `call: builtin set()`                        |     82 |     34 |       23 |
| sqlalchemy         | `binop (unknown operands)`                   |     81 |     43 |       32 |
| sqlalchemy         | `call: other name`                           |     76 |     58 |       34 |
| sqlalchemy         | `subscript: param[...]`                      |     74 |     59 |       35 |
| sqlalchemy         | `boolop (or)`                                |     73 |     59 |       47 |
| sqlalchemy         | `conditional`                                |     71 |     40 |       21 |
| sqlalchemy         | `call: local name`                           |     63 |     52 |       23 |
| sqlalchemy         | `copy: other`                                |     63 |     20 |       16 |
| sqlalchemy         | `list (mixed/unknown elements)`              |     62 |     18 |       10 |
| sqlalchemy         | `DictComp (unknown elements)`                |     60 |     38 |       16 |
| sqlalchemy         | `call: module function (unannotated)`        |     59 |     49 |       37 |
| sqlalchemy         | `call: builtin zip()`                        |     57 |     39 |       19 |
| sqlalchemy         | `copy: global`                               |     50 |      6 |        6 |
| sqlalchemy         | `call: builtin dict()`                       |     49 |     24 |       12 |
| sqlalchemy         | `call: builtin enumerate()`                  |     39 |     29 |        6 |
| sqlalchemy         | `call: builtin tuple()`                      |     38 |     15 |        5 |
| sqlalchemy         | `call: other.method()`                       |     36 |     20 |       10 |
| sqlalchemy         | `SetComp (unknown elements)`                 |     35 |     22 |       16 |
| sqlalchemy         | `call: imported class`                       |     33 |      7 |        7 |
| sqlalchemy         | `call: module function (annotated)`          |     32 |     30 |       14 |
| sqlalchemy         | `call: cls.method()`                         |     30 |     24 |       15 |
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
| sqlalchemy         | `call: global.method()`                      |     13 |     11 |       11 |
| sqlalchemy         | `copy: moddef`                               |     13 |      0 |        0 |
| sqlalchemy         | `call: builtin sorted()`                     |     12 |      8 |        7 |
| sqlalchemy         | `subscript: global[...]`                     |     12 |     11 |        9 |
| sqlalchemy         | `call: global name`                          |     12 |     12 |        3 |
| sqlalchemy         | `attr: module.x`                             |     11 |      9 |        9 |
| sqlalchemy         | `copy: builtin`                              |     11 |      0 |        0 |
| sqlalchemy         | `attr: other.x`                              |     10 |      7 |        7 |
| sqlalchemy         | `call: builtin object()`                     |     10 |      7 |        7 |
| sqlalchemy         | `call: modclass.method()`                    |      8 |      8 |        5 |
| sqlalchemy         | `subscript: other[...]`                      |      8 |      8 |        4 |
| sqlalchemy         | `call: builtin reversed()`                   |      8 |      6 |        6 |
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
| sqlalchemy         | `call: builtin sum()`                        |      2 |      2 |        2 |
| sqlalchemy         | `await: call: module function (unannotated)` |      2 |      2 |        2 |
| sqlalchemy         | `await: copy: param (annotated)`             |      1 |      0 |        0 |
| sqlalchemy         | `JoinedStr`                                  |      1 |      0 |        0 |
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
| pandas             | `call: chained .method()`                    |  3,904 |  2,929 |    2,608 |
| pandas             | `call: local.method()`                       |  3,517 |  2,698 |    2,402 |
| pandas             | `call: module.func()`                        |  3,314 |  2,184 |    2,077 |
| pandas             | `copy: param (unannotated)`                  |  1,952 |  1,732 |      791 |
| pandas             | `subscript: other`                           |  1,509 |  1,225 |    1,095 |
| pandas             | `call: imported function`                    |  1,428 |  1,026 |      872 |
| pandas             | `call: param.method()`                       |  1,197 |    800 |      594 |
| pandas             | `binop (unknown operands)`                   |  1,100 |    949 |      802 |
| pandas             | `subscript: local[...]`                      |    948 |    758 |      708 |
| pandas             | `call: param name`                           |    769 |    726 |      270 |
| pandas             | `list (mixed/unknown elements)`              |    763 |    517 |      384 |
| pandas             | `attr: chained`                              |    729 |    478 |      383 |
| pandas             | `call: imported class`                       |    631 |    541 |      536 |
| pandas             | `call: self.method()`                        |    577 |    389 |      239 |
| pandas             | `call: other callee`                         |    502 |    417 |      338 |
| pandas             | `conditional`                                |    470 |    379 |      200 |
| pandas             | `attr: local.x`                              |    410 |    300 |      238 |
| pandas             | `copy: local`                                |    400 |    259 |      182 |
| pandas             | `subscript: param[...]`                      |    384 |    276 |      164 |
| pandas             | `tuple (mixed/unknown elements)`             |    361 |    215 |      165 |
| pandas             | `ListComp (unknown elements)`                |    358 |    185 |      131 |
| pandas             | `compare`                                    |    347 |    270 |      248 |
| pandas             | `dict (mixed/unknown elements)`              |    326 |    202 |      177 |
| pandas             | `call: builtin getattr()`                    |    307 |    225 |      156 |
| pandas             | `call: builtin zip()`                        |    304 |    207 |      145 |
| pandas             | `call: imported.attr()`                      |    300 |    207 |      144 |
| pandas             | `call: local name`                           |    293 |    252 |      145 |
| pandas             | `attr: param.x`                              |    279 |    188 |      101 |
| pandas             | `call: module function (unannotated)`        |    278 |    139 |       83 |
| pandas             | `empty list`                                 |    276 |      0 |        0 |
| pandas             | `attr: self.x`                               |    270 |    189 |      103 |
| pandas             | `binop (one side literal)`                   |    253 |    199 |      178 |
| pandas             | `call: builtin enumerate()`                  |    233 |    157 |      109 |
| pandas             | `other constant`                             |    177 |     46 |       46 |
| pandas             | `call: builtin list()`                       |    170 |    124 |       84 |
| pandas             | `None literal`                               |    157 |    112 |      112 |
| pandas             | `Lambda`                                     |    120 |     76 |       76 |
| pandas             | `call: global.method()`                      |    118 |      4 |        2 |
| pandas             | `attr: module.x`                             |    116 |     79 |       77 |
| pandas             | `call: other name`                           |    113 |     75 |       53 |
| pandas             | `attr: imported.x`                           |     93 |     21 |       21 |
| pandas             | `empty dict`                                 |     90 |      0 |        0 |
| pandas             | `copy: imported`                             |     89 |     50 |       50 |
| pandas             | `call: module function (annotated)`          |     84 |     47 |       26 |
| pandas             | `copy: other`                                |     78 |      7 |        4 |
| pandas             | `copy: param (annotated)`                    |     70 |     46 |       32 |
| pandas             | `GeneratorExp (unknown elements)`            |     70 |     60 |       60 |
| pandas             | `call: capitalised`                          |     60 |     59 |       58 |
| pandas             | `copy: builtin`                              |     59 |     42 |       42 |
| pandas             | `DictComp (unknown elements)`                |     58 |     43 |       33 |
| pandas             | `call: builtin set()`                        |     49 |     19 |       14 |
| pandas             | `unaryop Invert`                             |     40 |     28 |       26 |
| pandas             | `call: other.method()`                       |     39 |     21 |       16 |
| pandas             | `call: builtin next()`                       |     36 |     29 |       21 |
| pandas             | `boolop (and)`                               |     35 |     21 |       20 |
| pandas             | `call: builtin divmod()`                     |     35 |     24 |       24 |
| pandas             | `boolop (or)`                                |     32 |     20 |       20 |
| pandas             | `call: builtin dict()`                       |     31 |     12 |        6 |
| pandas             | `call: builtin sorted()`                     |     27 |     21 |       20 |
| pandas             | `call: builtin tuple()`                      |     26 |     17 |        9 |
| pandas             | `call: builtin type()`                       |     26 |     25 |        6 |
| pandas             | `call: builtin slice()`                      |     25 |     22 |       22 |
| pandas             | `call: cls name`                             |     22 |     15 |        1 |
| pandas             | `call: builtin open()`                       |     20 |     13 |        6 |
| pandas             | `unaryop USub`                               |     19 |     14 |       14 |
| pandas             | `call: builtin max()`                        |     19 |     14 |       12 |
| pandas             | `copy: self`                                 |     18 |     16 |        9 |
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
| pandas             | `call: builtin len()`                        |     11 |      5 |        5 |
| pandas             | `copy: modclass`                             |     10 |      0 |        0 |
| pandas             | `call: builtin.method()`                     |      9 |      8 |        7 |
| pandas             | `JoinedStr`                                  |      8 |      4 |        4 |
| pandas             | `attr: cls.x`                                |      7 |      5 |        4 |
| pandas             | `call: builtin map()`                        |      7 |      7 |        7 |
| pandas             | `call: builtin abs()`                        |      7 |      6 |        6 |
| pandas             | `call: module class`                         |      7 |      3 |        2 |
| pandas             | `subscript: other[...]`                      |      6 |      3 |        3 |
| pandas             | `call: builtin iter()`                       |      6 |      4 |        4 |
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
| structlog          | `copy: local`                                |      5 |      4 |        4 |
| structlog          | `call: self.method()`                        |      4 |      4 |        0 |
| structlog          | `empty list`                                 |      4 |      0 |        0 |
| structlog          | `call: module.func()`                        |      4 |      3 |        3 |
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
| hypercorn          | `call: local.method()`                       |     12 |      2 |        1 |
| hypercorn          | `call: module.func()`                        |     12 |      7 |        7 |
| hypercorn          | `call: param.method()`                       |     11 |      2 |        1 |
| hypercorn          | `attr: param.x`                              |     11 |      8 |        8 |
| hypercorn          | `None literal`                               |     10 |      3 |        3 |
| hypercorn          | `binop (unknown operands)`                   |      9 |      1 |        1 |
| hypercorn          | `call: imported class`                       |      7 |      3 |        3 |
| hypercorn          | `subscript: param[...]`                      |      6 |      6 |        6 |
| hypercorn          | `call: other.method()`                       |      5 |      3 |        3 |
| hypercorn          | `await: call: chained .method()`             |      4 |      1 |        0 |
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
| mkdocs             | `call: local.method()`                       |     44 |     25 |       25 |
| mkdocs             | `dict (mixed/unknown elements)`              |     43 |     33 |       33 |
| mkdocs             | `attr: param.x`                              |     36 |     31 |       30 |
| mkdocs             | `call: imported function`                    |     30 |     14 |       13 |
| mkdocs             | `call: chained .method()`                    |     29 |     19 |       17 |
| mkdocs             | `call: param.method()`                       |     29 |     21 |       18 |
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
| black              | `attr: param.x`                              |     59 |     57 |       29 |
| black              | `subscript: other`                           |     36 |     31 |       17 |
| black              | `attr: local.x`                              |     34 |     31 |       23 |
| black              | `call: local.method()`                       |     32 |     30 |       21 |
| black              | `attr: chained`                              |     19 |     15 |       12 |
| black              | `copy: local`                                |     18 |     15 |       12 |
| black              | `call: chained .method()`                    |     17 |     14 |       12 |
| black              | `copy: builtin`                              |     16 |      0 |        0 |
| black              | `call: imported function`                    |     13 |      5 |        4 |
| black              | `subscript: local[...]`                      |     12 |     11 |       11 |
| black              | `boolop (and)`                               |     11 |      8 |        6 |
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
| fastapi            | `call: module function (annotated)`          |     41 |     24 |       11 |
| fastapi            | `call: chained .method()`                    |     41 |     39 |       20 |
| fastapi            | `call: imported function`                    |     38 |     31 |        8 |
| fastapi            | `call: local.method()`                       |     27 |     20 |       16 |
| fastapi            | `call: param.method()`                       |     27 |     24 |       10 |
| fastapi            | `call: builtin getattr()`                    |     25 |     22 |       18 |
| fastapi            | `copy: local`                                |     18 |     17 |       11 |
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
| fastapi            | `ListComp (unknown elements)`                |      5 |      3 |        1 |
| fastapi            | `attr: param.x`                              |      5 |      4 |        4 |
| fastapi            | `call: other callee`                         |      5 |      5 |        5 |
| fastapi            | `call: global.method()`                      |      5 |      3 |        2 |
| fastapi            | `call: builtin dict()`                       |      5 |      2 |        0 |
| fastapi            | `call: other.method()`                       |      4 |      3 |        2 |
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
| fastapi            | `await: call: local.method()`                |      1 |      0 |        0 |
| fastapi            | `call: builtin object()`                     |      1 |      0 |        0 |
| fastapi            | `call: self.method()`                        |      1 |      1 |        1 |
| fastapi            | `other constant`                             |      1 |      0 |        0 |
| fastapi            | `call: imported.attr()`                      |      1 |      1 |        1 |
| fastapi            | `call: builtin type()`                       |      1 |      1 |        0 |
| fastapi            | `compare`                                    |      1 |      1 |        1 |
| fastapi            | `attr: other.x`                              |      1 |      1 |        0 |
| cattrs             | `call: imported function`                    |     54 |     44 |       17 |
| cattrs             | `attr: local.x`                              |     20 |     19 |       11 |
| cattrs             | `empty dict`                                 |     20 |      0 |        0 |
| cattrs             | `copy: local`                                |     19 |     19 |        9 |
| cattrs             | `call: builtin getattr()`                    |     18 |     15 |        3 |
| cattrs             | `empty list`                                 |     18 |      0 |        0 |
| cattrs             | `attr: param.x`                              |     15 |     15 |        7 |
| cattrs             | `call: chained .method()`                    |     13 |     11 |        7 |
| cattrs             | `copy: imported`                             |     11 |      3 |        3 |
| cattrs             | `conditional`                                |     10 |     10 |        5 |
| cattrs             | `attr: global.x`                             |      9 |      1 |        1 |
| cattrs             | `call: builtin set()`                        |      8 |      3 |        0 |
| cattrs             | `subscript: local[...]`                      |      8 |      6 |        5 |
| cattrs             | `call: local.method()`                       |      8 |      8 |        4 |
| cattrs             | `boolop (or)`                                |      7 |      6 |        2 |
| cattrs             | `SetComp (unknown elements)`                 |      7 |      7 |        0 |
| cattrs             | `copy: builtin`                              |      6 |      4 |        4 |
| cattrs             | `call: param.method()`                       |      6 |      5 |        4 |
| cattrs             | `subscript: other`                           |      6 |      5 |        0 |
| cattrs             | `call: builtin zip()`                        |      6 |      6 |        2 |
| cattrs             | `subscript: param[...]`                      |      6 |      6 |        4 |
| cattrs             | `copy: param (annotated)`                    |      6 |      6 |        3 |
| cattrs             | `None literal`                               |      6 |      5 |        5 |
| cattrs             | `call: module function (annotated)`          |      6 |      6 |        2 |
| cattrs             | `attr: imported.x`                           |      5 |      5 |        0 |
| cattrs             | `attr: chained`                              |      5 |      5 |        5 |
| cattrs             | `call: other.method()`                       |      5 |      5 |        3 |
| cattrs             | `dict (mixed/unknown elements)`              |      5 |      5 |        0 |
| cattrs             | `DictComp (unknown elements)`                |      4 |      2 |        1 |
| cattrs             | `call: builtin enumerate()`                  |      4 |      4 |        3 |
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
| cattrs             | `call: builtin dict()`                       |      1 |      1 |        1 |
| cattrs             | `call: param name`                           |      1 |      1 |        0 |
| cattrs             | `call: other callee`                         |      1 |      1 |        0 |
| pytest             | `call: chained .method()`                    |    156 |    126 |       98 |
| pytest             | `call: self.method()`                        |     89 |     76 |       61 |
| pytest             | `attr: chained`                              |     66 |     54 |       48 |
| pytest             | `copy: local`                                |     61 |     47 |       38 |
| pytest             | `call: local.method()`                       |     55 |     41 |       35 |
| pytest             | `attr: param.x`                              |     53 |     46 |       37 |
| pytest             | `call: builtin getattr()`                    |     51 |     45 |       31 |
| pytest             | `call: param.method()`                       |     51 |     46 |       41 |
| pytest             | `empty list`                                 |     49 |      0 |        0 |
| pytest             | `call: module.func()`                        |     45 |     31 |       27 |
| pytest             | `attr: local.x`                              |     45 |     35 |       24 |
| pytest             | `subscript: other`                           |     42 |     29 |       19 |
| pytest             | `attr: self.x`                               |     28 |     26 |       17 |
| pytest             | `None literal`                               |     27 |     23 |       23 |
| pytest             | `conditional`                                |     27 |     25 |       19 |
| pytest             | `tuple (mixed/unknown elements)`             |     23 |     21 |       19 |
| pytest             | `copy: param (annotated)`                    |     23 |     16 |        9 |
| pytest             | `call: module function (annotated)`          |     22 |     21 |        8 |
| pytest             | `binop (unknown operands)`                   |     20 |     17 |       14 |
| pytest             | `call: imported class`                       |     19 |      5 |        5 |
| pytest             | `other constant`                             |     17 |      4 |        4 |
| pytest             | `boolop (or)`                                |     17 |     11 |       10 |
| pytest             | `call: other callee`                         |     17 |      4 |        4 |
| pytest             | `ListComp (unknown elements)`                |     15 |     11 |        9 |
| pytest             | `call: imported.attr()`                      |     15 |      8 |        7 |
| pytest             | `call: other name`                           |     14 |     12 |       10 |
| pytest             | `call: builtin list()`                       |     12 |     10 |        9 |
| pytest             | `call: module class`                         |     12 |     10 |       10 |
| pytest             | `call: imported function`                    |     11 |      9 |        7 |
| pytest             | `call: builtin enumerate()`                  |     10 |      6 |        2 |
| pytest             | `Yield`                                      |     10 |      7 |        7 |
| pytest             | `copy: other`                                |     10 |      1 |        1 |
| pytest             | `subscript: local[...]`                      |      9 |      6 |        4 |
| pytest             | `DictComp (unknown elements)`                |      9 |      6 |        4 |
| pytest             | `list (mixed/unknown elements)`              |      9 |      7 |        6 |
| pytest             | `call: builtin reversed()`                   |      9 |      8 |        5 |
| pytest             | `dict (mixed/unknown elements)`              |      8 |      3 |        3 |
| pytest             | `call: module function (unannotated)`        |      8 |      3 |        3 |
| pytest             | `call: builtin sorted()`                     |      8 |      7 |        7 |
| pytest             | `compare`                                    |      7 |      7 |        7 |
| pytest             | `unaryop USub`                               |      7 |      3 |        3 |
| pytest             | `attr: module.x`                             |      7 |      4 |        1 |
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
| pytest             | `call: builtin dict()`                       |      3 |      2 |        2 |
| pytest             | `call: builtin max()`                        |      3 |      3 |        3 |
| pytest             | `copy: modclass`                             |      3 |      0 |        0 |
| pytest             | `call: builtin set()`                        |      3 |      2 |        0 |
| pytest             | `call: builtin compile()`                    |      3 |      3 |        3 |
| pytest             | `copy: self`                                 |      2 |      2 |        2 |
| pytest             | `call: builtin str()`                        |      2 |      2 |        2 |
| pytest             | `boolop (and)`                               |      2 |      2 |        0 |
| pytest             | `call: cls.method()`                         |      2 |      1 |        1 |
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
| pytest             | `call: builtin eval()`                       |      1 |      1 |        0 |
| pytest             | `call: builtin min()`                        |      1 |      0 |        0 |
| botocore           | `call: self.method()`                        |    367 |    322 |      210 |
| botocore           | `call: chained .method()`                    |    345 |    295 |      185 |
| botocore           | `call: param.method()`                       |    245 |    215 |      142 |
| botocore           | `call: local.method()`                       |    233 |    197 |      122 |
| botocore           | `copy: param (unannotated)`                  |    100 |     92 |       67 |
| botocore           | `subscript: other`                           |     97 |     76 |       61 |
| botocore           | `call: imported function`                    |     84 |     66 |       54 |
| botocore           | `attr: param.x`                              |     79 |     74 |       38 |
| botocore           | `empty dict`                                 |     76 |      0 |        0 |
| botocore           | `subscript: local[...]`                      |     75 |     68 |       46 |
| botocore           | `copy: local`                                |     71 |     65 |       49 |
| botocore           | `dict (mixed/unknown elements)`              |     70 |     36 |       27 |
| botocore           | `subscript: param[...]`                      |     65 |     53 |       32 |
| botocore           | `attr: self.x`                               |     60 |     57 |       31 |
| botocore           | `attr: chained`                              |     55 |     38 |       33 |
| botocore           | `empty list`                                 |     48 |      0 |        0 |
| botocore           | `call: module.func()`                        |     37 |     25 |       12 |
| botocore           | `call: module function (unannotated)`        |     33 |     26 |       20 |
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
| botocore           | `conditional`                                |      6 |      4 |        2 |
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
| uvicorn            | `call: chained .method()`                    |     32 |     29 |       24 |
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
| uvicorn            | `call: builtin hasattr()`                    |      1 |      0 |        0 |
| uvicorn            | `await: call: other name`                    |      1 |      1 |        0 |
| uvicorn            | `other constant`                             |      1 |      1 |        1 |
| uvicorn            | `subscript: local[...]`                      |      1 |      1 |        1 |
| uvicorn            | `call: local name`                           |      1 |      1 |        0 |
| uvicorn            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| uvicorn            | `copy: self`                                 |      1 |      1 |        0 |
| uvicorn            | `call: builtin list()`                       |      1 |      1 |        1 |
| mcp                | `call: chained .method()`                    |     73 |     66 |       40 |
| mcp                | `call: other callee`                         |     50 |     44 |       44 |
| mcp                | `call: imported function`                    |     46 |     38 |       20 |
| mcp                | `call: param.method()`                       |     42 |     41 |       16 |
| mcp                | `conditional`                                |     41 |     39 |       17 |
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
| mcp                | `subscript: other`                           |     10 |      9 |        8 |
| mcp                | `call: builtin getattr()`                    |     10 |      7 |        3 |
| mcp                | `copy: param (annotated)`                    |     10 |      9 |        6 |
| mcp                | `ListComp (unknown elements)`                |     10 |      8 |        7 |
| mcp                | `Yield`                                      |     10 |      9 |        9 |
| mcp                | `dict (mixed/unknown elements)`              |     10 |      9 |        9 |
| mcp                | `call: self.method()`                        |      9 |      8 |        6 |
| mcp                | `copy: other`                                |      9 |      7 |        7 |
| mcp                | `call: global.method()`                      |      9 |      7 |        3 |
| mcp                | `await: call: param name`                    |      5 |      5 |        2 |
| mcp                | `call: other.method()`                       |      5 |      4 |        3 |
| mcp                | `call: module class`                         |      5 |      5 |        5 |
| mcp                | `copy: imported`                             |      4 |      1 |        1 |
| mcp                | `boolop (and)`                               |      4 |      4 |        3 |
| mcp                | `subscript: local[...]`                      |      4 |      3 |        3 |
| mcp                | `SetComp (unknown elements)`                 |      4 |      4 |        4 |
| mcp                | `-`                                          |      4 |      0 |        0 |
| mcp                | `await: call: module function (annotated)`   |      4 |      4 |        1 |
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
| requests           | `call: imported function`                    |     43 |     39 |       35 |
| requests           | `copy: local`                                |     30 |     25 |       14 |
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
| requests           | `call: local name`                           |      4 |      4 |        3 |
| requests           | `compare`                                    |      4 |      2 |        2 |
| requests           | `call: module class`                         |      4 |      4 |        4 |
| requests           | `call: imported class`                       |      3 |      3 |        3 |
| requests           | `binop (one side literal)`                   |      3 |      1 |        1 |
| requests           | `attr: module.x`                             |      3 |      1 |        1 |
| requests           | `copy: global`                               |      3 |      0 |        0 |
| requests           | `attr: param.x`                              |      3 |      3 |        3 |
| requests           | `binop (unknown operands)`                   |      3 |      2 |        2 |
| requests           | `call: module function (annotated)`          |      3 |      2 |        2 |
| requests           | `boolop (and)`                               |      2 |      2 |        1 |
| requests           | `call: builtin list()`                       |      2 |      0 |        0 |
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
| pdm                | `call: chained .method()`                    |    143 |    119 |       96 |
| pdm                | `call: local.method()`                       |    107 |     85 |       75 |
| pdm                | `attr: chained`                              |     66 |     53 |       38 |
| pdm                | `call: module.func()`                        |     60 |     40 |       36 |
| pdm                | `call: imported function`                    |     56 |     50 |       48 |
| pdm                | `call: param.method()`                       |     54 |     48 |       37 |
| pdm                | `conditional`                                |     50 |     44 |       26 |
| pdm                | `tuple (mixed/unknown elements)`             |     40 |     12 |        8 |
| pdm                | `call: imported.attr()`                      |     35 |     32 |       27 |
| pdm                | `copy: local`                                |     33 |     28 |       23 |
| pdm                | `attr: local.x`                              |     30 |     25 |       11 |
| pdm                | `boolop (or)`                                |     30 |     27 |       23 |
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
| strawberry-graphql | `call: chained .method()`                    |     65 |     42 |       21 |
| strawberry-graphql | `call: imported function`                    |     64 |     48 |       13 |
| strawberry-graphql | `attr: chained`                              |     55 |     42 |       30 |
| strawberry-graphql | `call: builtin getattr()`                    |     43 |     31 |       14 |
| strawberry-graphql | `attr: param.x`                              |     42 |     34 |       21 |
| strawberry-graphql | `conditional`                                |     41 |     33 |       10 |
| strawberry-graphql | `call: self.method()`                        |     39 |     20 |       15 |
| strawberry-graphql | `call: local.method()`                       |     39 |     23 |       11 |
| strawberry-graphql | `attr: local.x`                              |     39 |     33 |       19 |
| strawberry-graphql | `subscript: other`                           |     34 |     21 |       17 |
| strawberry-graphql | `copy: local`                                |     28 |     19 |       14 |
| strawberry-graphql | `call: module function (annotated)`          |     23 |     18 |        3 |
| strawberry-graphql | `call: module.func()`                        |     23 |     18 |       12 |
| strawberry-graphql | `call: param.method()`                       |     21 |     11 |        4 |
| strawberry-graphql | `ListComp (unknown elements)`                |     17 |      8 |        4 |
| strawberry-graphql | `empty list`                                 |     17 |      0 |        0 |
| strawberry-graphql | `copy: imported`                             |     16 |      1 |        1 |
| strawberry-graphql | `attr: self.x`                               |     15 |     13 |        5 |
| strawberry-graphql | `tuple (mixed/unknown elements)`             |     14 |      4 |        2 |
| strawberry-graphql | `boolop (or)`                                |     14 |     12 |        9 |
| strawberry-graphql | `copy: param (annotated)`                    |     14 |      8 |        4 |
| strawberry-graphql | `empty dict`                                 |     13 |      0 |        0 |
| strawberry-graphql | `await: call: self.method()`                 |     12 |      0 |        0 |
| strawberry-graphql | `call: param name`                           |     12 |      9 |        6 |
| strawberry-graphql | `subscript: local[...]`                      |     11 |      4 |        3 |
| strawberry-graphql | `DictComp (unknown elements)`                |     11 |      8 |        5 |
| strawberry-graphql | `None literal`                               |     11 |     11 |       11 |
| strawberry-graphql | `GeneratorExp (unknown elements)`            |     10 |     10 |       10 |
| strawberry-graphql | `binop (unknown operands)`                   |      9 |      4 |        3 |
| strawberry-graphql | `other constant`                             |      8 |      1 |        1 |
| strawberry-graphql | `copy: modclass`                             |      8 |      0 |        0 |
| strawberry-graphql | `call: imported class`                       |      8 |      5 |        5 |
| strawberry-graphql | `dict (mixed/unknown elements)`              |      8 |      1 |        1 |
| strawberry-graphql | `call: builtin enumerate()`                  |      8 |      8 |        6 |
| strawberry-graphql | `call: other name`                           |      8 |      6 |        3 |
| strawberry-graphql | `call: builtin sorted()`                     |      7 |      1 |        0 |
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
| pygments           | `binop (one side literal)`                   |    102 |     19 |       19 |
| pygments           | `copy: param (unannotated)`                  |     97 |     89 |       89 |
| pygments           | `call: imported function`                    |     91 |     24 |       19 |
| pygments           | `call: local.method()`                       |     90 |     68 |       63 |
| pygments           | `call: param.method()`                       |     78 |     74 |       71 |
| pygments           | `attr: module.x`                             |     64 |      0 |        0 |
| pygments           | `call: chained .method()`                    |     63 |     49 |       39 |
| pygments           | `copy: local`                                |     60 |     46 |       42 |
| pygments           | `call: self.method()`                        |     52 |     43 |       38 |
| pygments           | `tuple (mixed/unknown elements)`             |     51 |     11 |       10 |
| pygments           | `attr: self.x`                               |     42 |     35 |       24 |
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
| pygments           | `attr: imported.x`                           |     16 |      3 |        3 |
| pygments           | `call: modclass.method()`                    |     16 |     16 |       16 |
| pygments           | `attr: chained`                              |     15 |      8 |        8 |
| pygments           | `attr: param.x`                              |     14 |     14 |        9 |
| pygments           | `attr: global.x`                             |     14 |      0 |        0 |
| pygments           | `call: builtin enumerate()`                  |     13 |      9 |        9 |
| pygments           | `copy: modclass`                             |     13 |      2 |        2 |
| pygments           | `empty tuple`                                |     13 |      0 |        0 |
| pygments           | `call: builtin sorted()`                     |     12 |      2 |        2 |
| pygments           | `boolop (or)`                                |     11 |     10 |        9 |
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
| pygments           | `boolop (and)`                               |      2 |      2 |        0 |
| pygments           | `call: imported class`                       |      2 |      0 |        0 |
| pygments           | `call: builtin dict()`                       |      2 |      0 |        0 |
| pygments           | `call: builtin next()`                       |      2 |      2 |        2 |
| pygments           | `call: builtin max()`                        |      2 |      1 |        1 |
| pygments           | `call: builtin zip()`                        |      2 |      0 |        0 |
| pygments           | `call: builtin open()`                       |      1 |      1 |        1 |
| pygments           | `subscript: imported[...]`                   |      1 |      0 |        0 |
| pygments           | `call: builtin staticmethod()`               |      1 |      0 |        0 |
| pygments           | `call: module class`                         |      1 |      1 |        1 |
| pygments           | `call: builtin sum()`                        |      1 |      0 |        0 |
| pygments           | `call: builtin min()`                        |      1 |      1 |        1 |
| streamlink         | `call: chained .method()`                    |    440 |     58 |       49 |
| streamlink         | `copy: local`                                |    198 |     27 |       23 |
| streamlink         | `call: self.method()`                        |    182 |     34 |       30 |
| streamlink         | `Yield`                                      |    118 |      6 |        5 |
| streamlink         | `call: local.method()`                       |    117 |     31 |       27 |
| streamlink         | `call: imported function`                    |     72 |     40 |       37 |
| streamlink         | `call: imported.attr()`                      |     62 |      7 |        7 |
| streamlink         | `call: param.method()`                       |     38 |     23 |        7 |
| streamlink         | `boolop (or)`                                |     37 |     19 |       17 |
| streamlink         | `subscript: other`                           |     35 |      6 |        3 |
| streamlink         | `subscript: local[...]`                      |     31 |      5 |        4 |
| streamlink         | `other constant`                             |     29 |      6 |        6 |
| streamlink         | `attr: chained`                              |     28 |     17 |       16 |
| streamlink         | `call: module.func()`                        |     27 |     12 |       11 |
| streamlink         | `dict (mixed/unknown elements)`              |     26 |      2 |        2 |
| streamlink         | `copy: param (unannotated)`                  |     20 |      6 |        5 |
| streamlink         | `tuple (mixed/unknown elements)`             |     19 |     16 |       14 |
| streamlink         | `attr: param.x`                              |     16 |     13 |        6 |
| streamlink         | `attr: self.x`                               |     15 |      9 |        8 |
| streamlink         | `empty dict`                                 |     14 |      0 |        0 |
| streamlink         | `binop (unknown operands)`                   |     14 |     14 |       11 |
| streamlink         | `conditional`                                |     13 |      9 |        3 |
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
| sphinx             | `call: chained .method()`                    |    411 |    310 |      241 |
| sphinx             | `other constant`                             |    356 |      4 |        4 |
| sphinx             | `call: imported function`                    |    242 |    112 |       92 |
| sphinx             | `call: local.method()`                       |    221 |    155 |      127 |
| sphinx             | `attr: chained`                              |    174 |    132 |      117 |
| sphinx             | `copy: local`                                |    160 |    124 |      107 |
| sphinx             | `call: imported.attr()`                      |    113 |     77 |       66 |
| sphinx             | `call: param.method()`                       |    112 |     93 |       58 |
| sphinx             | `subscript: other`                           |    108 |     88 |       76 |
| sphinx             | `empty list`                                 |    104 |      0 |        0 |
| sphinx             | `binop (unknown operands)`                   |     98 |     64 |       63 |
| sphinx             | `list (mixed/unknown elements)`              |     89 |     50 |       50 |
| sphinx             | `attr: self.x`                               |     83 |     69 |       67 |
| sphinx             | `subscript: local[...]`                      |     76 |     61 |       58 |
| sphinx             | `attr: local.x`                              |     73 |     63 |       48 |
| sphinx             | `copy: other`                                |     69 |      2 |        2 |
| sphinx             | `subscript: param[...]`                      |     66 |     59 |       55 |
| sphinx             | `tuple (mixed/unknown elements)`             |     66 |     25 |       20 |
| sphinx             | `dict (mixed/unknown elements)`              |     64 |     19 |       17 |
| sphinx             | `attr: param.x`                              |     62 |     45 |       32 |
| sphinx             | `call: self.method()`                        |     60 |     37 |       27 |
| sphinx             | `call: module.func()`                        |     59 |     49 |       46 |
| sphinx             | `call: builtin list()`                       |     53 |     35 |       33 |
| sphinx             | `call: builtin getattr()`                    |     42 |     30 |       13 |
| sphinx             | `None literal`                               |     42 |     33 |       33 |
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
| tox                | `call: chained .method()`                    |    115 |     97 |       79 |
| tox                | `call: local.method()`                       |     38 |     30 |       22 |
| tox                | `conditional`                                |     30 |     27 |       22 |
| tox                | `tuple (mixed/unknown elements)`             |     29 |     21 |       17 |
| tox                | `call: param.method()`                       |     29 |     27 |       13 |
| tox                | `subscript: other`                           |     27 |     22 |       21 |
| tox                | `attr: chained`                              |     26 |     22 |       20 |
| tox                | `call: imported function`                    |     24 |     21 |       18 |
| tox                | `copy: local`                                |     24 |     20 |       18 |
| tox                | `call: builtin getattr()`                    |     21 |     17 |       12 |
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
| tox                | `attr: module.x`                             |      5 |      1 |        1 |
| tox                | `call: global.method()`                      |      4 |      2 |        1 |
| tox                | `call: builtin enumerate()`                  |      4 |      4 |        2 |
| tox                | `None literal`                               |      4 |      2 |        2 |
| tox                | `call: other name`                           |      4 |      2 |        1 |
| tox                | `call: builtin.method()`                     |      4 |      3 |        2 |
| tox                | `other constant`                             |      4 |      0 |        0 |
| tox                | `call: builtin list()`                       |      3 |      2 |        2 |
| tox                | `GeneratorExp (unknown elements)`            |      3 |      3 |        3 |
| tox                | `subscript: param[...]`                      |      3 |      3 |        1 |
| tox                | `Yield`                                      |      3 |      3 |        3 |
| tox                | `attr: param.x`                              |      3 |      3 |        3 |
| tox                | `compare`                                    |      3 |      3 |        3 |
| tox                | `call: module function (annotated)`          |      3 |      3 |        2 |
| tox                | `call: imported.attr()`                      |      3 |      3 |        3 |
| tox                | `call: builtin object()`                     |      2 |      0 |        0 |
| tox                | `call: builtin next()`                       |      2 |      0 |        0 |
| tox                | `call: str-literal.method()`                 |      2 |      1 |        1 |
| tox                | `empty dict`                                 |      2 |      0 |        0 |
| tox                | `binop (one side literal)`                   |      2 |      2 |        2 |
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
| tox                | `JoinedStr`                                  |      1 |      1 |        1 |
| tox                | `call: builtin vars()`                       |      1 |      1 |        0 |
| tox                | `call: cls.method()`                         |      1 |      1 |        1 |
| tox                | `call: other.method()`                       |      1 |      1 |        1 |
| trio               | `call: imported.attr()`                      |    268 |    244 |      243 |
| trio               | `call: module.func()`                        |    206 |    171 |      167 |
| trio               | `call: module function (annotated)`          |     82 |     42 |       40 |
| trio               | `empty list`                                 |     61 |      0 |        0 |
| trio               | `call: imported class`                       |     48 |     38 |       38 |
| trio               | `call: other callee`                         |     47 |     43 |       43 |
| trio               | `await: call: local.method()`                |     45 |     40 |       38 |
| trio               | `call: imported function`                    |     44 |     28 |       27 |
| trio               | `call: local.method()`                       |     44 |     43 |       35 |
| trio               | `call: other name`                           |     38 |     36 |       35 |
| trio               | `await: call: module function (annotated)`   |     36 |     36 |       36 |
| trio               | `call: chained .method()`                    |     35 |     28 |       18 |
| trio               | `call: param.method()`                       |     29 |     28 |       27 |
| trio               | `await: call: imported function`             |     29 |     29 |       29 |
| trio               | `attr: chained`                              |     27 |     23 |       21 |
| trio               | `subscript: other`                           |     24 |     20 |       18 |
| trio               | `copy: local`                                |     24 |     20 |       20 |
| trio               | `tuple (mixed/unknown elements)`             |     24 |     21 |       15 |
| trio               | `attr: local.x`                              |     21 |     16 |       13 |
| trio               | `copy: param (annotated)`                    |     17 |     16 |       14 |
| trio               | `call: param name`                           |     17 |     17 |       12 |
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
| langchain-core     | `call: imported function`                    |    115 |     93 |       49 |
| langchain-core     | `call: chained .method()`                    |    113 |     75 |       46 |
| langchain-core     | `copy: local`                                |     87 |     71 |       38 |
| langchain-core     | `call: self.method()`                        |     69 |     39 |       19 |
| langchain-core     | `boolop (or)`                                |     56 |     46 |       29 |
| langchain-core     | `dict (mixed/unknown elements)`              |     54 |     37 |       19 |
| langchain-core     | `conditional`                                |     52 |     43 |       22 |
| langchain-core     | `copy: param (annotated)`                    |     50 |     34 |       18 |
| langchain-core     | `call: module function (annotated)`          |     46 |     33 |       13 |
| langchain-core     | `DictComp (unknown elements)`                |     43 |     32 |       20 |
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
| langchain-core     | `subscript: local[...]`                      |     17 |     14 |        9 |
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
| langchain-core     | `copy: other`                                |      7 |      5 |        3 |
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
| pint               | `call: self.method()`                        |    274 |     40 |       34 |
| pint               | `call: local.method()`                       |    164 |     26 |       22 |
| pint               | `call: chained .method()`                    |    150 |     48 |       39 |
| pint               | `binop (unknown operands)`                   |    134 |     13 |        8 |
| pint               | `tuple (mixed/unknown elements)`             |    128 |      2 |        1 |
| pint               | `call: param.method()`                       |    104 |     27 |       25 |
| pint               | `copy: param (unannotated)`                  |     99 |      5 |        3 |
| pint               | `call: module.func()`                        |     96 |      4 |        3 |
| pint               | `call: imported function`                    |     88 |     40 |       28 |
| pint               | `binop (one side literal)`                   |     79 |      2 |        2 |
| pint               | `call: imported.attr()`                      |     65 |     13 |       11 |
| pint               | `attr: chained`                              |     64 |     22 |       20 |
| pint               | `call: module function (unannotated)`        |     37 |     28 |       23 |
| pint               | `call: other callee`                         |     34 |      0 |        0 |
| pint               | `call: imported class`                       |     33 |      3 |        3 |
| pint               | `attr: self.x`                               |     29 |     12 |       12 |
| pint               | `call: builtin zip()`                        |     27 |      6 |        3 |
| pint               | `attr: param.x`                              |     26 |      6 |        6 |
| pint               | `call: other name`                           |     26 |     11 |        3 |
| pint               | `call: param name`                           |     22 |      5 |        3 |
| pint               | `copy: local`                                |     21 |     11 |       10 |
| pint               | `subscript: local[...]`                      |     21 |     17 |       15 |
| pint               | `attr: local.x`                              |     20 |      4 |        3 |
| pint               | `list (mixed/unknown elements)`              |     19 |      1 |        1 |
| pint               | `call: capitalised`                          |     19 |      0 |        0 |
| pint               | `call: builtin tuple()`                      |     17 |      7 |        7 |
| pint               | `call: module function (annotated)`          |     16 |     13 |       11 |
| pint               | `call: builtin dict()`                       |     16 |      3 |        2 |
| pint               | `call: local name`                           |     16 |      1 |        1 |
| pint               | `subscript: other`                           |     15 |      4 |        2 |
| pint               | `call: builtin getattr()`                    |     14 |     10 |        7 |
| pint               | `attr: imported.x`                           |     14 |      1 |        1 |
| pint               | `empty list`                                 |     13 |      0 |        0 |
| pint               | `call: builtin enumerate()`                  |     12 |      8 |        7 |
| pint               | `ListComp (unknown elements)`                |     12 |      9 |        6 |
| pint               | `copy: param (annotated)`                    |     11 |      6 |        5 |
| pint               | `None literal`                               |     10 |      3 |        3 |
| pint               | `call: builtin set()`                        |     10 |      0 |        0 |
| pint               | `GeneratorExp (unknown elements)`            |      9 |      7 |        7 |
| pint               | `Lambda`                                     |      9 |      1 |        1 |
| pint               | `subscript: param[...]`                      |      9 |      5 |        4 |
| pint               | `empty dict`                                 |      8 |      0 |        0 |
| pint               | `call: builtin divmod()`                     |      8 |      2 |        0 |
| pint               | `call: builtin next()`                       |      7 |      2 |        2 |
| pint               | `call: global.method()`                      |      7 |      1 |        1 |
| pint               | `copy: other`                                |      6 |      4 |        2 |
| pint               | `conditional`                                |      6 |      6 |        3 |
| pint               | `copy: moddef`                               |      6 |      1 |        1 |
| pint               | `DictComp (unknown elements)`                |      6 |      3 |        1 |
| pint               | `call: builtin list()`                       |      6 |      3 |        2 |
| pint               | `attr: module.x`                             |      5 |      0 |        0 |
| pint               | `copy: imported`                             |      4 |      2 |        2 |
| pint               | `dict (mixed/unknown elements)`              |      4 |      1 |        1 |
| pint               | `boolop (or)`                                |      4 |      1 |        1 |
| pint               | `other constant`                             |      4 |      3 |        3 |
| pint               | `copy: self`                                 |      4 |      4 |        4 |
| pint               | `call: module class`                         |      4 |      4 |        4 |
| pint               | `compare`                                    |      3 |      1 |        0 |
| pint               | `attr: builtin.x`                            |      3 |      0 |        0 |
| pint               | `empty tuple`                                |      3 |      0 |        0 |
| pint               | `call: builtin.method()`                     |      3 |      1 |        1 |
| pint               | `call: builtin frozenset()`                  |      2 |      2 |        2 |
| pint               | `subscript: imported[...]`                   |      2 |      0 |        0 |
| pint               | `call: other.method()`                       |      2 |      2 |        2 |
| pint               | `SetComp (unknown elements)`                 |      2 |      2 |        1 |
| pint               | `call: builtin sorted()`                     |      2 |      2 |        2 |
| pint               | `call: builtin iter()`                       |      1 |      1 |        1 |
| pint               | `copy: modclass`                             |      1 |      0 |        0 |
| pint               | `call: builtin any()`                        |      1 |      1 |        1 |
| pint               | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| pint               | `call: builtin object()`                     |      1 |      0 |        0 |
| pint               | `copy: global`                               |      1 |      1 |        1 |
| pint               | `call: str-literal.method()`                 |      1 |      1 |        1 |
| pint               | `call: builtin sum()`                        |      1 |      1 |        1 |
| pint               | `await: copy: local`                         |      1 |      0 |        0 |
| pint               | `call: builtin type()`                       |      1 |      0 |        0 |
| pint               | `copy: builtin`                              |      1 |      1 |        1 |
| pint               | `call: builtin max()`                        |      1 |      1 |        1 |
| altair             | `dict (mixed/unknown elements)`              |    472 |      6 |        2 |
| altair             | `other constant`                             |    203 |      0 |        0 |
| altair             | `call: self.method()`                        |    100 |     51 |       42 |
| altair             | `call: chained .method()`                    |     57 |     29 |       17 |
| altair             | `call: param.method()`                       |     46 |     42 |       31 |
| altair             | `call: local.method()`                       |     46 |     38 |       17 |
| altair             | `call: module function (annotated)`          |     23 |     18 |       12 |
| altair             | `call: module.func()`                        |     22 |     13 |       11 |
| altair             | `copy: param (annotated)`                    |     21 |     16 |       10 |
| altair             | `call: imported function`                    |     20 |     14 |       14 |
| altair             | `conditional`                                |     17 |     12 |        9 |
| altair             | `call: builtin getattr()`                    |     15 |     13 |        5 |
| altair             | `call: imported.attr()`                      |     12 |      8 |        7 |
| altair             | `attr: param.x`                              |     12 |     12 |        9 |
| altair             | `copy: local`                                |     11 |      9 |        4 |
| altair             | `attr: local.x`                              |     10 |      7 |        5 |
| altair             | `empty list`                                 |     10 |      0 |        0 |
| altair             | `subscript: other`                           |      9 |      7 |        6 |
| altair             | `GeneratorExp (unknown elements)`            |      9 |      8 |        8 |
| altair             | `subscript: local[...]`                      |      9 |      5 |        2 |
| altair             | `tuple (mixed/unknown elements)`             |      8 |      7 |        5 |
| altair             | `attr: chained`                              |      7 |      5 |        4 |
| altair             | `empty dict`                                 |      7 |      0 |        0 |
| altair             | `attr: imported.x`                           |      7 |      0 |        0 |
| altair             | `call: module function (unannotated)`        |      7 |      7 |        4 |
| altair             | `binop (unknown operands)`                   |      6 |      4 |        3 |
| altair             | `ListComp (unknown elements)`                |      6 |      4 |        3 |
| altair             | `attr: self.x`                               |      5 |      5 |        3 |
| altair             | `call: builtin set()`                        |      4 |      1 |        1 |
| altair             | `boolop (or)`                                |      4 |      4 |        2 |
| altair             | `subscript: param[...]`                      |      4 |      4 |        4 |
| altair             | `DictComp (unknown elements)`                |      4 |      4 |        1 |
| altair             | `binop (one side literal)`                   |      3 |      0 |        0 |
| altair             | `subscript: imported[...]`                   |      3 |      2 |        2 |
| altair             | `None literal`                               |      3 |      2 |        2 |
| altair             | `call: local name`                           |      3 |      2 |        1 |
| altair             | `call: builtin tuple()`                      |      2 |      1 |        1 |
| altair             | `subscript: self[...]`                       |      2 |      2 |        2 |
| altair             | `copy: self`                                 |      2 |      1 |        0 |
| altair             | `call: builtin dict()`                       |      2 |      0 |        0 |
| altair             | `call: builtin list()`                       |      2 |      0 |        0 |
| altair             | `call: imported class`                       |      2 |      0 |        0 |
| altair             | `call: builtin next()`                       |      2 |      2 |        0 |
| altair             | `call: other.method()`                       |      2 |      2 |        2 |
| altair             | `set (mixed/unknown elements)`               |      2 |      2 |        2 |
| altair             | `call: other name`                           |      2 |      1 |        1 |
| altair             | `subscript: other[...]`                      |      2 |      0 |        0 |
| altair             | `list (mixed/unknown elements)`              |      2 |      2 |        0 |
| altair             | `compare`                                    |      2 |      2 |        2 |
| altair             | `call: other callee`                         |      1 |      0 |        0 |
| altair             | `copy: modclass`                             |      1 |      0 |        0 |
| altair             | `call: builtin enumerate()`                  |      1 |      1 |        1 |
| altair             | `copy: imported`                             |      1 |      0 |        0 |
| altair             | `call: builtin compile()`                    |      1 |      1 |        1 |
| altair             | `call: global.method()`                      |      1 |      1 |        1 |
| altair             | `call: builtin zip()`                        |      1 |      1 |        1 |
| altair             | `call: builtin min()`                        |      1 |      1 |        1 |
| altair             | `call: builtin sorted()`                     |      1 |      1 |        1 |
| altair             | `call: cls.method()`                         |      1 |      1 |        1 |
| altair             | `call: modclass.method()`                    |      1 |      1 |        0 |
| altair             | `SetComp (unknown elements)`                 |      1 |      0 |        0 |
| altair             | `copy: global`                               |      1 |      0 |        0 |
| altair             | `call: builtin iter()`                       |      1 |      1 |        1 |
| altair             | `attr: modclass.x`                           |      1 |      0 |        0 |
| seaborn            | `call: self.method()`                        |    149 |    137 |      101 |
| seaborn            | `call: module.func()`                        |    139 |    120 |      114 |
| seaborn            | `call: local.method()`                       |    126 |    110 |       93 |
| seaborn            | `call: chained .method()`                    |    124 |    112 |       96 |
| seaborn            | `call: param.method()`                       |    124 |    117 |       63 |
| seaborn            | `call: imported function`                    |     89 |     73 |       58 |
| seaborn            | `tuple (mixed/unknown elements)`             |     81 |     57 |       44 |
| seaborn            | `binop (unknown operands)`                   |     79 |     70 |       56 |
| seaborn            | `subscript: other`                           |     70 |     61 |       50 |
| seaborn            | `copy: param (unannotated)`                  |     68 |     50 |       26 |
| seaborn            | `copy: local`                                |     59 |     49 |       31 |
| seaborn            | `empty list`                                 |     55 |      0 |        0 |
| seaborn            | `attr: self.x`                               |     49 |     44 |       18 |
| seaborn            | `conditional`                                |     48 |     42 |       24 |
| seaborn            | `ListComp (unknown elements)`                |     45 |     44 |       40 |
| seaborn            | `subscript: local[...]`                      |     42 |     39 |       28 |
| seaborn            | `attr: chained`                              |     41 |     33 |       30 |
| seaborn            | `call: local name`                           |     39 |     39 |       36 |
| seaborn            | `subscript: imported[...]`                   |     33 |      1 |        0 |
| seaborn            | `dict (mixed/unknown elements)`              |     32 |     29 |       11 |
| seaborn            | `empty dict`                                 |     30 |      0 |        0 |
| seaborn            | `binop (one side literal)`                   |     30 |     21 |       19 |
| seaborn            | `call: builtin getattr()`                    |     29 |     23 |        9 |
| seaborn            | `call: builtin enumerate()`                  |     29 |     25 |       20 |
| seaborn            | `call: builtin zip()`                        |     29 |     27 |       22 |
| seaborn            | `subscript: param[...]`                      |     26 |     25 |       21 |
| seaborn            | `None literal`                               |     25 |     12 |       12 |
| seaborn            | `call: param name`                           |     25 |     25 |       18 |
| seaborn            | `list (mixed/unknown elements)`              |     25 |     21 |       17 |
| seaborn            | `DictComp (unknown elements)`                |     25 |     22 |       19 |
| seaborn            | `call: builtin dict()`                       |     24 |     22 |       10 |
| seaborn            | `other constant`                             |     20 |      9 |        9 |
| seaborn            | `call: imported.attr()`                      |     19 |     14 |       13 |
| seaborn            | `call: module function (unannotated)`        |     16 |     15 |        5 |
| seaborn            | `compare`                                    |     14 |     12 |       10 |
| seaborn            | `attr: local.x`                              |     13 |     13 |       13 |
| seaborn            | `call: other name`                           |     12 |      7 |        6 |
| seaborn            | `attr: param.x`                              |     10 |      8 |        7 |
| seaborn            | `boolop (or)`                                |      9 |      9 |        7 |
| seaborn            | `call: builtin min()`                        |      8 |      8 |        3 |
| seaborn            | `boolop (and)`                               |      7 |      6 |        5 |
| seaborn            | `call: builtin tuple()`                      |      7 |      7 |        2 |
| seaborn            | `subscript: self[...]`                       |      7 |      3 |        3 |
| seaborn            | `call: builtin list()`                       |      6 |      6 |        5 |
| seaborn            | `attr: module.x`                             |      6 |      6 |        6 |
| seaborn            | `copy: param (annotated)`                    |      5 |      5 |        3 |
| seaborn            | `call: builtin max()`                        |      5 |      5 |        3 |
| seaborn            | `call: other.method()`                       |      4 |      3 |        2 |
| seaborn            | `SetComp (unknown elements)`                 |      3 |      3 |        3 |
| seaborn            | `call: other callee`                         |      3 |      2 |        1 |
| seaborn            | `call: imported class`                       |      3 |      2 |        2 |
| seaborn            | `copy: imported`                             |      3 |      3 |        3 |
| seaborn            | `call: builtin sorted()`                     |      3 |      2 |        1 |
| seaborn            | `copy: other`                                |      2 |      1 |        1 |
| seaborn            | `unaryop Invert`                             |      2 |      1 |        0 |
| seaborn            | `copy: modclass`                             |      2 |      2 |        2 |
| seaborn            | `call: capitalised`                          |      2 |      2 |        0 |
| seaborn            | `copy: moddef`                               |      2 |      1 |        1 |
| seaborn            | `copy: global`                               |      2 |      0 |        0 |
| seaborn            | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| seaborn            | `call: module class`                         |      1 |      0 |        0 |
| seaborn            | `call: builtin sum()`                        |      1 |      1 |        0 |
| seaborn            | `GeneratorExp (unknown elements)`            |      1 |      1 |        1 |
| seaborn            | `call: builtin set()`                        |      1 |      1 |        1 |
| seaborn            | `call: builtin reversed()`                   |      1 |      1 |        0 |
| seaborn            | `call: builtin slice()`                      |      1 |      1 |        1 |
| seaborn            | `copy: builtin`                              |      1 |      0 |        0 |
| seaborn            | `call: builtin str()`                        |      1 |      0 |        0 |
| seaborn            | `call: builtin map()`                        |      1 |      1 |        1 |
| seaborn            | `call: self name`                            |      1 |      1 |        1 |
| aiohttp            | `call: chained .method()`                    |    106 |    100 |       69 |
| aiohttp            | `attr: self.x`                               |     80 |     76 |       42 |
| aiohttp            | `other constant`                             |     74 |      2 |        2 |
| aiohttp            | `call: local.method()`                       |     66 |     59 |       43 |
| aiohttp            | `call: module.func()`                        |     43 |     29 |       29 |
| aiohttp            | `attr: local.x`                              |     34 |     32 |       22 |
| aiohttp            | `copy: local`                                |     27 |     27 |       22 |
| aiohttp            | `attr: chained`                              |     25 |     14 |       12 |
| aiohttp            | `conditional`                                |     25 |     23 |       13 |
| aiohttp            | `attr: param.x`                              |     25 |     24 |       11 |
| aiohttp            | `tuple (mixed/unknown elements)`             |     19 |     12 |       10 |
| aiohttp            | `subscript: other`                           |     18 |     17 |       17 |
| aiohttp            | `call: self.method()`                        |     16 |     14 |       11 |
| aiohttp            | `call: param.method()`                       |     16 |     16 |       10 |
| aiohttp            | `copy: param (annotated)`                    |     15 |     13 |        8 |
| aiohttp            | `binop (unknown operands)`                   |     15 |      9 |        7 |
| aiohttp            | `await: call: chained .method()`             |     15 |     10 |        8 |
| aiohttp            | `None literal`                               |     14 |      8 |        8 |
| aiohttp            | `await: call: local.method()`                |     14 |      6 |        3 |
| aiohttp            | `subscript: imported[...]`                   |     13 |      0 |        0 |
| aiohttp            | `empty list`                                 |     12 |      0 |        0 |
| aiohttp            | `call: imported class`                       |     12 |      8 |        7 |
| aiohttp            | `copy: imported`                             |     11 |      0 |        0 |
| aiohttp            | `await: call: self.method()`                 |     11 |     11 |        5 |
| aiohttp            | `boolop (or)`                                |     10 |      6 |        5 |
| aiohttp            | `call: global.method()`                      |      9 |      7 |        7 |
| aiohttp            | `dict (mixed/unknown elements)`              |      8 |      5 |        5 |
| aiohttp            | `attr: module.x`                             |      8 |      1 |        1 |
| aiohttp            | `call: builtin getattr()`                    |      8 |      8 |        6 |
| aiohttp            | `call: imported function`                    |      7 |      6 |        5 |
| aiohttp            | `subscript: local[...]`                      |      7 |      7 |        6 |
| aiohttp            | `boolop (and)`                               |      6 |      5 |        2 |
| aiohttp            | `attr: imported.x`                           |      4 |      0 |        0 |
| aiohttp            | `call: capitalised`                          |      4 |      4 |        4 |
| aiohttp            | `call: builtin frozenset()`                  |      4 |      0 |        0 |
| aiohttp            | `DictComp (unknown elements)`                |      4 |      1 |        1 |
| aiohttp            | `ListComp (unknown elements)`                |      3 |      3 |        3 |
| aiohttp            | `set (mixed/unknown elements)`               |      3 |      0 |        0 |
| aiohttp            | `copy: global`                               |      3 |      0 |        0 |
| aiohttp            | `call: imported.attr()`                      |      3 |      2 |        1 |
| aiohttp            | `binop (one side literal)`                   |      3 |      1 |        1 |
| aiohttp            | `empty dict`                                 |      3 |      0 |        0 |
| aiohttp            | `compare`                                    |      3 |      0 |        0 |
| aiohttp            | `call: local name`                           |      3 |      3 |        1 |
| aiohttp            | `call: other name`                           |      3 |      1 |        0 |
| aiohttp            | `subscript: builtin[...]`                    |      3 |      0 |        0 |
| aiohttp            | `copy: moddef`                               |      2 |      0 |        0 |
| aiohttp            | `copy: modclass`                             |      2 |      1 |        1 |
| aiohttp            | `call: builtin list()`                       |      2 |      2 |        0 |
| aiohttp            | `attr: global.x`                             |      2 |      1 |        1 |
| aiohttp            | `call: builtin reversed()`                   |      2 |      2 |        2 |
| aiohttp            | `SetComp (unknown elements)`                 |      2 |      2 |        2 |
| aiohttp            | `GeneratorExp (unknown elements)`            |      2 |      2 |        2 |
| aiohttp            | `subscript: param[...]`                      |      2 |      1 |        1 |
| aiohttp            | `call: builtin sorted()`                     |      2 |      2 |        2 |
| aiohttp            | `attr: builtin.x`                            |      1 |      0 |        0 |
| aiohttp            | `copy: builtin`                              |      1 |      0 |        0 |
| aiohttp            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| aiohttp            | `call: builtin.method()`                     |      1 |      0 |        0 |
| aiohttp            | `await: call: param.method()`                |      1 |      1 |        1 |
| aiohttp            | `copy: other`                                |      1 |      1 |        0 |
| aiohttp            | `JoinedStr`                                  |      1 |      1 |        1 |
| aiohttp            | `call: builtin memoryview()`                 |      1 |      1 |        1 |
| aiohttp            | `list (mixed/unknown elements)`              |      1 |      1 |        1 |
| aiohttp            | `await: call: module.func()`                 |      1 |      0 |        0 |
| aiohttp            | `call: module function (annotated)`          |      1 |      1 |        1 |
| aiohttp            | `call: builtin open()`                       |      1 |      1 |        1 |
| aiohttp            | `call: builtin int()`                        |      1 |      1 |        1 |
| aiohttp            | `call: builtin dict()`                       |      1 |      1 |        1 |
| aiohttp            | `call: builtin set()`                        |      1 |      1 |        1 |
| aiohttp            | `unaryop Not`                                |      1 |      0 |        0 |
| aiohttp            | `call: global name`                          |      1 |      1 |        1 |
| aiohttp            | `call: builtin min()`                        |      1 |      1 |        1 |
| aiohttp            | `call: module class`                         |      1 |      1 |        1 |
| aiohttp            | `call: module function (unannotated)`        |      1 |      0 |        0 |
| aiohttp            | `call: param name`                           |      1 |      0 |        0 |
| aiohttp            | `call: builtin tuple()`                      |      1 |      0 |        0 |
| aiohttp            | `call: other callee`                         |      1 |      0 |        0 |
| aiohttp            | `copy: self`                                 |      1 |      1 |        1 |
| aiohttp            | `unaryop USub`                               |      1 |      0 |        0 |
| aiohttp            | `await: call: param name`                    |      1 |      1 |        0 |
| aiohttp            | `await: copy: local`                         |      1 |      1 |        1 |
| aiohttp            | `await: call: local name`                    |      1 |      1 |        1 |
| websockets         | `call: local.method()`                       |     31 |     24 |       24 |
| websockets         | `call: module.func()`                        |     29 |     21 |       21 |
| websockets         | `call: chained .method()`                    |     23 |     15 |       10 |
| websockets         | `tuple (mixed/unknown elements)`             |     13 |      7 |        7 |
| websockets         | `YieldFrom`                                  |     12 |     11 |       11 |
| websockets         | `attr: modclass.x`                           |     12 |      0 |        0 |
| websockets         | `attr: self.x`                               |     10 |      7 |        6 |
| websockets         | `call: self.method()`                        |      9 |      8 |        5 |
| websockets         | `copy: param (annotated)`                    |      9 |      8 |        2 |
| websockets         | `attr: local.x`                              |      9 |      9 |        7 |
| websockets         | `call: other name`                           |      8 |      8 |        4 |
| websockets         | `subscript: other`                           |      8 |      6 |        6 |
| websockets         | `copy: local`                                |      8 |      6 |        6 |
| websockets         | `await: call: chained .method()`             |      7 |      6 |        5 |
| websockets         | `attr: chained`                              |      6 |      2 |        2 |
| websockets         | `binop (unknown operands)`                   |      6 |      3 |        2 |
| websockets         | `call: param.method()`                       |      6 |      6 |        2 |
| websockets         | `copy: moddef`                               |      5 |      0 |        0 |
| websockets         | `subscript: param[...]`                      |      5 |      5 |        5 |
| websockets         | `dict (mixed/unknown elements)`              |      4 |      0 |        0 |
| websockets         | `call: builtin iter()`                       |      4 |      3 |        3 |
| websockets         | `call: builtin next()`                       |      4 |      3 |        0 |
| websockets         | `None literal`                               |      4 |      4 |        4 |
| websockets         | `subscript: other[...]`                      |      4 |      4 |        4 |
| websockets         | `other constant`                             |      4 |      0 |        0 |
| websockets         | `copy: self`                                 |      3 |      3 |        3 |
| websockets         | `attr: other.x`                              |      3 |      3 |        3 |
| websockets         | `call: capitalised`                          |      3 |      3 |        3 |
| websockets         | `call: param name`                           |      3 |      3 |        0 |
| websockets         | `subscript: local[...]`                      |      3 |      3 |        3 |
| websockets         | `call: imported class`                       |      3 |      0 |        0 |
| websockets         | `binop (one side literal)`                   |      3 |      3 |        3 |
| websockets         | `await: call: self.method()`                 |      3 |      3 |        3 |
| websockets         | `await: call: local.method()`                |      2 |      0 |        0 |
| websockets         | `call: builtin aiter()`                      |      2 |      2 |        2 |
| websockets         | `list (mixed/unknown elements)`              |      2 |      2 |        2 |
| websockets         | `ListComp (unknown elements)`                |      2 |      1 |        1 |
| websockets         | `set (mixed/unknown elements)`               |      2 |      0 |        0 |
| websockets         | `call: builtin reversed()`                   |      2 |      1 |        1 |
| websockets         | `empty list`                                 |      2 |      0 |        0 |
| websockets         | `copy: modclass`                             |      2 |      0 |        0 |
| websockets         | `await: call: param name`                    |      2 |      2 |        2 |
| websockets         | `await: call: other name`                    |      1 |      0 |        0 |
| websockets         | `call: builtin.method()`                     |      1 |      0 |        0 |
| websockets         | `await: call: imported function`             |      1 |      0 |        0 |
| websockets         | `empty dict`                                 |      1 |      0 |        0 |
| websockets         | `conditional`                                |      1 |      0 |        0 |
| websockets         | `call: builtin int()`                        |      1 |      0 |        0 |
| websockets         | `call: builtin __import__()`                 |      1 |      1 |        1 |
| websockets         | `call: builtin dict()`                       |      1 |      1 |        1 |
| websockets         | `call: local name`                           |      1 |      0 |        0 |
| websockets         | `await: call: imported.attr()`               |      1 |      1 |        1 |
| websockets         | `await: copy: local`                         |      1 |      1 |        0 |
| websockets         | `binop: literal % formatting`                |      1 |      1 |        1 |
| websockets         | `call: builtin memoryview()`                 |      1 |      1 |        1 |
| websockets         | `await: call: param.method()`                |      1 |      1 |        1 |
| websockets         | `compare`                                    |      1 |      1 |        1 |
| zarr               | `call: imported function`                    |     92 |     80 |       49 |
| zarr               | `call: chained .method()`                    |     90 |     71 |       57 |
| zarr               | `call: param.method()`                       |     64 |     39 |       27 |
| zarr               | `call: module.func()`                        |     58 |     44 |       44 |
| zarr               | `binop (unknown operands)`                   |     57 |     33 |       28 |
| zarr               | `call: param name`                           |     53 |     52 |       38 |
| zarr               | `call: local.method()`                       |     52 |     43 |       26 |
| zarr               | `copy: local`                                |     50 |     37 |       27 |
| zarr               | `call: self.method()`                        |     42 |     28 |       14 |
| zarr               | `attr: chained`                              |     41 |     18 |       17 |
| zarr               | `subscript: param[...]`                      |     31 |     30 |       27 |
| zarr               | `call: builtin tuple()`                      |     31 |     25 |       24 |
| zarr               | `subscript: other`                           |     29 |     22 |       20 |
| zarr               | `subscript: local[...]`                      |     25 |     20 |       11 |
| zarr               | `call: module function (annotated)`          |     23 |     17 |        5 |
| zarr               | `other constant`                             |     22 |      8 |        8 |
| zarr               | `await: call: chained .method()`             |     22 |     14 |        3 |
| zarr               | `ListComp (unknown elements)`                |     20 |      9 |        8 |
| zarr               | `copy: param (annotated)`                    |     20 |     14 |        9 |
| zarr               | `conditional`                                |     17 |      9 |        7 |
| zarr               | `attr: param.x`                              |     14 |     11 |        7 |
| zarr               | `await: call: module.func()`                 |     14 |      0 |        0 |
| zarr               | `call: builtin sorted()`                     |     13 |     10 |       10 |
| zarr               | `empty list`                                 |     12 |      0 |        0 |
| zarr               | `await: call: param.method()`                |     12 |     12 |       11 |
| zarr               | `call: imported.attr()`                      |     11 |     10 |        9 |
| zarr               | `await: call: imported function`             |     11 |      9 |        8 |
| zarr               | `dict (mixed/unknown elements)`              |     11 |      6 |        4 |
| zarr               | `call: builtin list()`                       |     10 |      7 |        7 |
| zarr               | `call: builtin zip()`                        |     10 |      9 |        5 |
| zarr               | `None literal`                               |      9 |      8 |        8 |
| zarr               | `tuple (mixed/unknown elements)`             |      9 |      9 |        6 |
| zarr               | `attr: self.x`                               |      8 |      8 |        2 |
| zarr               | `binop (one side literal)`                   |      8 |      4 |        4 |
| zarr               | `empty dict`                                 |      6 |      0 |        0 |
| zarr               | `boolop (or)`                                |      6 |      5 |        3 |
| zarr               | `call: builtin enumerate()`                  |      6 |      5 |        4 |
| zarr               | `compare`                                    |      6 |      6 |        6 |
| zarr               | `list (mixed/unknown elements)`              |      6 |      3 |        3 |
| zarr               | `JoinedStr`                                  |      6 |      2 |        2 |
| zarr               | `attr: local.x`                              |      5 |      4 |        4 |
| zarr               | `call: global.method()`                      |      5 |      5 |        5 |
| zarr               | `await: copy: local`                         |      5 |      5 |        2 |
| zarr               | `await: call: local.method()`                |      5 |      2 |        1 |
| zarr               | `SetComp (unknown elements)`                 |      4 |      4 |        2 |
| zarr               | `call: other.method()`                       |      4 |      2 |        0 |
| zarr               | `call: builtin dict()`                       |      4 |      4 |        2 |
| zarr               | `call: builtin slice()`                      |      4 |      4 |        4 |
| zarr               | `call: builtin getattr()`                    |      3 |      3 |        1 |
| zarr               | `call: builtin max()`                        |      3 |      3 |        3 |
| zarr               | `await: call: imported.attr()`               |      3 |      2 |        2 |
| zarr               | `DictComp (unknown elements)`                |      3 |      1 |        1 |
| zarr               | `call: cls name`                             |      3 |      3 |        3 |
| zarr               | `subscript: self[...]`                       |      3 |      3 |        2 |
| zarr               | `call: builtin sum()`                        |      3 |      2 |        2 |
| zarr               | `copy: self`                                 |      3 |      2 |        0 |
| zarr               | `GeneratorExp (unknown elements)`            |      3 |      1 |        1 |
| zarr               | `await: call: self.method()`                 |      3 |      3 |        3 |
| zarr               | `call: other name`                           |      2 |      1 |        1 |
| zarr               | `boolop (and)`                               |      2 |      2 |        2 |
| zarr               | `call: builtin set()`                        |      2 |      2 |        2 |
| zarr               | `call: builtin.method()`                     |      2 |      2 |        2 |
| zarr               | `call: builtin next()`                       |      2 |      0 |        0 |
| zarr               | `call: imported class`                       |      2 |      0 |        0 |
| zarr               | `call: cls.method()`                         |      2 |      2 |        2 |
| zarr               | `copy: global`                               |      2 |      0 |        0 |
| zarr               | `subscript: imported[...]`                   |      2 |      0 |        0 |
| zarr               | `copy: builtin`                              |      1 |      0 |        0 |
| zarr               | `call: builtin object()`                     |      1 |      1 |        1 |
| zarr               | `await: call: modclass.method()`             |      1 |      1 |        1 |
| zarr               | `call: modclass.method()`                    |      1 |      1 |        1 |
| zarr               | `call: module class`                         |      1 |      1 |        1 |
| zarr               | `copy: imported`                             |      1 |      1 |        1 |
| zarr               | `attr: modclass.x`                           |      1 |      1 |        1 |
| zarr               | `attr: cls.x`                                |      1 |      1 |        1 |
| zarr               | `await: call: cls.method()`                  |      1 |      0 |        0 |
| zarr               | `await: call: module function (annotated)`   |      1 |      1 |        1 |
| zarr               | `attr: module.x`                             |      1 |      0 |        0 |
| zarr               | `await: copy: param (annotated)`             |      1 |      0 |        0 |
| zarr               | `call: builtin min()`                        |      1 |      1 |        1 |
| joblib             | `call: imported function`                    |    118 |     19 |       16 |
| joblib             | `call: imported.attr()`                      |    109 |      7 |        4 |
| joblib             | `call: local.method()`                       |    106 |      8 |        6 |
| joblib             | `call: chained .method()`                    |     93 |     38 |       33 |
| joblib             | `attr: chained`                              |     79 |      4 |        3 |
| joblib             | `call: module.func()`                        |     77 |     16 |       16 |
| joblib             | `call: module function (unannotated)`        |     56 |     23 |       13 |
| joblib             | `call: other callee`                         |     41 |      0 |        0 |
| joblib             | `call: param.method()`                       |     39 |     14 |       10 |
| joblib             | `call: self.method()`                        |     33 |     27 |       24 |
| joblib             | `copy: param (unannotated)`                  |     32 |      9 |        7 |
| joblib             | `copy: local`                                |     32 |      8 |        5 |
| joblib             | `None literal`                               |     31 |     11 |       11 |
| joblib             | `binop (unknown operands)`                   |     30 |     13 |       13 |
| joblib             | `call: other name`                           |     26 |      1 |        0 |
| joblib             | `call: local name`                           |     25 |      2 |        0 |
| joblib             | `attr: self.x`                               |     24 |     17 |       13 |
| joblib             | `tuple (mixed/unknown elements)`             |     24 |      8 |        8 |
| joblib             | `list (mixed/unknown elements)`              |     24 |      4 |        4 |
| joblib             | `empty list`                                 |     22 |      0 |        0 |
| joblib             | `ListComp (unknown elements)`                |     19 |      3 |        3 |
| joblib             | `attr: param.x`                              |     18 |      9 |        8 |
| joblib             | `other constant`                             |     18 |      2 |        2 |
| joblib             | `call: builtin list()`                       |     18 |      3 |        3 |
| joblib             | `subscript: other`                           |     17 |      7 |        6 |
| joblib             | `attr: local.x`                              |     17 |      3 |        3 |
| joblib             | `call: builtin getattr()`                    |     16 |      9 |        5 |
| joblib             | `dict (mixed/unknown elements)`              |     16 |      3 |        2 |
| joblib             | `call: param name`                           |     16 |      0 |        0 |
| joblib             | `call: builtin zip()`                        |     15 |      1 |        1 |
| joblib             | `call: imported class`                       |     15 |      1 |        1 |
| joblib             | `call: builtin dict()`                       |     14 |      7 |        6 |
| joblib             | `empty dict`                                 |     13 |      0 |        0 |
| joblib             | `attr: module.x`                             |     13 |      0 |        0 |
| joblib             | `subscript: local[...]`                      |     13 |      2 |        2 |
| joblib             | `call: builtin set()`                        |      7 |      0 |        0 |
| joblib             | `binop (one side literal)`                   |      7 |      2 |        2 |
| joblib             | `compare`                                    |      7 |      1 |        1 |
| joblib             | `boolop (or)`                                |      6 |      4 |        4 |
| joblib             | `call: builtin max()`                        |      6 |      4 |        4 |
| joblib             | `conditional`                                |      6 |      4 |        3 |
| joblib             | `copy: global`                               |      6 |      0 |        0 |
| joblib             | `call: global.method()`                      |      6 |      2 |        2 |
| joblib             | `call: builtin open()`                       |      6 |      0 |        0 |
| joblib             | `call: other.method()`                       |      5 |      3 |        3 |
| joblib             | `copy: imported`                             |      5 |      1 |        1 |
| joblib             | `attr: global.x`                             |      5 |      0 |        0 |
| joblib             | `call: builtin staticmethod()`               |      4 |      0 |        0 |
| joblib             | `call: builtin enumerate()`                  |      4 |      2 |        2 |
| joblib             | `DictComp (unknown elements)`                |      4 |      1 |        1 |
| joblib             | `subscript: param[...]`                      |      4 |      2 |        0 |
| joblib             | `call: builtin iter()`                       |      4 |      1 |        1 |
| joblib             | `await: call: local.method()`                |      4 |      0 |        0 |
| joblib             | `call: builtin sum()`                        |      3 |      2 |        2 |
| joblib             | `call: builtin min()`                        |      3 |      3 |        3 |
| joblib             | `copy: builtin`                              |      3 |      0 |        0 |
| joblib             | `boolop (and)`                               |      3 |      2 |        2 |
| joblib             | `subscript: global[...]`                     |      3 |      2 |        1 |
| joblib             | `copy: other`                                |      3 |      0 |        0 |
| joblib             | `call: builtin eval()`                       |      3 |      0 |        0 |
| joblib             | `await: call: other name`                    |      3 |      0 |        0 |
| joblib             | `await: call: other.method()`                |      2 |      0 |        0 |
| joblib             | `call: builtin type()`                       |      2 |      0 |        0 |
| joblib             | `call: str-literal.method()`                 |      2 |      1 |        1 |
| joblib             | `call: builtin vars()`                       |      2 |      0 |        0 |
| joblib             | `SetComp (unknown elements)`                 |      1 |      0 |        0 |
| joblib             | `call: builtin abs()`                        |      1 |      1 |        0 |
| joblib             | `call: builtin RuntimeError()`               |      1 |      0 |        0 |
| joblib             | `call: builtin tuple()`                      |      1 |      1 |        1 |
| joblib             | `copy: modclass`                             |      1 |      0 |        0 |
| joblib             | `call: modclass.method()`                    |      1 |      1 |        1 |
| joblib             | `call: module class`                         |      1 |      1 |        1 |
| joblib             | `await: call: self.method()`                 |      1 |      0 |        0 |
| joblib             | `call: builtin.method()`                     |      1 |      1 |        1 |
| joblib             | `subscript: imported[...]`                   |      1 |      1 |        1 |
| joblib             | `call: builtin next()`                       |      1 |      1 |        1 |
| joblib             | `Lambda`                                     |      1 |      0 |        0 |
| joblib             | `call: moddef.method()`                      |      1 |      0 |        0 |
| joblib             | `await: call: param name`                    |      1 |      0 |        0 |
| joblib             | `await: call: local name`                    |      1 |      0 |        0 |
| joblib             | `empty tuple`                                |      1 |      0 |        0 |
| joblib             | `attr: imported.x`                           |      1 |      0 |        0 |
| joblib             | `call: builtin sorted()`                     |      1 |      0 |        0 |
| joblib             | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| networkx           | `call: module.func()`                        |  4,473 |    582 |      501 |
| networkx           | `call: local.method()`                       |    791 |    401 |      304 |
| networkx           | `call: imported function`                    |    725 |    200 |      140 |
| networkx           | `copy: local`                                |    667 |    468 |      332 |
| networkx           | `call: param.method()`                       |    603 |    482 |      373 |
| networkx           | `copy: param (unannotated)`                  |    503 |    373 |      212 |
| networkx           | `call: module function (unannotated)`        |    480 |    352 |      256 |
| networkx           | `call: chained .method()`                    |    451 |    215 |      158 |
| networkx           | `binop (unknown operands)`                   |    383 |    317 |      275 |
| networkx           | `call: builtin list()`                       |    373 |    150 |      104 |
| networkx           | `call: self.method()`                        |    333 |    113 |       57 |
| networkx           | `subscript: other`                           |    326 |    213 |      148 |
| networkx           | `subscript: local[...]`                      |    307 |    263 |      189 |
| networkx           | `attr: self.x`                               |    296 |     75 |       32 |
| networkx           | `list (mixed/unknown elements)`              |    276 |     97 |       58 |
| networkx           | `call: builtin set()`                        |    274 |    121 |       82 |
| networkx           | `ListComp (unknown elements)`                |    267 |    159 |      111 |
| networkx           | `call: builtin sorted()`                     |    256 |     42 |       35 |
| networkx           | `DictComp (unknown elements)`                |    219 |    118 |       55 |
| networkx           | `empty dict`                                 |    219 |      0 |        0 |
| networkx           | `tuple (mixed/unknown elements)`             |    218 |    126 |       84 |
| networkx           | `empty list`                                 |    198 |      0 |        0 |
| networkx           | `call: global.method()`                      |    170 |      0 |        0 |
| networkx           | `dict (mixed/unknown elements)`              |    169 |     74 |       46 |
| networkx           | `call: local name`                           |    168 |     73 |       62 |
| networkx           | `call: imported.attr()`                      |    157 |      4 |        4 |
| networkx           | `call: param name`                           |    157 |     21 |       15 |
| networkx           | `call: builtin zip()`                        |    144 |     72 |       51 |
| networkx           | `subscript: param[...]`                      |    142 |    113 |       85 |
| networkx           | `attr: local.x`                              |    139 |     56 |       52 |
| networkx           | `call: builtin dict()`                       |    137 |     71 |       38 |
| networkx           | `call: builtin sum()`                        |    126 |     80 |       72 |
| networkx           | `conditional`                                |    126 |     85 |       45 |
| networkx           | `call: other name`                           |    123 |     93 |       55 |
| networkx           | `GeneratorExp (unknown elements)`            |    106 |     74 |       73 |
| networkx           | `attr: param.x`                              |    105 |     91 |       70 |
| networkx           | `binop (one side literal)`                   |    102 |     79 |       78 |
| networkx           | `SetComp (unknown elements)`                 |     95 |     51 |       33 |
| networkx           | `attr: module.x`                             |     91 |     30 |       30 |
| networkx           | `call: builtin enumerate()`                  |     87 |     71 |       48 |
| networkx           | `call: builtin next()`                       |     79 |     67 |       45 |
| networkx           | `attr: chained`                              |     79 |     30 |       25 |
| networkx           | `other constant`                             |     69 |     53 |       53 |
| networkx           | `call: builtin.method()`                     |     61 |     40 |       28 |
| networkx           | `call: builtin min()`                        |     60 |     56 |       42 |
| networkx           | `None literal`                               |     60 |     50 |       50 |
| networkx           | `copy: global`                               |     58 |      0 |        0 |
| networkx           | `call: capitalised`                          |     53 |      6 |        5 |
| networkx           | `call: builtin max()`                        |     47 |     43 |       38 |
| networkx           | `set (mixed/unknown elements)`               |     45 |     29 |       12 |
| networkx           | `copy: other`                                |     32 |     19 |        9 |
| networkx           | `call: other.method()`                       |     32 |     25 |       18 |
| networkx           | `subscript: other[...]`                      |     28 |     28 |        8 |
| networkx           | `call: other callee`                         |     28 |     13 |       10 |
| networkx           | `call: builtin iter()`                       |     27 |     17 |       17 |
| networkx           | `copy: moddef`                               |     25 |     14 |       14 |
| networkx           | `compare`                                    |     22 |     11 |       11 |
| networkx           | `copy: modclass`                             |     21 |      0 |        0 |
| networkx           | `call: imported class`                       |     17 |     12 |       11 |
| networkx           | `call: builtin staticmethod()`               |     16 |      0 |        0 |
| networkx           | `boolop (or)`                                |     14 |     10 |        8 |
| networkx           | `call: builtin object()`                     |     13 |      1 |        1 |
| networkx           | `subscript: global[...]`                     |     11 |      6 |        6 |
| networkx           | `copy: imported`                             |     11 |      2 |        2 |
| networkx           | `call: global name`                          |     10 |      3 |        3 |
| networkx           | `call: builtin tuple()`                      |      9 |      8 |        7 |
| networkx           | `copy: builtin`                              |      9 |      0 |        0 |
| networkx           | `call: builtin frozenset()`                  |      8 |      5 |        3 |
| networkx           | `attr: imported.x`                           |      6 |      0 |        0 |
| networkx           | `boolop (and)`                               |      6 |      1 |        1 |
| networkx           | `call: module class`                         |      6 |      1 |        1 |
| networkx           | `call: modclass.method()`                    |      5 |      3 |        3 |
| networkx           | `call: builtin round()`                      |      4 |      3 |        3 |
| networkx           | `call: builtin map()`                        |      4 |      4 |        2 |
| networkx           | `call: builtin reversed()`                   |      3 |      3 |        3 |
| networkx           | `copy: self`                                 |      3 |      3 |        3 |
| networkx           | `call: builtin len()`                        |      2 |      1 |        1 |
| networkx           | `unaryop USub`                               |      2 |      2 |        2 |
| networkx           | `call: cls.method()`                         |      2 |      2 |        2 |
| networkx           | `call: builtin float()`                      |      1 |      1 |        1 |
| networkx           | `attr: global.x`                             |      1 |      0 |        0 |
| networkx           | `call: builtin range()`                      |      1 |      1 |        1 |
| networkx           | `subscript: self[...]`                       |      1 |      1 |        1 |
| networkx           | `call: builtin abs()`                        |      1 |      0 |        0 |
| networkx           | `empty tuple`                                |      1 |      0 |        0 |
| networkx           | `attr: cls.x`                                |      1 |      0 |        0 |
| networkx           | `call: builtin type()`                       |      1 |      1 |        0 |
| networkx           | `call: builtin compile()`                    |      1 |      1 |        1 |
| networkx           | `call: builtin getattr()`                    |      1 |      0 |        0 |
| networkx           | `call: cls name`                             |      1 |      0 |        0 |
| nibabel            | `call: module.func()`                        |    549 |    130 |      119 |
| nibabel            | `call: chained .method()`                    |    411 |    124 |      111 |
| nibabel            | `call: imported function`                    |    366 |     48 |       36 |
| nibabel            | `tuple (mixed/unknown elements)`             |    337 |     67 |       33 |
| nibabel            | `call: local.method()`                       |    316 |     65 |       60 |
| nibabel            | `call: self.method()`                        |    257 |     81 |       54 |
| nibabel            | `subscript: other`                           |    217 |    113 |      105 |
| nibabel            | `call: imported.attr()`                      |    216 |      7 |        6 |
| nibabel            | `binop (unknown operands)`                   |    208 |     88 |       69 |
| nibabel            | `attr: self.x`                               |    173 |     69 |       60 |
| nibabel            | `call: module function (unannotated)`        |    164 |     69 |       45 |
| nibabel            | `copy: local`                                |    123 |     36 |       24 |
| nibabel            | `attr: local.x`                              |    114 |     23 |       18 |
| nibabel            | `call: local name`                           |    105 |      4 |        2 |
| nibabel            | `copy: imported`                             |    105 |      3 |        1 |
| nibabel            | `call: param.method()`                       |    102 |     73 |       62 |
| nibabel            | `subscript: local[...]`                      |     95 |     52 |       45 |
| nibabel            | `list (mixed/unknown elements)`              |     84 |      4 |        4 |
| nibabel            | `attr: chained`                              |     83 |     15 |       11 |
| nibabel            | `attr: param.x`                              |     76 |     47 |       39 |
| nibabel            | `copy: global`                               |     76 |      2 |        2 |
| nibabel            | `call: builtin zip()`                        |     67 |     19 |       19 |
| nibabel            | `ListComp (unknown elements)`                |     62 |     18 |       15 |
| nibabel            | `copy: param (unannotated)`                  |     58 |     47 |       28 |
| nibabel            | `subscript: param[...]`                      |     57 |     42 |       31 |
| nibabel            | `binop (one side literal)`                   |     56 |     27 |       24 |
| nibabel            | `other constant`                             |     56 |     10 |       10 |
| nibabel            | `call: param name`                           |     55 |      4 |        0 |
| nibabel            | `empty list`                                 |     53 |      0 |        0 |
| nibabel            | `empty dict`                                 |     52 |      0 |        0 |
| nibabel            | `call: builtin enumerate()`                  |     46 |     30 |       24 |
| nibabel            | `conditional`                                |     43 |     25 |       19 |
| nibabel            | `call: global name`                          |     38 |      0 |        0 |
| nibabel            | `dict (mixed/unknown elements)`              |     36 |      3 |        2 |
| nibabel            | `call: capitalised`                          |     32 |      0 |        0 |
| nibabel            | `None literal`                               |     31 |     12 |       12 |
| nibabel            | `compare`                                    |     30 |     14 |       14 |
| nibabel            | `call: imported class`                       |     30 |      5 |        5 |
| nibabel            | `call: builtin dict()`                       |     27 |      5 |        4 |
| nibabel            | `attr: module.x`                             |     26 |      3 |        3 |
| nibabel            | `copy: modclass`                             |     24 |      0 |        0 |
| nibabel            | `call: global.method()`                      |     24 |      3 |        1 |
| nibabel            | `call: builtin list()`                       |     22 |      3 |        3 |
| nibabel            | `attr: imported.x`                           |     20 |      0 |        0 |
| nibabel            | `call: builtin getattr()`                    |     18 |      8 |        4 |
| nibabel            | `attr: modclass.x`                           |     17 |      0 |        0 |
| nibabel            | `call: other.method()`                       |     16 |      5 |        5 |
| nibabel            | `call: builtin tuple()`                      |     16 |     10 |       10 |
| nibabel            | `subscript: imported[...]`                   |     16 |      1 |        0 |
| nibabel            | `subscript: global[...]`                     |     14 |      3 |        2 |
| nibabel            | `copy: other`                                |     12 |      2 |        1 |
| nibabel            | `copy: self`                                 |     11 |     11 |        5 |
| nibabel            | `copy: param (annotated)`                    |     11 |     10 |        7 |
| nibabel            | `call: builtin next()`                       |     10 |      8 |        8 |
| nibabel            | `call: other name`                           |      8 |      0 |        0 |
| nibabel            | `call: builtin sorted()`                     |      8 |      4 |        4 |
| nibabel            | `call: other callee`                         |      8 |      3 |        2 |
| nibabel            | `GeneratorExp (unknown elements)`            |      8 |      5 |        5 |
| nibabel            | `attr: other.x`                              |      6 |      2 |        1 |
| nibabel            | `boolop (and)`                               |      6 |      3 |        2 |
| nibabel            | `boolop (or)`                                |      6 |      3 |        2 |
| nibabel            | `call: cls.method()`                         |      6 |      6 |        4 |
| nibabel            | `call: builtin __import__()`                 |      6 |      3 |        3 |
| nibabel            | `call: builtin set()`                        |      6 |      1 |        1 |
| nibabel            | `call: builtin open()`                       |      6 |      0 |        0 |
| nibabel            | `DictComp (unknown elements)`                |      5 |      3 |        3 |
| nibabel            | `SetComp (unknown elements)`                 |      4 |      1 |        1 |
| nibabel            | `call: builtin min()`                        |      4 |      1 |        1 |
| nibabel            | `call: modclass.method()`                    |      4 |      4 |        4 |
| nibabel            | `call: builtin.method()`                     |      4 |      1 |        1 |
| nibabel            | `empty tuple`                                |      4 |      0 |        0 |
| nibabel            | `call: builtin max()`                        |      3 |      1 |        1 |
| nibabel            | `call: builtin sum()`                        |      3 |      2 |        2 |
| nibabel            | `call: str-literal.method()`                 |      3 |      3 |        3 |
| nibabel            | `call: builtin type()`                       |      3 |      0 |        0 |
| nibabel            | `call: builtin slice()`                      |      3 |      1 |        1 |
| nibabel            | `call: builtin staticmethod()`               |      3 |      0 |        0 |
| nibabel            | `call: module function (annotated)`          |      3 |      3 |        2 |
| nibabel            | `call: module class`                         |      2 |      1 |        1 |
| nibabel            | `call: builtin property()`                   |      2 |      0 |        0 |
| nibabel            | `copy: builtin`                              |      2 |      0 |        0 |
| nibabel            | `unaryop Invert`                             |      2 |      1 |        1 |
| nibabel            | `call: builtin iter()`                       |      2 |      1 |        1 |
| nibabel            | `copy: moddef`                               |      2 |      2 |        2 |
| nibabel            | `subscript: other[...]`                      |      2 |      2 |        2 |
| nibabel            | `attr: global.x`                             |      2 |      0 |        0 |
| nibabel            | `call: builtin abs()`                        |      1 |      1 |        0 |
| nibabel            | `call: builtin range()`                      |      1 |      1 |        1 |
| nibabel            | `call: builtin len()`                        |      1 |      0 |        0 |
| nibabel            | `unaryop USub`                               |      1 |      0 |        0 |
| nibabel            | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| nibabel            | `Lambda`                                     |      1 |      0 |        0 |
| nibabel            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| narwhals           | `call: chained .method()`                    |    214 |    168 |      147 |
| narwhals           | `call: imported function`                    |    204 |    127 |       90 |
| narwhals           | `attr: chained`                              |    135 |    113 |       88 |
| narwhals           | `conditional`                                |    133 |    117 |       72 |
| narwhals           | `call: module.func()`                        |    129 |    113 |      108 |
| narwhals           | `call: local.method()`                       |     98 |     86 |       68 |
| narwhals           | `attr: self.x`                               |     93 |     86 |       77 |
| narwhals           | `call: self.method()`                        |     84 |     71 |       61 |
| narwhals           | `call: param.method()`                       |     80 |     53 |       32 |
| narwhals           | `ListComp (unknown elements)`                |     65 |     49 |       36 |
| narwhals           | `tuple (mixed/unknown elements)`             |     59 |     50 |       32 |
| narwhals           | `call: module function (annotated)`          |     55 |     34 |       33 |
| narwhals           | `attr: param.x`                              |     45 |     40 |       28 |
| narwhals           | `binop (unknown operands)`                   |     38 |     31 |       31 |
| narwhals           | `call: imported class`                       |     38 |      8 |        8 |
| narwhals           | `GeneratorExp (unknown elements)`            |     28 |     22 |       22 |
| narwhals           | `attr: local.x`                              |     27 |     23 |       22 |
| narwhals           | `attr: imported.x`                           |     24 |      1 |        1 |
| narwhals           | `call: builtin list()`                       |     19 |     15 |       15 |
| narwhals           | `call: other.method()`                       |     19 |     17 |       10 |
| narwhals           | `copy: param (annotated)`                    |     18 |     18 |        9 |
| narwhals           | `copy: local`                                |     18 |     16 |       12 |
| narwhals           | `subscript: other`                           |     17 |     14 |       12 |
| narwhals           | `call: builtin tuple()`                      |     16 |     16 |       12 |
| narwhals           | `DictComp (unknown elements)`                |     15 |     14 |        5 |
| narwhals           | `subscript: local[...]`                      |     12 |     12 |        9 |
| narwhals           | `dict (mixed/unknown elements)`              |     12 |      6 |        6 |
| narwhals           | `binop (one side literal)`                   |     12 |     11 |       11 |
| narwhals           | `attr: other.x`                              |     12 |     12 |       12 |
| narwhals           | `call: builtin zip()`                        |     11 |     10 |        7 |
| narwhals           | `call: local name`                           |     11 |     11 |       10 |
| narwhals           | `call: other name`                           |     10 |     10 |        5 |
| narwhals           | `call: builtin len()`                        |     10 |      9 |        9 |
| narwhals           | `boolop (or)`                                |      9 |      5 |        4 |
| narwhals           | `empty list`                                 |      9 |      0 |        0 |
| narwhals           | `call: builtin getattr()`                    |      9 |      5 |        4 |
| narwhals           | `call: imported.attr()`                      |      8 |      4 |        4 |
| narwhals           | `compare`                                    |      7 |      6 |        5 |
| narwhals           | `call: builtin next()`                       |      6 |      5 |        3 |
| narwhals           | `attr: module.x`                             |      6 |      1 |        1 |
| narwhals           | `other constant`                             |      6 |      4 |        4 |
| narwhals           | `call: global.method()`                      |      6 |      6 |        3 |
| narwhals           | `unaryop Invert`                             |      5 |      4 |        4 |
| narwhals           | `subscript: param[...]`                      |      5 |      4 |        3 |
| narwhals           | `call: other callee`                         |      5 |      4 |        3 |
| narwhals           | `call: builtin enumerate()`                  |      4 |      4 |        3 |
| narwhals           | `boolop (and)`                               |      4 |      4 |        4 |
| narwhals           | `list (mixed/unknown elements)`              |      4 |      3 |        2 |
| narwhals           | `call: param name`                           |      4 |      4 |        2 |
| narwhals           | `SetComp (unknown elements)`                 |      4 |      4 |        4 |
| narwhals           | `call: builtin dict()`                       |      3 |      1 |        0 |
| narwhals           | `call: capitalised`                          |      3 |      3 |        2 |
| narwhals           | `copy: other`                                |      2 |      0 |        0 |
| narwhals           | `empty tuple`                                |      2 |      0 |        0 |
| narwhals           | `call: builtin max()`                        |      2 |      2 |        2 |
| narwhals           | `call: builtin type()`                       |      2 |      1 |        1 |
| narwhals           | `call: builtin iter()`                       |      2 |      1 |        1 |
| narwhals           | `subscript: other[...]`                      |      2 |      1 |        1 |
| narwhals           | `attr: modclass.x`                           |      2 |      1 |        1 |
| narwhals           | `set (mixed/unknown elements)`               |      2 |      0 |        0 |
| narwhals           | `copy: imported`                             |      2 |      0 |        0 |
| narwhals           | `call: builtin sorted()`                     |      2 |      2 |        2 |
| narwhals           | `call: builtin all()`                        |      1 |      1 |        1 |
| narwhals           | `call: global name`                          |      1 |      1 |        0 |
| narwhals           | `copy: self`                                 |      1 |      1 |        0 |
| narwhals           | `call: builtin sum()`                        |      1 |      1 |        1 |
| narwhals           | `attr: cls.x`                                |      1 |      1 |        1 |
| narwhals           | `call: builtin slice()`                      |      1 |      1 |        1 |
| narwhals           | `call: modclass.method()`                    |      1 |      1 |        1 |
| narwhals           | `call: builtin str()`                        |      1 |      1 |        1 |
| narwhals           | `call: builtin object()`                     |      1 |      1 |        1 |
| narwhals           | `subscript: imported[...]`                   |      1 |      1 |        1 |
| narwhals           | `copy: global`                               |      1 |      0 |        0 |
| narwhals           | `call: builtin.method()`                     |      1 |      1 |        1 |
| xarray             | `call: module.func()`                        |  1,329 |    104 |      100 |
| xarray             | `call: chained .method()`                    |  1,110 |    171 |      110 |
| xarray             | `call: imported function`                    |    842 |    174 |      119 |
| xarray             | `binop (unknown operands)`                   |    737 |     94 |       77 |
| xarray             | `call: local.method()`                       |    714 |    101 |       69 |
| xarray             | `call: module function (unannotated)`        |    392 |     64 |       44 |
| xarray             | `call: param.method()`                       |    325 |    153 |      105 |
| xarray             | `call: self.method()`                        |    310 |    105 |       93 |
| xarray             | `subscript: local[...]`                      |    298 |     30 |       21 |
| xarray             | `subscript: other`                           |    250 |     41 |       34 |
| xarray             | `attr: chained`                              |    228 |     44 |       35 |
| xarray             | `dict (mixed/unknown elements)`              |    205 |     10 |        8 |
| xarray             | `ListComp (unknown elements)`                |    203 |     73 |       59 |
| xarray             | `call: imported.attr()`                      |    179 |     51 |       31 |
| xarray             | `call: param name`                           |    170 |      6 |        4 |
| xarray             | `list (mixed/unknown elements)`              |    157 |     20 |       18 |
| xarray             | `conditional`                                |    149 |     56 |       38 |
| xarray             | `DictComp (unknown elements)`                |    148 |     56 |       41 |
| xarray             | `copy: local`                                |    147 |     55 |       42 |
| xarray             | `call: builtin zip()`                        |    144 |     47 |       34 |
| xarray             | `attr: local.x`                              |    131 |     43 |       33 |
| xarray             | `empty dict`                                 |    120 |      0 |        0 |
| xarray             | `copy: param (unannotated)`                  |    116 |     40 |       28 |
| xarray             | `call: local name`                           |    114 |      6 |        3 |
| xarray             | `binop (one side literal)`                   |    108 |      9 |        9 |
| xarray             | `call: imported class`                       |     97 |      5 |        4 |
| xarray             | `attr: self.x`                               |     83 |     40 |       31 |
| xarray             | `call: builtin tuple()`                      |     83 |     43 |       35 |
| xarray             | `attr: param.x`                              |     82 |     33 |       25 |
| xarray             | `call: builtin getattr()`                    |     80 |     29 |       16 |
| xarray             | `empty list`                                 |     80 |      0 |        0 |
| xarray             | `call: other name`                           |     80 |     10 |       10 |
| xarray             | `subscript: param[...]`                      |     76 |     28 |       12 |
| xarray             | `call: builtin dict()`                       |     73 |     13 |        5 |
| xarray             | `call: module function (annotated)`          |     71 |     27 |       17 |
| xarray             | `call: other callee`                         |     65 |      9 |        3 |
| xarray             | `tuple (mixed/unknown elements)`             |     61 |      9 |        7 |
| xarray             | `call: builtin set()`                        |     55 |     20 |       17 |
| xarray             | `compare`                                    |     53 |     19 |       17 |
| xarray             | `other constant`                             |     52 |      1 |        1 |
| xarray             | `copy: param (annotated)`                    |     44 |     26 |       18 |
| xarray             | `call: global.method()`                      |     41 |      1 |        1 |
| xarray             | `call: builtin list()`                       |     40 |     18 |       15 |
| xarray             | `call: builtin enumerate()`                  |     40 |     17 |        9 |
| xarray             | `copy: imported`                             |     39 |      0 |        0 |
| xarray             | `attr: global.x`                             |     36 |      0 |        0 |
| xarray             | `Lambda`                                     |     33 |     21 |       21 |
| xarray             | `None literal`                               |     30 |     16 |       16 |
| xarray             | `attr: module.x`                             |     26 |      0 |        0 |
| xarray             | `SetComp (unknown elements)`                 |     25 |     16 |       13 |
| xarray             | `subscript: imported[...]`                   |     21 |     13 |       13 |
| xarray             | `boolop (or)`                                |     18 |      8 |        7 |
| xarray             | `call: builtin next()`                       |     16 |     11 |        6 |
| xarray             | `call: builtin.method()`                     |     14 |      8 |        7 |
| xarray             | `boolop (and)`                               |     12 |      4 |        3 |
| xarray             | `call: other.method()`                       |     12 |      3 |        3 |
| xarray             | `call: builtin sorted()`                     |     11 |      5 |        3 |
| xarray             | `call: modclass.method()`                    |     10 |      0 |        0 |
| xarray             | `copy: other`                                |     10 |      2 |        2 |
| xarray             | `copy: self`                                 |     10 |      7 |        6 |
| xarray             | `GeneratorExp (unknown elements)`            |      9 |      5 |        5 |
| xarray             | `copy: global`                               |      9 |      0 |        0 |
| xarray             | `subscript: global[...]`                     |      8 |      4 |        1 |
| xarray             | `subscript: other[...]`                      |      8 |      3 |        3 |
| xarray             | `copy: modclass`                             |      7 |      0 |        0 |
| xarray             | `call: builtin open()`                       |      7 |      0 |        0 |
| xarray             | `call: builtin type()`                       |      6 |      2 |        2 |
| xarray             | `await: call: chained .method()`             |      6 |      1 |        1 |
| xarray             | `call: capitalised`                          |      6 |      0 |        0 |
| xarray             | `call: builtin staticmethod()`               |      6 |      0 |        0 |
| xarray             | `call: builtin max()`                        |      5 |      4 |        3 |
| xarray             | `call: global name`                          |      5 |      3 |        3 |
| xarray             | `call: builtin slice()`                      |      5 |      2 |        2 |
| xarray             | `attr: imported.x`                           |      5 |      3 |        3 |
| xarray             | `call: builtin abs()`                        |      4 |      0 |        0 |
| xarray             | `unaryop Invert`                             |      4 |      2 |        2 |
| xarray             | `call: builtin iter()`                       |      4 |      3 |        3 |
| xarray             | `call: builtin min()`                        |      4 |      4 |        4 |
| xarray             | `copy: builtin`                              |      3 |      0 |        0 |
| xarray             | `copy: moddef`                               |      3 |      2 |        2 |
| xarray             | `attr: modclass.x`                           |      3 |      0 |        0 |
| xarray             | `subscript: self[...]`                       |      3 |      3 |        3 |
| xarray             | `call: builtin object()`                     |      3 |      0 |        0 |
| xarray             | `call: cls name`                             |      3 |      2 |        2 |
| xarray             | `call: builtin reversed()`                   |      3 |      1 |        0 |
| xarray             | `call: module class`                         |      3 |      2 |        2 |
| xarray             | `set (mixed/unknown elements)`               |      2 |      2 |        2 |
| xarray             | `call: builtin locals()`                     |      2 |      0 |        0 |
| xarray             | `unaryop USub`                               |      2 |      0 |        0 |
| xarray             | `empty tuple`                                |      1 |      0 |        0 |
| xarray             | `await: call: imported.attr()`               |      1 |      0 |        0 |
| xarray             | `JoinedStr`                                  |      1 |      1 |        1 |
| xarray             | `call: builtin property()`                   |      1 |      0 |        0 |
| xarray             | `call: cls.method()`                         |      1 |      1 |        1 |
| xarray             | `call: builtin compile()`                    |      1 |      1 |        1 |
| xarray             | `call: builtin any()`                        |      1 |      1 |        1 |
| xarray             | `await: call: param name`                    |      1 |      0 |        0 |
| xarray             | `await: call: module.func()`                 |      1 |      0 |        0 |
| xarray             | `await: copy: local`                         |      1 |      0 |        0 |
| xarray             | `attr: other.x`                              |      1 |      1 |        1 |
| litestar           | `call: imported function`                    |     84 |     64 |       45 |
| litestar           | `call: chained .method()`                    |     78 |     63 |       42 |
| litestar           | `conditional`                                |     62 |     58 |       35 |
| litestar           | `subscript: other`                           |     56 |     50 |       33 |
| litestar           | `call: local.method()`                       |     55 |     42 |       28 |
| litestar           | `call: param.method()`                       |     54 |     36 |       21 |
| litestar           | `call: builtin getattr()`                    |     47 |     43 |       15 |
| litestar           | `attr: self.x`                               |     34 |     32 |       12 |
| litestar           | `attr: chained`                              |     34 |     32 |       19 |
| litestar           | `await: call: self.method()`                 |     33 |     31 |       25 |
| litestar           | `call: self.method()`                        |     33 |     29 |       19 |
| litestar           | `attr: local.x`                              |     28 |     21 |       13 |
| litestar           | `attr: param.x`                              |     27 |     18 |        5 |
| litestar           | `copy: local`                                |     25 |     19 |       15 |
| litestar           | `boolop (or)`                                |     24 |     21 |       17 |
| litestar           | `call: module function (annotated)`          |     23 |     20 |        4 |
| litestar           | `copy: param (annotated)`                    |     21 |     17 |       11 |
| litestar           | `ListComp (unknown elements)`                |     21 |     17 |       13 |
| litestar           | `subscript: imported[...]`                   |     19 |      0 |        0 |
| litestar           | `dict (mixed/unknown elements)`              |     18 |     10 |        8 |
| litestar           | `DictComp (unknown elements)`                |     16 |     13 |       12 |
| litestar           | `empty list`                                 |     14 |      0 |        0 |
| litestar           | `GeneratorExp (unknown elements)`            |     13 |     13 |       12 |
| litestar           | `copy: imported`                             |     13 |      6 |        6 |
| litestar           | `await: call: chained .method()`             |     13 |     13 |       11 |
| litestar           | `empty dict`                                 |     12 |      0 |        0 |
| litestar           | `subscript: local[...]`                      |     12 |     11 |        8 |
| litestar           | `call: module.func()`                        |     12 |      9 |        8 |
| litestar           | `subscript: param[...]`                      |     11 |     10 |        5 |
| litestar           | `call: builtin list()`                       |     11 |     11 |        6 |
| litestar           | `attr: imported.x`                           |     10 |      4 |        4 |
| litestar           | `call: cls.method()`                         |     10 |      9 |        5 |
| litestar           | `await: call: param.method()`                |      9 |      9 |        3 |
| litestar           | `call: builtin set()`                        |      9 |      4 |        4 |
| litestar           | `call: imported class`                       |      9 |      8 |        8 |
| litestar           | `copy: modclass`                             |      7 |      0 |        0 |
| litestar           | `SetComp (unknown elements)`                 |      6 |      2 |        2 |
| litestar           | `binop (unknown operands)`                   |      6 |      5 |        5 |
| litestar           | `call: builtin tuple()`                      |      6 |      6 |        1 |
| litestar           | `set (mixed/unknown elements)`               |      5 |      2 |        2 |
| litestar           | `list (mixed/unknown elements)`              |      5 |      3 |        2 |
| litestar           | `other constant`                             |      5 |      2 |        2 |
| litestar           | `call: other callee`                         |      5 |      5 |        5 |
| litestar           | `call: builtin dict()`                       |      4 |      4 |        3 |
| litestar           | `tuple (mixed/unknown elements)`             |      4 |      0 |        0 |
| litestar           | `call: imported.attr()`                      |      3 |      3 |        3 |
| litestar           | `None literal`                               |      3 |      1 |        1 |
| litestar           | `call: modclass.method()`                    |      3 |      2 |        1 |
| litestar           | `call: global.method()`                      |      3 |      3 |        2 |
| litestar           | `call: other name`                           |      3 |      2 |        2 |
| litestar           | `await: call: local.method()`                |      3 |      3 |        2 |
| litestar           | `call: builtin next()`                       |      2 |      2 |        2 |
| litestar           | `await: call: imported function`             |      2 |      1 |        0 |
| litestar           | `attr: other.x`                              |      2 |      1 |        0 |
| litestar           | `await: call: local name`                    |      2 |      2 |        1 |
| litestar           | `call: local name`                           |      2 |      2 |        1 |
| litestar           | `subscript: global[...]`                     |      2 |      2 |        1 |
| litestar           | `subscript: other[...]`                      |      1 |      1 |        1 |
| litestar           | `JoinedStr`                                  |      1 |      0 |        0 |
| litestar           | `call: module class`                         |      1 |      1 |        1 |
| litestar           | `call: builtin enumerate()`                  |      1 |      1 |        0 |
| litestar           | `call: str-literal.method()`                 |      1 |      1 |        1 |
| litestar           | `call: builtin sorted()`                     |      1 |      1 |        1 |
| litestar           | `await: call: other name`                    |      1 |      1 |        0 |
| litestar           | `call: builtin compile()`                    |      1 |      1 |        1 |
| litestar           | `call: param name`                           |      1 |      1 |        1 |
| litestar           | `call: builtin reversed()`                   |      1 |      1 |        0 |
| litestar           | `binop (one side literal)`                   |      1 |      1 |        1 |
| litestar           | `attr: cls.x`                                |      1 |      1 |        1 |
| litestar           | `boolop (and)`                               |      1 |      1 |        1 |
| litestar           | `await: call: param name`                    |      1 |      1 |        0 |
| litestar           | `copy: other`                                |      1 |      1 |        0 |
| litestar           | `copy: builtin`                              |      1 |      0 |        0 |
| celery             | `None literal`                               |    294 |     39 |       39 |
| celery             | `call: chained .method()`                    |    209 |    142 |      106 |
| celery             | `call: self.method()`                        |    185 |    138 |      101 |
| celery             | `call: imported function`                    |    185 |     74 |       50 |
| celery             | `attr: self.x`                               |    166 |    141 |      110 |
| celery             | `tuple (mixed/unknown elements)`             |    155 |     76 |       61 |
| celery             | `call: local.method()`                       |    104 |     68 |       45 |
| celery             | `attr: chained`                              |     97 |     71 |       60 |
| celery             | `call: param.method()`                       |     93 |     81 |       60 |
| celery             | `other constant`                             |     93 |      4 |        4 |
| celery             | `copy: local`                                |     62 |     44 |       33 |
| celery             | `conditional`                                |     62 |     48 |       33 |
| celery             | `attr: param.x`                              |     61 |     58 |       43 |
| celery             | `boolop (or)`                                |     60 |     45 |       34 |
| celery             | `copy: other`                                |     57 |      1 |        0 |
| celery             | `call: module.func()`                        |     56 |     23 |       15 |
| celery             | `call: module function (unannotated)`        |     54 |     36 |       22 |
| celery             | `subscript: other`                           |     51 |     34 |       27 |
| celery             | `copy: param (unannotated)`                  |     49 |     41 |       26 |
| celery             | `attr: local.x`                              |     44 |     39 |       32 |
| celery             | `dict (mixed/unknown elements)`              |     43 |     21 |       13 |
| celery             | `attr: imported.x`                           |     33 |     10 |       10 |
| celery             | `call: builtin getattr()`                    |     30 |     22 |       10 |
| celery             | `call: param name`                           |     29 |     21 |       18 |
| celery             | `binop (unknown operands)`                   |     29 |     19 |       16 |
| celery             | `call: builtin set()`                        |     27 |      5 |        5 |
| celery             | `copy: imported`                             |     27 |      1 |        1 |
| celery             | `empty dict`                                 |     24 |      0 |        0 |
| celery             | `call: imported.attr()`                      |     23 |     18 |       13 |
| celery             | `call: local name`                           |     23 |     19 |        9 |
| celery             | `empty list`                                 |     22 |      0 |        0 |
| celery             | `copy: modclass`                             |     21 |      0 |        0 |
| celery             | `call: global name`                          |     20 |      0 |        0 |
| celery             | `call: other name`                           |     20 |     10 |        7 |
| celery             | `call: builtin next()`                       |     19 |      9 |        5 |
| celery             | `subscript: local[...]`                      |     19 |     14 |       10 |
| celery             | `call: imported class`                       |     16 |      6 |        5 |
| celery             | `call: builtin list()`                       |     16 |     11 |       10 |
| celery             | `subscript: param[...]`                      |     15 |     10 |       10 |
| celery             | `call: builtin dict()`                       |     15 |      9 |        5 |
| celery             | `call: capitalised`                          |     14 |      8 |        6 |
| celery             | `boolop (and)`                               |     13 |     10 |        5 |
| celery             | `call: builtin enumerate()`                  |     12 |     10 |        5 |
| celery             | `DictComp (unknown elements)`                |     12 |      5 |        3 |
| celery             | `attr: global.x`                             |     11 |      0 |        0 |
| celery             | `ListComp (unknown elements)`                |     11 |      7 |        5 |
| celery             | `call: builtin tuple()`                      |     10 |      8 |        7 |
| celery             | `call: other.method()`                       |      9 |      5 |        1 |
| celery             | `copy: global`                               |      9 |      3 |        3 |
| celery             | `call: other callee`                         |      9 |      6 |        2 |
| celery             | `attr: module.x`                             |      9 |      0 |        0 |
| celery             | `set (mixed/unknown elements)`               |      9 |      2 |        2 |
| celery             | `call: module function (annotated)`          |      8 |      8 |        5 |
| celery             | `subscript: other[...]`                      |      7 |      6 |        3 |
| celery             | `call: global.method()`                      |      7 |      6 |        2 |
| celery             | `binop (one side literal)`                   |      7 |      6 |        6 |
| celery             | `empty tuple`                                |      6 |      0 |        0 |
| celery             | `compare`                                    |      6 |      4 |        4 |
| celery             | `call: builtin min()`                        |      6 |      6 |        6 |
| celery             | `subscript: self[...]`                       |      6 |      5 |        1 |
| celery             | `call: builtin reversed()`                   |      5 |      2 |        2 |
| celery             | `copy: self`                                 |      5 |      4 |        1 |
| celery             | `list (mixed/unknown elements)`              |      5 |      3 |        3 |
| celery             | `copy: moddef`                               |      5 |      1 |        1 |
| celery             | `copy: builtin`                              |      4 |      0 |        0 |
| celery             | `call: builtin type()`                       |      3 |      3 |        1 |
| celery             | `GeneratorExp (unknown elements)`            |      3 |      3 |        3 |
| celery             | `call: builtin property()`                   |      3 |      0 |        0 |
| celery             | `SetComp (unknown elements)`                 |      3 |      1 |        1 |
| celery             | `call: cls.method()`                         |      3 |      2 |        0 |
| celery             | `call: builtin max()`                        |      3 |      2 |        2 |
| celery             | `call: builtin.method()`                     |      3 |      3 |        3 |
| celery             | `attr: cls.x`                                |      2 |      2 |        2 |
| celery             | `call: builtin frozenset()`                  |      2 |      0 |        0 |
| celery             | `call: builtin iter()`                       |      2 |      1 |        0 |
| celery             | `call: builtin sum()`                        |      2 |      0 |        0 |
| celery             | `call: builtin len()`                        |      2 |      2 |        2 |
| celery             | `call: modclass.method()`                    |      2 |      2 |        0 |
| celery             | `attr: other.x`                              |      2 |      2 |        1 |
| celery             | `subscript: global[...]`                     |      2 |      2 |        0 |
| celery             | `attr: builtin.x`                            |      2 |      2 |        2 |
| celery             | `call: builtin object()`                     |      2 |      0 |        0 |
| celery             | `call: builtin open()`                       |      2 |      2 |        2 |
| celery             | `call: builtin sorted()`                     |      2 |      2 |        2 |
| celery             | `JoinedStr`                                  |      1 |      1 |        1 |
| celery             | `call: builtin map()`                        |      1 |      1 |        1 |
| celery             | `call: builtin bytearray()`                  |      1 |      0 |        0 |
| celery             | `call: builtin memoryview()`                 |      1 |      0 |        0 |
| celery             | `call: str-literal.method()`                 |      1 |      1 |        1 |
| celery             | `call: builtin __import__()`                 |      1 |      1 |        1 |
| celery             | `subscript: imported[...]`                   |      1 |      1 |        1 |
| celery             | `attr: modclass.x`                           |      1 |      0 |        0 |
| celery             | `call: cls name`                             |      1 |      1 |        1 |
| optuna             | `call: module.func()`                        |    278 |    230 |      220 |
| optuna             | `call: chained .method()`                    |    209 |    159 |      123 |
| optuna             | `call: imported.attr()`                      |    108 |     41 |       41 |
| optuna             | `binop (unknown operands)`                   |     87 |     76 |       72 |
| optuna             | `call: imported function`                    |     79 |      5 |        3 |
| optuna             | `empty list`                                 |     71 |      0 |        0 |
| optuna             | `attr: param.x`                              |     65 |     59 |       49 |
| optuna             | `call: local.method()`                       |     62 |     36 |       29 |
| optuna             | `subscript: other`                           |     54 |     43 |       37 |
| optuna             | `call: module function (annotated)`          |     39 |     34 |       33 |
| optuna             | `subscript: param[...]`                      |     35 |     35 |       33 |
| optuna             | `call: builtin zip()`                        |     35 |     24 |       18 |
| optuna             | `call: imported class`                       |     35 |      0 |        0 |
| optuna             | `call: param.method()`                       |     33 |     17 |       14 |
| optuna             | `subscript: local[...]`                      |     32 |     28 |       24 |
| optuna             | `ListComp (unknown elements)`                |     32 |     23 |       21 |
| optuna             | `attr: chained`                              |     31 |     19 |       15 |
| optuna             | `binop (one side literal)`                   |     28 |     26 |       26 |
| optuna             | `conditional`                                |     28 |     21 |       14 |
| optuna             | `None literal`                               |     28 |      5 |        5 |
| optuna             | `attr: local.x`                              |     28 |     16 |       13 |
| optuna             | `tuple (mixed/unknown elements)`             |     24 |     15 |       12 |
| optuna             | `compare`                                    |     23 |     22 |       22 |
| optuna             | `empty dict`                                 |     21 |      0 |        0 |
| optuna             | `call: global.method()`                      |     20 |      0 |        0 |
| optuna             | `copy: local`                                |     18 |      6 |        6 |
| optuna             | `call: builtin enumerate()`                  |     15 |      8 |        6 |
| optuna             | `call: other name`                           |     13 |      8 |        8 |
| optuna             | `other constant`                             |     12 |      4 |        4 |
| optuna             | `DictComp (unknown elements)`                |     11 |      7 |        0 |
| optuna             | `copy: param (annotated)`                    |     11 |      6 |        4 |
| optuna             | `list (mixed/unknown elements)`              |     10 |      5 |        5 |
| optuna             | `unaryop USub`                               |      9 |      9 |        8 |
| optuna             | `call: self.method()`                        |      9 |      6 |        4 |
| optuna             | `call: builtin max()`                        |      9 |      6 |        3 |
| optuna             | `attr: self.x`                               |      8 |      8 |        4 |
| optuna             | `dict (mixed/unknown elements)`              |      7 |      2 |        2 |
| optuna             | `call: builtin getattr()`                    |      6 |      4 |        4 |
| optuna             | `call: builtin set()`                        |      6 |      5 |        5 |
| optuna             | `unaryop Invert`                             |      5 |      4 |        4 |
| optuna             | `subscript: imported[...]`                   |      5 |      0 |        0 |
| optuna             | `call: builtin list()`                       |      4 |      1 |        1 |
| optuna             | `copy: other`                                |      4 |      3 |        2 |
| optuna             | `call: builtin tuple()`                      |      4 |      0 |        0 |
| optuna             | `boolop (or)`                                |      3 |      1 |        1 |
| optuna             | `copy: global`                               |      2 |      1 |        0 |
| optuna             | `subscript: other[...]`                      |      2 |      2 |        2 |
| optuna             | `boolop (and)`                               |      2 |      2 |        0 |
| optuna             | `copy: imported`                             |      2 |      1 |        1 |
| optuna             | `call: builtin next()`                       |      2 |      2 |        0 |
| optuna             | `attr: imported.x`                           |      2 |      1 |        1 |
| optuna             | `call: param name`                           |      2 |      2 |        2 |
| optuna             | `call: builtin sorted()`                     |      2 |      2 |        2 |
| optuna             | `call: builtin min()`                        |      2 |      0 |        0 |
| optuna             | `GeneratorExp (unknown elements)`            |      1 |      1 |        1 |
| optuna             | `call: other.method()`                       |      1 |      1 |        0 |
| optuna             | `attr: modclass.x`                           |      1 |      0 |        0 |
| optuna             | `call: builtin len()`                        |      1 |      0 |        0 |
| optuna             | `call: local name`                           |      1 |      0 |        0 |
| optuna             | `call: other callee`                         |      1 |      1 |        1 |
| optuna             | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| optuna             | `call: builtin sum()`                        |      1 |      1 |        1 |
| optuna             | `call: builtin globals()`                    |      1 |      0 |        0 |
| optuna             | `attr: module.x`                             |      1 |      0 |        0 |
| optuna             | `call: moddef.method()`                      |      1 |      0 |        0 |
| optuna             | `call: builtin property()`                   |      1 |      0 |        0 |
| optuna             | `call: builtin object()`                     |      1 |      0 |        0 |
| dask               | `call: module.func()`                        |  3,971 |    195 |      182 |
| dask               | `call: imported function`                    |  1,742 |    334 |      248 |
| dask               | `call: chained .method()`                    |  1,377 |    179 |      146 |
| dask               | `call: local.method()`                       |  1,373 |    163 |      103 |
| dask               | `call: global.method()`                      |    908 |     11 |        9 |
| dask               | `call: module function (unannotated)`        |    491 |    215 |      150 |
| dask               | `call: param.method()`                       |    470 |    213 |      143 |
| dask               | `dict (mixed/unknown elements)`              |    446 |     56 |       45 |
| dask               | `binop (unknown operands)`                   |    405 |    214 |      170 |
| dask               | `copy: param (unannotated)`                  |    390 |    159 |      106 |
| dask               | `list (mixed/unknown elements)`              |    366 |     59 |       33 |
| dask               | `ListComp (unknown elements)`                |    350 |    195 |      142 |
| dask               | `subscript: other`                           |    331 |     87 |       68 |
| dask               | `empty list`                                 |    296 |      0 |        0 |
| dask               | `tuple (mixed/unknown elements)`             |    269 |     83 |       73 |
| dask               | `subscript: local[...]`                      |    247 |     98 |       71 |
| dask               | `call: builtin zip()`                        |    235 |    119 |       92 |
| dask               | `copy: local`                                |    232 |    111 |       80 |
| dask               | `call: builtin list()`                       |    211 |    109 |       82 |
| dask               | `binop (one side literal)`                   |    195 |     27 |       27 |
| dask               | `empty dict`                                 |    192 |      0 |        0 |
| dask               | `subscript: param[...]`                      |    180 |    113 |       86 |
| dask               | `attr: chained`                              |    178 |     75 |       54 |
| dask               | `DictComp (unknown elements)`                |    168 |     89 |       67 |
| dask               | `call: module class`                         |    168 |      6 |        5 |
| dask               | `attr: self.x`                               |    164 |    128 |       61 |
| dask               | `call: other callee`                         |    152 |     22 |       14 |
| dask               | `conditional`                                |    148 |     80 |       45 |
| dask               | `call: builtin getattr()`                    |    146 |     33 |       19 |
| dask               | `call: local name`                           |    143 |     34 |       18 |
| dask               | `attr: local.x`                              |    141 |     67 |       52 |
| dask               | `call: builtin enumerate()`                  |    135 |     91 |       68 |
| dask               | `call: param name`                           |    131 |     25 |       10 |
| dask               | `call: self.method()`                        |    129 |    113 |       64 |
| dask               | `attr: imported.x`                           |    112 |      1 |        1 |
| dask               | `other constant`                             |    100 |     25 |       25 |
| dask               | `attr: param.x`                              |     97 |     64 |       46 |
| dask               | `call: builtin tuple()`                      |     96 |     58 |       44 |
| dask               | `call: builtin set()`                        |     82 |     21 |       15 |
| dask               | `call: builtin staticmethod()`               |     79 |      0 |        0 |
| dask               | `call: builtin dict()`                       |     72 |     19 |        9 |
| dask               | `call: imported.attr()`                      |     70 |     36 |       24 |
| dask               | `None literal`                               |     67 |     36 |       36 |
| dask               | `attr: module.x`                             |     59 |      1 |        1 |
| dask               | `boolop (or)`                                |     56 |     46 |       38 |
| dask               | `Lambda`                                     |     53 |      3 |        3 |
| dask               | `call: other name`                           |     51 |     20 |       14 |
| dask               | `compare`                                    |     48 |     18 |       17 |
| dask               | `call: imported class`                       |     46 |     10 |       10 |
| dask               | `call: module function (annotated)`          |     31 |     28 |       10 |
| dask               | `call: builtin sorted()`                     |     31 |     18 |        9 |
| dask               | `GeneratorExp (unknown elements)`            |     31 |     14 |       14 |
| dask               | `call: builtin max()`                        |     30 |     23 |       17 |
| dask               | `SetComp (unknown elements)`                 |     28 |     21 |       16 |
| dask               | `copy: other`                                |     19 |      6 |        5 |
| dask               | `call: builtin type()`                       |     19 |     12 |        3 |
| dask               | `call: builtin divmod()`                     |     18 |     14 |       14 |
| dask               | `await: call: param.method()`                |     17 |      0 |        0 |
| dask               | `call: builtin sum()`                        |     16 |      5 |        5 |
| dask               | `copy: builtin`                              |     15 |      1 |        0 |
| dask               | `copy: param (annotated)`                    |     14 |     13 |        7 |
| dask               | `copy: imported`                             |     14 |      5 |        5 |
| dask               | `call: builtin next()`                       |     14 |     12 |        5 |
| dask               | `call: global name`                          |     13 |      4 |        3 |
| dask               | `copy: modclass`                             |     13 |      0 |        0 |
| dask               | `call: builtin min()`                        |     12 |      8 |        7 |
| dask               | `call: builtin slice()`                      |     11 |      5 |        5 |
| dask               | `copy: global`                               |     11 |      0 |        0 |
| dask               | `call: cls.method()`                         |     10 |      9 |        7 |
| dask               | `call: other.method()`                       |     10 |      6 |        4 |
| dask               | `copy: self`                                 |     10 |      8 |        5 |
| dask               | `subscript: global[...]`                     |      9 |      4 |        4 |
| dask               | `set (mixed/unknown elements)`               |      8 |      4 |        3 |
| dask               | `copy: moddef`                               |      8 |      3 |        3 |
| dask               | `subscript: other[...]`                      |      8 |      5 |        4 |
| dask               | `attr: global.x`                             |      8 |      0 |        0 |
| dask               | `call: builtin iter()`                       |      7 |      5 |        4 |
| dask               | `call: capitalised`                          |      7 |      1 |        1 |
| dask               | `JoinedStr`                                  |      7 |      7 |        7 |
| dask               | `attr: modclass.x`                           |      6 |      0 |        0 |
| dask               | `empty tuple`                                |      5 |      0 |        0 |
| dask               | `call: builtin range()`                      |      5 |      4 |        4 |
| dask               | `call: builtin open()`                       |      5 |      0 |        0 |
| dask               | `call: builtin object()`                     |      4 |      0 |        0 |
| dask               | `call: builtin.method()`                     |      3 |      1 |        1 |
| dask               | `call: builtin int()`                        |      3 |      2 |        2 |
| dask               | `subscript: self[...]`                       |      3 |      3 |        3 |
| dask               | `boolop (and)`                               |      3 |      2 |        2 |
| dask               | `call: builtin abs()`                        |      2 |      2 |        2 |
| dask               | `call: builtin vars()`                       |      2 |      0 |        0 |
| dask               | `attr: cls.x`                                |      2 |      2 |        1 |
| dask               | `unaryop USub`                               |      2 |      1 |        1 |
| dask               | `call: cls name`                             |      1 |      0 |        0 |
| dask               | `call: builtin property()`                   |      1 |      0 |        0 |
| dask               | `attr: builtin.x`                            |      1 |      1 |        1 |
| dask               | `call: builtin any()`                        |      1 |      1 |        1 |
| dask               | `await: call: chained .method()`             |      1 |      0 |        0 |
| dask               | `call: builtin reversed()`                   |      1 |      1 |        1 |
| dask               | `call: builtin len()`                        |      1 |      1 |        1 |
| dask               | `call: builtin frozenset()`                  |      1 |      1 |        0 |
| dask               | `await: call: local.method()`                |      1 |      0 |        0 |
| mypy               | `call: imported function`                    |    391 |    279 |       99 |
| mypy               | `call: chained .method()`                    |    303 |    201 |      134 |
| mypy               | `attr: chained`                              |    249 |    169 |      133 |
| mypy               | `copy: local`                                |    234 |    153 |       97 |
| mypy               | `empty list`                                 |    223 |      0 |        0 |
| mypy               | `attr: local.x`                              |    222 |    134 |       96 |
| mypy               | `attr: param.x`                              |    208 |    176 |       96 |
| mypy               | `subscript: other`                           |    194 |    122 |       76 |
| mypy               | `call: local.method()`                       |    167 |    110 |       78 |
| mypy               | `call: self.method()`                        |    143 |    105 |       58 |
| mypy               | `call: param.method()`                       |     96 |     78 |       46 |
| mypy               | `None literal`                               |     91 |     66 |       66 |
| mypy               | `conditional`                                |     89 |     59 |       33 |
| mypy               | `ListComp (unknown elements)`                |     84 |     51 |       34 |
| mypy               | `binop (unknown operands)`                   |     75 |     34 |       27 |
| mypy               | `call: module.func()`                        |     73 |     28 |       17 |
| mypy               | `call: builtin zip()`                        |     71 |     51 |       22 |
| mypy               | `call: module function (annotated)`          |     70 |     45 |       21 |
| mypy               | `attr: self.x`                               |     62 |     53 |       37 |
| mypy               | `copy: param (annotated)`                    |     61 |     52 |       36 |
| mypy               | `subscript: local[...]`                      |     59 |     42 |       26 |
| mypy               | `subscript: param[...]`                      |     56 |     34 |       27 |
| mypy               | `call: builtin enumerate()`                  |     49 |     45 |       21 |
| mypy               | `tuple (mixed/unknown elements)`             |     48 |     31 |       24 |
| mypy               | `boolop (or)`                                |     47 |     34 |       29 |
| mypy               | `other constant`                             |     42 |     11 |       11 |
| mypy               | `call: builtin set()`                        |     40 |      8 |        7 |
| mypy               | `boolop (and)`                               |     33 |     28 |       27 |
| mypy               | `call: builtin sorted()`                     |     32 |     11 |       11 |
| mypy               | `list (mixed/unknown elements)`              |     32 |     12 |        8 |
| mypy               | `call: imported.attr()`                      |     27 |     19 |       13 |
| mypy               | `empty dict`                                 |     27 |      0 |        0 |
| mypy               | `SetComp (unknown elements)`                 |     27 |     14 |       13 |
| mypy               | `call: builtin list()`                       |     23 |     12 |        9 |
| mypy               | `DictComp (unknown elements)`                |     22 |     13 |        9 |
| mypy               | `call: builtin getattr()`                    |     21 |     15 |        8 |
| mypy               | `binop (one side literal)`                   |     17 |      5 |        5 |
| mypy               | `call: global.method()`                      |     17 |      1 |        1 |
| mypy               | `attr: imported.x`                           |     15 |      7 |        7 |
| mypy               | `copy: imported`                             |     15 |      5 |        5 |
| mypy               | `call: other name`                           |     13 |     10 |        9 |
| mypy               | `attr: module.x`                             |     11 |      0 |        0 |
| mypy               | `dict (mixed/unknown elements)`              |     11 |      6 |        4 |
| mypy               | `compare`                                    |      8 |      7 |        7 |
| mypy               | `copy: global`                               |      8 |      2 |        2 |
| mypy               | `call: builtin next()`                       |      7 |      5 |        4 |
| mypy               | `subscript: imported[...]`                   |      7 |      6 |        6 |
| mypy               | `call: imported class`                       |      7 |      6 |        6 |
| mypy               | `call: local name`                           |      7 |      2 |        0 |
| mypy               | `call: builtin dict()`                       |      5 |      1 |        1 |
| mypy               | `call: builtin open()`                       |      4 |      1 |        1 |
| mypy               | `call: builtin reversed()`                   |      4 |      0 |        0 |
| mypy               | `subscript: global[...]`                     |      4 |      4 |        3 |
| mypy               | `GeneratorExp (unknown elements)`            |      4 |      4 |        4 |
| mypy               | `call: modclass.method()`                    |      4 |      4 |        4 |
| mypy               | `copy: other`                                |      3 |      3 |        3 |
| mypy               | `call: builtin any()`                        |      3 |      3 |        3 |
| mypy               | `JoinedStr`                                  |      3 |      0 |        0 |
| mypy               | `subscript: other[...]`                      |      3 |      3 |        2 |
| mypy               | `call: builtin tuple()`                      |      3 |      1 |        1 |
| mypy               | `attr: modclass.x`                           |      2 |      1 |        1 |
| mypy               | `call: param name`                           |      2 |      1 |        0 |
| mypy               | `call: builtin type()`                       |      2 |      2 |        1 |
| mypy               | `call: builtin.method()`                     |      2 |      1 |        0 |
| mypy               | `call: builtin format()`                     |      2 |      1 |        1 |
| mypy               | `set (mixed/unknown elements)`               |      2 |      2 |        2 |
| mypy               | `call: other.method()`                       |      2 |      2 |        2 |
| mypy               | `call: builtin min()`                        |      2 |      2 |        2 |
| mypy               | `call: other callee`                         |      1 |      1 |        0 |
| mypy               | `call: builtin object()`                     |      1 |      0 |        0 |
| mypy               | `attr: other.x`                              |      1 |      1 |        1 |
| mypy               | `copy: builtin`                              |      1 |      0 |        0 |
| mypy               | `call: global name`                          |      1 |      0 |        0 |
| mypy               | `call: module class`                         |      1 |      1 |        1 |
| mypy               | `call: builtin str()`                        |      1 |      1 |        1 |
| mypy               | `call: builtin max()`                        |      1 |      0 |        0 |
| mypy               | `call: builtin iter()`                       |      1 |      0 |        0 |
| mypy               | `call: builtin property()`                   |      1 |      0 |        0 |
| mypy               | `copy: modclass`                             |      1 |      0 |        0 |

Each package's own tests, as released and after each fix: the failures every fixed run has and no
released run, those gone, and the differences in tests its catalog entry names:

| corpus             | run                | same as released | summary                                                               | new failures | gone | named | skipped anew | skipped no more |
| ------------------ | ------------------ | ---------------- | --------------------------------------------------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| django             | released           |                  | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |              |      |       |              |                 |
| django             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-union        | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| sqlalchemy         | released           |                  | 29,521 passed, 975 skipped                                            |              |      |       |              |                 |
| sqlalchemy         | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-union        | True             | 29,521 passed, 975 skipped                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | released           |                  | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      |              |      |       |              |                 |
| pydantic           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-union        | True             | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      |            0 |    0 |     0 |            0 |               0 |
| pandas             | released           |                  | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               |              |      |       |              |                 |
| pandas             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-union        | True             | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               |            0 |    0 |     0 |            0 |               0 |
| structlog          | released           |                  | 24 failed, 860 passed, 37 skipped                                     |              |      |       |              |                 |
| structlog          | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-union        | True             | 24 failed, 860 passed, 37 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| attrs              | released           |                  | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          |              |      |       |              |                 |
| attrs              | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-union        | True             | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          |            0 |    0 |     0 |            0 |               0 |
| click              | released           |                  | 1,991 passed, 24 skipped, 1 xfailed                                   |              |      |       |              |                 |
| click              | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-union        | True             | 1,991 passed, 24 skipped, 1 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | released           |                  | 2 failed, 194 passed                                                  |              |      |       |              |                 |
| hypercorn          | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-union        | True             | 2 failed, 194 passed                                                  |            0 |    0 |     0 |            0 |               0 |
| starlette          | released           |                  | 1,271 passed, 2 skipped, 2 xfailed                                    |              |      |       |              |                 |
| starlette          | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-union        | True             | 1,271 passed, 2 skipped, 2 xfailed                                    |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | released           |                  | 1 failed, 979 passed, 1 skipped                                       |              |      |       |              |                 |
| werkzeug           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-union        | True             | 1 failed, 979 passed, 1 skipped                                       |            0 |    0 |     0 |            0 |               0 |
| mkdocs             | released           |                  | 2 errors, 2 failures, 724 ran, 4 skipped                              |              |      |       |              |                 |
| mkdocs             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-union        | True             | 2 errors, 2 failures, 724 ran, 4 skipped                              |            0 |    0 |     0 |              |                 |
| httpx              | released           |                  | 1 failed, 1,416 passed, 1 skipped                                     |              |      |       |              |                 |
| httpx              | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-union        | True             | 1 failed, 1,416 passed, 1 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| black              | released           |                  | 519 passed, 1 skipped                                                 |              |      |       |              |                 |
| black              | fix-certain        | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | fix-likely         | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | fix-unsafe         | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| black              | infer-basedpyright | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-pyrefly      | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-trace        | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-ty           | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-union        | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| fastapi            | released           |                  | 3,551 passed, 17 skipped, 4 xfailed                                   |              |      |       |              |                 |
| fastapi            | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-union        | True             | 3,551 passed, 17 skipped, 4 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| cattrs             | released           |                  | 994 passed, 15 xfailed                                                |              |      |       |              |                 |
| cattrs             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-union        | True             | 994 passed, 15 xfailed                                                |            0 |    0 |     0 |            0 |               0 |
| pytest             | released           |                  | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  |              |      |       |              |                 |
| pytest             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-union        | True             | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  |            0 |    0 |     0 |            0 |               0 |
| botocore           | released           |                  | 4,600 passed, 96 skipped                                              |              |      |       |              |                 |
| botocore           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-union        | True             | 4,600 passed, 96 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | released           |                  | 1,350 passed, 12 skipped                                              |              |      |       |              |                 |
| uvicorn            | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-union        | True             | 1,350 passed, 12 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| mcp                | released           |                  | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          |              |      |       |              |                 |
| mcp                | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-union        | True             | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          |            0 |    0 |     0 |            0 |               0 |
| requests           | released           |                  | 617 passed, 15 skipped, 1 xpassed                                     |              |      |       |              |                 |
| requests           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-union        | True             | 617 passed, 15 skipped, 1 xpassed                                     |            0 |    0 |     0 |            0 |               0 |
| rich               | released           |                  | 1 failed, 955 passed, 25 skipped                                      |              |      |       |              |                 |
| rich               | fix-certain        | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-likely         | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-unsafe         | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-basedpyright | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-pyrefly      | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-trace        | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-ty           | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-union        | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| urllib3            | released           |                  | 2,418 passed, 288 skipped, 4 xfailed                                  |              |      |       |              |                 |
| urllib3            | fix-certain        | True             | as fix-likely's (implied)                                             |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-likely         | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-unsafe         | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-basedpyright | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-pyrefly      | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-trace        | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-ty           | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-union        | False            | 1 error, 2,417 passed, 288 skipped, 4 xfailed                         |            1 |    0 |     0 |            0 |               0 |
| sqlmodel           | released           |                  | 1 failed, 267 passed                                                  |              |      |       |              |                 |
| sqlmodel           | fix-certain        | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-likely         | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-unsafe         | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-basedpyright | True             | as infer-ty's (implied)                                               |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-pyrefly      | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-trace        | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-ty           | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-union        | True             | 2 failed, 266 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| marshmallow        | released           |                  | 1,188 passed                                                          |              |      |       |              |                 |
| marshmallow        | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-union        | True             | 1,188 passed                                                          |            0 |    0 |     0 |            0 |               0 |
| pdm                | released           |                  | 1 failed, 1,471 passed, 1 skipped                                     |              |      |       |              |                 |
| pdm                | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-union        | True             | 1 failed, 1,471 passed, 1 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | released           |                  | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           |              |      |       |              |                 |
| strawberry-graphql | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-union        | True             | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           |            0 |    0 |     0 |            0 |               0 |
| pygments           | released           |                  | 5,330 passed, 16 skipped                                              |              |      |       |              |                 |
| pygments           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-union        | True             | 5,330 passed, 16 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| streamlink         | released           |                  | 9 error, 15 failed, 7,233 passed, 36 skipped                          |              |      |       |              |                 |
| streamlink         | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-union        | True             | 9 error, 15 failed, 7,233 passed, 36 skipped                          |            0 |    0 |     0 |            0 |               0 |
| sphinx             | released           |                  | 8 failed, 2,393 passed, 23 skipped                                    |              |      |       |              |                 |
| sphinx             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-union        | True             | 8 failed, 2,393 passed, 23 skipped                                    |            0 |    0 |     0 |            0 |               0 |
| tox                | released           |                  | 6 error, 17 failed, 8,525 passed, 31 skipped                          |              |      |       |              |                 |
| tox                | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-union        | True             | 6 error, 17 failed, 8,525 passed, 31 skipped                          |            0 |    0 |     0 |            0 |               0 |
| trio               | released           |                  | 871 passed, 23 skipped, 3 xfailed                                     |              |      |       |              |                 |
| trio               | fix-certain        | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-likely         | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-unsafe         | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-basedpyright | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-pyrefly      | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-trace        | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-ty           | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-union        | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| langchain-core     | released           |                  | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              |              |      |       |              |                 |
| langchain-core     | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-union        | True             | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              |            0 |    0 |     0 |            0 |               0 |
| pint               | released           |                  | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       |              |      |       |              |                 |
| pint               | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-union        | True             | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       |            0 |    0 |     0 |            0 |               0 |
| altair             | released           |                  | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |              |      |       |              |                 |
| altair             | fix-certain        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-likely         | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-unsafe         | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-basedpyright | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-pyrefly      | True             | 28 failed, 1,866 passed, 12 skipped, 7 xfailed, 3 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-trace        | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-ty           | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-union        | True             | 28 failed, 1,866 passed, 12 skipped, 7 xfailed, 3 xpassed             |            0 |    0 |     0 |            0 |               0 |
| seaborn            | released           |                  | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               |              |      |       |              |                 |
| seaborn            | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-union        | True             | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | released           |                  | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        |              |      |       |              |                 |
| aiohttp            | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-union        | True             | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        |            0 |    0 |     0 |            0 |               0 |
| websockets         | released           |                  | 2,589 ran, 8 skipped                                                  |              |      |       |              |                 |
| websockets         | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-union        | True             | 2,589 ran, 8 skipped                                                  |            0 |    0 |     0 |              |                 |
| anyio              | released           |                  | 3,824 passed, 19 skipped, 5 xfailed                                   |              |      |       |              |                 |
| anyio              | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-union        | True             | 3,824 passed, 19 skipped, 5 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| zarr               | released           |                  | 8,422 passed, 1,205 skipped, 4 xfailed                                |              |      |       |              |                 |
| zarr               | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-union        | True             | 8,422 passed, 1,205 skipped, 4 xfailed                                |            0 |    0 |     0 |            0 |               0 |
| joblib             | released           |                  | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         |              |      |       |              |                 |
| joblib             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-union        | True             | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         |            0 |    0 |     0 |            0 |               0 |
| networkx           | released           |                  | 10,083 passed, 62 skipped, 741 xfailed                                |              |      |       |              |                 |
| networkx           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-union        | True             | 10,083 passed, 62 skipped, 741 xfailed                                |            0 |    0 |     0 |            0 |               0 |
| nibabel            | released           |                  | 19 error, 110 failed, 5,167 passed, 303 skipped, 40 xfailed           |              |      |       |              |                 |
| nibabel            | fix-certain        | True             | 19 error, 108 failed, 5,169 passed, 303 skipped, 40 xfailed           |            0 |    0 |     1 |            0 |               0 |
| nibabel            | fix-likely         | True             | 19 error, 109 failed, 5,169 passed, 303 skipped, 40 xfailed           |            0 |    0 |     1 |            0 |               0 |
| nibabel            | fix-unsafe         | True             | 19 error, 107 failed, 5,170 passed, 303 skipped, 40 xfailed           |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-basedpyright | True             | 19 error, 109 failed, 5,168 passed, 303 skipped, 40 xfailed           |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-pyrefly      | True             | 19 error, 108 failed, 5,170 passed, 303 skipped, 40 xfailed           |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-trace        | True             | 19 error, 107 failed, 5,170 passed, 303 skipped, 40 xfailed           |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-ty           | True             | 20 error, 109 failed, 5,168 passed, 303 skipped, 40 xfailed           |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-union        | False            | 18 error, 108 failed, 5,170 passed, 303 skipped, 40 xfailed           |            1 |    1 |     0 |            0 |               0 |
| narwhals           | released           |                  | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   |              |      |       |              |                 |
| narwhals           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-union        | True             | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   |            0 |    0 |     0 |            0 |               0 |
| xarray             | released           |                  | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed |              |      |       |              |                 |
| xarray             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-union        | True             | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed |            0 |    0 |     0 |            0 |               0 |
| litestar           | released           |                  | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |              |      |       |              |                 |
| litestar           | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-union        | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| celery             | released           |                  | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         |              |      |       |              |                 |
| celery             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-union        | True             | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         |            0 |    0 |     0 |            0 |               0 |
| optuna             | released           |                  | 12 error, 263 failed, 4,207 passed, 43 skipped                        |              |      |       |              |                 |
| optuna             | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-union        | True             | 12 error, 263 failed, 4,207 passed, 43 skipped                        |            0 |    0 |     0 |            0 |               0 |
| dask               | released           |                  | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        |              |      |       |              |                 |
| dask               | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-union        | True             | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        |            0 |    0 |     0 |            0 |               0 |
| mypy               | released           |                  | 14,464 passed, 366 skipped, 12 xfailed                                |              |      |       |              |                 |
| mypy               | fix-certain        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | fix-likely         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | fix-unsafe         | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-basedpyright | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-pyrefly      | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-trace        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-ty           | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-union        | True             | 14,464 passed, 366 skipped, 12 xfailed                                |            0 |    0 |     0 |            0 |               0 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus             | run                | errors | new | gone |                                                      change |
| ------------------ | ------------------ | -----: | --: | ---: | ----------------------------------------------------------: |
| sqlalchemy         | released           |      0 |     |      |                                                             |
| sqlalchemy         | fix-certain        |      1 |   1 |    0 |    184 files changed, 2319 insertions(+), 1770 deletions(-) |
| sqlalchemy         | fix-likely         |      1 |   1 |    0 |    195 files changed, 2816 insertions(+), 2215 deletions(-) |
| sqlalchemy         | fix-unsafe         |      1 |   1 |    0 |    206 files changed, 3510 insertions(+), 2866 deletions(-) |
| sqlalchemy         | infer-basedpyright |      4 |   4 |    0 |    210 files changed, 4241 insertions(+), 3552 deletions(-) |
| sqlalchemy         | infer-pyrefly      |      4 |   4 |    0 |    211 files changed, 4513 insertions(+), 3602 deletions(-) |
| sqlalchemy         | infer-trace        |      7 |   7 |    0 |    208 files changed, 3711 insertions(+), 3005 deletions(-) |
| sqlalchemy         | infer-ty           |      3 |   3 |    0 |    208 files changed, 4192 insertions(+), 3398 deletions(-) |
| sqlalchemy         | infer-union        |     11 |  11 |    0 |    214 files changed, 4879 insertions(+), 3877 deletions(-) |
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
| pandas             | fix-certain        |    261 |   3 |    1 | 1081 files changed, 19778 insertions(+), 16291 deletions(-) |
| pandas             | fix-likely         |    263 |   5 |    1 | 1203 files changed, 47788 insertions(+), 43369 deletions(-) |
| pandas             | fix-unsafe         |    270 |  12 |    1 | 1209 files changed, 49072 insertions(+), 44447 deletions(-) |
| pandas             | infer-basedpyright |    290 |  32 |    1 | 1217 files changed, 51688 insertions(+), 46821 deletions(-) |
| pandas             | infer-pyrefly      |    292 |  34 |    1 | 1221 files changed, 53895 insertions(+), 48643 deletions(-) |
| pandas             | infer-trace        |    270 |  12 |    1 | 1213 files changed, 50384 insertions(+), 45678 deletions(-) |
| pandas             | infer-ty           |    274 |  16 |    1 | 1219 files changed, 51657 insertions(+), 46716 deletions(-) |
| pandas             | infer-union        |    308 |  50 |    1 | 1226 files changed, 55689 insertions(+), 50281 deletions(-) |
| structlog          | released           |      8 |     |      |                                                             |
| structlog          | fix-certain        |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | fix-likely         |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | fix-unsafe         |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-basedpyright |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-pyrefly      |      8 |   0 |    0 |       16 files changed, 161 insertions(+), 118 deletions(-) |
| structlog          | infer-trace        |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-ty           |      8 |   0 |    0 |       16 files changed, 151 insertions(+), 116 deletions(-) |
| structlog          | infer-union        |      8 |   0 |    0 |       16 files changed, 174 insertions(+), 130 deletions(-) |
| click              | released           |      0 |     |      |                                                             |
| click              | fix-certain        |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | fix-likely         |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | fix-unsafe         |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | infer-basedpyright |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | infer-pyrefly      |      0 |   0 |    0 |       15 files changed, 468 insertions(+), 365 deletions(-) |
| click              | infer-trace        |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | infer-ty           |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-union        |      0 |   0 |    0 |       15 files changed, 473 insertions(+), 369 deletions(-) |
| hypercorn          | released           |     12 |     |      |                                                             |
| hypercorn          | fix-certain        |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | fix-likely         |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | fix-unsafe         |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-basedpyright |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-pyrefly      |     14 |   2 |    0 |       26 files changed, 269 insertions(+), 174 deletions(-) |
| hypercorn          | infer-trace        |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-ty           |     14 |   2 |    0 |       25 files changed, 253 insertions(+), 173 deletions(-) |
| hypercorn          | infer-union        |     14 |   2 |    0 |       26 files changed, 274 insertions(+), 178 deletions(-) |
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
| mcp                | fix-likely         |      0 |   0 |    0 |       80 files changed, 979 insertions(+), 697 deletions(-) |
| mcp                | fix-unsafe         |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-basedpyright |      1 |   1 |    0 |      84 files changed, 1290 insertions(+), 965 deletions(-) |
| mcp                | infer-pyrefly      |      1 |   1 |    0 |      85 files changed, 1350 insertions(+), 967 deletions(-) |
| mcp                | infer-trace        |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-ty           |      1 |   1 |    0 |      84 files changed, 1308 insertions(+), 936 deletions(-) |
| mcp                | infer-union        |      1 |   1 |    0 |      85 files changed, 1366 insertions(+), 979 deletions(-) |
| requests           | released           |      0 |     |      |                                                             |
| requests           | fix-certain        |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | fix-likely         |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | fix-unsafe         |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | infer-basedpyright |     17 |  17 |    0 |       13 files changed, 232 insertions(+), 176 deletions(-) |
| requests           | infer-pyrefly      |     10 |  10 |    0 |       13 files changed, 253 insertions(+), 174 deletions(-) |
| requests           | infer-trace        |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | infer-ty           |     10 |  10 |    0 |       13 files changed, 235 insertions(+), 162 deletions(-) |
| requests           | infer-union        |     17 |  17 |    0 |       13 files changed, 258 insertions(+), 179 deletions(-) |
| rich               | released           |      0 |     |      |                                                             |
| rich               | fix-certain        |      2 |   2 |    0 |      62 files changed, 1077 insertions(+), 680 deletions(-) |
| rich               | fix-likely         |      4 |   4 |    0 |      92 files changed, 1393 insertions(+), 983 deletions(-) |
| rich               | fix-unsafe         |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-basedpyright |      6 |   6 |    0 |     93 files changed, 1873 insertions(+), 1390 deletions(-) |
| rich               | infer-pyrefly      |      7 |   7 |    0 |     93 files changed, 1920 insertions(+), 1311 deletions(-) |
| rich               | infer-trace        |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-ty           |      7 |   7 |    0 |     93 files changed, 1832 insertions(+), 1286 deletions(-) |
| rich               | infer-union        |     10 |  10 |    0 |     93 files changed, 2021 insertions(+), 1403 deletions(-) |
| urllib3            | released           |      6 |     |      |                                                             |
| urllib3            | fix-certain        |      6 |   0 |    0 |       28 files changed, 311 insertions(+), 253 deletions(-) |
| urllib3            | fix-likely         |      6 |   0 |    0 |       28 files changed, 311 insertions(+), 253 deletions(-) |
| urllib3            | fix-unsafe         |      7 |   1 |    0 |       28 files changed, 348 insertions(+), 282 deletions(-) |
| urllib3            | infer-basedpyright |      9 |   3 |    0 |       29 files changed, 428 insertions(+), 349 deletions(-) |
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
| strawberry-graphql | fix-certain        |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | fix-likely         |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | fix-unsafe         |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | infer-basedpyright |     12 |   2 |    0 |     156 files changed, 1175 insertions(+), 885 deletions(-) |
| strawberry-graphql | infer-pyrefly      |     12 |   2 |    0 |     155 files changed, 1172 insertions(+), 878 deletions(-) |
| strawberry-graphql | infer-trace        |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | infer-ty           |     10 |   0 |    0 |     156 files changed, 1178 insertions(+), 883 deletions(-) |
| strawberry-graphql | infer-union        |     13 |   3 |    0 |     156 files changed, 1217 insertions(+), 909 deletions(-) |
| streamlink         | released           |      0 |     |      |                                                             |
| streamlink         | fix-certain        |      0 |   0 |    0 |    177 files changed, 1675 insertions(+), 1106 deletions(-) |
| streamlink         | fix-likely         |      0 |   0 |    0 |    177 files changed, 1675 insertions(+), 1106 deletions(-) |
| streamlink         | fix-unsafe         |      0 |   0 |    0 |    177 files changed, 1675 insertions(+), 1106 deletions(-) |
| streamlink         | infer-basedpyright |      0 |   0 |    0 |    190 files changed, 2067 insertions(+), 1432 deletions(-) |
| streamlink         | infer-pyrefly      |      0 |   0 |    0 |    179 files changed, 1990 insertions(+), 1308 deletions(-) |
| streamlink         | infer-trace        |      0 |   0 |    0 |    177 files changed, 1675 insertions(+), 1106 deletions(-) |
| streamlink         | infer-ty           |      0 |   0 |    0 |    178 files changed, 1954 insertions(+), 1286 deletions(-) |
| streamlink         | infer-union        |      0 |   0 |    0 |    190 files changed, 2170 insertions(+), 1458 deletions(-) |
| sphinx             | released           |      3 |     |      |                                                             |
| sphinx             | fix-certain        |      4 |   1 |    0 |    196 files changed, 3503 insertions(+), 2374 deletions(-) |
| sphinx             | fix-likely         |      4 |   1 |    0 |    198 files changed, 4075 insertions(+), 2841 deletions(-) |
| sphinx             | fix-unsafe         |      4 |   1 |    0 |    213 files changed, 4473 insertions(+), 3161 deletions(-) |
| sphinx             | infer-basedpyright |      4 |   1 |    0 |    216 files changed, 5239 insertions(+), 3851 deletions(-) |
| sphinx             | infer-pyrefly      |      5 |   2 |    0 |    217 files changed, 5471 insertions(+), 3906 deletions(-) |
| sphinx             | infer-trace        |      4 |   1 |    0 |    213 files changed, 4473 insertions(+), 3161 deletions(-) |
| sphinx             | infer-ty           |      4 |   1 |    0 |    217 files changed, 5350 insertions(+), 3869 deletions(-) |
| sphinx             | infer-union        |      4 |   1 |    0 |    217 files changed, 5520 insertions(+), 3950 deletions(-) |
| trio               | released           |      1 |     |      |                                                             |
| trio               | fix-certain        |      1 |   0 |    0 |    108 files changed, 1584 insertions(+), 1050 deletions(-) |
| trio               | fix-likely         |      1 |   0 |    0 |     108 files changed, 1512 insertions(+), 996 deletions(-) |
| trio               | fix-unsafe         |      1 |   0 |    0 |    108 files changed, 1584 insertions(+), 1050 deletions(-) |
| trio               | infer-basedpyright |      1 |   0 |    0 |    115 files changed, 1878 insertions(+), 1301 deletions(-) |
| trio               | infer-pyrefly      |      1 |   0 |    0 |    115 files changed, 2114 insertions(+), 1346 deletions(-) |
| trio               | infer-trace        |      1 |   0 |    0 |    108 files changed, 1584 insertions(+), 1050 deletions(-) |
| trio               | infer-ty           |      1 |   0 |    0 |    115 files changed, 2003 insertions(+), 1282 deletions(-) |
| trio               | infer-union        |      1 |   0 |    0 |    116 files changed, 2147 insertions(+), 1374 deletions(-) |
| langchain-core     | released           |      0 |     |      |                                                             |
| langchain-core     | fix-certain        |      1 |   1 |    0 |    147 files changed, 1787 insertions(+), 1335 deletions(-) |
| langchain-core     | fix-likely         |      1 |   1 |    0 |    150 files changed, 1966 insertions(+), 1487 deletions(-) |
| langchain-core     | fix-unsafe         |      1 |   1 |    0 |    150 files changed, 2108 insertions(+), 1594 deletions(-) |
| langchain-core     | infer-basedpyright |      2 |   2 |    0 |    152 files changed, 2371 insertions(+), 1824 deletions(-) |
| langchain-core     | infer-pyrefly      |      7 |   7 |    0 |    152 files changed, 2474 insertions(+), 1846 deletions(-) |
| langchain-core     | infer-trace        |      1 |   1 |    0 |    150 files changed, 2108 insertions(+), 1594 deletions(-) |
| langchain-core     | infer-ty           |      1 |   1 |    0 |    151 files changed, 2381 insertions(+), 1804 deletions(-) |
| langchain-core     | infer-union        |      7 |   7 |    0 |    152 files changed, 2514 insertions(+), 1873 deletions(-) |
| pint               | released           |    659 |     |      |                                                             |
| pint               | fix-certain        |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-likely         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-unsafe         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | infer-basedpyright |    661 |   2 |    0 |      81 files changed, 1326 insertions(+), 984 deletions(-) |
| pint               | infer-pyrefly      |    660 |   1 |    0 |     81 files changed, 1470 insertions(+), 1043 deletions(-) |
| pint               | infer-trace        |    662 |   3 |    0 |      78 files changed, 1038 insertions(+), 764 deletions(-) |
| pint               | infer-ty           |    660 |   2 |    1 |      79 files changed, 1204 insertions(+), 899 deletions(-) |
| pint               | infer-union        |    664 |   6 |    1 |     81 files changed, 1536 insertions(+), 1078 deletions(-) |
| altair             | released           |      1 |     |      |                                                             |
| altair             | fix-certain        |      1 |   0 |    0 |       40 files changed, 488 insertions(+), 387 deletions(-) |
| altair             | fix-likely         |      1 |   0 |    0 |       40 files changed, 488 insertions(+), 387 deletions(-) |
| altair             | fix-unsafe         |      1 |   0 |    0 |       40 files changed, 488 insertions(+), 387 deletions(-) |
| altair             | infer-basedpyright |      5 |   4 |    0 |       40 files changed, 578 insertions(+), 454 deletions(-) |
| altair             | infer-pyrefly      |      4 |   3 |    0 |       40 files changed, 599 insertions(+), 458 deletions(-) |
| altair             | infer-trace        |      1 |   0 |    0 |       40 files changed, 488 insertions(+), 387 deletions(-) |
| altair             | infer-ty           |      4 |   3 |    0 |       40 files changed, 561 insertions(+), 440 deletions(-) |
| altair             | infer-union        |      5 |   4 |    0 |       40 files changed, 619 insertions(+), 473 deletions(-) |
| seaborn            | released           |     39 |     |      |                                                             |
| seaborn            | fix-certain        |     39 |   0 |    0 |      47 files changed, 1127 insertions(+), 873 deletions(-) |
| seaborn            | fix-likely         |     39 |   0 |    0 |       46 files changed, 848 insertions(+), 644 deletions(-) |
| seaborn            | fix-unsafe         |     39 |   0 |    0 |      47 files changed, 1127 insertions(+), 873 deletions(-) |
| seaborn            | infer-basedpyright |     39 |   0 |    0 |      47 files changed, 1127 insertions(+), 873 deletions(-) |
| seaborn            | infer-pyrefly      |     39 |   0 |    0 |      47 files changed, 1159 insertions(+), 880 deletions(-) |
| seaborn            | infer-trace        |     39 |   0 |    0 |      47 files changed, 1019 insertions(+), 771 deletions(-) |
| seaborn            | infer-ty           |     39 |   0 |    0 |      46 files changed, 1044 insertions(+), 806 deletions(-) |
| seaborn            | infer-union        |     39 |   0 |    0 |     48 files changed, 1320 insertions(+), 1008 deletions(-) |
| websockets         | released           |      0 |     |      |                                                             |
| websockets         | fix-certain        |      0 |   0 |    0 |       39 files changed, 480 insertions(+), 323 deletions(-) |
| websockets         | fix-likely         |      0 |   0 |    0 |       39 files changed, 480 insertions(+), 323 deletions(-) |
| websockets         | fix-unsafe         |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-basedpyright |      4 |   4 |    0 |       40 files changed, 641 insertions(+), 467 deletions(-) |
| websockets         | infer-pyrefly      |      1 |   1 |    0 |       40 files changed, 641 insertions(+), 459 deletions(-) |
| websockets         | infer-trace        |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-ty           |      1 |   1 |    0 |       40 files changed, 651 insertions(+), 464 deletions(-) |
| websockets         | infer-union        |      2 |   2 |    0 |       40 files changed, 670 insertions(+), 482 deletions(-) |
| networkx           | released           |      0 |     |      |                                                             |
| networkx           | fix-certain        |      0 |   0 |    0 |    460 files changed, 6605 insertions(+), 5622 deletions(-) |
| networkx           | fix-likely         |      0 |   0 |    0 |    460 files changed, 6605 insertions(+), 5622 deletions(-) |
| networkx           | fix-unsafe         |      0 |   0 |    0 |    460 files changed, 6605 insertions(+), 5622 deletions(-) |
| networkx           | infer-basedpyright |      0 |   0 |    0 |    476 files changed, 7945 insertions(+), 6597 deletions(-) |
| networkx           | infer-pyrefly      |      0 |   0 |    0 |    472 files changed, 7450 insertions(+), 6193 deletions(-) |
| networkx           | infer-trace        |      0 |   0 |    0 |    476 files changed, 7138 insertions(+), 5910 deletions(-) |
| networkx           | infer-ty           |      0 |   0 |    0 |    466 files changed, 7152 insertions(+), 6018 deletions(-) |
| networkx           | infer-union        |      0 |   0 |    0 |    488 files changed, 8914 insertions(+), 7109 deletions(-) |
| nibabel            | released           |     12 |     |      |                                                             |
| nibabel            | fix-certain        |     12 |   0 |    0 |    184 files changed, 2098 insertions(+), 1397 deletions(-) |
| nibabel            | fix-likely         |     13 |   1 |    0 |    195 files changed, 2972 insertions(+), 2189 deletions(-) |
| nibabel            | fix-unsafe         |     13 |   1 |    0 |    200 files changed, 3328 insertions(+), 2471 deletions(-) |
| nibabel            | infer-basedpyright |     15 |   3 |    0 |    203 files changed, 3990 insertions(+), 3015 deletions(-) |
| nibabel            | infer-pyrefly      |     16 |   4 |    0 |    204 files changed, 4679 insertions(+), 3495 deletions(-) |
| nibabel            | infer-trace        |     14 |   2 |    0 |    200 files changed, 3423 insertions(+), 2536 deletions(-) |
| nibabel            | infer-ty           |     14 |   2 |    0 |    201 files changed, 3922 insertions(+), 2944 deletions(-) |
| nibabel            | infer-union        |     18 |   6 |    0 |    205 files changed, 4952 insertions(+), 3710 deletions(-) |
| narwhals           | released           |     19 |     |      |                                                             |
| narwhals           | fix-certain        |     20 |   1 |    0 |     100 files changed, 1132 insertions(+), 929 deletions(-) |
| narwhals           | fix-likely         |     20 |   1 |    0 |    100 files changed, 1222 insertions(+), 1007 deletions(-) |
| narwhals           | fix-unsafe         |     21 |   2 |    0 |    101 files changed, 1277 insertions(+), 1045 deletions(-) |
| narwhals           | infer-basedpyright |     22 |   3 |    0 |    101 files changed, 1897 insertions(+), 1558 deletions(-) |
| narwhals           | infer-pyrefly      |     34 |  15 |    0 |    102 files changed, 1868 insertions(+), 1490 deletions(-) |
| narwhals           | infer-trace        |     21 |   2 |    0 |    101 files changed, 1277 insertions(+), 1045 deletions(-) |
| narwhals           | infer-ty           |     26 |   7 |    0 |    102 files changed, 1811 insertions(+), 1460 deletions(-) |
| narwhals           | infer-union        |     31 |  12 |    0 |    102 files changed, 2012 insertions(+), 1613 deletions(-) |
| litestar           | released           |     86 |     |      |                                                             |
| litestar           | fix-certain        |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | fix-likely         |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | fix-unsafe         |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | infer-basedpyright |     88 |   2 |    0 |     178 files changed, 1149 insertions(+), 830 deletions(-) |
| litestar           | infer-pyrefly      |     93 |   7 |    0 |     178 files changed, 1226 insertions(+), 846 deletions(-) |
| litestar           | infer-trace        |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | infer-ty           |     91 |   5 |    0 |     179 files changed, 1162 insertions(+), 829 deletions(-) |
| litestar           | infer-union        |     90 |   4 |    0 |     178 files changed, 1241 insertions(+), 860 deletions(-) |
| optuna             | released           |     52 |     |      |                                                             |
| optuna             | fix-certain        |     52 |   0 |    0 |    144 files changed, 1921 insertions(+), 1355 deletions(-) |
| optuna             | fix-likely         |     52 |   0 |    0 |    144 files changed, 1921 insertions(+), 1355 deletions(-) |
| optuna             | fix-unsafe         |     53 |   1 |    0 |    144 files changed, 2042 insertions(+), 1449 deletions(-) |
| optuna             | infer-basedpyright |     53 |   1 |    0 |    164 files changed, 2435 insertions(+), 1772 deletions(-) |
| optuna             | infer-pyrefly      |     57 |   5 |    0 |    164 files changed, 2686 insertions(+), 1959 deletions(-) |
| optuna             | infer-trace        |     53 |   1 |    0 |    144 files changed, 2042 insertions(+), 1449 deletions(-) |
| optuna             | infer-ty           |     55 |   3 |    0 |    162 files changed, 2438 insertions(+), 1766 deletions(-) |
| optuna             | infer-union        |     57 |   5 |    0 |    164 files changed, 2752 insertions(+), 2001 deletions(-) |
| mypy               | released           |      0 |     |      |                                                             |
| mypy               | fix-certain        |      0 |   0 |    0 |    161 files changed, 6043 insertions(+), 3687 deletions(-) |
| mypy               | fix-likely         |     14 |  14 |    0 |    167 files changed, 7360 insertions(+), 4853 deletions(-) |
| mypy               | fix-unsafe         |     14 |  14 |    0 |    168 files changed, 7810 insertions(+), 5196 deletions(-) |
| mypy               | infer-basedpyright |     16 |  16 |    0 |    170 files changed, 9543 insertions(+), 6745 deletions(-) |
| mypy               | infer-pyrefly      |     16 |  16 |    0 |   170 files changed, 10084 insertions(+), 6900 deletions(-) |
| mypy               | infer-trace        |     14 |  14 |    0 |    168 files changed, 7810 insertions(+), 5196 deletions(-) |
| mypy               | infer-ty           |     18 |  18 |    0 |    170 files changed, 9853 insertions(+), 6918 deletions(-) |
| mypy               | infer-union        |     19 |  19 |    0 |   170 files changed, 10175 insertions(+), 6960 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus             | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| ------------------ | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| standard library   | check                    |    88.7 |       163.9 |  1.8 |    2.76 |          3 |     4.64 | False |
| standard library   | fix-certain              |   201.7 |       419.4 |  2.1 |    3.33 |          3 |     6.34 | False |
| standard library   | fix-likely               |   256.7 |       537.9 |  2.1 |    4.29 |          3 |     8.74 | False |
| standard library   | fix-unsafe               |   180.4 |       493.1 |  2.7 |    4.26 |          3 |     8.65 | False |
| standard library   | infer-basedpyright       |   843.1 |      1354.5 |  1.6 |   11.76 |          2 |     9.39 | False |
| standard library   | infer-ty                 |   332.0 |       816.3 |  2.5 |    9.67 |          1 |      3.0 | False |
| standard library   | infer-pyrefly            |   335.9 |       971.3 |  2.9 |    9.29 |          2 |     7.75 | False |
| standard library   | census                   |    27.6 |        27.0 |  1.0 |    0.53 |          3 |     4.64 | False |
| standard library   | coverage                 |    11.6 |        41.5 |  3.6 |    1.48 |          4 |     1.86 | False |
| standard library   | timing                   |   277.3 |       319.0 |  1.2 |     2.7 |          2 |     4.61 | False |
| django             | check                    |    10.2 |        25.7 |  2.5 |    1.02 |          3 |     1.36 | False |
| django             | fix-certain              |    28.1 |        69.5 |  2.5 |    1.17 |          3 |     1.75 | False |
| django             | fix-likely               |    44.2 |        97.9 |  2.2 |    1.38 |          3 |     2.21 | False |
| django             | fix-unsafe               |    70.1 |       104.5 |  1.5 |    1.36 |          2 |     2.24 | False |
| django             | infer-basedpyright       |   119.3 |       361.1 |  3.0 |    6.03 |          2 |     5.47 | False |
| django             | infer-ty                 |    97.0 |       168.8 |  1.7 |    2.69 |          1 |     2.01 | False |
| django             | infer-pyrefly            |   100.4 |       172.3 |  1.7 |    2.89 |          1 |     2.18 | False |
| django             | census                   |     3.4 |         3.1 |  0.9 |     0.1 |          3 |     1.36 | False |
| django             | coverage                 |     2.2 |         6.0 |  2.7 |    0.36 |          3 |     0.45 | False |
| django             | timing                   |    36.9 |        54.1 |  1.5 |    1.02 |          2 |     1.36 | False |
| django             | traced                   |    88.7 |       569.2 |  6.4 |    7.42 |          9 |     9.25 | False |
| django             | tests-released           |    61.7 |       405.1 |  6.6 |    4.03 |          8 |     4.97 | False |
| django             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          8 |     4.19 | False |
| django             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     4.48 | False |
| django             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     7.23 | False |
| django             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.23 | False |
| django             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.95 | False |
| django             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     4.47 | False |
| django             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     8.71 | False |
| django             | infer-union              |   106.7 |       381.8 |  3.6 |    5.26 |          4 |     7.04 | False |
| django             | tests-infer-union        |    57.9 |       421.3 |  7.3 |    4.86 |          8 |     6.63 | False |
| django             | tests                    |     2.6 |         2.3 |  0.9 |    0.17 |          8 |     4.53 | False |
| sqlalchemy         | check                    |     6.8 |         0.3 |  0.0 |    0.06 |          2 |     1.11 | False |
| sqlalchemy         | fix-certain              |    45.3 |        71.9 |  1.6 |    0.97 |          2 |     1.27 | False |
| sqlalchemy         | fix-likely               |    64.0 |        97.0 |  1.5 |     1.2 |          2 |     1.67 | False |
| sqlalchemy         | fix-unsafe               |    55.4 |        90.6 |  1.6 |    1.19 |          2 |     1.55 | False |
| sqlalchemy         | infer-basedpyright       |   196.4 |       299.0 |  1.5 |    4.49 |          1 |     0.85 | False |
| sqlalchemy         | infer-ty                 |   105.7 |       160.7 |  1.5 |    3.12 |          1 |     0.86 | False |
| sqlalchemy         | infer-pyrefly            |    89.7 |       141.5 |  1.6 |    3.16 |          2 |      1.7 | False |
| sqlalchemy         | census                   |    12.8 |        24.3 |  1.9 |    0.86 |          2 |     1.11 | False |
| sqlalchemy         | coverage                 |     2.0 |         5.4 |  2.7 |    0.41 |          3 |     0.51 | False |
| sqlalchemy         | timing                   |    33.6 |        46.1 |  1.4 |    0.87 |          2 |     1.12 | False |
| sqlalchemy         | traced                   |   157.1 |      1217.0 |  7.7 |    6.44 |          8 |     8.52 | False |
| sqlalchemy         | tests-released           |   117.7 |       860.8 |  7.3 |    4.55 |          8 |     5.98 | False |
| sqlalchemy         | tests-fix-certain        |     0.2 |         0.2 |  1.0 |    0.03 |          7 |     8.11 | False |
| sqlalchemy         | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     6.99 | False |
| sqlalchemy         | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.27 | False |
| sqlalchemy         | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.87 | False |
| sqlalchemy         | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.45 | False |
| sqlalchemy         | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.14 | False |
| sqlalchemy         | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.38 | False |
| sqlalchemy         | infer-union              |   100.5 |       286.0 |  2.8 |     5.9 |          4 |     7.56 | False |
| sqlalchemy         | tests-infer-union        |   116.3 |       888.7 |  7.6 |    4.83 |          9 |      6.1 | False |
| sqlalchemy         | tests                    |     3.0 |         2.6 |  0.9 |    0.17 |          2 |     0.21 | False |
| sqlalchemy         | types-released           |    12.2 |         7.1 |  0.6 |    0.35 |          1 |     0.42 | False |
| sqlalchemy         | types-fix-certain        |     3.6 |         3.5 |  1.0 |    0.33 |          1 |     0.41 | False |
| sqlalchemy         | types-fix-likely         |     3.8 |         3.7 |  1.0 |    0.32 |          1 |     0.39 | False |
| sqlalchemy         | types-fix-unsafe         |     3.8 |         3.8 |  1.0 |    0.31 |          1 |     0.39 | False |
| sqlalchemy         | types-infer-basedpyright |     8.0 |         7.2 |  0.9 |    0.33 |          1 |      0.4 | False |
| sqlalchemy         | types-infer-ty           |     7.2 |         6.5 |  0.9 |    0.31 |          1 |     0.39 | False |
| sqlalchemy         | types-infer-pyrefly      |     9.0 |         7.2 |  0.8 |    0.31 |          1 |     0.41 | False |
| sqlalchemy         | types-infer-trace        |     4.2 |         4.2 |  1.0 |    0.32 |          1 |      0.4 | False |
| sqlalchemy         | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pydantic           | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.4 | False |
| pydantic           | fix-certain              |     5.0 |        12.7 |  2.5 |    0.43 |          3 |     0.54 | False |
| pydantic           | fix-likely               |     6.6 |        17.0 |  2.6 |    0.49 |          3 |     0.64 | False |
| pydantic           | fix-unsafe               |     7.0 |        16.8 |  2.4 |    0.45 |          2 |     0.57 | False |
| pydantic           | infer-basedpyright       |    55.1 |       107.2 |  1.9 |    2.88 |          1 |     0.32 | False |
| pydantic           | infer-ty                 |    22.3 |        36.8 |  1.7 |    1.13 |          1 |     0.19 | False |
| pydantic           | infer-pyrefly            |    26.1 |        47.0 |  1.8 |    1.35 |          1 |     0.32 | False |
| pydantic           | census                   |     3.0 |         5.6 |  1.9 |    0.32 |          2 |      0.4 | False |
| pydantic           | coverage                 |     1.0 |         2.1 |  2.1 |    0.23 |          2 |     0.29 | False |
| pydantic           | timing                   |     5.4 |         8.4 |  1.6 |    0.32 |          2 |      0.4 | False |
| pydantic           | traced                   |    82.0 |        70.9 |  0.9 |    0.52 |          1 |      0.7 | False |
| pydantic           | tests-released           |    93.4 |        45.8 |  0.5 |    0.36 |          1 |     0.45 | False |
| pydantic           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.35 | False |
| pydantic           | infer-union              |    38.1 |        90.1 |  2.4 |    2.35 |          2 |     0.59 | False |
| pydantic           | tests-infer-union        |    65.1 |        43.7 |  0.7 |    0.28 |          1 |     0.41 | False |
| pydantic           | tests                    |     3.6 |         3.3 |  0.9 |    0.17 |          1 |     0.21 | False |
| pydantic           | types-released           |     9.8 |        14.7 |  1.5 |    0.53 |          2 |     0.66 | False |
| pydantic           | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.67 | False |
| pydantic           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.67 | False |
| pydantic           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.67 | False |
| pydantic           | types-infer-basedpyright |    11.0 |        16.1 |  1.5 |    0.54 |          2 |     0.67 | False |
| pydantic           | types-infer-ty           |    10.4 |        15.4 |  1.5 |    0.54 |          2 |     0.67 | False |
| pydantic           | types-infer-pyrefly      |     9.8 |        14.9 |  1.5 |    0.53 |          2 |     0.69 | False |
| pydantic           | types-infer-trace        |    11.8 |        16.9 |  1.4 |    0.55 |          2 |     0.69 | False |
| pydantic           | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pandas             | check                    |    55.1 |       171.2 |  3.1 |    3.04 |          3 |     4.74 | False |
| pandas             | fix-certain              |   124.7 |       392.6 |  3.1 |    3.22 |          4 |      5.6 | False |
| pandas             | fix-likely               |   206.7 |       681.1 |  3.3 |    4.19 |          4 |     8.86 | False |
| pandas             | fix-unsafe               |   294.6 |       845.7 |  2.9 |    4.24 |          3 |     8.75 | False |
| pandas             | infer-basedpyright       |  1147.1 |      2187.4 |  1.9 |   10.37 |          3 |     9.21 | False |
| pandas             | infer-ty                 |   571.9 |      1707.2 |  3.0 |    8.21 |          1 |     3.02 | False |
| pandas             | infer-pyrefly            |   421.5 |      1161.6 |  2.8 |    9.38 |          3 |    11.54 | False |
| pandas             | census                   |    14.6 |        14.4 |  1.0 |    0.39 |          3 |     4.74 | False |
| pandas             | coverage                 |     5.4 |        19.0 |  3.5 |    0.86 |          4 |     1.07 | False |
| pandas             | timing                   |   320.3 |       404.6 |  1.3 |    3.02 |          2 |     4.74 | False |
| pandas             | traced                   |   357.6 |      1693.8 |  4.7 |   16.34 |          7 |    20.44 | False |
| pandas             | tests-released           |   118.7 |       826.9 |  7.0 |   14.62 |          9 |     18.4 | False |
| pandas             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    20.12 | False |
| pandas             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |    20.08 | False |
| pandas             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |    19.95 | False |
| pandas             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    18.36 | False |
| pandas             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    18.36 | False |
| pandas             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    18.36 | False |
| pandas             | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |    16.71 | False |
| pandas             | infer-union              |   622.3 |      2165.0 |  3.5 |   10.01 |          4 |    15.59 | False |
| pandas             | tests-infer-union        |   109.9 |       798.4 |  7.3 |   14.54 |          8 |    18.36 | False |
| pandas             | tests                    |     3.4 |         3.2 |  0.9 |    0.17 |          2 |     0.21 | False |
| pandas             | types-released           |    89.5 |       114.0 |  1.3 |    2.21 |          2 |     2.84 | False |
| pandas             | types-fix-certain        |    53.9 |        88.0 |  1.6 |    2.25 |          2 |     2.82 | False |
| pandas             | types-fix-likely         |    58.3 |        93.5 |  1.6 |    2.34 |          2 |     2.85 | False |
| pandas             | types-fix-unsafe         |    50.2 |        77.1 |  1.5 |    2.32 |          2 |     2.95 | False |
| pandas             | types-infer-basedpyright |    53.9 |        88.6 |  1.6 |    2.18 |          2 |     2.92 | False |
| pandas             | types-infer-ty           |    49.7 |        80.5 |  1.6 |    2.34 |          2 |     2.85 | False |
| pandas             | types-infer-pyrefly      |    55.3 |        86.7 |  1.6 |    2.21 |          2 |     2.74 | False |
| pandas             | types-infer-trace        |    54.0 |        89.9 |  1.7 |    2.24 |          2 |     2.92 | False |
| pandas             | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| twisted            | check                    |     8.2 |        20.2 |  2.5 |    0.76 |          3 |     1.05 | False |
| twisted            | fix-certain              |    18.5 |        51.5 |  2.8 |    0.89 |          3 |     1.21 | False |
| twisted            | fix-likely               |    28.4 |        71.0 |  2.5 |    1.06 |          3 |     1.62 | False |
| twisted            | fix-unsafe               |    23.3 |        65.9 |  2.8 |    1.05 |          3 |     1.55 | False |
| twisted            | infer-basedpyright       |   111.4 |       256.5 |  2.3 |    4.99 |          2 |     1.25 | False |
| twisted            | infer-ty                 |    60.0 |       118.7 |  2.0 |    2.73 |          1 |     0.85 | False |
| twisted            | infer-pyrefly            |    57.4 |       137.1 |  2.4 |    2.54 |          1 |     0.57 | False |
| twisted            | census                   |     3.8 |         3.5 |  0.9 |    0.12 |          3 |     1.05 | False |
| twisted            | coverage                 |     2.2 |         6.3 |  2.9 |    0.39 |          3 |     0.49 | False |
| twisted            | timing                   |    35.8 |        42.5 |  1.2 |    0.75 |          1 |     1.04 | False |
| pip                | check                    |     6.2 |        14.4 |  2.3 |    0.65 |          3 |     0.82 | False |
| pip                | fix-certain              |    15.6 |        37.6 |  2.4 |    0.74 |          3 |     1.01 | False |
| pip                | fix-likely               |    16.9 |        45.6 |  2.7 |    0.86 |          3 |     1.26 | False |
| pip                | fix-unsafe               |    17.8 |        43.9 |  2.5 |    0.86 |          3 |      1.2 | False |
| pip                | infer-basedpyright       |   102.0 |       216.6 |  2.1 |    3.72 |          1 |     0.67 | False |
| pip                | infer-ty                 |    36.3 |        87.6 |  2.4 |    2.19 |          1 |     0.65 | False |
| pip                | infer-pyrefly            |    43.8 |        81.2 |  1.9 |    1.87 |          1 |     0.66 | False |
| pip                | census                   |     2.2 |         2.0 |  0.9 |     0.1 |          3 |     0.82 | False |
| pip                | coverage                 |     1.6 |         3.9 |  2.4 |    0.34 |          3 |     0.44 | False |
| pip                | timing                   |    29.1 |        29.9 |  1.0 |    0.63 |          1 |     0.81 | False |
| structlog          | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.21 | False |
| structlog          | fix-certain              |     1.6 |         2.8 |  1.7 |    0.26 |          2 |     0.34 | False |
| structlog          | fix-likely               |     1.8 |         3.1 |  1.7 |    0.27 |          2 |     0.32 | False |
| structlog          | fix-unsafe               |     2.4 |         3.4 |  1.4 |    0.27 |          2 |     0.32 | False |
| structlog          | infer-basedpyright       |     7.4 |         8.9 |  1.2 |    0.55 |          1 |     0.15 | False |
| structlog          | infer-ty                 |     3.4 |         4.6 |  1.4 |    0.27 |          1 |     0.17 | False |
| structlog          | infer-pyrefly            |     3.4 |         4.5 |  1.3 |    0.29 |          1 |     0.17 | False |
| structlog          | census                   |     1.0 |         1.1 |  1.1 |    0.18 |          2 |     0.21 | False |
| structlog          | coverage                 |     1.0 |         0.9 |  0.9 |    0.16 |          1 |      0.2 | False |
| structlog          | timing                   |     1.2 |         1.4 |  1.2 |    0.18 |          2 |     0.22 | False |
| structlog          | traced                   |     5.4 |         6.2 |  1.1 |    0.27 |          1 |     0.34 | False |
| structlog          | tests-released           |     2.4 |         2.0 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog          | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.09 | False |
| structlog          | infer-union              |     5.0 |         7.7 |  1.5 |     0.5 |          1 |     0.14 | False |
| structlog          | tests-infer-union        |     1.6 |         1.4 |  0.9 |    0.07 |          1 |      0.1 | False |
| structlog          | tests                    |     3.6 |         3.5 |  1.0 |    0.17 |          1 |     0.21 | False |
| structlog          | types-released           |     1.5 |         0.5 |  0.3 |    0.08 |          1 |      0.1 | False |
| structlog          | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types-infer-basedpyright |     1.2 |         0.5 |  0.4 |    0.08 |          1 |      0.1 | False |
| structlog          | types-infer-ty           |     0.6 |         0.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog          | types-infer-pyrefly      |     0.8 |         0.5 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog          | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog          | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| attrs              | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| attrs              | fix-certain              |     1.8 |         2.5 |  1.4 |    0.28 |          2 |     0.34 | False |
| attrs              | fix-likely               |     2.2 |         3.0 |  1.4 |    0.28 |          2 |     0.35 | False |
| attrs              | fix-unsafe               |     2.4 |         2.9 |  1.2 |    0.27 |          2 |     0.35 | False |
| attrs              | infer-basedpyright       |     8.2 |         9.8 |  1.2 |    0.61 |          1 |     0.15 | False |
| attrs              | infer-ty                 |     3.8 |         4.4 |  1.2 |    0.28 |          1 |     0.17 | False |
| attrs              | infer-pyrefly            |    13.2 |         5.4 |  0.4 |     0.3 |          1 |     0.27 | False |
| attrs              | census                   |     2.0 |         1.4 |  0.7 |    0.17 |          1 |     0.21 | False |
| attrs              | coverage                 |     1.0 |         0.8 |  0.8 |    0.16 |          1 |      0.2 | False |
| attrs              | timing                   |     2.4 |         1.8 |  0.8 |    0.17 |          1 |     0.21 | False |
| attrs              | traced                   |     5.4 |        22.3 |  4.1 |    0.75 |          5 |     0.95 | False |
| attrs              | tests-released           |     3.0 |        14.7 |  4.9 |     0.6 |          6 |     0.75 | False |
| attrs              | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     0.76 | False |
| attrs              | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     0.76 | False |
| attrs              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     0.76 | False |
| attrs              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     0.74 | False |
| attrs              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| attrs              | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     0.75 | False |
| attrs              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     0.76 | False |
| attrs              | infer-union              |     6.4 |         9.8 |  1.5 |    0.51 |          2 |     0.27 | False |
| attrs              | tests-infer-union        |     4.6 |        15.3 |  3.3 |    0.58 |          6 |     0.75 | False |
| attrs              | tests                    |     3.4 |         3.3 |  1.0 |    0.17 |          2 |     0.21 | False |
| click              | check                    |     1.0 |         0.2 |  0.2 |    0.03 |          2 |     0.22 | False |
| click              | fix-certain              |     2.2 |         4.3 |  2.0 |    0.31 |          2 |     0.39 | False |
| click              | fix-likely               |     2.6 |         4.9 |  1.9 |    0.31 |          2 |      0.4 | False |
| click              | fix-unsafe               |     2.4 |         4.3 |  1.8 |    0.32 |          2 |      0.4 | False |
| click              | infer-basedpyright       |    11.8 |        15.8 |  1.3 |     0.7 |          1 |     0.15 | False |
| click              | infer-ty                 |     5.2 |         7.1 |  1.4 |    0.33 |          1 |     0.18 | False |
| click              | infer-pyrefly            |     5.1 |         6.7 |  1.3 |    0.35 |          1 |     0.21 | False |
| click              | census                   |     1.2 |         1.4 |  1.2 |    0.19 |          2 |     0.22 | False |
| click              | coverage                 |     0.8 |         0.9 |  1.1 |    0.17 |          2 |     0.21 | False |
| click              | timing                   |     1.6 |         2.0 |  1.2 |    0.19 |          2 |     0.22 | False |
| click              | traced                   |     8.4 |        10.5 |  1.2 |    0.32 |          1 |     0.41 | False |
| click              | tests-released           |     6.0 |         5.7 |  1.0 |    0.17 |          1 |     0.21 | False |
| click              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| click              | infer-union              |     6.8 |        11.2 |  1.6 |     0.6 |          1 |     0.15 | False |
| click              | tests-infer-union        |     5.2 |         5.1 |  1.0 |    0.17 |          1 |     0.21 | False |
| click              | tests                    |     3.6 |         3.3 |  0.9 |    0.17 |          1 |     0.21 | False |
| click              | types-released           |     1.2 |         0.7 |  0.6 |    0.13 |          1 |     0.16 | False |
| click              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| click              | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.16 | False |
| click              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click              | types-infer-basedpyright |     0.8 |         0.6 |  0.7 |     0.1 |          1 |     0.12 | False |
| click              | types-infer-ty           |     1.0 |         0.6 |  0.6 |     0.1 |          1 |     0.12 | False |
| click              | types-infer-pyrefly      |     0.8 |         0.6 |  0.7 |     0.1 |          1 |     0.12 | False |
| click              | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| hypercorn          | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.24 | False |
| hypercorn          | fix-certain              |     2.0 |         3.5 |  1.8 |    0.27 |          2 |     0.34 | False |
| hypercorn          | fix-likely               |     1.6 |         3.3 |  2.1 |    0.27 |          2 |     0.34 | False |
| hypercorn          | fix-unsafe               |     1.8 |         3.8 |  2.1 |    0.27 |          2 |     0.32 | False |
| hypercorn          | infer-basedpyright       |     8.8 |        15.9 |  1.8 |    0.97 |          1 |     0.14 | False |
| hypercorn          | infer-ty                 |     3.8 |         6.4 |  1.7 |    0.39 |          1 |     0.17 | False |
| hypercorn          | infer-pyrefly            |     4.0 |         6.6 |  1.6 |    0.44 |          1 |     0.17 | False |
| hypercorn          | census                   |     2.2 |         2.1 |  1.0 |    0.21 |          1 |     0.24 | False |
| hypercorn          | coverage                 |     1.0 |         0.9 |  0.9 |    0.16 |          1 |      0.2 | False |
| hypercorn          | timing                   |     1.4 |         1.7 |  1.2 |    0.19 |          2 |     0.24 | False |
| hypercorn          | traced                   |    11.2 |         6.4 |  0.6 |    0.28 |          1 |     0.35 | False |
| hypercorn          | tests-released           |    11.7 |         1.8 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn          | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.11 | False |
| hypercorn          | infer-union              |     5.4 |        13.5 |  2.5 |    0.92 |          1 |     0.15 | False |
| hypercorn          | tests-infer-union        |     7.2 |         1.4 |  0.2 |    0.09 |          1 |     0.12 | False |
| hypercorn          | tests                    |     3.4 |         3.3 |  1.0 |    0.17 |          1 |     0.21 | False |
| hypercorn          | types-released           |     2.8 |         1.2 |  0.4 |    0.12 |          1 |     0.15 | False |
| hypercorn          | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn          | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn          | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn          | types-infer-basedpyright |     1.4 |         1.0 |  0.7 |    0.11 |          1 |     0.14 | False |
| hypercorn          | types-infer-ty           |     0.6 |         0.4 |  0.7 |    0.09 |          1 |     0.11 | False |
| hypercorn          | types-infer-pyrefly      |     1.2 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| hypercorn          | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn          | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| starlette          | check                    |     1.2 |         1.6 |  1.3 |     0.2 |          2 |     0.25 | False |
| starlette          | fix-certain              |     1.8 |         3.6 |  2.0 |    0.28 |          3 |     0.35 | False |
| starlette          | fix-likely               |     2.2 |         4.7 |  2.1 |    0.28 |          2 |     0.35 | False |
| starlette          | fix-unsafe               |     2.2 |         4.3 |  2.0 |    0.28 |          2 |     0.39 | False |
| starlette          | infer-basedpyright       |    13.0 |        20.8 |  1.6 |    1.08 |          1 |     0.15 | False |
| starlette          | infer-ty                 |     5.4 |         7.9 |  1.5 |     0.4 |          1 |     0.17 | False |
| starlette          | infer-pyrefly            |     4.9 |         7.5 |  1.5 |    0.44 |          1 |     0.17 | False |
| starlette          | census                   |     1.0 |         0.4 |  0.4 |    0.04 |          2 |     0.25 | False |
| starlette          | coverage                 |     1.2 |         1.1 |  0.9 |    0.16 |          1 |      0.2 | False |
| starlette          | timing                   |     1.6 |         2.1 |  1.3 |     0.2 |          2 |     0.25 | False |
| starlette          | traced                   |    10.6 |        11.2 |  1.1 |    0.31 |          1 |     0.37 | False |
| starlette          | tests-released           |    14.3 |         7.3 |  0.5 |    0.23 |          1 |     0.29 | False |
| starlette          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette          | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.27 | False |
| starlette          | infer-union              |     8.8 |        16.6 |  1.9 |     0.9 |          1 |     0.16 | False |
| starlette          | tests-infer-union        |     7.0 |         5.3 |  0.8 |    0.22 |          1 |     0.29 | False |
| starlette          | tests                    |     3.8 |         3.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| starlette          | types-released           |     2.8 |         1.8 |  0.6 |    0.15 |          1 |     0.19 | False |
| starlette          | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| starlette          | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.16 | False |
| starlette          | types-fix-unsafe         |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.16 | False |
| starlette          | types-infer-basedpyright |     2.4 |         1.6 |  0.7 |    0.13 |          1 |     0.12 | False |
| starlette          | types-infer-ty           |     2.0 |         1.6 |  0.8 |    0.13 |          1 |     0.12 | False |
| starlette          | types-infer-pyrefly      |     2.0 |         1.4 |  0.7 |    0.13 |          1 |     0.16 | False |
| starlette          | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| starlette          | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| werkzeug           | check                    |     1.0 |         2.0 |  2.0 |    0.22 |          2 |     0.27 | False |
| werkzeug           | fix-certain              |     2.4 |         5.6 |  2.3 |    0.32 |          3 |      0.4 | False |
| werkzeug           | fix-likely               |     3.2 |         7.9 |  2.5 |    0.32 |          3 |      0.4 | False |
| werkzeug           | fix-unsafe               |     2.8 |         7.1 |  2.5 |    0.32 |          3 |      0.4 | False |
| werkzeug           | infer-basedpyright       |    12.3 |        26.8 |  2.2 |    1.16 |          1 |     0.17 | False |
| werkzeug           | infer-ty                 |     7.4 |        13.8 |  1.9 |    0.49 |          1 |     0.21 | False |
| werkzeug           | infer-pyrefly            |     7.5 |        12.6 |  1.7 |    0.54 |          1 |     0.21 | False |
| werkzeug           | census                   |     0.6 |         0.5 |  0.8 |    0.04 |          2 |     0.27 | False |
| werkzeug           | coverage                 |     1.2 |         1.5 |  1.2 |    0.18 |          1 |     0.22 | False |
| werkzeug           | timing                   |     3.0 |         4.1 |  1.4 |    0.22 |          2 |     0.27 | False |
| werkzeug           | traced                   |    12.0 |        15.3 |  1.3 |    0.33 |          1 |     0.42 | False |
| werkzeug           | tests-released           |    17.8 |         8.1 |  0.5 |    0.17 |          1 |     0.22 | False |
| werkzeug           | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| werkzeug           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug           | infer-union              |    12.2 |        25.4 |  2.1 |    1.16 |          1 |     0.17 | False |
| werkzeug           | tests-infer-union        |     8.6 |         6.7 |  0.8 |    0.16 |          1 |     0.21 | False |
| werkzeug           | tests                    |     3.6 |         3.3 |  0.9 |    0.17 |          1 |     0.21 | False |
| werkzeug           | types-released           |     2.2 |         1.2 |  0.5 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types-infer-basedpyright |     1.4 |         0.9 |  0.6 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-infer-ty           |     1.4 |         1.1 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-infer-pyrefly      |     1.4 |         1.1 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug           | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug           | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| mkdocs             | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.36 | False |
| mkdocs             | fix-certain              |     3.4 |         7.5 |  2.2 |    0.36 |          3 |      0.5 | False |
| mkdocs             | fix-likely               |     4.6 |        10.0 |  2.2 |    0.36 |          3 |     0.44 | False |
| mkdocs             | fix-unsafe               |     5.4 |         9.8 |  1.8 |    0.36 |          2 |     0.45 | False |
| mkdocs             | infer-basedpyright       |    25.5 |        38.1 |  1.5 |    1.46 |          1 |     0.22 | False |
| mkdocs             | infer-ty                 |    12.1 |        16.5 |  1.4 |    0.63 |          1 |     0.22 | False |
| mkdocs             | infer-pyrefly            |    13.1 |        16.2 |  1.2 |    0.65 |          1 |     0.22 | False |
| mkdocs             | census                   |     1.8 |         2.8 |  1.6 |    0.29 |          2 |     0.36 | False |
| mkdocs             | coverage                 |     0.8 |         1.4 |  1.7 |     0.2 |          2 |     0.25 | False |
| mkdocs             | timing                   |     3.4 |         4.7 |  1.4 |    0.29 |          2 |     0.36 | False |
| mkdocs             | traced                   |    16.0 |        13.5 |  0.8 |    0.36 |          1 |     0.49 | False |
| mkdocs             | tests-released           |    13.8 |         2.8 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs             | infer-union              |    15.2 |        31.1 |  2.0 |    1.22 |          1 |     0.22 | False |
| mkdocs             | tests-infer-union        |    10.0 |         2.3 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs             | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          1 |     0.21 | False |
| httpx              | check                    |     1.6 |         1.8 |  1.1 |     0.2 |          1 |     0.24 | False |
| httpx              | fix-certain              |     1.8 |         3.3 |  1.8 |    0.28 |          2 |     0.34 | False |
| httpx              | fix-likely               |     2.4 |         4.8 |  2.0 |    0.28 |          2 |     0.34 | False |
| httpx              | fix-unsafe               |     3.9 |         4.9 |  1.3 |    0.27 |          2 |     0.34 | False |
| httpx              | infer-basedpyright       |    14.2 |        13.5 |  1.0 |    0.71 |          1 |     0.16 | False |
| httpx              | infer-ty                 |     9.6 |         8.5 |  0.9 |    0.43 |          1 |     0.17 | False |
| httpx              | infer-pyrefly            |     5.3 |         6.7 |  1.3 |    0.39 |          1 |     0.17 | False |
| httpx              | census                   |     0.6 |         0.4 |  0.7 |    0.04 |          1 |     0.24 | False |
| httpx              | coverage                 |     0.6 |         0.7 |  1.2 |    0.16 |          2 |      0.2 | False |
| httpx              | timing                   |     2.9 |         2.8 |  1.0 |     0.2 |          1 |     0.24 | False |
| httpx              | traced                   |    12.3 |        11.3 |  0.9 |    0.29 |          1 |     0.36 | False |
| httpx              | tests-released           |     9.6 |         5.7 |  0.6 |    0.23 |          1 |     0.29 | False |
| httpx              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-infer-pyrefly      |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| httpx              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| httpx              | infer-union              |    15.0 |        19.7 |  1.3 |    0.68 |          1 |     0.34 | False |
| httpx              | tests-infer-union        |     8.8 |         5.4 |  0.6 |    0.21 |          1 |     0.27 | False |
| httpx              | tests                    |     3.4 |         3.1 |  0.9 |    0.17 |          1 |     0.21 | False |
| httpx              | types-released           |    11.9 |         7.0 |  0.6 |    0.24 |          1 |     0.31 | False |
| httpx              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.31 | False |
| httpx              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.31 | False |
| httpx              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| httpx              | types-infer-basedpyright |     9.6 |         6.8 |  0.7 |     0.2 |          1 |     0.25 | False |
| httpx              | types-infer-ty           |     7.3 |         6.3 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx              | types-infer-pyrefly      |     9.2 |         6.8 |  0.7 |     0.2 |          1 |     0.25 | False |
| httpx              | types-infer-trace        |     6.6 |         5.8 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| black              | check                    |     1.0 |         1.7 |  1.7 |    0.21 |          2 |     0.26 | False |
| black              | fix-certain              |     2.0 |         4.7 |  2.4 |    0.32 |          3 |     0.41 | False |
| black              | fix-likely               |     2.8 |         6.7 |  2.4 |    0.32 |          3 |      0.4 | False |
| black              | fix-unsafe               |     2.6 |         5.7 |  2.2 |    0.32 |          3 |      0.4 | False |
| black              | infer-basedpyright       |    11.2 |        17.7 |  1.6 |    0.79 |          1 |     0.19 | False |
| black              | infer-ty                 |     6.7 |        10.2 |  1.5 |    0.43 |          1 |     0.13 | False |
| black              | infer-pyrefly            |     4.4 |         8.6 |  2.0 |    0.41 |          1 |     0.13 | False |
| black              | census                   |     0.4 |         0.3 |  0.7 |    0.05 |          2 |     0.26 | False |
| black              | coverage                 |     0.8 |         1.2 |  1.5 |    0.18 |          2 |     0.22 | False |
| black              | timing                   |     2.4 |         3.1 |  1.3 |    0.21 |          2 |     0.26 | False |
| black              | traced                   |     8.4 |        51.0 |  6.1 |    0.89 |          7 |     1.15 | False |
| black              | tests-released           |     7.4 |        44.3 |  6.0 |     0.8 |          8 |     0.99 | False |
| black              | tests-fix-certain        |     7.0 |        46.8 |  6.7 |    0.76 |          8 |     0.97 | False |
| black              | tests-fix-likely         |     6.6 |        45.1 |  6.8 |    0.77 |          8 |     0.97 | False |
| black              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     0.96 | False |
| black              | tests-infer-basedpyright |     4.4 |        30.1 |  6.8 |    0.78 |          8 |     0.91 | False |
| black              | tests-infer-ty           |     6.6 |        43.4 |  6.6 |    0.76 |          8 |     0.96 | False |
| black              | tests-infer-pyrefly      |     5.2 |        33.6 |  6.5 |    0.74 |          8 |     0.97 | False |
| black              | tests-infer-trace        |     7.2 |        45.1 |  6.3 |    0.77 |          8 |     0.97 | False |
| black              | infer-union              |     8.4 |        15.8 |  1.9 |    0.69 |          1 |     0.16 | False |
| black              | tests-infer-union        |     5.2 |        32.4 |  6.2 |    0.78 |          8 |     0.95 | False |
| black              | tests                    |     1.8 |         1.7 |  0.9 |    0.17 |          2 |     0.21 | False |
| fastapi            | check                    |     3.5 |         0.2 |  0.1 |    0.03 |          1 |     0.31 | False |
| fastapi            | fix-certain              |     3.4 |         5.4 |  1.6 |    0.33 |          2 |     0.41 | False |
| fastapi            | fix-likely               |     6.4 |         9.6 |  1.5 |    0.52 |          2 |     0.55 | False |
| fastapi            | fix-unsafe               |     5.2 |         7.7 |  1.5 |    0.37 |          2 |     0.45 | False |
| fastapi            | infer-basedpyright       |    22.3 |        28.6 |  1.3 |    1.32 |          1 |     0.22 | False |
| fastapi            | infer-ty                 |    15.3 |        13.9 |  0.9 |    0.69 |          1 |     0.22 | False |
| fastapi            | infer-pyrefly            |    12.8 |        12.7 |  1.0 |    0.68 |          1 |     0.22 | False |
| fastapi            | census                   |     4.1 |         4.2 |  1.0 |    0.33 |          1 |     0.31 | False |
| fastapi            | coverage                 |     0.6 |         0.7 |  1.2 |    0.18 |          2 |     0.22 | False |
| fastapi            | timing                   |     2.8 |         3.2 |  1.1 |    0.26 |          2 |     0.31 | False |
| fastapi            | traced                   |    16.8 |       100.0 |  6.0 |    2.37 |          8 |     2.91 | False |
| fastapi            | tests-released           |    14.6 |        92.9 |  6.4 |     2.1 |          8 |     2.65 | False |
| fastapi            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.55 | False |
| fastapi            | infer-union              |    14.0 |        23.4 |  1.7 |    1.17 |          1 |     0.23 | False |
| fastapi            | tests-infer-union        |    14.4 |        90.3 |  6.3 |    2.02 |          8 |     2.65 | False |
| fastapi            | tests                    |     3.2 |         3.1 |  1.0 |    0.17 |          2 |     0.21 | False |
| cattrs             | check                    |     1.2 |         1.4 |  1.2 |     0.2 |          2 |     0.25 | False |
| cattrs             | fix-certain              |     2.0 |         3.7 |  1.9 |    0.27 |          2 |     0.34 | False |
| cattrs             | fix-likely               |     2.4 |         4.2 |  1.8 |    0.27 |          2 |     0.34 | False |
| cattrs             | fix-unsafe               |     3.0 |         4.5 |  1.5 |    0.27 |          2 |     0.34 | False |
| cattrs             | infer-basedpyright       |    17.5 |        22.4 |  1.3 |    1.01 |          1 |     0.15 | False |
| cattrs             | infer-ty                 |     6.1 |         6.7 |  1.1 |    0.37 |          1 |     0.34 | False |
| cattrs             | infer-pyrefly            |    10.8 |         8.4 |  0.8 |    0.43 |          1 |     0.34 | False |
| cattrs             | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.25 | False |
| cattrs             | coverage                 |     0.8 |         0.8 |  1.0 |    0.16 |          2 |     0.19 | False |
| cattrs             | timing                   |     2.6 |         2.7 |  1.0 |     0.2 |          1 |     0.25 | False |
| cattrs             | traced                   |    22.0 |       124.8 |  5.7 |    1.28 |          8 |      1.7 | False |
| cattrs             | tests-released           |    23.8 |       123.5 |  5.2 |    1.01 |          7 |     1.27 | False |
| cattrs             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| cattrs             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.24 | False |
| cattrs             | infer-union              |     7.6 |        15.1 |  2.0 |    0.86 |          2 |      0.3 | False |
| cattrs             | tests-infer-union        |    17.4 |       103.5 |  5.9 |    0.98 |          8 |     1.16 | False |
| cattrs             | tests                    |     2.0 |         1.9 |  0.9 |    0.17 |          2 |     0.21 | False |
| pytest             | check                    |     2.4 |         4.1 |  1.7 |     0.3 |          2 |     0.39 | False |
| pytest             | fix-certain              |     4.8 |        10.7 |  2.2 |    0.41 |          3 |     0.51 | False |
| pytest             | fix-likely               |     6.2 |        14.1 |  2.3 |    0.43 |          3 |     0.57 | False |
| pytest             | fix-unsafe               |     7.6 |        15.0 |  2.0 |    0.41 |          3 |     0.51 | False |
| pytest             | infer-basedpyright       |    36.5 |        54.1 |  1.5 |    1.94 |          1 |     0.28 | False |
| pytest             | infer-ty                 |    10.4 |        22.8 |  2.2 |    0.78 |          1 |     0.26 | False |
| pytest             | infer-pyrefly            |    24.3 |        25.4 |  1.0 |    0.87 |          1 |     0.28 | False |
| pytest             | census                   |     0.6 |         0.5 |  0.8 |    0.05 |          2 |     0.39 | False |
| pytest             | coverage                 |     1.0 |         1.8 |  1.8 |    0.23 |          2 |     0.29 | False |
| pytest             | timing                   |     5.2 |         7.1 |  1.4 |     0.3 |          2 |     0.39 | False |
| pytest             | traced                   |    45.4 |       314.4 |  6.9 |    1.78 |          7 |     2.19 | False |
| pytest             | tests-released           |    19.0 |       137.7 |  7.2 |    1.35 |          8 |     1.72 | False |
| pytest             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.7 | False |
| pytest             | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.67 | False |
| pytest             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.7 | False |
| pytest             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.7 | False |
| pytest             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.7 | False |
| pytest             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      1.7 | False |
| pytest             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.67 | False |
| pytest             | infer-union              |    18.2 |        46.7 |  2.6 |    1.75 |          3 |     2.29 | False |
| pytest             | tests-infer-union        |    18.8 |       134.4 |  7.1 |    1.36 |          8 |      1.7 | False |
| pytest             | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          2 |     0.21 | False |
| botocore           | check                    |     2.6 |         5.8 |  2.2 |    0.33 |          3 |     0.42 | False |
| botocore           | fix-certain              |     8.8 |        16.5 |  1.9 |    0.39 |          3 |     0.54 | False |
| botocore           | fix-likely               |    10.8 |        21.2 |  2.0 |    0.43 |          3 |     0.65 | False |
| botocore           | fix-unsafe               |     8.8 |        18.0 |  2.0 |    0.45 |          2 |     0.64 | False |
| botocore           | infer-basedpyright       |    42.4 |        66.4 |  1.6 |    2.12 |          2 |     0.46 | False |
| botocore           | infer-ty                 |    24.5 |        30.3 |  1.2 |     0.8 |          1 |     0.22 | False |
| botocore           | infer-pyrefly            |    23.5 |        29.2 |  1.2 |    0.85 |          2 |     0.44 | False |
| botocore           | census                   |     0.8 |         0.7 |  0.9 |    0.05 |          3 |     0.42 | False |
| botocore           | coverage                 |     0.8 |         1.3 |  1.6 |    0.22 |          2 |     0.27 | False |
| botocore           | timing                   |     6.2 |         9.4 |  1.5 |    0.33 |          2 |     0.42 | False |
| botocore           | traced                   |    75.4 |       130.2 |  1.7 |    5.18 |          3 |     6.51 | False |
| botocore           | tests-released           |    59.3 |        98.5 |  1.7 |    4.92 |          3 |     6.26 | False |
| botocore           | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          4 |     6.02 | False |
| botocore           | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          4 |     6.02 | False |
| botocore           | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     5.97 | False |
| botocore           | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.04 |          4 |     6.06 | False |
| botocore           | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          4 |     6.04 | False |
| botocore           | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.04 |          4 |     6.02 | False |
| botocore           | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.04 |          5 |     6.05 | False |
| botocore           | infer-union              |    47.9 |        98.9 |  2.1 |    1.79 |          1 |      0.8 | False |
| botocore           | tests-infer-union        |    50.5 |        84.9 |  1.7 |    4.84 |          3 |     6.19 | False |
| botocore           | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          2 |     0.21 | False |
| uvicorn            | check                    |     2.1 |         2.0 |  1.0 |     0.2 |          1 |     0.25 | False |
| uvicorn            | fix-certain              |     2.0 |         3.8 |  1.9 |    0.28 |          2 |     0.35 | False |
| uvicorn            | fix-likely               |     2.2 |         4.7 |  2.1 |    0.28 |          3 |     0.35 | False |
| uvicorn            | fix-unsafe               |     3.0 |         5.1 |  1.7 |    0.28 |          2 |     0.35 | False |
| uvicorn            | infer-basedpyright       |    10.9 |        19.6 |  1.8 |    1.09 |          1 |     0.15 | False |
| uvicorn            | infer-ty                 |     5.2 |         8.1 |  1.6 |    0.44 |          1 |     0.17 | False |
| uvicorn            | infer-pyrefly            |     4.8 |         8.4 |  1.8 |    0.46 |          1 |     0.17 | False |
| uvicorn            | census                   |     0.6 |         0.4 |  0.7 |    0.04 |          1 |     0.25 | False |
| uvicorn            | coverage                 |     0.6 |         0.7 |  1.2 |    0.17 |          2 |      0.2 | False |
| uvicorn            | timing                   |     1.8 |         2.1 |  1.2 |     0.2 |          2 |     0.25 | False |
| uvicorn            | traced                   |    40.8 |        34.1 |  0.8 |    0.97 |          1 |     1.21 | False |
| uvicorn            | tests-released           |    30.2 |        21.1 |  0.7 |    0.82 |          1 |     1.04 | False |
| uvicorn            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-fix-unsafe         |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.04 | False |
| uvicorn            | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     1.01 | False |
| uvicorn            | infer-union              |     8.8 |        17.6 |  2.0 |    0.98 |          1 |     0.16 | False |
| uvicorn            | tests-infer-union        |    41.4 |        21.1 |  0.5 |    0.85 |          1 |     1.04 | False |
| uvicorn            | tests                    |     3.6 |         3.5 |  1.0 |    0.17 |          1 |     0.21 | False |
| uvicorn            | types-released           |     2.3 |         1.6 |  0.7 |    0.16 |          1 |      0.2 | False |
| uvicorn            | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.2 | False |
| uvicorn            | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| uvicorn            | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.15 | False |
| uvicorn            | types-infer-basedpyright |     1.4 |         1.1 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn            | types-infer-ty           |     2.0 |         1.6 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn            | types-infer-pyrefly      |     1.8 |         1.5 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn            | types-infer-trace        |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.15 | False |
| uvicorn            | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mcp                | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.36 | False |
| mcp                | fix-certain              |     3.8 |         9.1 |  2.4 |    0.35 |          3 |     0.44 | False |
| mcp                | fix-likely               |     5.4 |        12.4 |  2.3 |    0.44 |          3 |     0.56 | False |
| mcp                | fix-unsafe               |     6.4 |        12.8 |  2.0 |    0.39 |          2 |     0.49 | False |
| mcp                | infer-basedpyright       |    26.9 |        63.2 |  2.3 |    2.65 |          1 |     0.28 | False |
| mcp                | infer-ty                 |    19.1 |        26.1 |  1.4 |    1.04 |          1 |     0.28 | False |
| mcp                | infer-pyrefly            |    19.9 |        28.2 |  1.4 |    1.18 |          1 |     0.28 | False |
| mcp                | census                   |     2.4 |         4.2 |  1.8 |    0.28 |          2 |     0.36 | False |
| mcp                | coverage                 |     1.0 |         1.6 |  1.6 |     0.2 |          2 |     0.25 | False |
| mcp                | timing                   |     4.2 |         5.8 |  1.4 |    0.29 |          2 |     0.35 | False |
| mcp                | traced                   |    24.4 |        96.4 |  4.0 |    2.07 |          4 |      2.6 | False |
| mcp                | tests-released           |    14.2 |        64.6 |  4.5 |    1.83 |          5 |      2.3 | False |
| mcp                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.25 | False |
| mcp                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     2.24 | False |
| mcp                | infer-union              |    26.4 |        81.4 |  3.1 |    1.95 |          1 |     0.19 | False |
| mcp                | tests-infer-union        |    19.2 |        73.0 |  3.8 |     1.8 |          7 |     2.24 | False |
| mcp                | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          2 |     0.21 | False |
| mcp                | types-released           |    52.5 |        33.4 |  0.6 |     1.2 |          1 |     1.54 | False |
| mcp                | types-fix-certain        |    15.0 |        23.8 |  1.6 |    1.29 |          2 |     1.57 | False |
| mcp                | types-fix-likely         |    13.2 |        21.7 |  1.6 |    1.25 |          2 |     1.55 | False |
| mcp                | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |      1.6 | False |
| mcp                | types-infer-basedpyright |    15.4 |        23.7 |  1.5 |    1.27 |          2 |     1.55 | False |
| mcp                | types-infer-ty           |    13.6 |        21.4 |  1.6 |    1.26 |          2 |     1.54 | False |
| mcp                | types-infer-pyrefly      |    14.2 |        22.5 |  1.6 |    1.26 |          2 |     1.57 | False |
| mcp                | types-infer-trace        |    23.4 |        26.7 |  1.1 |     1.2 |          2 |     1.55 | False |
| mcp                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| requests           | check                    |     0.8 |         1.1 |  1.4 |    0.17 |          2 |     0.21 | False |
| requests           | fix-certain              |     1.6 |         2.9 |  1.8 |    0.26 |          2 |     0.32 | False |
| requests           | fix-likely               |     2.0 |         3.7 |  1.9 |    0.26 |          2 |     0.32 | False |
| requests           | fix-unsafe               |     2.4 |         3.7 |  1.5 |    0.26 |          2 |     0.32 | False |
| requests           | infer-basedpyright       |    13.1 |        11.4 |  0.9 |    0.59 |          1 |     0.15 | False |
| requests           | infer-ty                 |     6.4 |         5.9 |  0.9 |     0.3 |          1 |     0.18 | False |
| requests           | infer-pyrefly            |     6.7 |         5.6 |  0.8 |    0.32 |          1 |     0.16 | False |
| requests           | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.21 | False |
| requests           | coverage                 |     1.0 |         0.9 |  0.9 |    0.15 |          1 |     0.19 | False |
| requests           | timing                   |     2.3 |         2.2 |  1.0 |    0.18 |          1 |     0.21 | False |
| requests           | traced                   |    26.7 |        15.2 |  0.6 |    0.64 |          1 |      0.8 | False |
| requests           | tests-released           |    22.8 |         8.4 |  0.4 |     0.5 |          1 |     0.62 | False |
| requests           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests           | infer-union              |     7.6 |         9.7 |  1.3 |    0.55 |          1 |     0.26 | False |
| requests           | tests-infer-union        |    22.3 |         7.1 |  0.3 |    0.49 |          1 |     0.62 | False |
| requests           | tests                    |     2.6 |         2.4 |  0.9 |    0.17 |          2 |     0.21 | False |
| requests           | types-released           |     5.2 |         4.3 |  0.8 |    0.36 |          1 |     0.45 | False |
| requests           | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.45 | False |
| requests           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| requests           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.46 | False |
| requests           | types-infer-basedpyright |     2.0 |         3.0 |  1.5 |    0.36 |          2 |     0.46 | False |
| requests           | types-infer-ty           |     1.8 |         3.0 |  1.7 |    0.36 |          2 |     0.45 | False |
| requests           | types-infer-pyrefly      |     2.2 |         3.3 |  1.5 |    0.39 |          2 |     0.45 | False |
| requests           | types-infer-trace        |     2.4 |         3.5 |  1.5 |    0.36 |          2 |     0.46 | False |
| requests           | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| rich               | check                    |     0.4 |         0.1 |  0.2 |    0.04 |          2 |     0.31 | False |
| rich               | fix-certain              |     3.0 |         8.3 |  2.8 |     0.4 |          3 |      0.5 | False |
| rich               | fix-likely               |     4.6 |        12.5 |  2.7 |    0.39 |          3 |     0.47 | False |
| rich               | fix-unsafe               |     3.8 |        10.7 |  2.8 |     0.4 |          3 |     0.49 | False |
| rich               | infer-basedpyright       |    20.1 |        48.3 |  2.4 |    1.77 |          1 |     0.14 | False |
| rich               | infer-ty                 |    11.2 |        20.1 |  1.8 |    0.72 |          1 |     0.17 | False |
| rich               | infer-pyrefly            |     9.8 |        18.4 |  1.9 |    0.76 |          1 |     0.17 | False |
| rich               | census                   |     1.8 |         3.2 |  1.8 |    0.25 |          2 |     0.31 | False |
| rich               | coverage                 |     1.0 |         1.6 |  1.6 |    0.21 |          2 |     0.26 | False |
| rich               | timing                   |     3.6 |         5.3 |  1.5 |    0.25 |          2 |     0.31 | False |
| rich               | traced                   |    10.6 |        15.3 |  1.4 |    0.38 |          1 |      0.5 | False |
| rich               | tests-released           |     7.9 |         3.0 |  0.4 |    0.11 |          1 |     0.14 | False |
| rich               | tests-fix-certain        |     4.6 |         2.0 |  0.4 |     0.1 |          1 |     0.14 | False |
| rich               | tests-fix-likely         |     5.0 |         2.2 |  0.4 |     0.1 |          1 |     0.14 | False |
| rich               | tests-fix-unsafe         |     4.8 |         2.2 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-basedpyright |     5.2 |         2.4 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-ty           |     5.4 |         2.5 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-pyrefly      |     4.8 |         2.1 |  0.4 |     0.1 |          1 |     0.12 | False |
| rich               | tests-infer-trace        |     5.2 |         2.4 |  0.5 |     0.1 |          1 |     0.12 | False |
| rich               | infer-union              |    16.6 |        43.0 |  2.6 |    1.49 |          1 |     0.16 | False |
| rich               | tests-infer-union        |     5.2 |         2.4 |  0.5 |     0.1 |          1 |     0.14 | False |
| rich               | tests                    |     3.4 |         3.3 |  1.0 |    0.17 |          1 |     0.21 | False |
| rich               | types-released           |     3.9 |         2.4 |  0.6 |    0.15 |          1 |     0.19 | False |
| rich               | types-fix-certain        |     2.0 |         1.8 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-fix-likely         |     2.2 |         2.0 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich               | types-fix-unsafe         |     4.0 |         2.8 |  0.7 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-basedpyright |     2.8 |         2.2 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-ty           |     3.0 |         2.4 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-pyrefly      |     3.0 |         2.4 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich               | types-infer-trace        |     3.2 |         2.6 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| urllib3            | check                    |     1.0 |         0.1 |  0.1 |    0.03 |          2 |     0.24 | False |
| urllib3            | fix-certain              |     2.2 |         4.1 |  1.9 |    0.29 |          2 |     0.36 | False |
| urllib3            | fix-likely               |     2.4 |         5.5 |  2.3 |    0.29 |          2 |      0.4 | False |
| urllib3            | fix-unsafe               |     5.0 |         6.0 |  1.2 |    0.27 |          2 |     0.36 | False |
| urllib3            | infer-basedpyright       |    17.6 |        21.3 |  1.2 |    1.02 |          1 |     0.15 | False |
| urllib3            | infer-ty                 |     6.4 |         8.1 |  1.3 |     0.4 |          1 |     0.18 | False |
| urllib3            | infer-pyrefly            |     4.6 |         7.5 |  1.6 |    0.45 |          1 |     0.12 | False |
| urllib3            | census                   |     1.2 |         1.7 |  1.4 |     0.2 |          2 |     0.24 | False |
| urllib3            | coverage                 |     1.4 |         1.1 |  0.8 |    0.17 |          1 |     0.21 | False |
| urllib3            | timing                   |     2.0 |         2.4 |  1.2 |     0.2 |          2 |     0.25 | False |
| urllib3            | traced                   |    74.4 |        20.3 |  0.3 |    0.31 |          1 |     0.44 | False |
| urllib3            | tests-released           |    67.5 |        12.3 |  0.2 |    0.19 |          1 |     0.26 | False |
| urllib3            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.25 | False |
| urllib3            | tests-fix-likely         |    60.1 |        10.4 |  0.2 |    0.17 |          1 |     0.25 | False |
| urllib3            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3            | tests-infer-basedpyright |    63.4 |        11.2 |  0.2 |    0.17 |          1 |     0.24 | False |
| urllib3            | tests-infer-ty           |    62.9 |        10.8 |  0.2 |    0.17 |          1 |     0.24 | False |
| urllib3            | tests-infer-pyrefly      |    61.9 |        10.4 |  0.2 |    0.17 |          1 |     0.24 | False |
| urllib3            | tests-infer-trace        |    70.1 |        12.8 |  0.2 |    0.17 |          1 |     0.24 | False |
| urllib3            | infer-union              |    10.4 |        18.4 |  1.8 |    0.93 |          1 |     0.17 | False |
| urllib3            | tests-infer-union        |    70.3 |        12.8 |  0.2 |    0.17 |          1 |     0.22 | False |
| urllib3            | tests                    |     3.4 |         3.2 |  0.9 |    0.17 |          1 |     0.21 | False |
| urllib3            | types-released           |     5.1 |         2.3 |  0.5 |    0.25 |          1 |     0.31 | False |
| urllib3            | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3            | types-fix-likely         |     2.2 |         2.0 |  0.9 |    0.21 |          1 |     0.25 | False |
| urllib3            | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3            | types-infer-basedpyright |     1.6 |         0.8 |  0.5 |    0.12 |          1 |     0.15 | False |
| urllib3            | types-infer-ty           |     2.4 |         2.1 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3            | types-infer-pyrefly      |     1.6 |         1.3 |  0.8 |    0.19 |          1 |     0.24 | False |
| urllib3            | types-infer-trace        |     1.4 |         1.2 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| sqlmodel           | check                    |     1.0 |         1.2 |  1.2 |    0.23 |          2 |     0.29 | False |
| sqlmodel           | fix-certain              |     2.2 |         3.5 |  1.6 |    0.25 |          2 |     0.31 | False |
| sqlmodel           | fix-likely               |     2.4 |         4.0 |  1.7 |    0.29 |          2 |     0.36 | False |
| sqlmodel           | fix-unsafe               |     6.6 |         6.9 |  1.0 |    0.39 |          1 |     0.36 | False |
| sqlmodel           | infer-basedpyright       |    10.9 |        13.6 |  1.2 |    0.84 |          1 |     0.18 | False |
| sqlmodel           | infer-ty                 |     5.2 |         6.1 |  1.2 |    0.43 |          1 |     0.18 | False |
| sqlmodel           | infer-pyrefly            |     8.6 |         8.9 |  1.0 |     0.6 |          1 |     0.44 | False |
| sqlmodel           | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.29 | False |
| sqlmodel           | coverage                 |     1.2 |         0.8 |  0.7 |    0.15 |          1 |     0.17 | False |
| sqlmodel           | timing                   |     2.2 |         2.4 |  1.1 |    0.23 |          1 |     0.29 | False |
| sqlmodel           | traced                   |    15.9 |        14.9 |  0.9 |    0.32 |          1 |     0.41 | False |
| sqlmodel           | tests-released           |    22.8 |        10.0 |  0.4 |    0.27 |          1 |     0.34 | False |
| sqlmodel           | tests-fix-certain        |     7.2 |         7.0 |  1.0 |    0.24 |          1 |     0.29 | False |
| sqlmodel           | tests-fix-likely         |     8.0 |         7.7 |  1.0 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-ty           |     7.4 |         7.3 |  1.0 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-pyrefly      |     8.6 |         7.9 |  0.9 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | tests-infer-trace        |     8.4 |         7.6 |  0.9 |    0.24 |          1 |      0.3 | False |
| sqlmodel           | infer-union              |    18.0 |        19.5 |  1.1 |    0.81 |          1 |     0.22 | False |
| sqlmodel           | tests-infer-union        |     9.0 |         8.1 |  0.9 |    0.24 |          1 |     0.32 | False |
| sqlmodel           | tests                    |     3.4 |         3.2 |  0.9 |    0.17 |          1 |     0.21 | False |
| marshmallow        | check                    |     1.6 |         1.2 |  0.7 |    0.17 |          1 |     0.21 | False |
| marshmallow        | fix-certain              |     3.7 |         3.1 |  0.8 |    0.27 |          1 |     0.35 | False |
| marshmallow        | fix-likely               |     2.0 |         2.8 |  1.4 |    0.27 |          2 |     0.35 | False |
| marshmallow        | fix-unsafe               |    10.0 |         3.8 |  0.4 |    0.29 |          1 |     0.35 | False |
| marshmallow        | infer-basedpyright       |    24.1 |        10.5 |  0.4 |    0.53 |          1 |     0.31 | False |
| marshmallow        | infer-ty                 |     3.4 |         4.0 |  1.2 |    0.29 |          1 |     0.36 | False |
| marshmallow        | infer-pyrefly            |    12.0 |         4.9 |  0.4 |    0.29 |          1 |     0.34 | False |
| marshmallow        | census                   |     0.8 |         0.3 |  0.4 |    0.04 |          1 |     0.21 | False |
| marshmallow        | coverage                 |     1.0 |         0.9 |  0.9 |    0.16 |          1 |      0.2 | False |
| marshmallow        | timing                   |     2.6 |         1.8 |  0.7 |    0.18 |          1 |     0.21 | False |
| marshmallow        | traced                   |     5.3 |         5.5 |  1.0 |    0.29 |          1 |     0.36 | False |
| marshmallow        | tests-released           |     1.8 |         1.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| marshmallow        | tests-fix-certain        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow        | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| marshmallow        | infer-union              |    10.6 |         8.6 |  0.8 |     0.5 |          1 |     0.14 | False |
| marshmallow        | tests-infer-union        |     1.8 |         1.6 |  0.9 |    0.07 |          1 |      0.1 | False |
| marshmallow        | tests                    |     3.0 |         2.7 |  0.9 |    0.17 |          1 |     0.21 | False |
| marshmallow        | types-released           |     3.4 |         1.3 |  0.4 |    0.13 |          1 |     0.16 | False |
| marshmallow        | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow        | types-infer-basedpyright |     1.6 |         0.6 |  0.4 |    0.08 |          1 |      0.1 | False |
| marshmallow        | types-infer-ty           |     1.1 |         0.5 |  0.5 |    0.08 |          1 |     0.09 | False |
| marshmallow        | types-infer-pyrefly      |     1.2 |         0.5 |  0.4 |    0.08 |          1 |      0.1 | False |
| marshmallow        | types-infer-trace        |     1.4 |         1.1 |  0.8 |     0.1 |          1 |     0.12 | False |
| marshmallow        | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| textual            | check                    |     4.5 |         8.9 |  2.0 |    0.43 |          2 |     0.54 | False |
| textual            | fix-certain              |     6.6 |        18.5 |  2.8 |    0.55 |          3 |      0.7 | False |
| textual            | fix-likely               |     8.2 |        24.4 |  3.0 |    0.57 |          3 |     0.72 | False |
| textual            | fix-unsafe               |     7.8 |        24.1 |  3.1 |    0.54 |          3 |     0.69 | False |
| textual            | infer-basedpyright       |    47.2 |       104.6 |  2.2 |    3.21 |          1 |     0.36 | False |
| textual            | infer-ty                 |    21.3 |        53.3 |  2.5 |     1.4 |          1 |     0.37 | False |
| textual            | infer-pyrefly            |    21.3 |        48.3 |  2.3 |    1.48 |          1 |     0.37 | False |
| textual            | census                   |     2.4 |         1.8 |  0.8 |    0.07 |          2 |     0.54 | False |
| textual            | coverage                 |     1.9 |         3.5 |  1.8 |    0.26 |          2 |     0.32 | False |
| textual            | timing                   |    16.4 |        17.6 |  1.1 |    0.43 |          1 |     0.54 | False |
| pdm                | check                    |     1.6 |         0.2 |  0.1 |    0.04 |          2 |     0.61 | False |
| pdm                | fix-certain              |     7.0 |        14.1 |  2.0 |    0.52 |          2 |     0.66 | False |
| pdm                | fix-likely               |     7.2 |        16.5 |  2.3 |    0.58 |          3 |     0.72 | False |
| pdm                | fix-unsafe               |    10.7 |        18.9 |  1.8 |    0.57 |          2 |     0.71 | False |
| pdm                | infer-basedpyright       |    30.9 |        65.9 |  2.1 |     2.7 |          1 |     0.37 | False |
| pdm                | infer-ty                 |    20.7 |        30.1 |  1.5 |    1.09 |          1 |     0.37 | False |
| pdm                | infer-pyrefly            |    22.7 |        33.1 |  1.5 |    1.31 |          1 |     0.36 | False |
| pdm                | census                   |     3.2 |         5.7 |  1.8 |    0.49 |          2 |     0.61 | False |
| pdm                | coverage                 |     0.8 |         1.7 |  2.1 |     0.2 |          2 |     0.25 | False |
| pdm                | timing                   |     6.6 |         9.1 |  1.4 |    0.49 |          2 |     0.61 | False |
| pdm                | traced                   |    24.0 |       100.7 |  4.2 |    1.54 |          7 |     1.91 | False |
| pdm                | tests-released           |    11.6 |        70.7 |  6.1 |    1.21 |          7 |     1.51 | False |
| pdm                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.5 | False |
| pdm                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.51 | False |
| pdm                | infer-union              |    39.0 |        98.4 |  2.5 |    2.54 |          3 |     0.74 | False |
| pdm                | tests-infer-union        |    16.4 |        98.7 |  6.0 |    1.19 |          8 |     1.51 | False |
| pdm                | tests                    |     2.4 |         2.2 |  0.9 |    0.17 |          2 |     0.21 | False |
| strawberry-graphql | check                    |     2.2 |         0.2 |  0.1 |    0.04 |          2 |      0.5 | False |
| strawberry-graphql | fix-certain              |     8.2 |        16.2 |  2.0 |    0.52 |          3 |     0.65 | False |
| strawberry-graphql | fix-likely               |     7.6 |        17.5 |  2.3 |    0.66 |          3 |     0.84 | False |
| strawberry-graphql | fix-unsafe               |    12.0 |        19.6 |  1.6 |    0.55 |          2 |     0.71 | False |
| strawberry-graphql | infer-basedpyright       |    37.7 |        84.2 |  2.2 |    3.31 |          1 |     0.42 | False |
| strawberry-graphql | infer-ty                 |    28.1 |        38.0 |  1.4 |    1.34 |          1 |     0.42 | False |
| strawberry-graphql | infer-pyrefly            |    19.3 |        29.2 |  1.5 |    1.32 |          1 |     0.35 | False |
| strawberry-graphql | census                   |     3.0 |         5.2 |  1.7 |     0.4 |          2 |      0.5 | False |
| strawberry-graphql | coverage                 |     0.8 |         1.7 |  2.1 |     0.2 |          2 |     0.25 | False |
| strawberry-graphql | timing                   |     6.2 |         9.0 |  1.5 |     0.4 |          2 |      0.5 | False |
| strawberry-graphql | traced                   |    27.0 |       113.7 |  4.2 |    1.53 |          7 |     1.89 | False |
| strawberry-graphql | tests-released           |    13.2 |        78.1 |  5.9 |    1.27 |          6 |     1.59 | False |
| strawberry-graphql | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.59 | False |
| strawberry-graphql | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.55 | False |
| strawberry-graphql | infer-union              |    41.2 |       118.7 |  2.9 |    2.75 |          1 |     0.42 | False |
| strawberry-graphql | tests-infer-union        |    14.2 |        81.7 |  5.8 |    1.24 |          8 |     1.55 | False |
| strawberry-graphql | tests                    |     2.4 |         2.3 |  1.0 |    0.17 |          2 |     0.21 | False |
| strawberry-graphql | types-released           |     3.6 |         2.1 |  0.6 |    0.25 |          1 |      0.3 | False |
| strawberry-graphql | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| strawberry-graphql | types-fix-likely         |     0.6 |         0.2 |  0.3 |    0.04 |          1 |     0.25 | False |
| strawberry-graphql | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.31 | False |
| strawberry-graphql | types-infer-basedpyright |     2.0 |         1.8 |  0.9 |    0.19 |          1 |     0.25 | False |
| strawberry-graphql | types-infer-ty           |     1.9 |         1.5 |  0.8 |    0.19 |          1 |     0.24 | False |
| strawberry-graphql | types-infer-pyrefly      |     2.9 |         2.1 |  0.7 |     0.2 |          1 |     0.24 | False |
| strawberry-graphql | types-infer-trace        |     1.8 |         1.6 |  0.9 |    0.21 |          1 |     0.25 | False |
| strawberry-graphql | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| pygments           | check                    |     0.4 |         0.3 |  0.7 |    0.05 |          3 |     0.56 | False |
| pygments           | fix-certain              |     7.0 |        20.6 |  2.9 |    0.61 |          2 |     0.75 | False |
| pygments           | fix-likely               |    10.8 |        27.6 |  2.6 |     0.6 |          3 |     0.82 | False |
| pygments           | fix-unsafe               |    21.8 |        34.8 |  1.6 |    0.61 |          2 |     0.81 | False |
| pygments           | infer-basedpyright       |    60.5 |       116.7 |  1.9 |     2.8 |          1 |     0.42 | False |
| pygments           | infer-ty                 |    31.1 |        49.5 |  1.6 |    1.18 |          2 |     0.86 | False |
| pygments           | infer-pyrefly            |    30.5 |        53.9 |  1.8 |     1.4 |          2 |     0.87 | False |
| pygments           | census                   |     5.2 |         9.3 |  1.8 |    0.44 |          3 |     0.56 | False |
| pygments           | coverage                 |     1.4 |         3.4 |  2.4 |     0.3 |          3 |     0.37 | False |
| pygments           | timing                   |     9.6 |        14.5 |  1.5 |    0.44 |          2 |     0.56 | False |
| pygments           | traced                   |    60.2 |        61.1 |  1.0 |     0.7 |          1 |     0.94 | False |
| pygments           | tests-released           |    14.2 |        12.6 |  0.9 |    0.29 |          1 |     0.37 | False |
| pygments           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.37 | False |
| pygments           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.37 | False |
| pygments           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-ty           |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.32 | False |
| pygments           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.05 | False |
| pygments           | infer-union              |    94.5 |       210.2 |  2.2 |    2.33 |          1 |     1.49 | False |
| pygments           | tests-infer-union        |    18.7 |        16.1 |  0.9 |    0.25 |          1 |     0.37 | False |
| pygments           | tests                    |     4.2 |         4.0 |  1.0 |    0.17 |          1 |     0.21 | False |
| streamlink         | check                    |     2.0 |         0.2 |  0.1 |    0.04 |          3 |     0.44 | False |
| streamlink         | fix-certain              |     7.8 |        18.0 |  2.3 |    0.44 |          3 |     0.55 | False |
| streamlink         | fix-likely               |     6.4 |        17.3 |  2.7 |    0.51 |          3 |     0.64 | False |
| streamlink         | fix-unsafe               |     6.6 |        18.1 |  2.7 |    0.45 |          3 |     0.57 | False |
| streamlink         | infer-basedpyright       |    33.9 |        87.9 |  2.6 |    2.76 |          1 |     0.34 | False |
| streamlink         | infer-ty                 |    18.2 |        36.3 |  2.0 |    1.01 |          1 |     0.33 | False |
| streamlink         | infer-pyrefly            |    19.9 |        37.0 |  1.9 |    1.16 |          1 |     0.33 | False |
| streamlink         | census                   |     2.8 |         6.0 |  2.1 |    0.34 |          3 |     0.44 | False |
| streamlink         | coverage                 |     1.0 |         2.0 |  2.0 |    0.24 |          2 |      0.3 | False |
| streamlink         | timing                   |     7.4 |        10.8 |  1.5 |    0.34 |          2 |     0.44 | False |
| streamlink         | traced                   |    20.6 |        32.2 |  1.6 |    0.54 |          1 |     0.69 | False |
| streamlink         | tests-released           |    30.9 |        14.1 |  0.5 |     0.2 |          1 |     0.26 | False |
| streamlink         | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.26 | False |
| streamlink         | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| streamlink         | infer-union              |    25.6 |       101.4 |  4.0 |    2.43 |          1 |     0.35 | False |
| streamlink         | tests-infer-union        |    14.2 |        12.2 |  0.9 |    0.18 |          1 |     0.25 | False |
| streamlink         | tests                    |     3.4 |         3.2 |  0.9 |    0.17 |          1 |     0.21 | False |
| streamlink         | types-released           |    11.9 |         7.5 |  0.6 |    0.38 |          1 |     0.49 | False |
| streamlink         | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.49 | False |
| streamlink         | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.04 |          1 |     0.47 | False |
| streamlink         | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.45 | False |
| streamlink         | types-infer-basedpyright |     9.2 |         7.0 |  0.8 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-infer-ty           |     9.7 |         6.8 |  0.7 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-infer-pyrefly      |     8.3 |         7.1 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink         | types-infer-trace        |     5.4 |         5.3 |  1.0 |    0.36 |          1 |     0.45 | False |
| streamlink         | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| sphinx             | check                    |     0.4 |         0.2 |  0.5 |    0.06 |          4 |     0.59 | False |
| sphinx             | fix-certain              |    10.0 |        31.9 |  3.2 |    0.64 |          4 |     0.84 | False |
| sphinx             | fix-likely               |    12.0 |        39.1 |  3.3 |    0.81 |          4 |     1.04 | False |
| sphinx             | fix-unsafe               |    13.4 |        40.1 |  3.0 |    0.72 |          3 |     0.91 | False |
| sphinx             | infer-basedpyright       |    64.7 |       132.1 |  2.0 |    3.03 |          1 |     0.35 | False |
| sphinx             | infer-ty                 |    34.7 |        73.9 |  2.1 |     1.7 |          1 |     0.35 | False |
| sphinx             | infer-pyrefly            |    30.5 |        69.7 |  2.3 |    1.83 |          1 |     0.52 | False |
| sphinx             | census                   |     4.6 |        11.7 |  2.5 |    0.47 |          4 |     0.59 | False |
| sphinx             | coverage                 |     1.6 |         3.8 |  2.4 |    0.29 |          3 |     0.36 | False |
| sphinx             | timing                   |    12.2 |        20.6 |  1.7 |    0.47 |          2 |     0.59 | False |
| sphinx             | traced                   |    38.9 |       165.1 |  4.2 |    1.68 |          8 |     2.12 | False |
| sphinx             | tests-released           |    12.2 |        83.6 |  6.9 |    1.35 |          8 |     1.67 | False |
| sphinx             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.67 | False |
| sphinx             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.67 | False |
| sphinx             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.67 | False |
| sphinx             | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          7 |     1.66 | False |
| sphinx             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx             | infer-union              |    33.4 |       151.3 |  4.5 |    3.44 |          3 |     1.07 | False |
| sphinx             | tests-infer-union        |    15.8 |       104.0 |  6.6 |    1.32 |          7 |     1.67 | False |
| sphinx             | tests                    |     2.2 |         2.0 |  0.9 |    0.17 |          2 |     0.21 | False |
| sphinx             | types-released           |    13.5 |         7.3 |  0.5 |    0.33 |          1 |     0.41 | False |
| sphinx             | types-fix-certain        |     6.4 |         6.2 |  1.0 |    0.27 |          1 |     0.34 | False |
| sphinx             | types-fix-likely         |     5.4 |         5.2 |  1.0 |    0.27 |          1 |     0.34 | False |
| sphinx             | types-fix-unsafe         |     0.6 |         0.3 |  0.5 |    0.04 |          1 |     0.41 | False |
| sphinx             | types-infer-basedpyright |     7.5 |         6.4 |  0.9 |    0.26 |          1 |     0.32 | False |
| sphinx             | types-infer-ty           |     7.9 |         6.5 |  0.8 |    0.26 |          1 |     0.32 | False |
| sphinx             | types-infer-pyrefly      |     8.8 |         6.5 |  0.7 |    0.29 |          1 |     0.36 | False |
| sphinx             | types-infer-trace        |     4.4 |         4.2 |  1.0 |    0.27 |          1 |     0.34 | False |
| sphinx             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| tox                | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.32 | False |
| tox                | fix-certain              |     3.6 |         8.3 |  2.3 |    0.34 |          3 |     0.41 | False |
| tox                | fix-likely               |     4.0 |        10.3 |  2.6 |     0.4 |          3 |     0.51 | False |
| tox                | fix-unsafe               |     9.0 |        12.4 |  1.4 |    0.36 |          2 |     0.45 | False |
| tox                | infer-basedpyright       |    15.6 |        44.4 |  2.8 |    2.27 |          1 |     0.22 | False |
| tox                | infer-ty                 |    14.5 |        19.0 |  1.3 |    0.72 |          1 |     0.15 | False |
| tox                | infer-pyrefly            |    11.6 |        21.6 |  1.9 |     0.9 |          1 |     0.26 | False |
| tox                | census                   |     1.6 |         2.8 |  1.7 |    0.26 |          2 |     0.32 | False |
| tox                | coverage                 |     0.8 |         1.5 |  1.9 |    0.19 |          2 |     0.24 | False |
| tox                | timing                   |     4.2 |         5.8 |  1.4 |    0.26 |          2 |     0.32 | False |
| tox                | traced                   |    18.8 |       102.3 |  5.4 |     1.6 |          7 |     1.96 | False |
| tox                | tests-released           |    16.8 |        89.6 |  5.3 |    1.39 |          8 |      1.7 | False |
| tox                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.66 | False |
| tox                | infer-union              |    30.2 |        69.8 |  2.3 |    1.97 |          2 |     0.51 | False |
| tox                | tests-infer-union        |    22.8 |       110.9 |  4.9 |    1.38 |          7 |     1.69 | False |
| tox                | tests                    |     3.4 |         3.1 |  0.9 |    0.17 |          2 |     0.21 | False |
| trio               | check                    |     0.6 |         0.2 |  0.3 |    0.04 |          3 |     0.41 | False |
| trio               | fix-certain              |     5.8 |        13.5 |  2.3 |    0.47 |          3 |     0.59 | False |
| trio               | fix-likely               |     7.0 |        17.5 |  2.5 |    0.67 |          3 |     0.85 | False |
| trio               | fix-unsafe               |    10.8 |        18.6 |  1.7 |    0.54 |          3 |     0.67 | False |
| trio               | infer-basedpyright       |    33.5 |        64.5 |  1.9 |     2.2 |          1 |     0.22 | False |
| trio               | infer-ty                 |    25.4 |        37.0 |  1.5 |    1.28 |          1 |     0.42 | False |
| trio               | infer-pyrefly            |    14.3 |        27.8 |  1.9 |    1.19 |          1 |     0.22 | False |
| trio               | census                   |     3.0 |         5.3 |  1.8 |    0.33 |          3 |     0.41 | False |
| trio               | coverage                 |     1.0 |         2.0 |  2.0 |    0.22 |          2 |     0.27 | False |
| trio               | timing                   |     5.4 |         8.0 |  1.5 |    0.33 |          2 |     0.41 | False |
| trio               | traced                   |   113.9 |        72.6 |  0.6 |    0.65 |          1 |     0.81 | False |
| trio               | tests-released           |    92.1 |        44.6 |  0.5 |    0.62 |          1 |     0.81 | False |
| trio               | tests-fix-certain        |    49.6 |        34.6 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio               | tests-fix-likely         |    47.7 |        36.7 |  0.8 |    0.61 |          1 |     0.76 | False |
| trio               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.81 | False |
| trio               | tests-infer-basedpyright |    62.0 |        42.0 |  0.7 |    0.62 |          1 |     0.77 | False |
| trio               | tests-infer-ty           |    61.4 |        42.3 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio               | tests-infer-pyrefly      |    64.8 |        43.0 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio               | tests-infer-trace        |    59.3 |        42.6 |  0.7 |    0.57 |          1 |     0.72 | False |
| trio               | infer-union              |    28.2 |        62.5 |  2.2 |    2.19 |          1 |     0.34 | False |
| trio               | tests-infer-union        |    70.2 |        44.7 |  0.6 |    0.56 |          1 |     0.79 | False |
| trio               | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| trio               | types-released           |     1.4 |         2.3 |  1.6 |    0.26 |          2 |     0.31 | False |
| trio               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.32 | False |
| trio               | types-fix-likely         |     1.2 |         1.9 |  1.6 |    0.24 |          2 |     0.32 | False |
| trio               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.37 | False |
| trio               | types-infer-basedpyright |     1.0 |         1.9 |  1.9 |    0.25 |          2 |     0.31 | False |
| trio               | types-infer-ty           |     1.4 |         2.2 |  1.6 |    0.25 |          2 |     0.29 | False |
| trio               | types-infer-pyrefly      |     1.4 |         2.2 |  1.6 |    0.25 |          2 |     0.29 | False |
| trio               | types-infer-trace        |     1.2 |         2.1 |  1.8 |    0.24 |          2 |     0.31 | False |
| trio               | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| langchain-core     | check                    |     3.0 |         5.6 |  1.9 |    0.41 |          3 |      0.5 | False |
| langchain-core     | fix-certain              |    11.6 |        20.4 |  1.8 |    0.59 |          3 |     0.75 | False |
| langchain-core     | fix-likely               |    11.2 |        26.1 |  2.3 |    0.84 |          3 |     1.06 | False |
| langchain-core     | fix-unsafe               |    19.3 |        27.2 |  1.4 |    0.66 |          2 |     0.84 | False |
| langchain-core     | infer-basedpyright       |    41.3 |       106.6 |  2.6 |    3.88 |          1 |     0.53 | False |
| langchain-core     | infer-ty                 |    26.3 |        47.0 |  1.8 |    1.59 |          1 |     0.53 | False |
| langchain-core     | infer-pyrefly            |    27.1 |        47.5 |  1.8 |    1.77 |          1 |     0.53 | False |
| langchain-core     | census                   |     3.0 |         0.9 |  0.3 |    0.06 |          3 |      0.5 | False |
| langchain-core     | coverage                 |     1.0 |         2.4 |  2.4 |    0.24 |          2 |      0.3 | False |
| langchain-core     | timing                   |     7.2 |        10.3 |  1.4 |    0.41 |          2 |      0.5 | False |
| langchain-core     | traced                   |    19.6 |        76.8 |  3.9 |    1.47 |          5 |     1.84 | False |
| langchain-core     | tests-released           |    10.0 |        34.0 |  3.4 |    1.19 |          6 |     1.49 | False |
| langchain-core     | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.49 | False |
| langchain-core     | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          6 |     1.49 | False |
| langchain-core     | infer-union              |    64.9 |       151.3 |  2.3 |    3.04 |          1 |     0.54 | False |
| langchain-core     | tests-infer-union        |     8.8 |        33.8 |  3.8 |    1.16 |          5 |     1.45 | False |
| langchain-core     | tests                    |     2.2 |         2.1 |  1.0 |    0.17 |          2 |     0.21 | False |
| langchain-core     | types-released           |     8.7 |         4.7 |  0.5 |    0.31 |          1 |      0.4 | False |
| langchain-core     | types-fix-certain        |     6.2 |         4.1 |  0.7 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-fix-likely         |     8.6 |         4.4 |  0.5 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-fix-unsafe         |     1.0 |         0.3 |  0.3 |    0.04 |          1 |     0.32 | False |
| langchain-core     | types-infer-basedpyright |     5.4 |         4.3 |  0.8 |    0.25 |          1 |     0.34 | False |
| langchain-core     | types-infer-ty           |     4.5 |         3.8 |  0.8 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types-infer-pyrefly      |     7.4 |         5.0 |  0.7 |    0.27 |          1 |     0.32 | False |
| langchain-core     | types-infer-trace        |     2.6 |         2.4 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core     | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| matplotlib         | check                    |    28.4 |        75.4 |  2.7 |    1.55 |          3 |      2.1 | False |
| matplotlib         | fix-certain              |    80.5 |       204.1 |  2.5 |    1.87 |          3 |     3.65 | False |
| matplotlib         | fix-likely               |   117.9 |       272.4 |  2.3 |    2.06 |          3 |      4.1 | False |
| matplotlib         | fix-unsafe               |    98.3 |       246.9 |  2.5 |    2.06 |          3 |     4.14 | False |
| matplotlib         | infer-basedpyright       |   320.6 |       597.0 |  1.9 |    5.37 |          1 |     1.53 | False |
| matplotlib         | infer-ty                 |   215.8 |       417.6 |  1.9 |     4.1 |          1 |     1.53 | False |
| matplotlib         | infer-pyrefly            |   214.1 |       398.3 |  1.9 |    4.52 |          1 |     2.32 | False |
| matplotlib         | census                   |    27.5 |         6.7 |  0.2 |    0.17 |          3 |      2.1 | False |
| matplotlib         | coverage                 |     2.0 |         5.6 |  2.8 |    0.48 |          3 |      0.6 | False |
| matplotlib         | timing                   |   141.7 |       176.8 |  1.2 |    1.55 |          2 |     2.14 | False |
| pint               | check                    |     2.6 |         4.6 |  1.8 |    0.42 |          2 |     0.52 | False |
| pint               | fix-certain              |     9.2 |        15.3 |  1.7 |    0.46 |          2 |     0.59 | False |
| pint               | fix-likely               |     7.4 |        16.7 |  2.3 |    0.52 |          3 |     0.66 | False |
| pint               | fix-unsafe               |    21.2 |        23.1 |  1.1 |    0.56 |          1 |     0.66 | False |
| pint               | infer-basedpyright       |    77.3 |       115.3 |  1.5 |    2.93 |          1 |     0.34 | False |
| pint               | infer-ty                 |    31.1 |        49.0 |  1.6 |     2.1 |          1 |     0.35 | False |
| pint               | infer-pyrefly            |    24.9 |        36.9 |  1.5 |    1.27 |          1 |     0.34 | False |
| pint               | census                   |     1.8 |         0.7 |  0.4 |    0.05 |          2 |     0.52 | False |
| pint               | coverage                 |     1.2 |         2.0 |  1.7 |    0.23 |          2 |     0.29 | False |
| pint               | timing                   |     6.6 |         9.0 |  1.4 |    0.42 |          2 |     0.52 | False |
| pint               | traced                   |    64.8 |        57.4 |  0.9 |    0.52 |          1 |     0.69 | False |
| pint               | tests-released           |    43.2 |        30.9 |  0.7 |    0.15 |          1 |      0.2 | False |
| pint               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| pint               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| pint               | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.2 | False |
| pint               | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| pint               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| pint               | tests-infer-pyrefly      |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.2 | False |
| pint               | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.19 | False |
| pint               | infer-union              |    97.2 |       219.2 |  2.3 |     2.7 |          1 |     0.38 | False |
| pint               | tests-infer-union        |    40.3 |        31.5 |  0.8 |    0.14 |          1 |     0.19 | False |
| pint               | tests                    |     4.0 |         3.8 |  0.9 |    0.17 |          1 |     0.21 | False |
| pint               | types-released           |     6.2 |        10.0 |  1.6 |    0.55 |          2 |     0.67 | False |
| pint               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.67 | False |
| pint               | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.67 | False |
| pint               | types-fix-unsafe         |     4.8 |         8.5 |  1.8 |    0.54 |          2 |     0.66 | False |
| pint               | types-infer-basedpyright |     4.8 |         8.7 |  1.8 |    0.53 |          2 |     0.69 | False |
| pint               | types-infer-ty           |     4.8 |         8.6 |  1.8 |    0.54 |          2 |     0.66 | False |
| pint               | types-infer-pyrefly      |     5.4 |         8.9 |  1.6 |    0.54 |          2 |     0.71 | False |
| pint               | types-infer-trace        |     6.0 |        10.2 |  1.7 |    0.55 |          2 |     0.69 | False |
| pint               | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| altair             | check                    |     6.6 |         8.9 |  1.3 |    0.85 |          2 |     1.05 | False |
| altair             | fix-certain              |    20.1 |        26.2 |  1.3 |    0.97 |          2 |     1.19 | False |
| altair             | fix-likely               |    17.4 |        25.9 |  1.5 |    1.04 |          2 |     1.31 | False |
| altair             | fix-unsafe               |    53.8 |        40.9 |  0.8 |    1.12 |          1 |     1.32 | False |
| altair             | infer-basedpyright       |    78.1 |        83.8 |  1.1 |    2.92 |          1 |     0.71 | False |
| altair             | infer-ty                 |    40.7 |        39.2 |  1.0 |    1.46 |          2 |     1.31 | False |
| altair             | infer-pyrefly            |    52.0 |        48.8 |  0.9 |    1.82 |          1 |     0.68 | False |
| altair             | census                   |     2.6 |         1.0 |  0.4 |    0.11 |          2 |     1.05 | False |
| altair             | coverage                 |     1.2 |         2.3 |  1.9 |    0.29 |          3 |     0.36 | False |
| altair             | timing                   |    13.2 |        15.3 |  1.2 |    0.85 |          2 |     1.05 | False |
| altair             | traced                   |    43.2 |       181.9 |  4.2 |    5.19 |          6 |     6.51 | False |
| altair             | tests-released           |    19.2 |       123.3 |  6.4 |    3.71 |          8 |     5.74 | False |
| altair             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     5.71 | False |
| altair             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.56 | False |
| altair             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     5.89 | False |
| altair             | tests-infer-basedpyright |    20.4 |       144.6 |  7.1 |    3.75 |          8 |     4.59 | False |
| altair             | tests-infer-ty           |    19.4 |       130.1 |  6.7 |     3.7 |          8 |     4.56 | False |
| altair             | tests-infer-pyrefly      |    17.8 |       121.5 |  6.8 |    3.71 |          8 |     4.52 | False |
| altair             | tests-infer-trace        |    19.4 |       137.2 |  7.1 |    3.74 |          8 |     4.72 | False |
| altair             | infer-union              |    38.0 |        73.5 |  1.9 |    2.58 |          2 |     1.44 | False |
| altair             | tests-infer-union        |    20.0 |       136.0 |  6.8 |    3.67 |          8 |     4.71 | False |
| altair             | tests                    |     2.6 |         2.4 |  0.9 |    0.17 |          2 |     0.21 | False |
| altair             | types-released           |    12.1 |         7.2 |  0.6 |    0.42 |          1 |     0.54 | False |
| altair             | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.54 | False |
| altair             | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.49 | False |
| altair             | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.47 | False |
| altair             | types-infer-basedpyright |     6.4 |         5.9 |  0.9 |    0.38 |          1 |     0.47 | False |
| altair             | types-infer-ty           |     7.1 |         6.2 |  0.9 |    0.39 |          1 |     0.47 | False |
| altair             | types-infer-pyrefly      |     6.9 |         6.1 |  0.9 |    0.38 |          1 |     0.47 | False |
| altair             | types-infer-trace        |     3.4 |         3.4 |  1.0 |    0.39 |          1 |     0.49 | False |
| altair             | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| seaborn            | check                    |     5.2 |         8.4 |  1.6 |    0.77 |          2 |     0.97 | False |
| seaborn            | fix-certain              |    11.6 |        19.5 |  1.7 |    0.92 |          2 |     1.17 | False |
| seaborn            | fix-likely               |    16.6 |        29.5 |  1.8 |    0.97 |          2 |      1.3 | False |
| seaborn            | fix-unsafe               |    29.8 |        32.1 |  1.1 |    0.95 |          2 |     1.21 | False |
| seaborn            | infer-basedpyright       |   105.8 |       147.4 |  1.4 |    3.45 |          1 |     0.61 | False |
| seaborn            | infer-ty                 |    39.8 |        50.2 |  1.3 |    1.45 |          1 |      1.3 | False |
| seaborn            | infer-pyrefly            |    49.9 |        55.9 |  1.1 |    1.78 |          1 |     1.37 | False |
| seaborn            | census                   |     4.2 |         0.6 |  0.1 |    0.05 |          2 |     0.97 | False |
| seaborn            | coverage                 |     0.8 |         1.4 |  1.7 |    0.21 |          2 |     0.26 | False |
| seaborn            | timing                   |    10.4 |        13.4 |  1.3 |    0.77 |          2 |     0.97 | False |
| seaborn            | traced                   |    69.1 |       421.3 |  6.1 |    3.48 |          8 |     4.29 | False |
| seaborn            | tests-released           |    51.3 |       374.7 |  7.3 |    3.11 |          8 |     3.95 | False |
| seaborn            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.95 | False |
| seaborn            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.26 | False |
| seaborn            | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.95 | False |
| seaborn            | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.95 | False |
| seaborn            | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     3.95 | False |
| seaborn            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.95 | False |
| seaborn            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.29 | False |
| seaborn            | infer-union              |    58.1 |       125.4 |  2.2 |    3.13 |          3 |     4.25 | False |
| seaborn            | tests-infer-union        |    39.2 |       391.9 | 10.0 |    3.13 |          8 |     3.87 | False |
| seaborn            | tests                    |     2.6 |         2.4 |  0.9 |    0.17 |          2 |     0.21 | False |
| seaborn            | types-released           |     1.4 |         1.1 |  0.8 |    0.17 |          1 |     0.21 | False |
| seaborn            | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| seaborn            | types-fix-likely         |     1.0 |         0.8 |  0.8 |    0.16 |          1 |      0.2 | False |
| seaborn            | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| seaborn            | types-infer-basedpyright |     1.8 |         1.0 |  0.6 |    0.15 |          1 |     0.19 | False |
| seaborn            | types-infer-ty           |     1.7 |         1.2 |  0.7 |    0.15 |          1 |     0.19 | False |
| seaborn            | types-infer-pyrefly      |     1.4 |         1.1 |  0.8 |    0.15 |          1 |     0.19 | False |
| seaborn            | types-infer-trace        |     1.4 |         0.8 |  0.6 |    0.15 |          1 |     0.19 | False |
| seaborn            | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| aiohttp            | check                    |     1.8 |         3.2 |  1.8 |    0.26 |          2 |     0.32 | False |
| aiohttp            | fix-certain              |     4.6 |        10.5 |  2.3 |    0.36 |          3 |     0.45 | False |
| aiohttp            | fix-likely               |     5.6 |        12.5 |  2.2 |    0.44 |          3 |     0.55 | False |
| aiohttp            | fix-unsafe               |     7.1 |        15.0 |  2.1 |    0.38 |          2 |     0.49 | False |
| aiohttp            | infer-basedpyright       |    26.0 |        55.0 |  2.1 |    1.66 |          1 |     0.27 | False |
| aiohttp            | infer-ty                 |    23.0 |        29.1 |  1.3 |    0.93 |          1 |     0.31 | False |
| aiohttp            | infer-pyrefly            |    15.9 |        22.6 |  1.4 |    0.76 |          1 |     0.27 | False |
| aiohttp            | census                   |     0.6 |         0.4 |  0.7 |    0.04 |          2 |     0.32 | False |
| aiohttp            | coverage                 |     0.8 |         1.4 |  1.7 |     0.2 |          2 |     0.25 | False |
| aiohttp            | timing                   |     4.6 |         6.2 |  1.3 |    0.26 |          2 |     0.32 | False |
| aiohttp            | traced                   |   120.5 |       753.5 |  6.3 |    2.95 |          1 |     3.75 | False |
| aiohttp            | tests-released           |    88.1 |       645.8 |  7.3 |    2.61 |          1 |     3.25 | False |
| aiohttp            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.25 | False |
| aiohttp            | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      3.2 | False |
| aiohttp            | infer-union              |    69.7 |       100.7 |  1.4 |    1.41 |          1 |     0.32 | False |
| aiohttp            | tests-infer-union        |    94.4 |       627.2 |  6.6 |    2.55 |          1 |     3.21 | False |
| aiohttp            | tests                    |     3.4 |         3.1 |  0.9 |    0.17 |          1 |     0.21 | False |
| websockets         | check                    |     0.2 |         0.2 |  1.0 |    0.03 |          2 |     0.27 | False |
| websockets         | fix-certain              |     2.2 |         4.8 |  2.2 |    0.31 |          3 |     0.39 | False |
| websockets         | fix-likely               |     2.6 |         6.1 |  2.3 |    0.31 |          3 |     0.39 | False |
| websockets         | fix-unsafe               |     4.2 |         7.4 |  1.8 |    0.31 |          2 |     0.39 | False |
| websockets         | infer-basedpyright       |    15.3 |        24.1 |  1.6 |    1.23 |          1 |     0.12 | False |
| websockets         | infer-ty                 |     7.5 |        11.9 |  1.6 |    0.52 |          1 |     0.19 | False |
| websockets         | infer-pyrefly            |     5.9 |         9.8 |  1.7 |    0.53 |          2 |     0.26 | False |
| websockets         | census                   |     1.2 |         1.8 |  1.5 |    0.22 |          2 |     0.27 | False |
| websockets         | coverage                 |     0.8 |         0.9 |  1.1 |    0.18 |          2 |     0.22 | False |
| websockets         | timing                   |     2.0 |         2.9 |  1.4 |    0.22 |          2 |     0.27 | False |
| websockets         | traced                   |    54.8 |        18.9 |  0.3 |    0.32 |          1 |     0.44 | False |
| websockets         | tests-released           |    28.0 |         5.9 |  0.2 |    0.16 |          1 |     0.19 | False |
| websockets         | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| websockets         | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.16 | False |
| websockets         | infer-union              |    17.9 |        24.3 |  1.4 |    1.17 |          2 |     0.24 | False |
| websockets         | tests-infer-union        |    41.2 |         6.6 |  0.2 |    0.13 |          1 |     0.16 | False |
| websockets         | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| websockets         | types-released           |     1.6 |         0.9 |  0.6 |    0.12 |          1 |     0.15 | False |
| websockets         | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| websockets         | types-fix-likely         |     1.2 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets         | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| websockets         | types-infer-basedpyright |     2.1 |         1.1 |  0.5 |    0.11 |          1 |     0.14 | False |
| websockets         | types-infer-ty           |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets         | types-infer-pyrefly      |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets         | types-infer-trace        |     1.4 |         0.9 |  0.6 |    0.11 |          1 |     0.14 | False |
| websockets         | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| anyio              | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.27 | False |
| anyio              | fix-certain              |     4.2 |         7.0 |  1.7 |    0.31 |          2 |     0.39 | False |
| anyio              | fix-likely               |     4.9 |         8.1 |  1.7 |    0.32 |          2 |     0.39 | False |
| anyio              | fix-unsafe               |     4.6 |         8.0 |  1.7 |    0.32 |          2 |     0.39 | False |
| anyio              | infer-basedpyright       |    19.9 |        27.7 |  1.4 |     1.2 |          1 |     0.19 | False |
| anyio              | infer-ty                 |    10.2 |        14.0 |  1.4 |    0.59 |          1 |     0.46 | False |
| anyio              | infer-pyrefly            |    10.6 |        12.4 |  1.2 |    0.61 |          1 |     0.39 | False |
| anyio              | census                   |     1.4 |         2.0 |  1.4 |    0.22 |          2 |     0.27 | False |
| anyio              | coverage                 |     0.8 |         1.0 |  1.2 |    0.18 |          2 |     0.22 | False |
| anyio              | timing                   |     2.6 |         3.4 |  1.3 |    0.23 |          2 |     0.27 | False |
| anyio              | traced                   |   155.5 |        63.1 |  0.4 |    0.35 |          1 |     0.56 | False |
| anyio              | tests-released           |   124.2 |        50.8 |  0.4 |    0.29 |          1 |     0.34 | False |
| anyio              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-infer-pyrefly      |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.34 | False |
| anyio              | tests-infer-trace        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.34 | False |
| anyio              | infer-union              |    20.8 |        24.5 |  1.2 |     1.1 |          1 |      0.4 | False |
| anyio              | tests-infer-union        |   131.5 |        52.8 |  0.4 |    0.25 |          1 |     0.34 | False |
| anyio              | tests                    |     3.6 |         3.5 |  1.0 |    0.17 |          1 |     0.21 | False |
| zarr               | check                    |     1.8 |         4.0 |  2.2 |    0.33 |          3 |     0.41 | False |
| zarr               | fix-certain              |     4.8 |        11.9 |  2.5 |    0.42 |          3 |     0.52 | False |
| zarr               | fix-likely               |     5.6 |        15.0 |  2.7 |    0.47 |          3 |      0.7 | False |
| zarr               | fix-unsafe               |     6.7 |        16.6 |  2.5 |    0.47 |          2 |     0.59 | False |
| zarr               | infer-basedpyright       |    46.1 |        78.0 |  1.7 |    2.79 |          1 |      0.3 | False |
| zarr               | infer-ty                 |    13.1 |        32.2 |  2.5 |    1.24 |          2 |     0.71 | False |
| zarr               | infer-pyrefly            |    12.7 |        31.5 |  2.5 |    1.39 |          2 |     0.71 | False |
| zarr               | census                   |     1.2 |         0.8 |  0.7 |    0.05 |          3 |     0.41 | False |
| zarr               | coverage                 |     0.8 |         1.4 |  1.7 |    0.21 |          2 |     0.26 | False |
| zarr               | timing                   |     5.2 |         7.9 |  1.5 |    0.33 |          2 |     0.41 | False |
| zarr               | traced                   |   180.1 |       273.6 |  1.5 |    2.51 |          3 |     3.14 | False |
| zarr               | tests-released           |   176.8 |       234.0 |  1.3 |    2.26 |          2 |      2.9 | False |
| zarr               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     3.01 | False |
| zarr               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     3.04 | False |
| zarr               | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          3 |     2.82 | False |
| zarr               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          3 |     2.94 | False |
| zarr               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          3 |     2.92 | False |
| zarr               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          3 |     2.82 | False |
| zarr               | infer-union              |    51.2 |       118.0 |  2.3 |    2.48 |          2 |     0.72 | False |
| zarr               | tests-infer-union        |    79.7 |       200.5 |  2.5 |    2.27 |          4 |     2.85 | False |
| zarr               | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          2 |     0.21 | False |
| joblib             | check                    |     2.6 |         4.1 |  1.6 |    0.37 |          2 |     0.46 | False |
| joblib             | fix-certain              |     5.2 |         9.9 |  1.9 |    0.42 |          2 |     0.54 | False |
| joblib             | fix-likely               |     5.0 |        10.2 |  2.0 |    0.44 |          2 |     0.57 | False |
| joblib             | fix-unsafe               |    19.5 |        16.3 |  0.8 |    0.49 |          1 |     0.59 | False |
| joblib             | infer-basedpyright       |    55.5 |        65.4 |  1.2 |    2.42 |          1 |     0.59 | False |
| joblib             | infer-ty                 |    23.5 |        26.7 |  1.1 |    0.97 |          1 |     0.59 | False |
| joblib             | infer-pyrefly            |    21.1 |        23.7 |  1.1 |    0.97 |          1 |      0.6 | False |
| joblib             | census                   |     0.8 |         0.7 |  0.9 |    0.05 |          2 |     0.46 | False |
| joblib             | coverage                 |     1.0 |         1.3 |  1.3 |     0.2 |          2 |     0.25 | False |
| joblib             | timing                   |     5.2 |         6.7 |  1.3 |    0.37 |          2 |     0.46 | False |
| joblib             | traced                   |   182.5 |       462.3 |  2.5 |    1.08 |          1 |      1.4 | False |
| joblib             | tests-released           |   230.6 |       455.2 |  2.0 |    1.09 |          1 |     1.32 | False |
| joblib             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.36 | False |
| joblib             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.36 | False |
| joblib             | tests-fix-unsafe         |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     1.36 | False |
| joblib             | tests-infer-basedpyright |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     1.32 | False |
| joblib             | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     1.37 | False |
| joblib             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.36 | False |
| joblib             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.34 | False |
| joblib             | infer-union              |   118.8 |       120.7 |  1.0 |    1.91 |          1 |     0.31 | False |
| joblib             | tests-infer-union        |   191.4 |       463.5 |  2.4 |    1.08 |          1 |     1.34 | False |
| joblib             | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          1 |     0.21 | False |
| networkx           | check                    |    12.2 |        29.5 |  2.4 |    1.31 |          2 |      1.7 | False |
| networkx           | fix-certain              |    33.1 |        78.7 |  2.4 |     1.5 |          3 |     2.04 | False |
| networkx           | fix-likely               |    43.7 |       108.9 |  2.5 |    1.83 |          3 |     2.71 | False |
| networkx           | fix-unsafe               |    73.5 |       131.9 |  1.8 |    1.81 |          2 |     2.71 | False |
| networkx           | infer-basedpyright       |   295.2 |       437.0 |  1.5 |    4.85 |          1 |     1.41 | False |
| networkx           | infer-ty                 |   104.0 |       182.3 |  1.8 |    3.04 |          1 |     1.38 | False |
| networkx           | infer-pyrefly            |   175.7 |       291.7 |  1.7 |     4.1 |          1 |      1.4 | False |
| networkx           | census                   |    15.2 |         4.3 |  0.3 |    0.13 |          2 |      1.7 | False |
| networkx           | coverage                 |     1.8 |         4.8 |  2.7 |    0.41 |          3 |     0.51 | False |
| networkx           | timing                   |    42.2 |        58.2 |  1.4 |    1.32 |          2 |      1.7 | False |
| networkx           | traced                   |    54.4 |       275.5 |  5.1 |    2.45 |          7 |     3.05 | False |
| networkx           | tests-released           |    21.0 |       203.8 |  9.7 |    2.18 |          8 |     2.92 | False |
| networkx           | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.01 | False |
| networkx           | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.01 | False |
| networkx           | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.01 | False |
| networkx           | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      3.0 | False |
| networkx           | tests-infer-ty           |     0.2 |         0.2 |  1.0 |    0.03 |          8 |     3.02 | False |
| networkx           | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.99 | False |
| networkx           | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.01 | False |
| networkx           | infer-union              |   165.8 |       648.9 |  3.9 |    5.89 |          1 |      2.0 | False |
| networkx           | tests-infer-union        |    21.4 |       195.5 |  9.1 |    2.15 |          8 |     2.74 | False |
| networkx           | tests                    |     2.8 |         2.5 |  0.9 |    0.17 |          2 |     0.21 | False |
| networkx           | types-released           |     7.4 |         3.5 |  0.5 |    0.34 |          1 |     0.44 | False |
| networkx           | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.05 |          1 |     0.44 | False |
| networkx           | types-fix-likely         |     0.6 |         0.4 |  0.7 |    0.05 |          1 |     0.44 | False |
| networkx           | types-fix-unsafe         |     2.4 |         2.3 |  1.0 |    0.26 |          1 |     0.32 | False |
| networkx           | types-infer-basedpyright |     7.0 |         4.1 |  0.6 |    0.31 |          1 |     0.39 | False |
| networkx           | types-infer-ty           |     9.0 |         4.5 |  0.5 |    0.31 |          1 |     0.41 | False |
| networkx           | types-infer-pyrefly      |     5.5 |         3.9 |  0.7 |    0.33 |          1 |     0.37 | False |
| networkx           | types-infer-trace        |     2.0 |         2.0 |  1.0 |    0.29 |          1 |      0.4 | False |
| networkx           | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| nibabel            | check                    |     0.6 |         0.2 |  0.3 |    0.05 |          2 |      0.8 | False |
| nibabel            | fix-certain              |    10.8 |        26.8 |  2.5 |    0.71 |          3 |     0.95 | False |
| nibabel            | fix-likely               |    14.8 |        37.4 |  2.5 |    0.83 |          3 |     1.24 | False |
| nibabel            | fix-unsafe               |    18.1 |        40.3 |  2.2 |     0.8 |          3 |     1.12 | False |
| nibabel            | infer-basedpyright       |   118.4 |       313.5 |  2.6 |     4.2 |          1 |     0.64 | False |
| nibabel            | infer-ty                 |   101.7 |       225.4 |  2.2 |    2.18 |          1 |     0.64 | False |
| nibabel            | infer-pyrefly            |    59.9 |        96.4 |  1.6 |    2.11 |          1 |     0.43 | False |
| nibabel            | census                   |     6.2 |        12.6 |  2.0 |    0.62 |          2 |      0.8 | False |
| nibabel            | coverage                 |     1.2 |         3.0 |  2.5 |    0.26 |          3 |     0.32 | False |
| nibabel            | timing                   |    15.2 |        22.5 |  1.5 |    0.62 |          2 |      0.8 | False |
| nibabel            | traced                   |    27.4 |       120.6 |  4.4 |    1.15 |          6 |     1.46 | False |
| nibabel            | tests-released           |    12.4 |        86.9 |  7.0 |     1.0 |          8 |     1.29 | False |
| nibabel            | tests-fix-certain        |    14.4 |        93.3 |  6.5 |     1.0 |          8 |     1.27 | False |
| nibabel            | tests-fix-likely         |    14.4 |        94.5 |  6.6 |    1.01 |          8 |     1.27 | False |
| nibabel            | tests-fix-unsafe         |    17.8 |        81.9 |  4.6 |    1.01 |          7 |     1.27 | False |
| nibabel            | tests-infer-basedpyright |    12.2 |        86.4 |  7.1 |    1.01 |          8 |     1.27 | False |
| nibabel            | tests-infer-ty           |    14.0 |        88.4 |  6.3 |    1.02 |          8 |     1.27 | False |
| nibabel            | tests-infer-pyrefly      |    16.2 |        89.7 |  5.5 |    1.02 |          7 |     1.29 | False |
| nibabel            | tests-infer-trace        |    15.6 |        87.3 |  5.6 |    1.01 |          8 |     1.26 | False |
| nibabel            | infer-union              |   160.2 |       588.7 |  3.7 |    4.38 |          3 |     3.54 | False |
| nibabel            | tests-infer-union        |    14.6 |        88.8 |  6.1 |    0.99 |          8 |     1.27 | False |
| nibabel            | tests                    |    55.1 |       356.4 |  6.5 |    1.11 |          7 |     1.37 | False |
| nibabel            | types-released           |     3.4 |         2.5 |  0.7 |    0.18 |          1 |     0.22 | False |
| nibabel            | types-fix-certain        |     3.0 |         2.5 |  0.8 |    0.17 |          1 |     0.21 | False |
| nibabel            | types-fix-likely         |     3.8 |         2.6 |  0.7 |    0.17 |          1 |     0.21 | False |
| nibabel            | types-fix-unsafe         |     2.0 |         1.4 |  0.7 |    0.14 |          1 |     0.17 | False |
| nibabel            | types-infer-basedpyright |     2.4 |         2.2 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel            | types-infer-ty           |     2.2 |         2.0 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel            | types-infer-pyrefly      |     2.8 |         2.4 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel            | types-infer-trace        |     2.6 |         2.4 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel            | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| narwhals           | check                    |     3.2 |         7.9 |  2.5 |    0.52 |          3 |     0.66 | False |
| narwhals           | fix-certain              |     7.0 |        18.0 |  2.6 |    0.53 |          3 |     0.67 | False |
| narwhals           | fix-likely               |    15.4 |        35.5 |  2.3 |    1.04 |          3 |     1.31 | False |
| narwhals           | fix-unsafe               |    26.0 |        42.2 |  1.6 |    1.03 |          3 |     1.31 | False |
| narwhals           | infer-basedpyright       |    65.9 |       150.0 |  2.3 |    4.67 |          1 |     0.66 | False |
| narwhals           | infer-ty                 |    41.9 |        84.0 |  2.0 |    2.51 |          2 |     1.32 | False |
| narwhals           | infer-pyrefly            |    41.7 |        74.1 |  1.8 |    2.81 |          1 |     0.67 | False |
| narwhals           | census                   |     3.0 |         0.7 |  0.2 |    0.05 |          3 |     0.66 | False |
| narwhals           | coverage                 |     1.0 |         2.1 |  2.1 |    0.23 |          2 |     0.29 | False |
| narwhals           | timing                   |    10.4 |        15.0 |  1.4 |    0.53 |          2 |     0.66 | False |
| narwhals           | traced                   |    53.9 |       235.9 |  4.4 |    3.35 |          6 |     4.04 | False |
| narwhals           | tests-released           |    37.4 |       194.9 |  5.2 |    2.91 |          6 |     5.82 | False |
| narwhals           | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     5.82 | False |
| narwhals           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     5.51 | False |
| narwhals           | infer-union              |    64.3 |       213.4 |  3.3 |    4.19 |          2 |     1.34 | False |
| narwhals           | tests-infer-union        |    26.0 |       154.7 |  5.9 |    2.88 |          8 |     3.54 | False |
| narwhals           | tests                    |     3.6 |         3.3 |  0.9 |    0.17 |          2 |     0.21 | False |
| narwhals           | types-released           |    46.1 |        63.6 |  1.4 |    1.56 |          2 |      2.0 | False |
| narwhals           | types-fix-certain        |    23.4 |        46.4 |  2.0 |    1.59 |          2 |     1.92 | False |
| narwhals           | types-fix-likely         |    33.4 |        52.4 |  1.6 |    1.54 |          2 |     1.92 | False |
| narwhals           | types-fix-unsafe         |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     1.91 | False |
| narwhals           | types-infer-basedpyright |    21.4 |        47.2 |  2.2 |    1.58 |          3 |     1.96 | False |
| narwhals           | types-infer-ty           |    20.8 |        45.7 |  2.2 |    1.57 |          3 |      2.0 | False |
| narwhals           | types-infer-pyrefly      |    20.8 |        44.8 |  2.2 |    1.65 |          3 |     1.96 | False |
| narwhals           | types-infer-trace        |    37.5 |        60.6 |  1.6 |    1.55 |          2 |     1.91 | False |
| narwhals           | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| xarray             | check                    |     7.2 |         0.4 |  0.1 |    0.09 |          2 |     1.77 | False |
| xarray             | fix-certain              |    55.3 |       111.3 |  2.0 |    1.53 |          2 |     2.41 | False |
| xarray             | fix-likely               |    69.9 |       146.7 |  2.1 |    1.78 |          3 |     3.17 | False |
| xarray             | fix-unsafe               |   131.8 |       168.9 |  1.3 |    1.79 |          2 |     3.15 | False |
| xarray             | infer-basedpyright       |   344.3 |       536.6 |  1.6 |    5.22 |          1 |     1.64 | False |
| xarray             | infer-ty                 |   201.7 |       349.5 |  1.7 |    3.99 |          1 |     1.64 | False |
| xarray             | infer-pyrefly            |   175.0 |       258.2 |  1.5 |    4.27 |          1 |     1.69 | False |
| xarray             | census                   |    28.4 |        51.4 |  1.8 |    1.35 |          2 |     1.77 | False |
| xarray             | coverage                 |     2.4 |         6.8 |  2.8 |    0.47 |          3 |      0.6 | False |
| xarray             | timing                   |    60.5 |        83.8 |  1.4 |    1.35 |          2 |     1.77 | False |
| xarray             | traced                   |    77.3 |       234.9 |  3.0 |    2.06 |          4 |     3.25 | False |
| xarray             | tests-released           |    16.0 |       104.1 |  6.5 |    1.97 |          8 |     2.47 | False |
| xarray             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.47 | False |
| xarray             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      2.5 | False |
| xarray             | infer-union              |   198.1 |       626.1 |  3.2 |    7.23 |          3 |     3.45 | False |
| xarray             | tests-infer-union        |    17.0 |       109.0 |  6.4 |    1.97 |          8 |     2.47 | False |
| xarray             | tests                    |     2.6 |         2.5 |  1.0 |    0.17 |          2 |     0.21 | False |
| litestar           | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.57 | False |
| litestar           | fix-certain              |     8.2 |        18.1 |  2.2 |    0.69 |          3 |     0.86 | False |
| litestar           | fix-likely               |     9.8 |        20.7 |  2.1 |    0.92 |          3 |     1.17 | False |
| litestar           | fix-unsafe               |    31.7 |        30.5 |  1.0 |    0.81 |          2 |     0.95 | False |
| litestar           | infer-basedpyright       |    68.7 |       131.9 |  1.9 |    4.27 |          1 |     0.59 | False |
| litestar           | infer-ty                 |    22.9 |        42.3 |  1.8 |     1.5 |          1 |     0.31 | False |
| litestar           | infer-pyrefly            |    46.4 |        56.5 |  1.2 |    2.17 |          1 |     0.59 | False |
| litestar           | census                   |     3.6 |         6.8 |  1.9 |    0.45 |          2 |     0.57 | False |
| litestar           | coverage                 |     0.8 |         1.7 |  2.1 |    0.21 |          3 |     0.26 | False |
| litestar           | timing                   |     7.4 |        11.1 |  1.5 |    0.45 |          2 |     0.57 | False |
| litestar           | traced                   |    40.9 |       187.5 |  4.6 |    4.27 |          6 |     5.39 | False |
| litestar           | tests-released           |    41.2 |       134.3 |  3.3 |    3.81 |          7 |     4.84 | False |
| litestar           | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.62 | False |
| litestar           | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     4.77 | False |
| litestar           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     4.84 | False |
| litestar           | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     4.76 | False |
| litestar           | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     4.72 | False |
| litestar           | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     4.79 | False |
| litestar           | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     4.76 | False |
| litestar           | infer-union              |    43.3 |       168.4 |  3.9 |    3.54 |          2 |      1.2 | False |
| litestar           | tests-infer-union        |    47.3 |       159.3 |  3.4 |    3.76 |          6 |     4.71 | False |
| litestar           | tests                    |     2.2 |         2.0 |  0.9 |    0.17 |          2 |     0.21 | False |
| litestar           | types-released           |    54.8 |        73.5 |  1.3 |    2.04 |          1 |     2.52 | False |
| litestar           | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     2.52 | False |
| litestar           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     2.52 | False |
| litestar           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     2.45 | False |
| litestar           | types-infer-basedpyright |    42.3 |        66.3 |  1.6 |    1.86 |          2 |     2.35 | False |
| litestar           | types-infer-ty           |    34.5 |        57.7 |  1.7 |     1.9 |          2 |     2.35 | False |
| litestar           | types-infer-pyrefly      |    42.1 |        63.0 |  1.5 |    1.88 |          2 |     2.35 | False |
| litestar           | types-infer-trace        |    43.9 |        66.6 |  1.5 |    1.87 |          2 |     2.32 | False |
| litestar           | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| stripe             | check                    |     5.0 |         0.2 |  0.0 |    0.04 |          3 |     0.91 | False |
| stripe             | fix-certain              |    20.9 |        58.9 |  2.8 |    0.93 |          3 |     1.14 | False |
| stripe             | fix-likely               |    25.6 |        66.0 |  2.6 |    1.04 |          3 |     1.34 | False |
| stripe             | fix-unsafe               |    28.0 |        72.2 |  2.6 |    1.06 |          3 |     1.37 | False |
| stripe             | infer-basedpyright       |  1678.3 |      2765.1 |  1.6 |    3.78 |          2 |     1.14 | False |
| stripe             | infer-ty                 |    48.3 |        97.4 |  2.0 |    2.01 |          1 |     0.72 | False |
| stripe             | infer-pyrefly            |    51.8 |       106.3 |  2.1 |    2.65 |          1 |     0.82 | False |
| stripe             | census                   |     7.2 |        17.9 |  2.5 |    0.72 |          3 |     0.91 | False |
| stripe             | coverage                 |     2.6 |         7.7 |  3.0 |    0.38 |          3 |     0.47 | False |
| stripe             | timing                   |    34.3 |        46.3 |  1.3 |    0.72 |          2 |     0.91 | False |
| celery             | check                    |     6.6 |        10.4 |  1.6 |    0.96 |          2 |     1.21 | False |
| celery             | fix-certain              |    20.4 |        30.6 |  1.5 |    1.19 |          2 |     1.51 | False |
| celery             | fix-likely               |    19.6 |        34.4 |  1.8 |    1.26 |          2 |     1.69 | False |
| celery             | fix-unsafe               |    31.8 |        37.0 |  1.2 |    1.23 |          1 |     1.57 | False |
| celery             | infer-basedpyright       |    66.1 |       119.3 |  1.8 |    4.06 |          1 |     1.59 | False |
| celery             | infer-ty                 |    28.5 |        46.7 |  1.6 |    1.77 |          1 |     0.79 | False |
| celery             | infer-pyrefly            |    29.6 |        47.1 |  1.6 |    1.98 |          2 |     1.59 | False |
| celery             | census                   |     6.6 |         1.0 |  0.2 |    0.05 |          2 |     1.21 | False |
| celery             | coverage                 |     1.0 |         1.8 |  1.8 |    0.22 |          3 |     0.27 | False |
| celery             | timing                   |    49.7 |        35.0 |  0.7 |     1.0 |          1 |     1.24 | False |
| celery             | traced                   |    87.0 |       118.3 |  1.4 |    3.99 |          2 |     6.09 | False |
| celery             | tests-released           |    50.8 |        61.4 |  1.2 |    3.44 |          2 |     5.17 | False |
| celery             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     5.17 | False |
| celery             | tests-fix-likely         |     0.6 |         0.2 |  0.3 |    0.03 |          2 |     5.05 | False |
| celery             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     5.17 | False |
| celery             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     5.17 | False |
| celery             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     5.17 | False |
| celery             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     5.17 | False |
| celery             | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          2 |      5.0 | False |
| celery             | infer-union              |    96.2 |       166.1 |  1.7 |    3.45 |          1 |     0.83 | False |
| celery             | tests-infer-union        |    43.7 |        60.4 |  1.4 |    3.35 |          2 |     5.12 | False |
| celery             | tests                    |     2.8 |         2.6 |  0.9 |    0.17 |          2 |     0.27 | False |
| optuna             | check                    |     5.0 |         9.9 |  2.0 |    0.77 |          2 |     0.95 | False |
| optuna             | fix-certain              |    15.4 |        28.9 |  1.9 |     1.2 |          2 |     1.49 | False |
| optuna             | fix-likely               |    23.6 |        47.0 |  2.0 |    1.66 |          3 |     2.07 | False |
| optuna             | fix-unsafe               |    24.1 |        42.6 |  1.8 |    1.24 |          2 |     1.55 | False |
| optuna             | infer-basedpyright       |   105.1 |       177.3 |  1.7 |     5.5 |          1 |     1.31 | False |
| optuna             | infer-ty                 |    90.6 |        98.2 |  1.1 |    2.77 |          1 |     1.04 | False |
| optuna             | infer-pyrefly            |    89.1 |        98.4 |  1.1 |    3.15 |          2 |     2.11 | False |
| optuna             | census                   |     1.8 |         0.6 |  0.3 |    0.05 |          2 |     0.95 | False |
| optuna             | coverage                 |     1.0 |         1.9 |  1.9 |    0.21 |          2 |     0.26 | False |
| optuna             | timing                   |    12.6 |        17.3 |  1.4 |    0.76 |          2 |     0.95 | False |
| optuna             | traced                   |   166.4 |      1733.0 | 10.4 |    4.72 |          8 |     6.09 | False |
| optuna             | tests-released           |   188.4 |      1898.1 | 10.1 |    3.79 |          8 |      4.9 | False |
| optuna             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.89 | False |
| optuna             | infer-union              |    60.9 |       189.3 |  3.1 |    4.33 |          1 |     1.05 | False |
| optuna             | tests-infer-union        |   190.4 |      1923.8 | 10.1 |    3.83 |          8 |     4.92 | False |
| optuna             | tests                    |     3.0 |         2.9 |  1.0 |    0.17 |          2 |     0.21 | False |
| optuna             | types-released           |    14.7 |         7.6 |  0.5 |     0.5 |          1 |     0.64 | False |
| optuna             | types-fix-certain        |     1.2 |         0.4 |  0.3 |    0.04 |          1 |     0.46 | False |
| optuna             | types-fix-likely         |    11.0 |         6.1 |  0.6 |    0.37 |          1 |     0.46 | False |
| optuna             | types-fix-unsafe         |     0.8 |         0.3 |  0.4 |    0.04 |          1 |     0.59 | False |
| optuna             | types-infer-basedpyright |    12.4 |         6.8 |  0.5 |    0.37 |          1 |     0.46 | False |
| optuna             | types-infer-ty           |     7.8 |         6.3 |  0.8 |    0.39 |          1 |     0.47 | False |
| optuna             | types-infer-pyrefly      |     7.2 |         6.5 |  0.9 |    0.41 |          1 |     0.49 | False |
| optuna             | types-infer-trace        |     5.8 |         4.8 |  0.8 |    0.37 |          1 |      0.5 | False |
| optuna             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| dask               | check                    |    17.4 |         0.5 |  0.0 |    0.09 |          2 |     2.25 | False |
| dask               | fix-certain              |    63.8 |       134.3 |  2.1 |    1.93 |          2 |     2.96 | False |
| dask               | fix-likely               |   140.3 |       225.0 |  1.6 |    2.42 |          2 |      3.9 | False |
| dask               | fix-unsafe               |    96.5 |       186.5 |  1.9 |    2.22 |          2 |      3.8 | False |
| dask               | infer-basedpyright       |   294.1 |       793.6 |  2.7 |    8.23 |          2 |      2.7 | False |
| dask               | infer-ty                 |   190.2 |       409.6 |  2.2 |    4.81 |          1 |     1.99 | False |
| dask               | infer-pyrefly            |   171.2 |       341.5 |  2.0 |    5.38 |          1 |      2.1 | False |
| dask               | census                   |    30.6 |        58.1 |  1.9 |    1.71 |          2 |     2.25 | False |
| dask               | coverage                 |     1.8 |         5.2 |  2.9 |    0.47 |          3 |      0.6 | False |
| dask               | timing                   |    79.5 |       111.1 |  1.4 |    1.71 |          2 |     2.25 | False |
| dask               | traced                   |   197.4 |      1182.2 |  6.0 |    4.58 |          8 |     6.07 | False |
| dask               | tests-released           |   185.8 |       969.1 |  5.2 |    4.15 |          8 |     5.56 | False |
| dask               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.56 | False |
| dask               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.76 | False |
| dask               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.56 | False |
| dask               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.82 | False |
| dask               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.64 | False |
| dask               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     5.52 | False |
| dask               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      5.4 | False |
| dask               | infer-union              |   257.9 |       719.8 |  2.8 |    8.44 |          4 |    11.69 | False |
| dask               | tests-infer-union        |   186.8 |       972.0 |  5.2 |    4.25 |          8 |     5.34 | False |
| dask               | tests                    |     2.6 |         2.4 |  0.9 |    0.17 |          2 |     0.21 | False |
| mypy               | check                    |     4.6 |        13.9 |  3.0 |    0.54 |          2 |     0.69 | False |
| mypy               | fix-certain              |    13.0 |        43.8 |  3.4 |    0.79 |          4 |     1.07 | False |
| mypy               | fix-likely               |    32.1 |        71.5 |  2.2 |    0.97 |          4 |     1.25 | False |
| mypy               | fix-unsafe               |    36.7 |        68.7 |  1.9 |     0.9 |          2 |     1.19 | False |
| mypy               | infer-basedpyright       |    54.6 |       167.8 |  3.1 |    3.76 |          1 |     0.66 | False |
| mypy               | infer-ty                 |    38.4 |        98.9 |  2.6 |    2.08 |          2 |     1.24 | False |
| mypy               | infer-pyrefly            |    33.6 |        90.4 |  2.7 |    2.15 |          2 |     1.24 | False |
| mypy               | census                   |     7.2 |         3.0 |  0.4 |     0.1 |          2 |     0.69 | False |
| mypy               | coverage                 |     2.0 |         5.8 |  2.9 |    0.37 |          3 |     0.46 | False |
| mypy               | timing                   |    17.8 |        27.6 |  1.6 |    0.54 |          2 |     0.69 | False |
| mypy               | traced                   |   369.0 |      2269.8 |  6.2 |    6.42 |          7 |     7.96 | False |
| mypy               | tests-released           |   262.0 |      1931.9 |  7.4 |    5.86 |          8 |     7.55 | False |
| mypy               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.55 | False |
| mypy               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.47 | False |
| mypy               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.55 | False |
| mypy               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.55 | False |
| mypy               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.55 | False |
| mypy               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.55 | False |
| mypy               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     7.65 | False |
| mypy               | infer-union              |    46.8 |       192.3 |  4.1 |    3.86 |          2 |     0.86 | False |
| mypy               | tests-infer-union        |   259.6 |      1882.4 |  7.3 |    6.34 |          8 |     7.75 | False |
| mypy               | tests                    |     3.0 |         2.8 |  0.9 |    0.17 |          2 |     0.21 | False |
| mypy               | types-released           |    14.2 |        30.6 |  2.2 |    0.63 |          3 |     0.77 | False |
| mypy               | types-fix-certain        |     8.4 |        22.5 |  2.7 |    0.62 |          3 |     0.77 | False |
| mypy               | types-fix-likely         |     9.0 |        21.9 |  2.4 |    0.49 |          3 |     0.79 | False |
| mypy               | types-fix-unsafe         |     0.6 |         0.5 |  0.8 |    0.05 |          3 |     0.77 | False |
| mypy               | types-infer-basedpyright |    10.0 |        25.7 |  2.6 |    0.62 |          3 |     0.77 | False |
| mypy               | types-infer-ty           |     6.6 |        16.5 |  2.5 |     0.5 |          3 |     0.62 | False |
| mypy               | types-infer-pyrefly      |     6.8 |        16.6 |  2.4 |    0.49 |          3 |     0.62 | False |
| mypy               | types-infer-trace        |     9.2 |        24.1 |  2.6 |    0.63 |          3 |     0.77 | False |
| mypy               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |

The likely fixes the unsafe fixes leave out or write otherwise, where there are any (the fixes
interact, so unsafe isn't likely with more):

| corpus     | likely | absent from unsafe | annotated otherwise |
| ---------- | -----: | -----------------: | ------------------: |
| matplotlib |  9,806 |                  0 |                   1 |

The fixes whose bindings typed after aren't those typed before and those fixed, where they differ (a
fix that didn't make its binding typed):

| corpus | fix                | typed before | fixed | typed after | short |
| ------ | ------------------ | -----------: | ----: | ----------: | ----: |
| sphinx | certain            |          929 | 3,417 |       4,345 |     1 |
| sphinx | likely             |          929 | 3,980 |       4,908 |     1 |
| sphinx | unsafe             |          929 | 4,364 |       5,292 |     1 |
| sphinx | infer-basedpyright |          929 | 5,099 |       6,027 |     1 |
| sphinx | infer-ty           |          929 | 5,213 |       6,141 |     1 |
| sphinx | infer-pyrefly      |          929 | 5,329 |       6,257 |     1 |
| sphinx | infer-trace        |          929 | 4,364 |       5,292 |     1 |
| mypy   | unsafe             |        2,300 | 7,502 |       9,801 |     1 |
| mypy   | infer-basedpyright |        2,300 | 9,138 |      11,436 |     2 |
| mypy   | infer-ty           |        2,300 | 9,445 |      11,743 |     2 |
| mypy   | infer-pyrefly      |        2,300 | 9,662 |      11,960 |     2 |
| mypy   | infer-trace        |        2,300 | 7,502 |       9,801 |     1 |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus             | released                                                              | traced                                                                | same failures |
| ------------------ | --------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------- |
| django             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            | 5 expected failures, 5 failures, 17,595 ran, 1,149 skipped            | False         |
| sqlalchemy         | 29,521 passed, 975 skipped                                            | 29,521 passed, 975 skipped                                            | True          |
| pydantic           | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      | True          |
| pandas             | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               | True          |
| structlog          | 24 failed, 860 passed, 37 skipped                                     | 24 failed, 860 passed, 37 skipped                                     | True          |
| attrs              | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          | True          |
| click              | 1,991 passed, 24 skipped, 1 xfailed                                   | 1,991 passed, 24 skipped, 1 xfailed                                   | True          |
| hypercorn          | 2 failed, 194 passed                                                  | 2 failed, 194 passed                                                  | True          |
| starlette          | 1,271 passed, 2 skipped, 2 xfailed                                    | 1,271 passed, 2 skipped, 2 xfailed                                    | True          |
| werkzeug           | 1 failed, 979 passed, 1 skipped                                       | 1 failed, 979 passed, 1 skipped                                       | True          |
| mkdocs             | 2 errors, 2 failures, 724 ran, 4 skipped                              | 2 errors, 2 failures, 724 ran, 4 skipped                              | True          |
| httpx              | 1 failed, 1,416 passed, 1 skipped                                     | 1 failed, 1,416 passed, 1 skipped                                     | True          |
| black              | 519 passed, 1 skipped                                                 | 519 passed, 1 skipped                                                 | True          |
| fastapi            | 3,551 passed, 17 skipped, 4 xfailed                                   | 3,551 passed, 17 skipped, 4 xfailed                                   | True          |
| cattrs             | 994 passed, 15 xfailed                                                | 994 passed, 15 xfailed                                                | True          |
| pytest             | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  | True          |
| botocore           | 4,600 passed, 96 skipped                                              | 4,600 passed, 96 skipped                                              | True          |
| uvicorn            | 1,350 passed, 12 skipped                                              | 1,350 passed, 12 skipped                                              | True          |
| mcp                | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          | False         |
| requests           | 617 passed, 15 skipped, 1 xpassed                                     | 617 passed, 15 skipped, 1 xpassed                                     | True          |
| rich               | 1 failed, 955 passed, 25 skipped                                      | 956 passed, 25 skipped                                                | False         |
| urllib3            | 2,418 passed, 288 skipped, 4 xfailed                                  | 2,418 passed, 288 skipped, 4 xfailed                                  | True          |
| sqlmodel           | 1 failed, 267 passed                                                  | 1 failed, 267 passed                                                  | True          |
| marshmallow        | 1,188 passed                                                          | 1,188 passed                                                          | True          |
| pdm                | 1 failed, 1,471 passed, 1 skipped                                     | 1 failed, 1,471 passed, 1 skipped                                     | True          |
| strawberry-graphql | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           | False         |
| pygments           | 5,330 passed, 16 skipped                                              | 5,330 passed, 16 skipped                                              | True          |
| streamlink         | 9 error, 15 failed, 7,233 passed, 36 skipped                          | 9 error, 15 failed, 7,233 passed, 36 skipped                          | True          |
| sphinx             | 8 failed, 2,393 passed, 23 skipped                                    | 8 failed, 2,393 passed, 23 skipped                                    | True          |
| tox                | 6 error, 17 failed, 8,525 passed, 31 skipped                          | 6 error, 17 failed, 8,525 passed, 31 skipped                          | True          |
| trio               | 871 passed, 23 skipped, 3 xfailed                                     | 871 passed, 23 skipped, 3 xfailed                                     | True          |
| langchain-core     | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              | False         |
| pint               | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | True          |
| altair             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | True          |
| seaborn            | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | False         |
| aiohttp            | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | True          |
| websockets         | 2,589 ran, 8 skipped                                                  | 2,589 ran, 8 skipped                                                  | True          |
| anyio              | 3,824 passed, 19 skipped, 5 xfailed                                   | 3,824 passed, 19 skipped, 5 xfailed                                   | True          |
| zarr               | 8,422 passed, 1,205 skipped, 4 xfailed                                | 8,422 passed, 1,205 skipped, 4 xfailed                                | True          |
| joblib             | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         | 10 failed, 1,482 passed, 45 skipped, 4 xpassed                        | False         |
| networkx           | 10,083 passed, 62 skipped, 741 xfailed                                | 10,083 passed, 62 skipped, 741 xfailed                                | True          |
| nibabel            | 19 error, 110 failed, 5,167 passed, 303 skipped, 40 xfailed           | 19 error, 110 failed, 5,167 passed, 303 skipped, 40 xfailed           | False         |
| narwhals           | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | True          |
| xarray             | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed | 3 error, 3 failed, 6,333 passed, 9,626 skipped, 11 xfailed, 4 xpassed | False         |
| litestar           | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           | True          |
| celery             | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | True          |
| optuna             | 12 error, 263 failed, 4,207 passed, 43 skipped                        | 12 error, 263 failed, 4,207 passed, 43 skipped                        | False         |
| dask               | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | 5 failed, 16,196 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | False         |
| mypy               | 14,464 passed, 366 skipped, 12 xfailed                                | 14,464 passed, 366 skipped, 12 xfailed                                | True          |

- standard library, mega+dev, infer-basedpyright: held 11.76 GB beside other steps
- standard library, mega+dev, infer-ty: held 9.67 GB beside other steps
- standard library, mega+dev, infer-pyrefly: held 9.29 GB beside other steps
- django, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so
  its seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- pydantic, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, infer-basedpyright: held 10.37 GB beside other steps
- pandas, mega+dev, infer-ty: held 8.21 GB beside other steps
- pandas, mega+dev, infer-pyrefly: held 9.38 GB beside other steps
- pandas, mega+dev, traced: held 16.34 GB beside other steps
- pandas, mega+dev, tests-released: held 14.62 GB beside other steps
- pandas, mega+dev, infer-union: held 10.01 GB beside other steps
- pandas, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, tests-infer-union: held 14.54 GB beside other steps
- structlog, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- structlog, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- structlog, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- attrs, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, mega+dev, infer-union: ty's hints for 2 of 4 rounds came from the store, so its seconds
  measure less of the checker
- click, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- hypercorn, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- starlette, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- werkzeug, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: ty's hints for 2 of 4 rounds came from the store, so its seconds
  measure less of the checker
- httpx, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- black, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- cattrs, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, mega+dev, infer-union: ty's hints for 2 of 4 rounds came from the store, so its seconds
  measure less of the checker
- pytest, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: ty's hints for 1 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so
  its seconds measure less of the checker
- botocore, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- botocore, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- uvicorn, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mcp, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mcp, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- requests, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- requests, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- marshmallow, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pdm, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- strawberry-graphql, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pygments, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- streamlink, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- streamlink, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- streamlink, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- tox, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- trio, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- trio, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- langchain-core, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: basedpyright's hints for 2 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: pyrefly's hints for 2 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pint, mega+dev, infer-union: ty's hints for 2 of 6 rounds came from the store, so its seconds
  measure less of the checker
- altair, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- seaborn, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- aiohttp, mega+dev, infer-union: basedpyright's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: pyrefly's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: ty's hints for 1 of 4 rounds came from the store, so its seconds
  measure less of the checker
- websockets, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- websockets, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- websockets, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- zarr, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- joblib, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- networkx, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so
  its seconds measure less of the checker
- networkx, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- networkx, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- nibabel, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- narwhals, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- narwhals, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- narwhals, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- xarray, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- litestar, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- litestar, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- litestar, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- celery, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- optuna, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-basedpyright: held 8.23 GB beside other steps
- dask, mega+dev, infer-union: held 8.44 GB beside other steps
- dask, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- dask, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mypy, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
