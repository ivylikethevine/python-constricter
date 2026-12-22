# Mega corpora

The run `mega` (`python -m tests.corpus`) on mega: constricter 0.4.7.dev1+gfa6079225.d20261118
(`4fa958a7572c`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 92 minutes. Timings don't compare across machines, nor their seconds across runs, taken
beside the other steps: their instructions do.

Offences per code at `suffocate`, with `all-scopes` (Python 3.14.7); the total row gives each code's
share of them:

| Corpus                | Version      | constricter |  Files |        `LVA001` |      `LVA002` | `LVA003` |       `LVA004` |     `LVA005` |     `LVA006` |  `LVA009` | `LVA010` |  `LVA011` |   Total |
| --------------------- | ------------ | ----------- | -----: | --------------: | ------------: | -------: | -------------: | -----------: | -----------: | --------: | -------: | --------: | ------: |
| standard library      | 3.14.7       | mega+dev    |  1,867 |          88,565 |        12,334 |        0 |         12,772 |           57 |           14 |         8 |        0 |         0 | 113,750 |
| django                | 5.2.20       | mega+dev    |    885 |           9,951 |         2,172 |        0 |          5,093 |            0 |            0 |         1 |        0 |         0 |  17,217 |
| sqlalchemy            | 2.1.4        | mega+dev    |    258 |           8,825 |         1,636 |        0 |          2,471 |          572 |          128 |         2 |        0 |         1 |  13,635 |
| pydantic              | 2.14.0       | mega+dev    |    105 |           2,072 |           440 |        0 |            605 |          184 |           15 |         0 |        0 |         0 |   3,316 |
| pandas                | 3.0.6        | mega+dev    |  1,420 |          73,367 |         2,778 |        0 |          1,648 |          134 |            2 |         1 |        0 |         1 |  77,931 |
| twisted               | 12.3.0       | mega+dev    |    819 |          13,310 |         1,349 |        0 |          3,215 |            0 |            0 |         0 |        0 |         0 |  17,874 |
| pip                   | 20.3.4       | mega+dev    |    366 |           5,902 |         1,150 |        0 |          1,871 |            0 |            0 |         0 |        0 |         0 |   8,923 |
| handson-ml3           | ef1c9f5ab110 | mega+dev    |     29 |             373 |           121 |        0 |          1,458 |            0 |            0 |         0 |        0 |         0 |   1,952 |
| machine-learning-book | 63bee951ca45 | mega+dev    |     70 |             865 |           334 |        0 |          2,117 |            0 |            0 |         0 |        0 |         0 |   3,316 |
| structlog             | 26.1.0       | mega+dev    |     21 |             156 |            47 |        0 |            113 |           12 |            1 |         0 |        0 |         0 |     329 |
| attrs                 | 26.1.0       | mega+dev    |     13 |             285 |            50 |        0 |             58 |            2 |            0 |         1 |        0 |         0 |     396 |
| click                 | 8.5.0        | mega+dev    |     17 |             481 |            58 |        0 |             68 |           28 |            1 |         0 |        0 |         0 |     636 |
| hypercorn             | 0.18.0       | mega+dev    |     39 |             220 |            67 |        0 |             68 |            8 |            0 |         0 |        0 |         0 |     363 |
| starlette             | 1.7.0        | mega+dev    |     36 |             499 |            99 |        0 |            146 |           18 |            0 |         0 |        0 |         0 |     762 |
| werkzeug              | 3.1.9        | mega+dev    |     52 |             835 |           235 |        0 |            223 |           15 |            1 |         0 |        0 |         0 |   1,309 |
| mkdocs                | 1.6.1        | mega+dev    |     61 |           1,674 |           198 |        0 |            459 |            8 |            0 |         0 |        0 |         0 |   2,339 |
| httpx                 | 0.28.1       | mega+dev    |     23 |             395 |           112 |        0 |             62 |            1 |            0 |         0 |        0 |         0 |     570 |
| black                 | 26.10.0      | mega+dev    |     25 |             996 |           232 |        0 |             45 |            5 |            4 |         0 |        0 |         0 |   1,282 |
| fastapi               | 0.142.2      | mega+dev    |     52 |             586 |           105 |        0 |             51 |           98 |            5 |         0 |        0 |         0 |     845 |
| cattrs                | 26.2.1       | mega+dev    |     36 |             420 |            70 |        0 |             30 |            9 |            1 |         0 |        0 |         0 |     530 |
| pytest                | 9.1.1        | mega+dev    |     78 |           2,363 |           470 |        0 |            167 |           33 |            9 |         0 |        0 |         0 |   3,042 |
| botocore              | 1.43.108     | mega+dev    |     76 |           2,825 |           367 |        0 |            594 |            2 |            0 |         0 |        0 |         0 |   3,788 |
| uvicorn               | 0.54.0       | mega+dev    |     45 |             363 |            71 |        0 |             55 |           11 |            4 |         0 |        0 |         0 |     504 |
| mcp                   | 2.3.0        | mega+dev    |    124 |           1,356 |           173 |        0 |            191 |          105 |            8 |         0 |        0 |         0 |   1,833 |
| requests              | 2.34.2       | mega+dev    |     19 |             305 |            62 |        0 |             32 |           10 |            0 |         0 |        0 |         0 |     409 |
| rich                  | 15.0.0       | mega+dev    |    100 |           1,612 |           258 |        0 |            308 |            6 |            7 |         0 |        0 |         0 |   2,191 |
| urllib3               | 2.8.0        | mega+dev    |     36 |             443 |            57 |        0 |            134 |            5 |            1 |         2 |        0 |         0 |     642 |
| sqlmodel              | 0.0.48       | mega+dev    |     16 |              86 |            18 |        0 |             21 |           17 |            0 |         0 |        0 |         0 |     142 |
| marshmallow           | 4.3.1        | mega+dev    |     14 |             147 |            50 |        0 |            105 |           20 |            3 |         0 |        0 |         0 |     325 |
| textual               | 8.2.8        | mega+dev    |    247 |           4,979 |           718 |        0 |            786 |           31 |           26 |         0 |        0 |         0 |   6,540 |
| pdm                   | 2.29.2       | mega+dev    |    128 |           2,114 |           417 |        0 |            182 |           39 |            2 |         0 |        0 |         0 |   2,754 |
| strawberry-graphql    | 0.332.0      | mega+dev    |    244 |           1,436 |           243 |        0 |            127 |          138 |            2 |         0 |        0 |         0 |   1,946 |
| pygments              | 2.21.0       | mega+dev    |    343 |           1,124 |           539 |        0 |          6,003 |            0 |            0 |         0 |        0 |         0 |   7,666 |
| streamlink            | 8.6.1        | mega+dev    |    227 |           2,080 |           310 |        0 |            639 |           37 |           11 |         0 |        0 |         0 |   3,077 |
| sphinx                | 9.1.0        | mega+dev    |    243 |           5,505 |         1,336 |        1 |          1,131 |           73 |           29 |         5 |        0 |         3 |   8,083 |
| tox                   | 4.64.9       | mega+dev    |    129 |           1,369 |           286 |        0 |            107 |           18 |            5 |         0 |        0 |         0 |   1,785 |
| trio                  | 0.34.0       | mega+dev    |    144 |           2,540 |           245 |        0 |            199 |           39 |            2 |         0 |        0 |         0 |   3,025 |
| langchain-core        | 1.7.0        | mega+dev    |    182 |           2,872 |           632 |        0 |            226 |          188 |           10 |         0 |        0 |         0 |   3,928 |
| matplotlib            | 3.11.2       | mega+dev    |    256 |          20,464 |         2,224 |        0 |          1,392 |            7 |            4 |         3 |        0 |         1 |  24,095 |
| healthchecks          | 5.1          | mega+dev    |    662 |           4,390 |           196 |        0 |          1,064 |            7 |            1 |         0 |        0 |         0 |   5,658 |
| mealie                | 3.33.0       | mega+dev    |    490 |           2,722 |           530 |        0 |            775 |           71 |            5 |         0 |        0 |         0 |   4,103 |
| llms-from-scratch     | 5c086406c49b | mega+dev    |    223 |           6,958 |           911 |        0 |          2,040 |            0 |            0 |         0 |        0 |         0 |   9,909 |
| readthedocs           | 2026.12.15   | mega+dev    |    985 |           9,215 |           670 |        0 |          4,251 |            3 |            0 |         9 |        0 |         0 |  14,148 |
| polar                 | ed009e8e55a9 | mega+dev    |  1,231 |          12,730 |         1,400 |        0 |          2,409 |          263 |           54 |         0 |        0 |         5 |  16,861 |
| beets                 | 2.15.0       | mega+dev    |     71 |           1,142 |           292 |        0 |            260 |           16 |           11 |         0 |        0 |         2 |   1,723 |
| ctfd                  | 3.8.9        | mega+dev    |    178 |           1,954 |           166 |        0 |            730 |            4 |            0 |         1 |        0 |         0 |   2,855 |
| babybuddy             | 2.11.0       | mega+dev    |    215 |           1,578 |           148 |        0 |          1,294 |            1 |            0 |         0 |        0 |         0 |   3,021 |
| inventree             | 1.7.7        | mega+dev    |    659 |          10,222 |         1,695 |        0 |          5,373 |           37 |            1 |         5 |        0 |         0 |  17,333 |
| yt-dlp                | 2026.12.12   | mega+dev    |  1,044 |          19,350 |         2,435 |        0 |          6,953 |            4 |            0 |         0 |        0 |         0 |  28,742 |
| pint                  | 0.26.1       | mega+dev    |    109 |           2,591 |           297 |        0 |            190 |           14 |            2 |         0 |        0 |         0 |   3,094 |
| altair                | 6.3.0        | mega+dev    |     55 |             814 |           130 |        0 |            756 |           60 |            8 |         0 |        0 |         0 |   1,768 |
| seaborn               | 0.13.2       | mega+dev    |     54 |           2,361 |           370 |        0 |            164 |           23 |            3 |         0 |        0 |         0 |   2,921 |
| aiohttp               | 3.14.4       | mega+dev    |     54 |           1,307 |           195 |        0 |            355 |           13 |            5 |         2 |        0 |         0 |   1,877 |
| websockets            | 17.2         | mega+dev    |     52 |             605 |            85 |        0 |            101 |            0 |            0 |         0 |        0 |         0 |     791 |
| anyio                 | 4.15.1       | mega+dev    |     46 |             615 |            77 |        0 |             23 |           27 |            6 |         0 |        0 |         0 |     748 |
| zarr                  | 3.4.0        | mega+dev    |     98 |           1,874 |           370 |        0 |            167 |           26 |           35 |         0 |        0 |         0 |   2,472 |
| joblib                | 1.6.0        | mega+dev    |     73 |           1,842 |           158 |        0 |            239 |            1 |            0 |         0 |        0 |         0 |   2,240 |
| networkx              | 3.7          | mega+dev    |    583 |          18,854 |         3,221 |        0 |            381 |            7 |            0 |         0 |        0 |         0 |  22,463 |
| nibabel               | 5.4.2        | mega+dev    |    229 |           6,504 |         1,032 |        0 |            930 |            5 |            1 |         0 |        0 |         0 |   8,472 |
| narwhals              | 2.26.0       | mega+dev    |    162 |           2,775 |           106 |        0 |            231 |           62 |            5 |         0 |        0 |         0 |   3,179 |
| xarray                | 2026.9.0     | mega+dev    |    199 |          18,968 |         1,599 |        0 |            777 |          255 |           20 |         0 |        0 |         0 |  21,619 |
| litestar              | 2.24.0       | mega+dev    |    374 |           1,474 |           306 |        0 |            125 |          166 |           12 |         4 |        0 |         0 |   2,087 |
| stripe                | 16.0.0       | mega+dev    |  1,460 |           1,772 |            49 |        0 |          1,536 |           16 |          854 |         0 |        0 |         0 |   4,227 |
| celery                | 5.6.3        | mega+dev    |    161 |           2,202 |           331 |        0 |          1,214 |            0 |            0 |         2 |        0 |         0 |   3,749 |
| optuna                | 5.0.0        | mega+dev    |    220 |           2,740 |           446 |        0 |            409 |           28 |            4 |         0 |        0 |         0 |   3,627 |
| dask                  | 2026.8.0     | mega+dev    |    361 |          20,748 |         1,691 |        0 |          1,732 |           75 |            5 |         2 |        0 |         1 |  24,254 |
| mypy                  | 2.4.0        | mega+dev    |    195 |           9,008 |         2,197 |        0 |            196 |           58 |           45 |         0 |        1 |         1 |  11,506 |
| **Total**             |              | mega+dev    | 19,088 | 431,075 (75.8%) | 53,166 (9.4%) | 1 (0.0%) | 79,647 (14.0%) | 3,172 (0.6%) | 1,372 (0.2%) | 48 (0.0%) | 1 (0.0%) | 15 (0.0%) | 568,497 |

Errors / warnings at each level, by the version's own rules and defaults; what `--fix` fixed, what
`--likely` guessed on top and what `--unsafe-fixes` did (each also as a share of the offences at
`suffocate`; the likely guesses are among the guessed), files a fix broke, and what a second pass
would still fix, with every guess and with the likely ones:

| Corpus                | constricter |   `relaxed` |         `strict` |     `constrict` | `suffocate` |           Fixed |         Likely |         Guessed | Broken | Left | Left, likely |
| --------------------- | ----------- | ----------: | ---------------: | --------------: | ----------: | --------------: | -------------: | --------------: | -----: | ---: | -----------: |
| standard library      | mega+dev    | 0 / 113,679 | 101,337 / 12,413 |    113,679 / 71 | 113,750 / 0 |  37,451 (32.9%) |   7,903 (6.9%) |  14,294 (12.6%) |      0 |    0 |            0 |
| django                | mega+dev    |  0 / 17,217 |   15,044 / 2,173 |      17,217 / 0 |  17,217 / 0 |   2,628 (15.3%) |     893 (5.2%) |   2,897 (16.8%) |      0 |    0 |            1 |
| sqlalchemy            | mega+dev    |  0 / 12,934 |   11,296 / 2,339 |    12,934 / 701 |  13,635 / 0 |   2,193 (16.1%) |     476 (3.5%) |    1,153 (8.5%) |      0 |    0 |            0 |
| pydantic              | mega+dev    |   0 / 3,117 |      2,677 / 639 |     3,117 / 199 |   3,316 / 0 |   1,203 (36.3%) |     158 (4.8%) |     414 (12.5%) |      0 |    0 |            0 |
| pandas                | mega+dev    |  0 / 77,794 |   75,015 / 2,916 |    77,794 / 137 |  77,931 / 0 |  18,234 (23.4%) | 27,819 (35.7%) |  30,700 (39.4%) |      0 |    0 |            0 |
| twisted               | mega+dev    |  0 / 17,874 |   16,525 / 1,349 |      17,874 / 0 |  17,874 / 0 |   2,435 (13.6%) |  3,851 (21.5%) |   4,830 (27.0%) |      0 |    0 |            0 |
| pip                   | mega+dev    |   0 / 8,923 |    7,773 / 1,150 |       8,923 / 0 |   8,923 / 0 |   2,243 (25.1%) |     642 (7.2%) |   1,344 (15.1%) |      0 |    0 |            0 |
| handson-ml3           | mega+dev    |   0 / 1,952 |      1,831 / 121 |       1,952 / 0 |   1,952 / 0 |     284 (14.5%) |    288 (14.8%) |     294 (15.1%) |      0 |    0 |            0 |
| machine-learning-book | mega+dev    |   0 / 3,316 |      2,982 / 334 |       3,316 / 0 |   3,316 / 0 |     608 (18.3%) |    515 (15.5%) |     620 (18.7%) |      0 |    0 |            0 |
| structlog             | mega+dev    |     0 / 316 |         269 / 60 |        316 / 13 |     329 / 0 |      98 (29.8%) |      17 (5.2%) |       28 (8.5%) |      0 |    0 |            0 |
| attrs                 | mega+dev    |     0 / 394 |         343 / 53 |         394 / 2 |     396 / 0 |      93 (23.5%) |      11 (2.8%) |       14 (3.5%) |      0 |    0 |            0 |
| click                 | mega+dev    |     0 / 607 |         549 / 87 |        607 / 29 |     636 / 0 |     311 (48.9%) |      37 (5.8%) |      64 (10.1%) |      0 |    0 |            0 |
| hypercorn             | mega+dev    |     0 / 355 |         288 / 75 |         355 / 8 |     363 / 0 |     137 (37.7%) |      25 (6.9%) |      59 (16.3%) |      0 |    0 |            0 |
| starlette             | mega+dev    |     0 / 744 |        645 / 117 |        744 / 18 |     762 / 0 |     322 (42.3%) |     78 (10.2%) |     117 (15.4%) |      0 |    0 |            0 |
| werkzeug              | mega+dev    |   0 / 1,293 |      1,058 / 251 |      1,293 / 16 |   1,309 / 0 |     545 (41.6%) |      84 (6.4%) |     139 (10.6%) |      0 |    0 |            0 |
| mkdocs                | mega+dev    |   0 / 2,331 |      2,133 / 206 |       2,331 / 8 |   2,339 / 0 |     828 (35.4%) |    464 (19.8%) |     580 (24.8%) |      0 |    0 |            0 |
| httpx                 | mega+dev    |     0 / 569 |        457 / 113 |         569 / 1 |     570 / 0 |     240 (42.1%) |     70 (12.3%) |      84 (14.7%) |      0 |    0 |            0 |
| black                 | mega+dev    |   0 / 1,273 |      1,041 / 241 |       1,273 / 9 |   1,282 / 0 |     714 (55.7%) |    134 (10.5%) |     170 (13.3%) |      0 |    0 |            0 |
| fastapi               | mega+dev    |     0 / 742 |        637 / 208 |       742 / 103 |     845 / 0 |     265 (31.4%) |      45 (5.3%) |       71 (8.4%) |      0 |    0 |            0 |
| cattrs                | mega+dev    |     0 / 520 |         450 / 80 |        520 / 10 |     530 / 0 |     114 (21.5%) |      40 (7.5%) |      53 (10.0%) |      0 |    0 |            0 |
| pytest                | mega+dev    |   0 / 3,000 |      2,530 / 512 |      3,000 / 42 |   3,042 / 0 |   1,381 (45.4%) |     166 (5.5%) |     313 (10.3%) |      0 |    0 |            0 |
| botocore              | mega+dev    |   0 / 3,786 |      3,419 / 369 |       3,786 / 2 |   3,788 / 0 |     548 (14.5%) |     205 (5.4%) |     651 (17.2%) |      0 |    0 |            0 |
| uvicorn               | mega+dev    |     0 / 489 |         418 / 86 |        489 / 15 |     504 / 0 |     236 (46.8%) |      33 (6.5%) |      57 (11.3%) |      0 |    0 |            0 |
| mcp                   | mega+dev    |   0 / 1,720 |      1,547 / 286 |     1,720 / 113 |   1,833 / 0 |     720 (39.3%) |     167 (9.1%) |     248 (13.5%) |      0 |    0 |            0 |
| requests              | mega+dev    |     0 / 399 |         337 / 72 |        399 / 10 |     409 / 0 |      96 (23.5%) |      11 (2.7%) |       16 (3.9%) |      0 |    0 |            0 |
| rich                  | mega+dev    |   0 / 2,178 |      1,920 / 271 |      2,178 / 13 |   2,191 / 0 |   1,022 (46.6%) |    309 (14.1%) |     433 (19.8%) |      0 |    0 |            0 |
| urllib3               | mega+dev    |     0 / 636 |         577 / 65 |         636 / 6 |     642 / 0 |     259 (40.3%) |      43 (6.7%) |      79 (12.3%) |      0 |    0 |            0 |
| sqlmodel              | mega+dev    |     0 / 125 |         107 / 35 |        125 / 17 |     142 / 0 |       11 (7.7%) |       5 (3.5%) |       10 (7.0%) |      0 |    0 |            0 |
| marshmallow           | mega+dev    |     0 / 302 |         252 / 73 |        302 / 23 |     325 / 0 |      51 (15.7%) |       5 (1.5%) |      52 (16.0%) |      0 |    0 |            0 |
| textual               | mega+dev    |   0 / 6,483 |      5,765 / 775 |      6,483 / 57 |   6,540 / 0 |   2,834 (43.3%) |     534 (8.2%) |     781 (11.9%) |      0 |    0 |            0 |
| pdm                   | mega+dev    |   0 / 2,713 |      2,296 / 458 |      2,713 / 41 |   2,754 / 0 |   1,247 (45.3%) |     231 (8.4%) |     368 (13.4%) |      0 |    0 |            0 |
| strawberry-graphql    | mega+dev    |   0 / 1,806 |      1,563 / 383 |     1,806 / 140 |   1,946 / 0 |     662 (34.0%) |     191 (9.8%) |     241 (12.4%) |      0 |    0 |            0 |
| pygments              | mega+dev    |   0 / 7,666 |      7,127 / 539 |       7,666 / 0 |   7,666 / 0 |      736 (9.6%) |     122 (1.6%) |   4,617 (60.2%) |      0 |    0 |            0 |
| streamlink            | mega+dev    |   0 / 3,029 |      2,719 / 358 |      3,029 / 48 |   3,077 / 0 |     889 (28.9%) |     149 (4.8%) |     601 (19.5%) |      0 |    0 |            0 |
| sphinx                | mega+dev    |   0 / 7,978 |    6,636 / 1,447 |     7,977 / 106 |   8,083 / 0 |   3,441 (42.6%) |     580 (7.2%) |     946 (11.7%) |      0 |    0 |            0 |
| tox                   | mega+dev    |   0 / 1,762 |      1,476 / 309 |      1,762 / 23 |   1,785 / 0 |     995 (55.7%) |     112 (6.3%) |      162 (9.1%) |      0 |    0 |            0 |
| trio                  | mega+dev    |   0 / 2,984 |      2,739 / 286 |      2,984 / 41 |   3,025 / 0 |   1,117 (36.9%) |    336 (11.1%) |     393 (13.0%) |      0 |    0 |            0 |
| langchain-core        | mega+dev    |   0 / 3,730 |      3,098 / 830 |     3,730 / 198 |   3,928 / 0 |   1,705 (43.4%) |     196 (5.0%) |      311 (7.9%) |      0 |    0 |            0 |
| matplotlib            | mega+dev    |  0 / 24,083 |   21,856 / 2,239 |     24,083 / 12 |  24,095 / 0 |   7,664 (31.8%) |   2,166 (9.0%) |   3,543 (14.7%) |      0 |    0 |            0 |
| healthchecks          | mega+dev    |   0 / 5,650 |      5,454 / 204 |       5,650 / 8 |   5,658 / 0 |   1,597 (28.2%) |     530 (9.4%) |   2,110 (37.3%) |      0 |    0 |            0 |
| mealie                | mega+dev    |   0 / 4,027 |      3,497 / 606 |      4,027 / 76 |   4,103 / 0 |   1,731 (42.2%) |    530 (12.9%) |     707 (17.2%) |      0 |    0 |            0 |
| llms-from-scratch     | mega+dev    |   0 / 9,909 |      8,998 / 911 |       9,909 / 0 |   9,909 / 0 |   1,992 (20.1%) |     727 (7.3%) |      841 (8.5%) |      0 |    0 |            0 |
| readthedocs           | mega+dev    |  0 / 14,145 |     13,466 / 682 |      14,145 / 3 |  14,148 / 0 |   1,593 (11.3%) |     716 (5.1%) |   1,882 (13.3%) |      0 |    0 |            0 |
| polar                 | mega+dev    |  0 / 16,539 |   15,139 / 1,722 |    16,539 / 322 |  16,861 / 0 |   5,507 (32.7%) |     809 (4.8%) |    1,313 (7.8%) |      0 |    0 |            0 |
| beets                 | mega+dev    |   0 / 1,694 |      1,402 / 321 |      1,694 / 29 |   1,723 / 0 |     806 (46.8%) |     148 (8.6%) |     251 (14.6%) |      0 |    0 |            0 |
| ctfd                  | mega+dev    |   0 / 2,851 |      2,684 / 171 |       2,851 / 4 |   2,855 / 0 |     305 (10.7%) |     262 (9.2%) |     561 (19.6%) |      0 |    0 |            0 |
| babybuddy             | mega+dev    |   0 / 3,020 |      2,872 / 149 |       3,020 / 1 |   3,021 / 0 |      251 (8.3%) |     164 (5.4%) |     446 (14.8%) |      0 |    0 |            0 |
| inventree             | mega+dev    |  0 / 17,295 |   15,595 / 1,738 |     17,295 / 38 |  17,333 / 0 |   2,648 (15.3%) |     606 (3.5%) |   2,838 (16.4%) |      0 |    0 |            0 |
| yt-dlp                | mega+dev    |  0 / 28,738 |   26,303 / 2,439 |      28,738 / 4 |  28,742 / 0 |    2,176 (7.6%) |     470 (1.6%) |   4,631 (16.1%) |      0 |    0 |            0 |
| pint                  | mega+dev    |   0 / 3,078 |      2,781 / 313 |      3,078 / 16 |   3,094 / 0 |     650 (21.0%) |     280 (9.0%) |     328 (10.6%) |      0 |    0 |            0 |
| altair                | mega+dev    |   0 / 1,700 |      1,570 / 198 |      1,700 / 68 |   1,768 / 0 |     389 (22.0%) |      52 (2.9%) |       65 (3.7%) |      0 |    0 |            0 |
| seaborn               | mega+dev    |   0 / 2,895 |      2,525 / 396 |      2,895 / 26 |   2,921 / 0 |     658 (22.5%) |     165 (5.6%) |     310 (10.6%) |      0 |    0 |            0 |
| aiohttp               | mega+dev    |   0 / 1,859 |      1,662 / 215 |      1,859 / 18 |   1,877 / 0 |     722 (38.5%) |     160 (8.5%) |     274 (14.6%) |      0 |    0 |            0 |
| websockets            | mega+dev    |     0 / 791 |         706 / 85 |         791 / 0 |     791 / 0 |     364 (46.0%) |     87 (11.0%) |     130 (16.4%) |      0 |    0 |            0 |
| anyio                 | mega+dev    |     0 / 715 |        638 / 110 |        715 / 33 |     748 / 0 |     230 (30.7%) |      41 (5.5%) |       69 (9.2%) |      0 |    0 |            0 |
| zarr                  | mega+dev    |   0 / 2,411 |      2,041 / 431 |      2,411 / 61 |   2,472 / 0 |   1,169 (47.3%) |      79 (3.2%) |      137 (5.5%) |      0 |    0 |            0 |
| joblib                | mega+dev    |   0 / 2,239 |      2,081 / 159 |       2,239 / 1 |   2,240 / 0 |     525 (23.4%) |     200 (8.9%) |     308 (13.8%) |      0 |    0 |            0 |
| networkx              | mega+dev    |  0 / 22,456 |   19,235 / 3,228 |      22,456 / 7 |  22,463 / 0 |   3,975 (17.7%) |  2,276 (10.1%) |   2,676 (11.9%) |      0 |    0 |            0 |
| nibabel               | mega+dev    |   0 / 8,466 |    7,434 / 1,038 |       8,466 / 6 |   8,472 / 0 |   1,877 (22.2%) |    887 (10.5%) |   1,518 (17.9%) |      0 |    0 |            0 |
| narwhals              | mega+dev    |   0 / 3,112 |      3,006 / 173 |      3,112 / 67 |   3,179 / 0 |   1,100 (34.6%) |      81 (2.5%) |      132 (4.2%) |      0 |    0 |            0 |
| xarray                | mega+dev    |  0 / 21,344 |   19,745 / 1,874 |    21,344 / 275 |  21,619 / 0 |   4,822 (22.3%) |  5,722 (26.5%) |   6,654 (30.8%) |      0 |    0 |            0 |
| litestar              | mega+dev    |   0 / 1,909 |      1,599 / 488 |     1,909 / 178 |   2,087 / 0 |     653 (31.3%) |     129 (6.2%) |      203 (9.7%) |      0 |    0 |            0 |
| stripe                | mega+dev    |   0 / 3,357 |      3,308 / 919 |     3,357 / 870 |   4,227 / 0 |     781 (18.5%) |     167 (4.0%) |     671 (15.9%) |      0 |    0 |            0 |
| celery                | mega+dev    |   0 / 3,749 |      3,416 / 333 |       3,749 / 0 |   3,749 / 0 |     508 (13.6%) |     153 (4.1%) |      372 (9.9%) |      0 |    0 |            0 |
| optuna                | mega+dev    |   0 / 3,595 |      3,149 / 478 |      3,595 / 32 |   3,627 / 0 |   1,584 (43.7%) |     235 (6.5%) |     445 (12.3%) |      0 |    0 |            0 |
| dask                  | mega+dev    |  0 / 24,173 |   22,480 / 1,774 |     24,173 / 81 |  24,254 / 0 |   3,278 (13.5%) |   2,096 (8.6%) |   3,388 (14.0%) |      0 |    0 |            0 |
| mypy                  | mega+dev    |  0 / 11,401 |    9,204 / 2,301 |    11,401 / 105 |  11,506 / 0 |   5,783 (50.3%) |  1,330 (11.6%) |   1,721 (15.0%) |      0 |    0 |            0 |
| **Total**             | mega+dev    | 0 / 563,937 | 510,722 / 57,774 | 563,936 / 4,561 | 568,497 / 0 | 144,234 (25.4%) | 68,213 (12.0%) | 106,728 (18.8%) |      0 |    0 |            1 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus                | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| --------------------- | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| standard library      | mega+dev    |              1.2% |         33.7% |            40.6% |                  46.2% | +32.6 pts, 32.9% of untyped | +45.0 pts, 45.5% of untyped |
| django                | mega+dev    |              0.0% |         15.3% |            20.5% |                  32.1% | +15.3 pts, 15.3% of untyped | +32.1 pts, 32.1% of untyped |
| sqlalchemy            | mega+dev    |             15.3% |         29.6% |            32.7% |                  37.1% | +14.3 pts, 16.9% of untyped | +21.9 pts, 25.8% of untyped |
| pydantic              | mega+dev    |             22.4% |         52.4% |            56.3% |                  62.7% | +29.9 pts, 38.6% of untyped | +40.2 pts, 51.9% of untyped |
| pandas                | mega+dev    |              1.6% |         24.7% |            59.9% |                  63.5% | +23.1 pts, 23.4% of untyped | +61.9 pts, 62.9% of untyped |
| twisted               | mega+dev    |              0.0% |         13.6% |            35.2% |                  40.6% | +13.6 pts, 13.6% of untyped | +40.6 pts, 40.6% of untyped |
| pip                   | mega+dev    |              1.5% |         26.3% |            33.3% |                  41.1% | +24.7 pts, 25.1% of untyped | +39.6 pts, 40.2% of untyped |
| handson-ml3           | mega+dev    |              0.0% |         14.5% |            29.3% |                  29.6% | +14.5 pts, 14.5% of untyped | +29.6 pts, 29.6% of untyped |
| machine-learning-book | mega+dev    |              0.0% |         18.3% |            33.9% |                  37.0% | +18.3 pts, 18.3% of untyped | +37.0 pts, 37.0% of untyped |
| structlog             | mega+dev    |             25.6% |         48.7% |            52.7% |                  55.3% | +23.1 pts, 31.0% of untyped | +29.6 pts, 39.9% of untyped |
| attrs                 | mega+dev    |              0.8% |         24.2% |            27.0% |                  27.8% | +23.5 pts, 23.7% of untyped | +27.0 pts, 27.2% of untyped |
| click                 | mega+dev    |             31.5% |         66.5% |            70.7% |                  73.7% | +35.1 pts, 51.2% of untyped | +42.3 pts, 61.7% of untyped |
| hypercorn             | mega+dev    |             32.4% |         58.5% |            63.2% |                  69.7% | +26.1 pts, 38.6% of untyped | +37.3 pts, 55.2% of untyped |
| starlette             | mega+dev    |             10.3% |         49.1% |            58.5% |                  63.2% | +38.8 pts, 43.3% of untyped | +53.0 pts, 59.0% of untyped |
| werkzeug              | mega+dev    |             14.3% |         50.4% |            56.0% |                  59.6% | +36.1 pts, 42.2% of untyped | +45.3 pts, 52.9% of untyped |
| mkdocs                | mega+dev    |              4.5% |         38.4% |            57.4% |                  62.2% | +33.9 pts, 35.5% of untyped | +57.6 pts, 60.4% of untyped |
| httpx                 | mega+dev    |              6.3% |         45.8% |            57.3% |                  59.6% | +39.5 pts, 42.2% of untyped | +53.4 pts, 56.9% of untyped |
| black                 | mega+dev    |             15.9% |         63.1% |            71.9% |                  74.3% | +47.2 pts, 56.1% of untyped | +58.4 pts, 69.4% of untyped |
| fastapi               | mega+dev    |             42.0% |         62.7% |            66.2% |                  68.3% | +20.7 pts, 35.7% of untyped | +26.3 pts, 45.3% of untyped |
| cattrs                | mega+dev    |              7.0% |         27.4% |            34.5% |                  36.9% | +20.4 pts, 21.9% of untyped | +29.9 pts, 32.1% of untyped |
| pytest                | mega+dev    |             12.1% |         52.5% |            57.4% |                  61.7% | +40.4 pts, 46.0% of untyped | +49.6 pts, 56.4% of untyped |
| botocore              | mega+dev    |              0.5% |         14.9% |            20.3% |                  32.0% | +14.4 pts, 14.5% of untyped | +31.5 pts, 31.7% of untyped |
| uvicorn               | mega+dev    |             23.6% |         60.5% |            65.6% |                  69.4% | +36.9 pts, 48.3% of untyped | +45.8 pts, 59.9% of untyped |
| mcp                   | mega+dev    |             30.7% |         59.7% |            66.5% |                  69.7% | +29.0 pts, 41.9% of untyped | +39.0 pts, 56.3% of untyped |
| requests              | mega+dev    |             28.6% |         45.8% |            47.8% |                  48.7% | +17.2 pts, 24.1% of untyped | +20.0 pts, 28.1% of untyped |
| rich                  | mega+dev    |             13.4% |         54.1% |            66.3% |                  71.3% | +40.6 pts, 46.9% of untyped | +57.8 pts, 66.8% of untyped |
| urllib3               | mega+dev    |             25.8% |         56.1% |            61.2% |                  65.4% | +30.3 pts, 40.9% of untyped | +39.5 pts, 53.3% of untyped |
| sqlmodel              | mega+dev    |             23.8% |         30.5% |            33.5% |                  36.6% |   +6.7 pts, 8.8% of untyped | +12.8 pts, 16.8% of untyped |
| marshmallow           | mega+dev    |             20.1% |         33.6% |            34.9% |                  47.4% | +13.5 pts, 16.9% of untyped | +27.2 pts, 34.1% of untyped |
| textual               | mega+dev    |             15.6% |         52.5% |            59.4% |                  62.6% | +36.9 pts, 43.7% of untyped | +47.1 pts, 55.8% of untyped |
| pdm                   | mega+dev    |             11.7% |         52.2% |            59.7% |                  64.2% | +40.5 pts, 45.9% of untyped | +52.5 pts, 59.4% of untyped |
| strawberry-graphql    | mega+dev    |             30.1% |         55.7% |            63.1% |                  65.0% | +25.6 pts, 36.7% of untyped | +35.0 pts, 50.0% of untyped |
| pygments              | mega+dev    |              0.0% |          9.6% |            11.2% |                  69.8% |   +9.6 pts, 9.6% of untyped | +69.8 pts, 69.8% of untyped |
| streamlink            | mega+dev    |             42.8% |         59.6% |            62.4% |                  70.9% | +16.8 pts, 29.3% of untyped | +28.2 pts, 49.2% of untyped |
| sphinx                | mega+dev    |             10.4% |         49.1% |            55.6% |                  59.7% | +38.6 pts, 43.2% of untyped | +49.3 pts, 55.0% of untyped |
| tox                   | mega+dev    |             16.0% |         63.4% |            68.8% |                  71.2% | +47.4 pts, 56.5% of untyped | +55.1 pts, 65.7% of untyped |
| trio                  | mega+dev    |             15.0% |         46.7% |            56.2% |                  57.8% | +31.6 pts, 37.2% of untyped | +42.8 pts, 50.3% of untyped |
| langchain-core        | mega+dev    |             20.6% |         56.9% |            61.1% |                  63.5% | +36.3 pts, 45.7% of untyped | +42.9 pts, 54.0% of untyped |
| matplotlib            | mega+dev    |              0.7% |         32.3% |            41.3% |                  46.9% | +31.6 pts, 31.8% of untyped | +46.2 pts, 46.5% of untyped |
| healthchecks          | mega+dev    |              3.7% |         31.0% |            40.0% |                  66.9% | +27.2 pts, 28.3% of untyped | +63.2 pts, 65.6% of untyped |
| mealie                | mega+dev    |             36.9% |         64.0% |            72.3% |                  75.1% | +27.1 pts, 43.0% of untyped | +38.2 pts, 60.5% of untyped |
| llms-from-scratch     | mega+dev    |              0.1% |         20.2% |            27.5% |                  28.7% | +20.1 pts, 20.1% of untyped | +28.6 pts, 28.6% of untyped |
| readthedocs           | mega+dev    |              0.9% |         12.0% |            17.0% |                  25.2% | +11.2 pts, 11.3% of untyped | +24.3 pts, 24.6% of untyped |
| polar                 | mega+dev    |             34.8% |         56.5% |            59.7% |                  61.7% | +21.7 pts, 33.3% of untyped | +26.9 pts, 41.2% of untyped |
| beets                 | mega+dev    |             17.8% |         56.9% |            64.1% |                  69.1% | +39.1 pts, 47.6% of untyped | +51.3 pts, 62.4% of untyped |
| ctfd                  | mega+dev    |              3.5% |         13.9% |            22.7% |                  32.8% | +10.3 pts, 10.7% of untyped | +29.3 pts, 30.4% of untyped |
| babybuddy             | mega+dev    |              0.3% |          8.6% |            14.0% |                  23.3% |   +8.3 pts, 8.3% of untyped | +23.0 pts, 23.1% of untyped |
| inventree             | mega+dev    |              1.8% |         16.9% |            20.3% |                  33.0% | +15.0 pts, 15.3% of untyped | +31.1 pts, 31.7% of untyped |
| yt-dlp                | mega+dev    |              0.4% |          7.9% |             9.5% |                  24.0% |   +7.5 pts, 7.6% of untyped | +23.6 pts, 23.7% of untyped |
| pint                  | mega+dev    |              5.1% |         25.1% |            33.8% |                  35.2% | +20.0 pts, 21.1% of untyped | +30.2 pts, 31.8% of untyped |
| altair                | mega+dev    |             49.7% |         61.2% |            62.8% |                  63.1% | +11.5 pts, 22.9% of untyped | +13.4 pts, 26.7% of untyped |
| seaborn               | mega+dev    |              6.9% |         28.1% |            33.4% |                  38.0% | +21.2 pts, 22.7% of untyped | +31.1 pts, 33.4% of untyped |
| aiohttp               | mega+dev    |             23.7% |         53.3% |            59.9% |                  64.6% | +29.7 pts, 38.9% of untyped | +40.9 pts, 53.6% of untyped |
| websockets            | mega+dev    |             13.8% |         53.5% |            63.0% |                  67.6% | +39.7 pts, 46.0% of untyped | +53.8 pts, 62.5% of untyped |
| anyio                 | mega+dev    |             27.8% |         51.0% |            55.2% |                  58.0% | +23.2 pts, 32.2% of untyped | +30.2 pts, 41.8% of untyped |
| zarr                  | mega+dev    |             21.7% |         59.7% |            62.2% |                  64.1% | +38.0 pts, 48.5% of untyped | +42.4 pts, 54.2% of untyped |
| joblib                | mega+dev    |              0.0% |         23.5% |            32.4% |                  37.2% | +23.4 pts, 23.4% of untyped | +37.2 pts, 37.2% of untyped |
| networkx              | mega+dev    |              0.3% |         17.9% |            28.0% |                  29.8% | +17.7 pts, 17.7% of untyped | +29.5 pts, 29.6% of untyped |
| nibabel               | mega+dev    |              1.0% |         22.9% |            33.3% |                  40.7% | +22.0 pts, 22.2% of untyped | +39.7 pts, 40.1% of untyped |
| narwhals              | mega+dev    |             21.7% |         49.3% |            51.3% |                  52.6% | +27.6 pts, 35.3% of untyped | +30.9 pts, 39.5% of untyped |
| xarray                | mega+dev    |              4.6% |         26.2% |            51.7% |                  55.9% | +21.6 pts, 22.6% of untyped | +51.3 pts, 53.8% of untyped |
| litestar              | mega+dev    |             44.9% |         63.8% |            67.5% |                  69.7% | +18.9 pts, 34.3% of untyped | +24.7 pts, 44.9% of untyped |
| stripe                | mega+dev    |             89.5% |         92.0% |            92.5% |                  94.1% |  +2.4 pts, 23.3% of untyped |  +4.5 pts, 43.3% of untyped |
| celery                | mega+dev    |              0.4% |         13.9% |            18.0% |                  23.8% | +13.5 pts, 13.6% of untyped | +23.4 pts, 23.5% of untyped |
| optuna                | mega+dev    |              7.5% |         48.2% |            54.3% |                  59.7% | +40.7 pts, 44.0% of untyped | +52.2 pts, 56.4% of untyped |
| dask                  | mega+dev    |              1.1% |         14.5% |            23.1% |                  28.3% | +13.4 pts, 13.6% of untyped | +27.3 pts, 27.6% of untyped |
| mypy                  | mega+dev    |             16.8% |         59.0% |            68.7% |                  71.5% | +42.2 pts, 50.7% of untyped | +54.8 pts, 65.8% of untyped |
| **Total**             | mega+dev    |             10.9% |         33.7% |            44.5% |                  50.5% | +22.8 pts, 25.6% of untyped | +39.7 pts, 44.5% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus                | fix                |  fixed | certain | likely |  guess | broken | left |  typed | bindings | seconds |
| --------------------- | ------------------ | -----: | ------: | -----: | -----: | -----: | ---: | -----: | -------: | ------: |
| standard library      | certain            | 37,451 |  37,451 |        |        |      0 |    0 | 38,780 |  115,001 |    77.8 |
| standard library      | likely             | 45,354 |  37,961 |  7,393 |        |      0 |    0 | 46,683 |  115,001 |   155.7 |
| standard library      | unsafe             | 51,745 |  37,459 |  7,383 |  6,903 |      0 |    0 | 53,074 |  115,001 |   131.2 |
| standard library      | infer-basedpyright | 59,397 |  37,461 |  7,489 | 14,447 |      0 |    4 | 60,726 |  115,001 |   158.7 |
| standard library      | infer-ty           | 57,580 |  37,489 |  7,523 | 12,568 |      0 |    1 | 58,909 |  115,001 |   186.1 |
| standard library      | infer-pyrefly      | 59,854 |  37,450 |  7,552 | 14,852 |      0 |    9 | 61,183 |  115,001 |   168.9 |
| django                | certain            |  2,628 |   2,628 |        |        |      0 |    0 |  2,633 |   17,221 |    13.1 |
| django                | likely             |  3,521 |   2,642 |    879 |        |      0 |    1 |  3,526 |   17,221 |    17.8 |
| django                | unsafe             |  5,525 |   2,629 |    877 |  2,019 |      0 |    0 |  5,530 |   17,221 |    48.2 |
| django                | infer-basedpyright |  5,918 |   2,622 |    871 |  2,425 |      0 |    0 |  5,923 |   17,221 |    58.7 |
| django                | infer-ty           |  5,739 |   2,629 |    879 |  2,231 |      0 |    0 |  5,744 |   17,221 |    42.0 |
| django                | infer-pyrefly      |  6,205 |   2,617 |    879 |  2,709 |      0 |    0 |  6,210 |   17,221 |    49.4 |
| django                | infer-trace        |  6,066 |   2,629 |    890 |  2,547 |      0 |    0 |  6,071 |   17,221 |    24.6 |
| sqlalchemy            | certain            |  2,193 |   2,193 |        |        |      0 |    0 |  4,528 |   15,304 |    32.5 |
| sqlalchemy            | likely             |  2,669 |   2,201 |    468 |        |      0 |    0 |  5,004 |   15,304 |    40.5 |
| sqlalchemy            | unsafe             |  3,346 |   2,193 |    468 |    685 |      0 |    0 |  5,681 |   15,304 |    39.5 |
| sqlalchemy            | infer-basedpyright |  4,053 |   2,195 |    493 |  1,365 |      0 |    0 |  6,388 |   15,304 |    41.2 |
| sqlalchemy            | infer-ty           |  3,997 |   2,196 |    484 |  1,317 |      0 |    0 |  6,332 |   15,304 |    38.9 |
| sqlalchemy            | infer-pyrefly      |  4,324 |   2,195 |    490 |  1,639 |      0 |    0 |  6,659 |   15,304 |    34.3 |
| sqlalchemy            | infer-trace        |  3,497 |   2,193 |    469 |    835 |      0 |    0 |  5,832 |   15,304 |    20.5 |
| pydantic              | certain            |  1,203 |   1,203 |        |        |      0 |    0 |  2,105 |    4,019 |     2.9 |
| pydantic              | likely             |  1,361 |   1,208 |    153 |        |      0 |    0 |  2,263 |    4,019 |     5.0 |
| pydantic              | unsafe             |  1,617 |   1,203 |    152 |    262 |      0 |    0 |  2,519 |    4,019 |     4.6 |
| pydantic              | infer-basedpyright |  1,835 |   1,204 |    151 |    480 |      0 |    0 |  2,737 |    4,019 |     7.6 |
| pydantic              | infer-ty           |  1,784 |   1,204 |    148 |    432 |      0 |    0 |  2,686 |    4,019 |     6.2 |
| pydantic              | infer-pyrefly      |  1,867 |   1,204 |    148 |    515 |      0 |    0 |  2,769 |    4,019 |     6.8 |
| pydantic              | infer-trace        |  1,618 |   1,203 |    152 |    263 |      0 |    0 |  2,520 |    4,019 |    11.8 |
| pandas                | certain            | 18,234 |  18,234 |        |        |      0 |    0 | 19,503 |   79,062 |    82.3 |
| pandas                | likely             | 46,053 |  18,487 | 27,566 |        |      0 |    0 | 47,322 |   79,062 |   219.3 |
| pandas                | unsafe             | 48,934 |  18,233 | 27,510 |  3,191 |      0 |    0 | 50,203 |   79,062 |   225.5 |
| pandas                | infer-basedpyright | 51,161 |  18,221 | 27,518 |  5,422 |      0 |    0 | 52,430 |   79,062 |   474.7 |
| pandas                | infer-ty           | 51,143 |  18,233 | 27,517 |  5,393 |      0 |    0 | 52,412 |   79,062 |   291.1 |
| pandas                | infer-pyrefly      | 52,141 |  18,218 | 27,500 |  6,423 |      0 |    0 | 53,410 |   79,062 |   254.3 |
| pandas                | infer-trace        | 50,188 |  18,237 | 27,355 |  4,596 |      0 |    0 | 51,457 |   79,062 |   161.8 |
| twisted               | certain            |  2,435 |   2,435 |        |        |      0 |    0 |  2,435 |   17,874 |     7.7 |
| twisted               | likely             |  6,286 |   2,479 |  3,807 |        |      0 |    0 |  6,286 |   17,874 |    14.8 |
| twisted               | unsafe             |  7,265 |   2,434 |  3,806 |  1,025 |      0 |    0 |  7,265 |   17,874 |    13.0 |
| twisted               | infer-basedpyright |  8,604 |   2,435 |  3,806 |  2,363 |      0 |    0 |  8,604 |   17,874 |    26.9 |
| twisted               | infer-ty           |  7,647 |   2,434 |  3,808 |  1,405 |      0 |    0 |  7,647 |   17,874 |    35.6 |
| twisted               | infer-pyrefly      |  8,467 |   2,434 |  3,810 |  2,223 |      0 |    0 |  8,467 |   17,874 |    16.2 |
| pip                   | certain            |  2,243 |   2,243 |        |        |      0 |    0 |  2,380 |    9,064 |     6.6 |
| pip                   | likely             |  2,885 |   2,261 |    624 |        |      0 |    0 |  3,022 |    9,064 |    12.2 |
| pip                   | unsafe             |  3,587 |   2,243 |    624 |    720 |      0 |    0 |  3,724 |    9,064 |     9.9 |
| pip                   | infer-basedpyright |  4,303 |   2,244 |    620 |  1,439 |      0 |    2 |  4,440 |    9,064 |    25.6 |
| pip                   | infer-ty           |  3,875 |   2,244 |    627 |  1,004 |      0 |    5 |  4,012 |    9,064 |    17.5 |
| pip                   | infer-pyrefly      |  4,198 |   2,242 |    631 |  1,325 |      0 |    0 |  4,335 |    9,064 |    16.9 |
| handson-ml3           | certain            |    284 |     284 |        |        |      0 |    0 |    284 |    1,952 |     2.4 |
| handson-ml3           | likely             |    572 |     286 |    286 |        |      0 |    0 |    572 |    1,952 |     4.6 |
| handson-ml3           | unsafe             |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     4.0 |
| handson-ml3           | infer-basedpyright |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     3.7 |
| handson-ml3           | infer-ty           |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     4.0 |
| handson-ml3           | infer-pyrefly      |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     3.7 |
| machine-learning-book | certain            |    608 |     608 |        |        |      0 |    0 |    608 |    3,316 |    12.8 |
| machine-learning-book | likely             |  1,123 |     614 |    509 |        |      0 |    0 |  1,123 |    3,316 |    34.1 |
| machine-learning-book | unsafe             |  1,228 |     608 |    507 |    113 |      0 |    0 |  1,228 |    3,316 |    14.9 |
| machine-learning-book | infer-basedpyright |  1,254 |     607 |    510 |    137 |      0 |    0 |  1,254 |    3,316 |    25.8 |
| machine-learning-book | infer-ty           |  1,241 |     607 |    509 |    125 |      0 |    0 |  1,241 |    3,316 |    24.3 |
| machine-learning-book | infer-pyrefly      |  1,249 |     607 |    508 |    134 |      0 |    0 |  1,249 |    3,316 |    37.5 |
| structlog             | certain            |     98 |      98 |        |        |      0 |    0 |    207 |      425 |     1.0 |
| structlog             | likely             |    115 |      98 |     17 |        |      0 |    0 |    224 |      425 |     0.9 |
| structlog             | unsafe             |    126 |      98 |     17 |     11 |      0 |    0 |    235 |      425 |     1.2 |
| structlog             | infer-basedpyright |    150 |      98 |     17 |     35 |      0 |    0 |    259 |      425 |     1.8 |
| structlog             | infer-ty           |    137 |      98 |     17 |     22 |      0 |    0 |    246 |      425 |     2.2 |
| structlog             | infer-pyrefly      |    147 |      98 |     17 |     32 |      0 |    0 |    256 |      425 |     1.5 |
| structlog             | infer-trace        |    126 |      98 |     17 |     11 |      0 |    0 |    235 |      425 |     1.3 |
| attrs                 | certain            |     93 |      93 |        |        |      0 |    0 |     96 |      396 |     1.2 |
| attrs                 | likely             |    104 |      93 |     11 |        |      0 |    0 |    107 |      396 |     1.0 |
| attrs                 | unsafe             |    107 |      93 |     11 |      3 |      0 |    0 |    110 |      396 |     1.7 |
| attrs                 | infer-basedpyright |    126 |      93 |     11 |     22 |      0 |    0 |    129 |      396 |     2.5 |
| attrs                 | infer-ty           |    118 |      93 |     11 |     14 |      0 |    0 |    121 |      396 |     1.7 |
| attrs                 | infer-pyrefly      |    123 |      93 |     11 |     19 |      0 |    0 |    126 |      396 |     2.2 |
| attrs                 | infer-trace        |    110 |      93 |     12 |      5 |      0 |    0 |    113 |      396 |     0.9 |
| click                 | certain            |    311 |     311 |        |        |      0 |    0 |    590 |      887 |     0.6 |
| click                 | likely             |    348 |     311 |     37 |        |      0 |    0 |    627 |      887 |     1.4 |
| click                 | unsafe             |    375 |     311 |     37 |     27 |      0 |    0 |    654 |      887 |     1.9 |
| click                 | infer-basedpyright |    437 |     311 |     34 |     92 |      0 |    0 |    716 |      887 |     1.9 |
| click                 | infer-ty           |    453 |     311 |     31 |    111 |      0 |    0 |    732 |      887 |     2.0 |
| click                 | infer-pyrefly      |    460 |     311 |     34 |    115 |      0 |    0 |    739 |      887 |     3.7 |
| click                 | infer-trace        |    375 |     311 |     37 |     27 |      0 |    0 |    654 |      887 |     2.2 |
| hypercorn             | certain            |    137 |     137 |        |        |      0 |    0 |    307 |      525 |     1.0 |
| hypercorn             | likely             |    162 |     137 |     25 |        |      0 |    0 |    332 |      525 |     0.8 |
| hypercorn             | unsafe             |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     2.3 |
| hypercorn             | infer-basedpyright |    223 |     137 |     20 |     66 |      0 |    0 |    393 |      525 |     3.4 |
| hypercorn             | infer-ty           |    232 |     137 |     20 |     75 |      0 |    0 |    402 |      525 |     1.0 |
| hypercorn             | infer-pyrefly      |    248 |     138 |     25 |     85 |      0 |    0 |    418 |      525 |     1.8 |
| hypercorn             | infer-trace        |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     2.4 |
| starlette             | certain            |    322 |     322 |        |        |      0 |    0 |    407 |      829 |     0.9 |
| starlette             | likely             |    400 |     324 |     76 |        |      0 |    0 |    485 |      829 |     0.7 |
| starlette             | unsafe             |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     1.7 |
| starlette             | infer-basedpyright |    522 |     322 |     75 |    125 |      0 |    0 |    607 |      829 |     3.9 |
| starlette             | infer-ty           |    508 |     322 |     75 |    111 |      0 |    0 |    593 |      829 |     2.6 |
| starlette             | infer-pyrefly      |    510 |     322 |     75 |    113 |      0 |    0 |    595 |      829 |     2.3 |
| starlette             | infer-trace        |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     2.0 |
| werkzeug              | certain            |    545 |     545 |        |        |      0 |    0 |    761 |    1,509 |     1.3 |
| werkzeug              | likely             |    629 |     546 |     83 |        |      0 |    0 |    845 |    1,509 |     1.6 |
| werkzeug              | unsafe             |    684 |     545 |     83 |     56 |      0 |    0 |    900 |    1,509 |     2.3 |
| werkzeug              | infer-basedpyright |    798 |     545 |     81 |    172 |      0 |    0 |  1,014 |    1,509 |     2.8 |
| werkzeug              | infer-ty           |    825 |     545 |     83 |    197 |      0 |    0 |  1,041 |    1,509 |     2.1 |
| werkzeug              | infer-pyrefly      |    881 |     546 |     82 |    253 |      0 |    0 |  1,097 |    1,509 |     2.1 |
| werkzeug              | infer-trace        |    684 |     545 |     83 |     56 |      0 |    0 |    900 |    1,509 |     2.8 |
| mkdocs                | certain            |    828 |     828 |        |        |      0 |    0 |    939 |    2,443 |     1.0 |
| mkdocs                | likely             |  1,292 |     861 |    431 |        |      0 |    0 |  1,403 |    2,443 |     2.4 |
| mkdocs                | unsafe             |  1,408 |     828 |    431 |    149 |      0 |    0 |  1,519 |    2,443 |     3.4 |
| mkdocs                | infer-basedpyright |  1,500 |     828 |    429 |    243 |      0 |    0 |  1,611 |    2,443 |    14.6 |
| mkdocs                | infer-ty           |  1,500 |     828 |    432 |    240 |      0 |    0 |  1,611 |    2,443 |     7.6 |
| mkdocs                | infer-pyrefly      |  1,561 |     828 |    432 |    301 |      0 |    0 |  1,672 |    2,443 |     5.5 |
| mkdocs                | infer-trace        |  1,420 |     829 |    431 |    160 |      0 |    0 |  1,531 |    2,443 |     2.7 |
| httpx                 | certain            |    240 |     240 |        |        |      0 |    0 |    278 |      607 |     0.6 |
| httpx                 | likely             |    310 |     250 |     60 |        |      0 |    0 |    348 |      607 |     1.0 |
| httpx                 | unsafe             |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     0.9 |
| httpx                 | infer-basedpyright |    411 |     240 |     59 |    112 |      0 |    0 |    449 |      607 |     3.6 |
| httpx                 | infer-ty           |    394 |     241 |     59 |     94 |      0 |    0 |    432 |      607 |     3.5 |
| httpx                 | infer-pyrefly      |    408 |     241 |     60 |    107 |      0 |    0 |    446 |      607 |     4.0 |
| httpx                 | infer-trace        |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     1.8 |
| black                 | certain            |    714 |     714 |        |        |      0 |    0 |    954 |    1,513 |     0.8 |
| black                 | likely             |    848 |     723 |    125 |        |      0 |    0 |  1,088 |    1,513 |     1.9 |
| black                 | unsafe             |    884 |     714 |    125 |     45 |      0 |    0 |  1,124 |    1,513 |     1.4 |
| black                 | infer-basedpyright |  1,043 |     714 |    124 |    205 |      0 |    0 |  1,283 |    1,513 |     2.9 |
| black                 | infer-ty           |  1,073 |     714 |    123 |    236 |      0 |    0 |  1,313 |    1,513 |     2.4 |
| black                 | infer-pyrefly      |  1,085 |     714 |    122 |    249 |      0 |    0 |  1,325 |    1,513 |     2.4 |
| black                 | infer-trace        |    884 |     714 |    125 |     45 |      0 |    0 |  1,124 |    1,513 |     1.3 |
| fastapi               | certain            |    265 |     265 |        |        |      0 |    0 |    802 |    1,279 |     2.0 |
| fastapi               | likely             |    310 |     271 |     39 |        |      0 |    0 |    847 |    1,279 |     4.4 |
| fastapi               | unsafe             |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     3.5 |
| fastapi               | infer-basedpyright |    379 |     265 |     37 |     77 |      0 |    0 |    916 |    1,279 |     9.6 |
| fastapi               | infer-ty           |    379 |     265 |     37 |     77 |      0 |    0 |    916 |    1,279 |     6.9 |
| fastapi               | infer-pyrefly      |    402 |     265 |     38 |     99 |      0 |    0 |    939 |    1,279 |     3.3 |
| fastapi               | infer-trace        |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     4.1 |
| cattrs                | certain            |    114 |     114 |        |        |      0 |    0 |    153 |      559 |     0.9 |
| cattrs                | likely             |    154 |     120 |     34 |        |      0 |    0 |    193 |      559 |     1.1 |
| cattrs                | unsafe             |    167 |     117 |     33 |     17 |      0 |    0 |    206 |      559 |     2.9 |
| cattrs                | infer-basedpyright |    200 |     116 |     32 |     52 |      0 |    0 |    239 |      559 |     3.0 |
| cattrs                | infer-ty           |    203 |     114 |     32 |     57 |      0 |    0 |    242 |      559 |     3.1 |
| cattrs                | infer-pyrefly      |    211 |     114 |     32 |     65 |      0 |    0 |    250 |      559 |     1.4 |
| cattrs                | infer-trace        |    167 |     117 |     33 |     17 |      0 |    0 |    206 |      559 |     1.4 |
| pytest                | certain            |  1,381 |   1,381 |        |        |      0 |    0 |  1,796 |    3,418 |     2.7 |
| pytest                | likely             |  1,547 |   1,384 |    163 |        |      0 |    0 |  1,962 |    3,418 |     3.6 |
| pytest                | unsafe             |  1,694 |   1,381 |    163 |    150 |      0 |    0 |  2,109 |    3,418 |     5.7 |
| pytest                | infer-basedpyright |  2,020 |   1,381 |    177 |    462 |      0 |    0 |  2,435 |    3,418 |    18.9 |
| pytest                | infer-ty           |  2,027 |   1,381 |    178 |    468 |      0 |    0 |  2,442 |    3,418 |    12.6 |
| pytest                | infer-pyrefly      |  2,097 |   1,381 |    179 |    537 |      0 |    0 |  2,512 |    3,418 |     9.7 |
| pytest                | infer-trace        |  1,706 |   1,381 |    163 |    162 |      0 |    0 |  2,121 |    3,418 |     3.1 |
| botocore              | certain            |    548 |     548 |        |        |      0 |    0 |    566 |    3,806 |     3.0 |
| botocore              | likely             |    753 |     551 |    202 |        |      0 |    0 |    771 |    3,806 |     3.3 |
| botocore              | unsafe             |  1,199 |     546 |    202 |    451 |      0 |    0 |  1,217 |    3,806 |    11.0 |
| botocore              | infer-basedpyright |  1,334 |     541 |    199 |    594 |      0 |    0 |  1,352 |    3,806 |    11.8 |
| botocore              | infer-ty           |  1,256 |     546 |    202 |    508 |      0 |    0 |  1,274 |    3,806 |    14.7 |
| botocore              | infer-pyrefly      |  1,320 |     541 |    198 |    581 |      0 |    0 |  1,338 |    3,806 |    12.2 |
| botocore              | infer-trace        |  1,535 |     546 |    217 |    772 |      0 |    0 |  1,553 |    3,806 |     5.1 |
| uvicorn               | certain            |    236 |     236 |        |        |      0 |    0 |    387 |      640 |     1.4 |
| uvicorn               | likely             |    269 |     236 |     33 |        |      0 |    0 |    420 |      640 |     0.9 |
| uvicorn               | unsafe             |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     2.3 |
| uvicorn               | infer-basedpyright |    378 |     236 |     33 |    109 |      0 |    0 |    529 |      640 |     3.3 |
| uvicorn               | infer-ty           |    362 |     237 |     33 |     92 |      0 |    0 |    513 |      640 |     3.5 |
| uvicorn               | infer-pyrefly      |    383 |     237 |     34 |    112 |      0 |    0 |    534 |      640 |     1.8 |
| uvicorn               | infer-trace        |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     1.2 |
| mcp                   | certain            |    720 |     720 |        |        |      0 |    0 |  1,483 |    2,483 |     1.8 |
| mcp                   | likely             |    887 |     725 |    162 |        |      0 |    0 |  1,650 |    2,483 |     3.1 |
| mcp                   | unsafe             |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     3.0 |
| mcp                   | infer-basedpyright |  1,170 |     721 |    165 |    284 |      0 |    0 |  1,933 |    2,483 |     6.0 |
| mcp                   | infer-ty           |  1,165 |     721 |    163 |    281 |      0 |    0 |  1,928 |    2,483 |     4.4 |
| mcp                   | infer-pyrefly      |  1,211 |     721 |    158 |    332 |      0 |    0 |  1,974 |    2,483 |     3.7 |
| mcp                   | infer-trace        |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     2.3 |
| requests              | certain            |     96 |      96 |        |        |      0 |    0 |    256 |      559 |     1.1 |
| requests              | likely             |    107 |      96 |     11 |        |      0 |    0 |    267 |      559 |     0.6 |
| requests              | unsafe             |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     0.9 |
| requests              | infer-basedpyright |    220 |      96 |      9 |    115 |      0 |    0 |    380 |      559 |     2.2 |
| requests              | infer-ty           |    223 |      96 |      9 |    118 |      0 |    0 |    383 |      559 |     3.2 |
| requests              | infer-pyrefly      |    241 |      96 |      9 |    136 |      0 |    0 |    401 |      559 |     3.2 |
| requests              | infer-trace        |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     1.4 |
| rich                  | certain            |  1,022 |   1,022 |        |        |      0 |    0 |  1,360 |    2,516 |     1.6 |
| rich                  | likely             |  1,331 |   1,032 |    299 |        |      0 |    0 |  1,669 |    2,516 |     1.7 |
| rich                  | unsafe             |  1,455 |   1,022 |    297 |    136 |      0 |    0 |  1,793 |    2,516 |     1.7 |
| rich                  | infer-basedpyright |  1,773 |   1,022 |    291 |    460 |      0 |    0 |  2,111 |    2,516 |     4.3 |
| rich                  | infer-ty           |  1,739 |   1,022 |    300 |    417 |      0 |    0 |  2,077 |    2,516 |     4.0 |
| rich                  | infer-pyrefly      |  1,823 |   1,022 |    305 |    496 |      0 |    0 |  2,161 |    2,516 |     3.9 |
| rich                  | infer-trace        |  1,455 |   1,022 |    297 |    136 |      0 |    0 |  1,793 |    2,516 |     3.5 |
| urllib3               | certain            |    259 |     259 |        |        |      0 |    0 |    480 |      855 |     0.7 |
| urllib3               | likely             |    302 |     263 |     39 |        |      0 |    0 |    523 |      855 |     1.2 |
| urllib3               | unsafe             |    338 |     259 |     39 |     40 |      0 |    0 |    559 |      855 |     1.9 |
| urllib3               | infer-basedpyright |    412 |     259 |     37 |    116 |      0 |    0 |    633 |      855 |     2.3 |
| urllib3               | infer-ty           |    417 |     259 |     37 |    121 |      0 |    0 |    638 |      855 |     1.9 |
| urllib3               | infer-pyrefly      |    434 |     259 |     37 |    138 |      0 |    0 |    655 |      855 |     1.9 |
| urllib3               | infer-trace        |    338 |     259 |     39 |     40 |      0 |    0 |    559 |      855 |     2.9 |
| sqlmodel              | certain            |     11 |      11 |        |        |      0 |    0 |     50 |      164 |     0.8 |
| sqlmodel              | likely             |     16 |      11 |      5 |        |      0 |    0 |     55 |      164 |     1.4 |
| sqlmodel              | unsafe             |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     2.6 |
| sqlmodel              | infer-basedpyright |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     6.9 |
| sqlmodel              | infer-ty           |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     3.6 |
| sqlmodel              | infer-pyrefly      |     30 |      11 |      5 |     14 |      0 |    0 |     69 |      164 |     4.7 |
| sqlmodel              | infer-trace        |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     2.6 |
| marshmallow           | certain            |     51 |      51 |        |        |      0 |    0 |    127 |      378 |     1.1 |
| marshmallow           | likely             |     56 |      51 |      5 |        |      0 |    0 |    132 |      378 |     0.9 |
| marshmallow           | unsafe             |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     1.5 |
| marshmallow           | infer-basedpyright |    119 |      51 |      5 |     63 |      0 |    0 |    195 |      378 |     3.6 |
| marshmallow           | infer-ty           |    118 |      51 |      5 |     62 |      0 |    0 |    194 |      378 |     1.6 |
| marshmallow           | infer-pyrefly      |    125 |      51 |      5 |     69 |      0 |    0 |    201 |      378 |     1.9 |
| marshmallow           | infer-trace        |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     1.3 |
| textual               | certain            |  2,834 |   2,834 |        |        |      0 |    0 |  4,028 |    7,677 |     3.1 |
| textual               | likely             |  3,368 |   2,863 |    505 |        |      0 |    0 |  4,562 |    7,677 |     6.1 |
| textual               | unsafe             |  3,615 |   2,834 |    502 |    279 |      0 |    0 |  4,809 |    7,677 |     4.5 |
| textual               | infer-basedpyright |  4,700 |   2,834 |    544 |  1,322 |      0 |    0 |  5,894 |    7,677 |     8.8 |
| textual               | infer-ty           |  4,833 |   2,834 |    553 |  1,446 |      0 |    0 |  6,027 |    7,677 |     9.6 |
| textual               | infer-pyrefly      |  4,941 |   2,834 |    553 |  1,554 |      0 |    0 |  6,135 |    7,677 |     7.4 |
| pdm                   | certain            |  1,247 |   1,247 |        |        |      0 |    0 |  1,608 |    3,079 |     5.5 |
| pdm                   | likely             |  1,478 |   1,265 |    213 |        |      0 |    0 |  1,839 |    3,079 |     7.7 |
| pdm                   | unsafe             |  1,615 |   1,247 |    211 |    157 |      0 |    0 |  1,976 |    3,079 |     6.6 |
| pdm                   | infer-basedpyright |  1,939 |   1,252 |    215 |    472 |      0 |    0 |  2,300 |    3,079 |    11.5 |
| pdm                   | infer-ty           |  1,984 |   1,252 |    215 |    517 |      0 |    0 |  2,345 |    3,079 |     8.8 |
| pdm                   | infer-pyrefly      |  2,044 |   1,252 |    216 |    576 |      0 |    0 |  2,405 |    3,079 |    12.0 |
| pdm                   | infer-trace        |  1,615 |   1,247 |    211 |    157 |      0 |    0 |  1,976 |    3,079 |     5.5 |
| strawberry-graphql    | certain            |    662 |     662 |        |        |      0 |    0 |  1,438 |    2,582 |     4.5 |
| strawberry-graphql    | likely             |    853 |     664 |    189 |        |      0 |    0 |  1,629 |    2,582 |     5.6 |
| strawberry-graphql    | unsafe             |    903 |     662 |    189 |     52 |      0 |    0 |  1,679 |    2,582 |    11.9 |
| strawberry-graphql    | infer-basedpyright |  1,044 |     664 |    187 |    193 |      0 |    0 |  1,820 |    2,582 |     9.7 |
| strawberry-graphql    | infer-ty           |  1,047 |     664 |    186 |    197 |      0 |    0 |  1,823 |    2,582 |     8.7 |
| strawberry-graphql    | infer-pyrefly      |  1,045 |     663 |    185 |    197 |      0 |    0 |  1,821 |    2,582 |     5.5 |
| strawberry-graphql    | infer-trace        |    903 |     662 |    189 |     52 |      0 |    0 |  1,679 |    2,582 |     4.2 |
| pygments              | certain            |    736 |     736 |        |        |      0 |    0 |    736 |    7,666 |     3.1 |
| pygments              | likely             |    858 |     739 |    119 |        |      0 |    0 |    858 |    7,666 |     6.6 |
| pygments              | unsafe             |  5,353 |     736 |    119 |  4,498 |      0 |    0 |  5,353 |    7,666 |     6.9 |
| pygments              | infer-basedpyright |  5,446 |     736 |    121 |  4,589 |      0 |    0 |  5,446 |    7,666 |     7.8 |
| pygments              | infer-ty           |  5,450 |     736 |    122 |  4,592 |      0 |    0 |  5,450 |    7,666 |    13.6 |
| pygments              | infer-pyrefly      |  5,518 |     736 |    122 |  4,660 |      0 |    0 |  5,518 |    7,666 |    16.1 |
| pygments              | infer-trace        |  5,462 |     731 |    132 |  4,599 |      0 |    0 |  5,462 |    7,666 |    13.6 |
| streamlink            | certain            |    889 |     889 |        |        |      0 |    0 |  3,151 |    5,291 |     3.4 |
| streamlink            | likely             |  1,038 |     895 |    143 |        |      0 |    0 |  3,300 |    5,291 |     6.7 |
| streamlink            | unsafe             |  1,490 |     889 |    143 |    458 |      0 |    0 |  3,752 |    5,291 |     6.1 |
| streamlink            | infer-basedpyright |  1,788 |     892 |    155 |    741 |      0 |    0 |  4,050 |    5,291 |    19.2 |
| streamlink            | infer-ty           |  1,714 |     890 |    152 |    672 |      0 |    0 |  3,976 |    5,291 |    11.9 |
| streamlink            | infer-pyrefly      |  1,758 |     891 |    152 |    715 |      0 |    0 |  4,020 |    5,291 |    13.9 |
| streamlink            | infer-trace        |  1,498 |     889 |    143 |    466 |      0 |    0 |  3,760 |    5,291 |     6.7 |
| sphinx                | certain            |  3,441 |   3,441 |        |        |      0 |    0 |  4,369 |    8,901 |     5.7 |
| sphinx                | likely             |  4,021 |   3,454 |    567 |        |      0 |    0 |  4,949 |    8,901 |    11.1 |
| sphinx                | unsafe             |  4,387 |   3,441 |    565 |    381 |      0 |    0 |  5,315 |    8,901 |    10.3 |
| sphinx                | infer-basedpyright |  5,100 |   3,442 |    571 |  1,087 |      0 |    0 |  6,028 |    8,901 |    70.7 |
| sphinx                | infer-ty           |  5,217 |   3,441 |    563 |  1,213 |      0 |    0 |  6,145 |    8,901 |    20.0 |
| sphinx                | infer-pyrefly      |  5,329 |   3,442 |    565 |  1,322 |      0 |    0 |  6,257 |    8,901 |    13.5 |
| sphinx                | infer-trace        |  4,387 |   3,441 |    565 |    381 |      0 |    0 |  5,315 |    8,901 |     6.9 |
| tox                   | certain            |    995 |     995 |        |        |      0 |    0 |  1,331 |    2,098 |     1.8 |
| tox                   | likely             |  1,107 |     998 |    109 |        |      0 |    0 |  1,443 |    2,098 |     3.1 |
| tox                   | unsafe             |  1,157 |     995 |    109 |     53 |      0 |    0 |  1,493 |    2,098 |     3.0 |
| tox                   | infer-basedpyright |  1,363 |     997 |    117 |    249 |      0 |    0 |  1,699 |    2,098 |     9.4 |
| tox                   | infer-ty           |  1,393 |     997 |    114 |    282 |      0 |    0 |  1,729 |    2,098 |     2.8 |
| tox                   | infer-pyrefly      |  1,432 |     997 |    114 |    321 |      0 |    0 |  1,768 |    2,098 |     5.1 |
| tox                   | infer-trace        |  1,157 |     995 |    109 |     53 |      0 |    0 |  1,493 |    2,098 |     1.8 |
| trio                  | certain            |  1,117 |   1,117 |        |        |      0 |    0 |  1,648 |    3,531 |     4.1 |
| trio                  | likely             |  1,453 |   1,123 |    330 |        |      0 |    0 |  1,984 |    3,531 |     7.4 |
| trio                  | unsafe             |  1,510 |   1,117 |    330 |     63 |      0 |    0 |  2,041 |    3,531 |     6.8 |
| trio                  | infer-basedpyright |  1,767 |   1,118 |    337 |    312 |      0 |    0 |  2,298 |    3,531 |     9.0 |
| trio                  | infer-ty           |  1,893 |   1,118 |    337 |    438 |      0 |    0 |  2,424 |    3,531 |    21.9 |
| trio                  | infer-pyrefly      |  1,998 |   1,118 |    337 |    543 |      0 |    0 |  2,529 |    3,531 |     9.3 |
| trio                  | infer-trace        |  1,510 |   1,117 |    330 |     63 |      0 |    0 |  2,041 |    3,531 |     6.7 |
| langchain-core        | certain            |  1,705 |   1,705 |        |        |      0 |    0 |  2,671 |    4,696 |     5.5 |
| langchain-core        | likely             |  1,901 |   1,712 |    189 |        |      0 |    0 |  2,867 |    4,696 |    14.6 |
| langchain-core        | unsafe             |  2,016 |   1,705 |    189 |    122 |      0 |    0 |  2,982 |    4,696 |     6.6 |
| langchain-core        | infer-basedpyright |  2,246 |   1,705 |    188 |    353 |      0 |    0 |  3,212 |    4,696 |    21.9 |
| langchain-core        | infer-ty           |  2,261 |   1,705 |    193 |    363 |      0 |    0 |  3,227 |    4,696 |    17.5 |
| langchain-core        | infer-pyrefly      |  2,354 |   1,705 |    196 |    453 |      0 |    0 |  3,320 |    4,696 |    11.1 |
| langchain-core        | infer-trace        |  2,016 |   1,705 |    189 |    122 |      0 |    0 |  2,982 |    4,696 |     7.0 |
| matplotlib            | certain            |  7,664 |   7,664 |        |        |      0 |    0 |  7,842 |   24,261 |    64.1 |
| matplotlib            | likely             |  9,830 |   7,738 |  2,092 |        |      0 |    0 | 10,008 |   24,261 |    65.7 |
| matplotlib            | unsafe             | 11,207 |   7,672 |  2,086 |  1,449 |      0 |    0 | 11,385 |   24,261 |    63.4 |
| matplotlib            | infer-basedpyright | 12,702 |   7,682 |  2,176 |  2,844 |      0 |    0 | 12,880 |   24,261 |   143.4 |
| matplotlib            | infer-ty           | 12,707 |   7,672 |  2,178 |  2,857 |      0 |    0 | 12,885 |   24,261 |   126.4 |
| matplotlib            | infer-pyrefly      | 13,411 |   7,669 |  2,176 |  3,566 |      0 |    0 | 13,589 |   24,261 |   161.8 |
| healthchecks          | certain            |  1,597 |   1,597 |        |        |      0 |    0 |  1,817 |    5,870 |     4.6 |
| healthchecks          | likely             |  2,127 |   1,601 |    526 |        |      0 |    0 |  2,347 |    5,870 |    12.4 |
| healthchecks          | unsafe             |  3,707 |   1,597 |    526 |  1,584 |      0 |    0 |  3,927 |    5,870 |     8.6 |
| healthchecks          | infer-basedpyright |  4,008 |   1,607 |    542 |  1,859 |      0 |    0 |  4,228 |    5,870 |    25.1 |
| healthchecks          | infer-ty           |  4,044 |   1,606 |    537 |  1,901 |      0 |    0 |  4,264 |    5,870 |    15.8 |
| healthchecks          | infer-pyrefly      |  4,073 |   1,598 |    543 |  1,932 |      0 |    0 |  4,293 |    5,870 |    15.1 |
| mealie                | certain            |  1,731 |   1,731 |        |        |      0 |    0 |  4,082 |    6,379 |    60.7 |
| mealie                | likely             |  2,261 |   1,759 |    502 |        |      0 |    0 |  4,612 |    6,379 |    26.9 |
| mealie                | unsafe             |  2,438 |   1,735 |    502 |    201 |      0 |    0 |  4,789 |    6,379 |    30.0 |
| mealie                | infer-basedpyright |  2,938 |   1,733 |    506 |    699 |      0 |    0 |  5,289 |    6,379 |    39.4 |
| mealie                | infer-ty           |  2,916 |   1,732 |    511 |    673 |      0 |    0 |  5,267 |    6,379 |    38.7 |
| mealie                | infer-pyrefly      |  3,045 |   1,732 |    508 |    805 |      0 |    0 |  5,396 |    6,379 |    40.0 |
| mealie                | infer-trace        |  2,442 |   1,735 |    502 |    205 |      0 |    0 |  4,793 |    6,379 |    23.0 |
| llms-from-scratch     | certain            |  1,992 |   1,992 |        |        |      0 |    0 |  2,001 |    9,918 |     9.7 |
| llms-from-scratch     | likely             |  2,719 |   2,004 |    715 |        |      0 |    0 |  2,728 |    9,918 |    24.0 |
| llms-from-scratch     | unsafe             |  2,833 |   1,992 |    715 |    126 |      0 |    0 |  2,842 |    9,918 |     9.6 |
| llms-from-scratch     | infer-basedpyright |  2,870 |   1,992 |    715 |    163 |      0 |    0 |  2,879 |    9,918 |    19.1 |
| llms-from-scratch     | infer-ty           |  2,871 |   1,992 |    716 |    163 |      0 |    0 |  2,880 |    9,918 |    13.3 |
| llms-from-scratch     | infer-pyrefly      |  2,975 |   1,992 |    717 |    266 |      0 |    0 |  2,984 |    9,918 |    16.1 |
| readthedocs           | certain            |  1,593 |   1,593 |        |        |      0 |    0 |  1,717 |   14,273 |    11.3 |
| readthedocs           | likely             |  2,309 |   1,605 |    704 |        |      0 |    0 |  2,433 |   14,273 |    25.6 |
| readthedocs           | unsafe             |  3,475 |   1,593 |    703 |  1,179 |      0 |    0 |  3,599 |   14,273 |    15.3 |
| readthedocs           | infer-basedpyright |  3,768 |   1,596 |    705 |  1,467 |      0 |    0 |  3,892 |   14,273 |    31.7 |
| readthedocs           | infer-ty           |  3,587 |   1,593 |    702 |  1,292 |      0 |    0 |  3,711 |   14,273 |    30.8 |
| readthedocs           | infer-pyrefly      |  3,812 |   1,593 |    709 |  1,510 |      0 |    0 |  3,936 |   14,273 |    31.4 |
| polar                 | certain            |  5,507 |   5,507 |        |        |      0 |    0 | 14,319 |   25,351 |    11.6 |
| polar                 | likely             |  6,316 |   5,585 |    731 |        |      0 |    0 | 15,128 |   25,351 |    19.8 |
| polar                 | unsafe             |  6,820 |   5,507 |    731 |    582 |      0 |    0 | 15,632 |   25,351 |    19.7 |
| polar                 | infer-basedpyright | 10,205 |   5,515 |    776 |  3,914 |      0 |    0 | 19,017 |   25,351 |   205.8 |
| polar                 | infer-ty           | 10,518 |   5,511 |    770 |  4,237 |      0 |    0 | 19,330 |   25,351 |    55.2 |
| polar                 | infer-pyrefly      | 10,676 |   5,510 |    779 |  4,387 |      0 |    0 | 19,488 |   25,351 |    37.9 |
| beets                 | certain            |    806 |     806 |        |        |      0 |    0 |  1,172 |    2,060 |     2.6 |
| beets                 | likely             |    954 |     806 |    148 |        |      0 |    0 |  1,320 |    2,060 |     4.8 |
| beets                 | unsafe             |  1,057 |     806 |    146 |    105 |      0 |    0 |  1,423 |    2,060 |     6.2 |
| beets                 | infer-basedpyright |  1,267 |     810 |    154 |    303 |      0 |    0 |  1,633 |    2,060 |     4.2 |
| beets                 | infer-ty           |  1,289 |     810 |    158 |    321 |      0 |    0 |  1,655 |    2,060 |     7.7 |
| beets                 | infer-pyrefly      |  1,325 |     810 |    156 |    359 |      0 |    0 |  1,691 |    2,060 |     4.6 |
| beets                 | infer-trace        |  1,058 |     807 |    146 |    105 |      0 |    0 |  1,424 |    2,060 |     2.2 |
| ctfd                  | certain            |    305 |     305 |        |        |      0 |    0 |    410 |    2,958 |     3.3 |
| ctfd                  | likely             |    567 |     315 |    252 |        |      0 |    0 |    672 |    2,958 |     4.3 |
| ctfd                  | unsafe             |    866 |     305 |    251 |    310 |      0 |    0 |    971 |    2,958 |     5.8 |
| ctfd                  | infer-basedpyright |    925 |     306 |    252 |    367 |      0 |    0 |  1,030 |    2,958 |     6.0 |
| ctfd                  | infer-ty           |    898 |     305 |    251 |    342 |      0 |    0 |  1,003 |    2,958 |     5.8 |
| ctfd                  | infer-pyrefly      |    924 |     306 |    249 |    369 |      0 |    0 |  1,029 |    2,958 |     5.8 |
| babybuddy             | certain            |    251 |     251 |        |        |      0 |    0 |    261 |    3,030 |     7.3 |
| babybuddy             | likely             |    415 |     256 |    159 |        |      0 |    0 |    425 |    3,030 |     8.7 |
| babybuddy             | unsafe             |    697 |     251 |    159 |    287 |      0 |    0 |    707 |    3,030 |     6.2 |
| babybuddy             | infer-basedpyright |    767 |     251 |    160 |    356 |      0 |    0 |    777 |    3,030 |    11.8 |
| babybuddy             | infer-ty           |    764 |     251 |    159 |    354 |      0 |    0 |    774 |    3,030 |    15.4 |
| babybuddy             | infer-pyrefly      |    799 |     251 |    159 |    389 |      0 |    0 |    809 |    3,030 |    14.8 |
| inventree             | certain            |  2,648 |   2,648 |        |        |      0 |    0 |  2,972 |   17,614 |    22.4 |
| inventree             | likely             |  3,254 |   2,672 |    582 |        |      0 |    0 |  3,578 |   17,614 |    73.2 |
| inventree             | unsafe             |  5,486 |   2,649 |    582 |  2,255 |      0 |    0 |  5,810 |   17,614 |    52.3 |
| inventree             | infer-basedpyright |  6,140 |   2,652 |    593 |  2,895 |      0 |    0 |  6,464 |   17,614 |   150.5 |
| inventree             | infer-ty           |  6,050 |   2,650 |    597 |  2,803 |      0 |    0 |  6,374 |   17,614 |    78.6 |
| inventree             | infer-pyrefly      |  6,033 |   2,651 |    590 |  2,792 |      0 |    0 |  6,357 |   17,614 |    83.6 |
| yt-dlp                | certain            |  2,176 |   2,176 |        |        |      0 |    0 |  2,279 |   28,841 |    16.3 |
| yt-dlp                | likely             |  2,646 |   2,193 |    453 |        |      0 |    0 |  2,749 |   28,841 |    29.5 |
| yt-dlp                | unsafe             |  6,807 |   2,176 |    451 |  4,180 |      0 |    0 |  6,910 |   28,841 |    23.9 |
| yt-dlp                | infer-basedpyright |  7,522 |   2,177 |    453 |  4,892 |      0 |    1 |  7,625 |   28,841 |    30.5 |
| yt-dlp                | infer-ty           |  7,002 |   2,176 |    452 |  4,374 |      0 |    0 |  7,105 |   28,841 |    32.0 |
| yt-dlp                | infer-pyrefly      |  7,454 |   2,177 |    452 |  4,825 |      0 |    0 |  7,557 |   28,841 |    33.3 |
| yt-dlp                | infer-trace        |  6,845 |   2,178 |    450 |  4,217 |      0 |    0 |  6,948 |   28,841 |    31.6 |
| pint                  | certain            |    650 |     650 |        |        |      0 |    0 |    815 |    3,243 |     3.4 |
| pint                  | likely             |    930 |     650 |    280 |        |      0 |    0 |  1,095 |    3,243 |     5.9 |
| pint                  | unsafe             |    978 |     650 |    280 |     48 |      0 |    0 |  1,143 |    3,243 |     8.4 |
| pint                  | infer-basedpyright |  1,224 |     651 |    284 |    289 |      0 |    0 |  1,389 |    3,243 |    12.4 |
| pint                  | infer-ty           |  1,134 |     651 |    281 |    202 |      0 |    0 |  1,299 |    3,243 |    17.5 |
| pint                  | infer-pyrefly      |  1,368 |     651 |    287 |    430 |      0 |    0 |  1,533 |    3,243 |    17.4 |
| pint                  | infer-trace        |    985 |     650 |    280 |     55 |      0 |    0 |  1,150 |    3,243 |    10.2 |
| altair                | certain            |    389 |     389 |        |        |      0 |    0 |  2,071 |    3,383 |     9.0 |
| altair                | likely             |    441 |     389 |     52 |        |      0 |    0 |  2,123 |    3,383 |    11.0 |
| altair                | unsafe             |    454 |     389 |     52 |     13 |      0 |    0 |  2,136 |    3,383 |    18.3 |
| altair                | infer-basedpyright |    531 |     389 |     54 |     88 |      0 |    0 |  2,213 |    3,383 |    22.0 |
| altair                | infer-ty           |    517 |     389 |     52 |     76 |      0 |    0 |  2,199 |    3,383 |    19.3 |
| altair                | infer-pyrefly      |    555 |     389 |     53 |    113 |      0 |    0 |  2,237 |    3,383 |    31.2 |
| altair                | infer-trace        |    461 |     389 |     53 |     19 |      0 |    0 |  2,143 |    3,383 |    10.8 |
| seaborn               | certain            |    658 |     658 |        |        |      0 |    0 |    873 |    3,110 |     9.7 |
| seaborn               | likely             |    823 |     665 |    158 |        |      0 |    0 |  1,038 |    3,110 |    10.2 |
| seaborn               | unsafe             |    968 |     658 |    158 |    152 |      0 |    0 |  1,183 |    3,110 |    24.2 |
| seaborn               | infer-basedpyright |  1,119 |     658 |    157 |    304 |      0 |    0 |  1,334 |    3,110 |    30.8 |
| seaborn               | infer-ty           |  1,056 |     657 |    159 |    240 |      0 |    0 |  1,271 |    3,110 |    14.8 |
| seaborn               | infer-pyrefly      |  1,145 |     658 |    148 |    339 |      0 |    0 |  1,360 |    3,110 |    15.9 |
| seaborn               | infer-trace        |  1,022 |     662 |    159 |    201 |      0 |    0 |  1,237 |    3,110 |    15.1 |
| aiohttp               | certain            |    722 |     722 |        |        |      0 |    0 |  1,298 |    2,433 |     2.8 |
| aiohttp               | likely             |    882 |     730 |    152 |        |      0 |    0 |  1,458 |    2,433 |     3.5 |
| aiohttp               | unsafe             |    996 |     722 |    152 |    122 |      0 |    0 |  1,572 |    2,433 |     4.0 |
| aiohttp               | infer-basedpyright |  1,253 |     724 |    149 |    380 |      0 |    0 |  1,829 |    2,433 |     7.6 |
| aiohttp               | infer-ty           |  1,276 |     724 |    148 |    404 |      0 |    0 |  1,852 |    2,433 |    12.4 |
| aiohttp               | infer-pyrefly      |  1,300 |     724 |    146 |    430 |      0 |    0 |  1,876 |    2,433 |     7.3 |
| aiohttp               | infer-trace        |    996 |     722 |    152 |    122 |      0 |    0 |  1,572 |    2,433 |     4.3 |
| websockets            | certain            |    364 |     364 |        |        |      0 |    0 |    491 |      918 |     0.9 |
| websockets            | likely             |    451 |     367 |     84 |        |      0 |    0 |    578 |      918 |     1.9 |
| websockets            | unsafe             |    494 |     364 |     84 |     46 |      0 |    0 |    621 |      918 |     1.9 |
| websockets            | infer-basedpyright |    607 |     366 |     82 |    159 |      0 |    0 |    734 |      918 |     5.0 |
| websockets            | infer-ty           |    613 |     366 |     84 |    163 |      0 |    0 |    740 |      918 |     6.0 |
| websockets            | infer-pyrefly      |    604 |     366 |     84 |    154 |      0 |    0 |    731 |      918 |     5.4 |
| websockets            | infer-trace        |    494 |     364 |     84 |     46 |      0 |    0 |    621 |      918 |     3.7 |
| anyio                 | certain            |    230 |     230 |        |        |      0 |    0 |    505 |      990 |     1.6 |
| anyio                 | likely             |    271 |     230 |     41 |        |      0 |    0 |    546 |      990 |     2.0 |
| anyio                 | unsafe             |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     5.6 |
| anyio                 | infer-basedpyright |    385 |     230 |     44 |    111 |      0 |    0 |    660 |      990 |     3.8 |
| anyio                 | infer-ty           |    408 |     230 |     44 |    134 |      0 |    0 |    683 |      990 |     5.0 |
| anyio                 | infer-pyrefly      |    444 |     230 |     44 |    170 |      0 |    0 |    719 |      990 |     3.0 |
| anyio                 | infer-trace        |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     2.6 |
| zarr                  | certain            |  1,169 |   1,169 |        |        |      0 |    0 |  1,837 |    3,079 |     2.3 |
| zarr                  | likely             |  1,248 |   1,169 |     79 |        |      0 |    0 |  1,916 |    3,079 |     3.9 |
| zarr                  | unsafe             |  1,306 |   1,169 |     79 |     58 |      0 |    0 |  1,974 |    3,079 |     7.5 |
| zarr                  | infer-basedpyright |  1,683 |   1,169 |     89 |    425 |      0 |    0 |  2,351 |    3,079 |    19.1 |
| zarr                  | infer-ty           |  1,659 |   1,169 |     88 |    402 |      0 |    0 |  2,327 |    3,079 |    13.2 |
| zarr                  | infer-pyrefly      |  1,761 |   1,169 |     90 |    502 |      0 |    0 |  2,429 |    3,079 |    14.9 |
| zarr                  | infer-trace        |  1,306 |   1,169 |     79 |     58 |      0 |    0 |  1,974 |    3,079 |    10.4 |
| joblib                | certain            |    525 |     525 |        |        |      0 |    0 |    526 |    2,241 |     2.4 |
| joblib                | likely             |    725 |     530 |    195 |        |      0 |    0 |    726 |    2,241 |     3.3 |
| joblib                | unsafe             |    833 |     524 |    195 |    114 |      0 |    0 |    834 |    2,241 |     5.4 |
| joblib                | infer-basedpyright |    944 |     524 |    194 |    226 |      0 |    0 |    945 |    2,241 |     7.3 |
| joblib                | infer-ty           |    891 |     524 |    196 |    171 |      0 |    0 |    892 |    2,241 |     4.4 |
| joblib                | infer-pyrefly      |    943 |     522 |    195 |    226 |      0 |    0 |    944 |    2,241 |     5.2 |
| joblib                | infer-trace        |    845 |     524 |    197 |    124 |      0 |    0 |    846 |    2,241 |     4.2 |
| networkx              | certain            |  3,975 |   3,975 |        |        |      0 |    0 |  4,037 |   22,518 |    15.6 |
| networkx              | likely             |  6,251 |   3,997 |  2,254 |        |      0 |    0 |  6,313 |   22,518 |    26.2 |
| networkx              | unsafe             |  6,651 |   3,980 |  2,251 |    420 |      0 |    0 |  6,713 |   22,518 |    46.0 |
| networkx              | infer-basedpyright |  7,663 |   3,980 |  2,283 |  1,400 |      0 |    0 |  7,725 |   22,518 |    64.9 |
| networkx              | infer-ty           |  7,095 |   3,980 |  2,254 |    861 |      0 |    0 |  7,157 |   22,518 |    60.7 |
| networkx              | infer-pyrefly      |  7,369 |   3,977 |  2,262 |  1,130 |      0 |    0 |  7,431 |   22,518 |    70.2 |
| networkx              | infer-trace        |  7,071 |   3,980 |  2,272 |    819 |      0 |    0 |  7,133 |   22,518 |    30.3 |
| nibabel               | certain            |  1,877 |   1,877 |        |        |      0 |    0 |  1,959 |    8,550 |     6.0 |
| nibabel               | likely             |  2,764 |   1,900 |    864 |        |      0 |    0 |  2,846 |    8,550 |    12.5 |
| nibabel               | unsafe             |  3,395 |   1,877 |    860 |    658 |      0 |    0 |  3,477 |    8,550 |    30.7 |
| nibabel               | infer-basedpyright |  3,948 |   1,877 |    884 |  1,187 |      0 |    0 |  4,030 |    8,550 |    20.6 |
| nibabel               | infer-ty           |  3,928 |   1,877 |    904 |  1,147 |      0 |    0 |  4,010 |    8,550 |    35.4 |
| nibabel               | infer-pyrefly      |  4,475 |   1,876 |    910 |  1,689 |      0 |    0 |  4,557 |    8,550 |    14.4 |
| nibabel               | infer-trace        |  3,473 |   1,878 |    863 |    732 |      0 |    0 |  3,555 |    8,550 |     8.8 |
| narwhals              | certain            |  1,100 |   1,100 |        |        |      0 |    0 |  1,965 |    3,985 |     3.1 |
| narwhals              | likely             |  1,181 |   1,102 |     79 |        |      0 |    0 |  2,046 |    3,985 |    14.4 |
| narwhals              | unsafe             |  1,232 |   1,101 |     79 |     52 |      0 |    0 |  2,097 |    3,985 |    17.7 |
| narwhals              | infer-basedpyright |  1,739 |   1,101 |     87 |    551 |      0 |    0 |  2,604 |    3,985 |    17.6 |
| narwhals              | infer-ty           |  1,676 |   1,101 |     99 |    476 |      0 |    0 |  2,541 |    3,985 |    22.4 |
| narwhals              | infer-pyrefly      |  1,725 |   1,100 |     91 |    534 |      0 |    0 |  2,590 |    3,985 |    16.4 |
| narwhals              | infer-trace        |  1,232 |   1,101 |     79 |     52 |      0 |    0 |  2,097 |    3,985 |    12.1 |
| xarray                | certain            |  4,822 |   4,822 |        |        |      0 |    0 |  5,851 |   22,373 |    38.6 |
| xarray                | likely             | 10,544 |   4,898 |  5,646 |        |      0 |    0 | 11,573 |   22,373 |    62.6 |
| xarray                | unsafe             | 11,476 |   4,822 |  5,634 |  1,020 |      0 |    0 | 12,505 |   22,373 |    81.5 |
| xarray                | infer-basedpyright | 13,332 |   4,822 |  5,649 |  2,861 |      0 |    0 | 14,361 |   22,373 |    76.3 |
| xarray                | infer-ty           | 13,394 |   4,822 |  5,637 |  2,935 |      0 |    0 | 14,423 |   22,373 |    73.0 |
| xarray                | infer-pyrefly      | 13,879 |   4,823 |  5,657 |  3,399 |      0 |    0 | 14,908 |   22,373 |    78.4 |
| xarray                | infer-trace        | 11,494 |   4,822 |  5,633 |  1,039 |      0 |    0 | 12,523 |   22,373 |    49.4 |
| litestar              | certain            |    653 |     653 |        |        |      0 |    0 |  2,207 |    3,459 |     4.6 |
| litestar              | likely             |    782 |     657 |    125 |        |      0 |    0 |  2,336 |    3,459 |     7.5 |
| litestar              | unsafe             |    856 |     653 |    125 |     78 |      0 |    0 |  2,410 |    3,459 |     8.7 |
| litestar              | infer-basedpyright |  1,060 |     654 |    129 |    277 |      0 |    0 |  2,614 |    3,459 |    25.2 |
| litestar              | infer-ty           |  1,073 |     653 |    132 |    288 |      0 |    0 |  2,627 |    3,459 |    10.0 |
| litestar              | infer-pyrefly      |  1,125 |     654 |    132 |    339 |      0 |    0 |  2,679 |    3,459 |    11.2 |
| litestar              | infer-trace        |    856 |     653 |    125 |     78 |      0 |    0 |  2,410 |    3,459 |     4.2 |
| stripe                | certain            |    781 |     781 |        |        |      0 |    0 | 29,531 |   32,107 |     9.9 |
| stripe                | likely             |    948 |     781 |    167 |        |      0 |    0 | 29,698 |   32,107 |    12.8 |
| stripe                | unsafe             |  1,452 |     781 |    167 |    504 |      0 |    0 | 30,202 |   32,107 |    11.9 |
| stripe                | infer-basedpyright |  2,158 |     781 |    162 |  1,215 |      0 |    0 | 30,908 |   32,107 |    37.0 |
| stripe                | infer-ty           |  1,499 |     781 |    162 |    556 |      0 |    0 | 30,249 |   32,107 |    28.2 |
| stripe                | infer-pyrefly      |  2,191 |     781 |    162 |  1,248 |      0 |    0 | 30,941 |   32,107 |    35.9 |
| celery                | certain            |    508 |     508 |        |        |      0 |    0 |    524 |    3,764 |     9.7 |
| celery                | likely             |    661 |     514 |    147 |        |      0 |    0 |    677 |    3,764 |    12.7 |
| celery                | unsafe             |    880 |     508 |    147 |    225 |      0 |    0 |    896 |    3,764 |    12.4 |
| celery                | infer-basedpyright |  1,114 |     508 |    149 |    457 |      0 |    6 |  1,130 |    3,764 |    30.9 |
| celery                | infer-ty           |    953 |     508 |    145 |    300 |      0 |    0 |    969 |    3,764 |    38.9 |
| celery                | infer-pyrefly      |  1,107 |     508 |    143 |    456 |      0 |    0 |  1,123 |    3,764 |    44.7 |
| celery                | infer-trace        |    946 |     508 |    146 |    292 |      0 |    0 |    962 |    3,764 |    31.3 |
| optuna                | certain            |  1,584 |   1,584 |        |        |      0 |    0 |  1,875 |    3,889 |     8.9 |
| optuna                | likely             |  1,819 |   1,594 |    225 |        |      0 |    0 |  2,110 |    3,889 |    16.6 |
| optuna                | unsafe             |  2,029 |   1,584 |    225 |    220 |      0 |    0 |  2,320 |    3,889 |    57.6 |
| optuna                | infer-basedpyright |  2,358 |   1,592 |    226 |    540 |      0 |    0 |  2,649 |    3,889 |    45.3 |
| optuna                | infer-ty           |  2,390 |   1,585 |    229 |    576 |      0 |    0 |  2,681 |    3,889 |    22.1 |
| optuna                | infer-pyrefly      |  2,532 |   1,586 |    231 |    715 |      0 |    0 |  2,823 |    3,889 |    18.8 |
| optuna                | infer-trace        |  2,029 |   1,584 |    225 |    220 |      0 |    0 |  2,320 |    3,889 |     7.8 |
| dask                  | certain            |  3,278 |   3,278 |        |        |      0 |    0 |  3,536 |   24,430 |    32.9 |
| dask                  | likely             |  5,374 |   3,359 |  2,015 |        |      0 |    0 |  5,632 |   24,430 |    63.6 |
| dask                  | unsafe             |  6,666 |   3,286 |  2,001 |  1,379 |      0 |    0 |  6,924 |   24,430 |    65.8 |
| dask                  | infer-basedpyright |  7,412 |   3,285 |  1,996 |  2,131 |      0 |    0 |  7,670 |   24,430 |   144.3 |
| dask                  | infer-ty           |  7,048 |   3,286 |  2,004 |  1,758 |      0 |    0 |  7,306 |   24,430 |   110.1 |
| dask                  | infer-pyrefly      |  7,884 |   3,290 |  1,983 |  2,611 |      0 |    0 |  8,142 |   24,430 |    90.5 |
| dask                  | infer-trace        |  6,829 |   3,283 |  2,002 |  1,544 |      0 |    0 |  7,087 |   24,430 |    32.0 |
| mypy                  | certain            |  5,783 |   5,783 |        |        |      0 |    0 |  8,083 |   13,701 |     8.3 |
| mypy                  | likely             |  7,113 |   5,820 |  1,293 |        |      0 |    0 |  9,413 |   13,701 |    11.2 |
| mypy                  | unsafe             |  7,504 |   5,784 |  1,292 |    428 |      0 |    0 |  9,803 |   13,701 |    19.0 |
| mypy                  | infer-basedpyright |  9,138 |   5,786 |  1,326 |  2,026 |      0 |    0 | 11,436 |   13,701 |    18.5 |
| mypy                  | infer-ty           |  9,445 |   5,785 |  1,324 |  2,336 |      0 |    0 | 11,743 |   13,701 |    14.3 |
| mypy                  | infer-pyrefly      |  9,662 |   5,782 |  1,326 |  2,554 |      0 |    0 | 11,960 |   13,701 |    16.5 |
| mypy                  | infer-trace        |  7,504 |   5,784 |  1,292 |    428 |      0 |    0 |  9,803 |   13,701 |     9.3 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               |  fixed | certain | likely |  guess |
| ------------------ | ------------------------ | -----: | ------: | -----: | -----: |
| certain            | literal                  | 29,440 |  29,440 |        |        |
| certain            | stdlib                   | 18,596 |  18,596 |        |        |
| certain            | call                     | 14,916 |  14,916 |        |        |
| certain            | container+literal        |  9,007 |   9,007 |        |        |
| certain            | method                   |  6,594 |   6,594 |        |        |
| certain            | builtin                  |  5,485 |   5,485 |        |        |
| certain            | loop                     |  5,177 |   5,177 |        |        |
| certain            | copy+loop                |  4,993 |   4,993 |        |        |
| certain            | call+unpack              |  4,172 |   4,172 |        |        |
| certain            | container+literal+loop   |  2,783 |   2,783 |        |        |
| certain            | literal+method           |  1,961 |   1,961 |        |        |
| certain            | method+unpack            |  1,711 |   1,711 |        |        |
| likely             | constructor              | 43,649 |     288 | 43,361 |        |
| likely             | literal                  | 29,451 |  29,451 |        |        |
| likely             | stdlib                   | 18,697 |  18,697 |        |        |
| likely             | call                     | 15,641 |  14,972 |    669 |        |
| likely             | method                   | 11,417 |   6,655 |  4,762 |        |
| likely             | container+literal        |  9,008 |   9,008 |        |        |
| likely             | builtin                  |  5,486 |   5,486 |        |        |
| likely             | copy+loop                |  5,248 |   5,248 |        |        |
| likely             | loop                     |  5,181 |   5,181 |        |        |
| likely             | call+unpack              |  4,172 |   4,172 |        |        |
| likely             | container+literal+loop   |  2,783 |   2,783 |        |        |
| likely             | attribute                |  2,204 |   1,646 |    558 |        |
| unsafe             | constructor              | 43,630 |     288 | 43,342 |        |
| unsafe             | literal                  | 29,445 |  29,438 |        |      7 |
| unsafe             | stdlib                   | 19,285 |  18,598 |        |    687 |
| unsafe             | call                     | 15,587 |  14,920 |    667 |        |
| unsafe             | literal+member           | 12,027 |         |        | 12,027 |
| unsafe             | method                   | 11,360 |   6,598 |  4,762 |        |
| unsafe             | container+literal        |  9,007 |   9,007 |        |        |
| unsafe             | copy+loop                |  5,759 |   4,993 |        |    766 |
| unsafe             | builtin                  |  5,488 |   5,485 |        |      3 |
| unsafe             | loop                     |  5,177 |   5,177 |        |        |
| unsafe             | container+literal+member |  4,509 |         |        |  4,509 |
| unsafe             | returned                 |  4,357 |   1,368 |        |  2,989 |
| infer-basedpyright | constructor              | 43,573 |     287 | 43,286 |        |
| infer-basedpyright | checker                  | 29,671 |         |        | 29,671 |
| infer-basedpyright | literal                  | 29,447 |  29,440 |        |      7 |
| infer-basedpyright | stdlib                   | 19,401 |  18,538 |        |    863 |
| infer-basedpyright | call                     | 15,720 |  14,913 |    807 |        |
| infer-basedpyright | literal+member           | 12,026 |         |        | 12,026 |
| infer-basedpyright | method                   | 11,751 |   6,611 |  5,140 |        |
| infer-basedpyright | container+literal        |  9,009 |   9,009 |        |        |
| infer-basedpyright | copy+loop                |  6,452 |   4,994 |        |  1,458 |
| infer-basedpyright | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-basedpyright | loop                     |  5,177 |   5,177 |        |        |
| infer-basedpyright | returned                 |  4,557 |   1,349 |        |  3,208 |
| infer-ty           | constructor              | 43,577 |     288 | 43,289 |        |
| infer-ty           | literal                  | 29,446 |  29,439 |        |      7 |
| infer-ty           | checker                  | 24,966 |         |        | 24,966 |
| infer-ty           | stdlib                   | 19,403 |  18,553 |        |    850 |
| infer-ty           | call                     | 15,663 |  14,914 |    749 |        |
| infer-ty           | literal+member           | 12,027 |         |        | 12,027 |
| infer-ty           | method                   | 11,696 |   6,605 |  5,091 |        |
| infer-ty           | container+literal        |  9,009 |   9,009 |        |        |
| infer-ty           | copy+loop                |  6,433 |   4,994 |        |  1,439 |
| infer-ty           | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-ty           | loop                     |  5,177 |   5,177 |        |        |
| infer-ty           | returned                 |  4,526 |   1,367 |        |  3,159 |
| infer-pyrefly      | constructor              | 43,542 |     287 | 43,255 |        |
| infer-pyrefly      | checker                  | 36,135 |         |        | 36,135 |
| infer-pyrefly      | literal                  | 29,446 |  29,439 |        |      7 |
| infer-pyrefly      | stdlib                   | 19,405 |  18,539 |        |    866 |
| infer-pyrefly      | call                     | 15,667 |  14,914 |    753 |        |
| infer-pyrefly      | literal+member           | 12,026 |         |        | 12,026 |
| infer-pyrefly      | method                   | 11,763 |   6,599 |  5,164 |        |
| infer-pyrefly      | container+literal        |  9,016 |   9,016 |        |        |
| infer-pyrefly      | copy+loop                |  6,559 |   4,993 |        |  1,566 |
| infer-pyrefly      | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-pyrefly      | loop                     |  5,177 |   5,177 |        |        |
| infer-pyrefly      | returned                 |  4,567 |   1,350 |        |  3,217 |
| infer-trace        | constructor              | 31,679 |      29 | 31,650 |        |
| infer-trace        | literal                  | 15,743 |  15,741 |        |      2 |
| infer-trace        | call                     | 12,151 |  11,545 |    606 |        |
| infer-trace        | method                   |  9,235 |   4,763 |  4,472 |        |
| infer-trace        | literal+member           |  8,767 |         |        |  8,767 |
| infer-trace        | stdlib                   |  5,019 |   4,724 |        |    295 |
| infer-trace        | container+literal        |  4,630 |   4,630 |        |        |
| infer-trace        | copy+loop                |  3,370 |   2,919 |        |    451 |
| infer-trace        | container+literal+member |  3,133 |         |        |  3,133 |
| infer-trace        | traced                   |  3,058 |         |        |  3,058 |
| infer-trace        | builtin                  |  2,954 |   2,951 |        |      3 |
| infer-trace        | loop                     |  2,344 |   2,344 |        |        |
| infer-union        | constructor              | 32,327 |      29 | 32,298 |        |
| infer-union        | literal                  | 16,464 |  16,462 |        |      2 |
| infer-union        | agreed+checker           | 15,794 |         |        | 15,794 |
| infer-union        | call                     | 13,154 |  12,450 |    704 |        |
| infer-union        | method                   |  9,893 |   5,044 |  4,849 |        |
| infer-union        | literal+member           |  9,246 |         |        |  9,246 |
| infer-union        | checker                  |  8,925 |         |        |  8,925 |
| infer-union        | stdlib                   |  5,490 |   5,174 |        |    316 |
| infer-union        | container+literal        |  5,099 |   5,099 |        |        |
| infer-union        | copy+loop                |  4,113 |   3,104 |        |  1,009 |
| infer-union        | container+literal+member |  3,629 |         |        |  3,629 |
| infer-union        | builtin                  |  3,108 |   3,105 |        |      3 |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus                | untyped | guessed | unfixed | unparsed |
| --------------------- | ------: | ------: | ------: | -------: |
| standard library      | 113,671 |  14,285 |  61,936 |        0 |
| django                |  17,216 |   2,896 |  11,692 |        0 |
| sqlalchemy            |  12,932 |   1,153 |   9,586 |        0 |
| pydantic              |   3,117 |     414 |   1,500 |        0 |
| pandas                |  77,793 |  30,315 |  29,244 |        0 |
| twisted               |  17,874 |   4,827 |  10,612 |        0 |
| pip                   |   8,923 |   1,344 |   5,336 |        0 |
| handson-ml3           |   1,952 |     294 |   1,374 |        0 |
| machine-learning-book |   3,316 |     620 |   2,088 |        0 |
| structlog             |     316 |      28 |     190 |        0 |
| attrs                 |     393 |      14 |     286 |        0 |
| click                 |     607 |      64 |     232 |        0 |
| hypercorn             |     355 |      59 |     159 |        0 |
| starlette             |     744 |     117 |     305 |        0 |
| werkzeug              |   1,293 |     139 |     609 |        0 |
| mkdocs                |   2,331 |     580 |     923 |        0 |
| httpx                 |     569 |      84 |     245 |        0 |
| black                 |   1,273 |     170 |     389 |        0 |
| fastapi               |     742 |      71 |     406 |        0 |
| cattrs                |     520 |      44 |     364 |        0 |
| pytest                |   3,000 |     313 |   1,306 |        0 |
| botocore              |   3,786 |     651 |   2,587 |        0 |
| uvicorn               |     489 |      57 |     196 |        0 |
| mcp                   |   1,720 |     248 |     752 |        0 |
| requests              |     399 |      16 |     287 |        0 |
| rich                  |   2,178 |     433 |     723 |        0 |
| urllib3               |     634 |      79 |     296 |        0 |
| sqlmodel              |     125 |      10 |     104 |        0 |
| marshmallow           |     302 |      52 |     199 |        0 |
| textual               |   6,483 |     781 |   2,868 |        0 |
| pdm                   |   2,713 |     368 |   1,098 |        0 |
| strawberry-graphql    |   1,806 |     241 |     903 |        0 |
| pygments              |   7,666 |   4,617 |   2,313 |        0 |
| streamlink            |   3,029 |     601 |   1,539 |        0 |
| sphinx                |   7,972 |     946 |   3,586 |        0 |
| tox                   |   1,762 |     162 |     605 |        0 |
| trio                  |   2,984 |     393 |   1,474 |        0 |
| langchain-core        |   3,730 |     311 |   1,714 |        0 |
| matplotlib            |  24,080 |   3,535 |  12,884 |        0 |
| healthchecks          |   5,650 |   2,110 |   1,943 |        0 |
| mealie                |   4,027 |     703 |   1,594 |        0 |
| llms-from-scratch     |   9,909 |     841 |   7,076 |        0 |
| readthedocs           |  14,136 |   1,882 |  10,661 |        0 |
| polar                 |  16,539 |   1,313 |   9,719 |        0 |
| beets                 |   1,694 |     251 |     637 |        0 |
| ctfd                  |   2,850 |     560 |   1,985 |        0 |
| babybuddy             |   3,020 |     446 |   2,323 |        0 |
| inventree             |  17,290 |   2,836 |  11,806 |        0 |
| yt-dlp                |  28,738 |   4,631 |  21,931 |        0 |
| pint                  |   3,078 |     323 |   2,105 |        0 |
| altair                |   1,700 |      65 |   1,246 |        0 |
| seaborn               |   2,895 |     310 |   1,927 |        0 |
| aiohttp               |   1,857 |     274 |     861 |        0 |
| websockets            |     791 |     130 |     297 |        0 |
| anyio                 |     715 |      69 |     416 |        0 |
| zarr                  |   2,411 |     137 |   1,105 |        0 |
| joblib                |   2,239 |     308 |   1,406 |        0 |
| networkx              |  22,456 |   2,617 |  15,864 |        0 |
| nibabel               |   8,466 |   1,518 |   5,071 |        0 |
| narwhals              |   3,112 |     130 |   1,882 |        0 |
| xarray                |  21,344 |   6,652 |   9,870 |        0 |
| litestar              |   1,905 |     203 |   1,049 |        0 |
| stripe                |   3,357 |     671 |   1,905 |        0 |
| celery                |   3,747 |     372 |   2,867 |        0 |
| optuna                |   3,595 |     445 |   1,566 |        0 |
| dask                  |  24,171 |   3,252 |  17,641 |        0 |
| mypy                  |  11,401 |   1,719 |   3,899 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus                | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| --------------------- | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| standard library      |    4 |       148.2 |     73.68 |    1 |                      1125.1 |    1177.5 | hyperfine |                yes |
| django                |    4 |       45.01 |     12.16 |    1 |                       221.2 |     236.3 | hyperfine |                yes |
| sqlalchemy            |    4 |       24.31 |     10.59 |    1 |                       234.7 |     246.6 | hyperfine |                yes |
| pydantic              |    4 |        4.16 |       1.9 |    1 |                        40.0 |      43.1 | hyperfine |                yes |
| pandas                |    4 |      280.73 |     121.3 |    1 |                      1568.4 |    1609.7 | hyperfine |                yes |
| twisted               |    4 |       31.58 |      6.86 |    1 |                       161.3 |     172.2 | hyperfine |                yes |
| pip                   |    4 |       10.75 |      5.24 |    1 |                       113.4 |     120.2 | hyperfine |                yes |
| handson-ml3           |    4 |        3.48 |      1.64 |    1 |                        46.8 |      48.0 | hyperfine |                yes |
| machine-learning-book |    4 |       36.31 |     12.23 |    1 |                       184.1 |     193.6 | hyperfine |                yes |
| structlog             |    4 |        0.71 |      0.83 |    1 |                         5.9 |       7.2 | hyperfine |                yes |
| attrs                 |    4 |        0.64 |      0.65 |    1 |                         4.7 |       5.9 | hyperfine |                yes |
| click                 |    4 |        1.08 |       1.0 |    1 |                         9.0 |      10.3 | hyperfine |                yes |
| hypercorn             |    4 |        0.66 |      0.55 |    1 |                         6.8 |       8.3 | hyperfine |                yes |
| starlette             |    4 |        1.12 |      0.77 |    1 |                         9.0 |      10.6 | hyperfine |                yes |
| werkzeug              |    4 |        2.22 |      1.31 |    1 |                        17.5 |      19.1 | hyperfine |                yes |
| mkdocs                |    4 |        2.13 |      1.35 |    1 |                        21.0 |      23.8 | hyperfine |                yes |
| httpx                 |    4 |        1.06 |      1.22 |    1 |                         8.7 |      10.0 | hyperfine |                yes |
| black                 |    4 |        1.56 |      1.07 |    1 |                        13.3 |      14.7 | hyperfine |                yes |
| fastapi               |    4 |         1.4 |       1.1 |    1 |                        15.7 |      17.7 | hyperfine |                yes |
| cattrs                |    4 |        0.83 |      1.04 |    1 |                         8.4 |      10.1 | hyperfine |                yes |
| pytest                |    4 |        3.77 |      2.08 |    1 |                        34.6 |      37.2 | hyperfine |                yes |
| botocore              |    4 |        3.67 |       1.6 |    1 |                        44.1 |      47.4 | hyperfine |                yes |
| uvicorn               |    4 |        1.01 |      0.65 |    1 |                         9.8 |      11.4 | hyperfine |                yes |
| mcp                   |    4 |        2.93 |      1.37 |    1 |                        26.1 |      28.9 | hyperfine |                yes |
| requests              |    4 |         0.7 |      0.56 |    1 |                         5.6 |       6.9 | hyperfine |                yes |
| rich                  |    4 |        3.19 |      1.23 |    1 |                        29.6 |      31.3 | hyperfine |                yes |
| urllib3               |    4 |        1.26 |       0.8 |    1 |                         9.8 |      11.3 | hyperfine |                yes |
| sqlmodel              |    4 |        0.76 |       0.9 |    1 |                         7.2 |      10.1 | hyperfine |                yes |
| marshmallow           |    4 |        0.78 |      0.96 |    1 |                         4.5 |       5.7 | hyperfine |                yes |
| textual               |    4 |        9.33 |      4.17 |    1 |                        63.2 |      67.7 | hyperfine |                yes |
| pdm                   |    4 |        5.09 |      2.49 |    1 |                        40.5 |      44.6 | hyperfine |                yes |
| strawberry-graphql    |    4 |        5.15 |      1.99 |    1 |                        39.4 |      44.2 | hyperfine |                yes |
| pygments              |    4 |        7.65 |      3.65 |    1 |                        84.3 |      88.1 | hyperfine |                yes |
| streamlink            |    4 |        4.76 |      1.82 |    1 |                        50.4 |      53.7 | hyperfine |                yes |
| sphinx                |    4 |       10.48 |      4.49 |    1 |                       107.1 |     111.1 | hyperfine |                yes |
| tox                   |    4 |        3.57 |      2.03 |    1 |                        23.5 |      25.0 | hyperfine |                yes |
| trio                  |    4 |        3.39 |      1.48 |    1 |                        38.9 |      40.5 | hyperfine |                yes |
| langchain-core        |    4 |        4.53 |      2.21 |    1 |                        49.1 |      53.3 | hyperfine |                yes |
| matplotlib            |    4 |       83.95 |     47.79 |    1 |                       726.0 |     751.6 | hyperfine |                yes |
| healthchecks          |    4 |        8.69 |      3.66 |    1 |                        70.6 |      76.2 | hyperfine |                yes |
| mealie                |    4 |       45.34 |     24.47 |    1 |                       150.0 |     173.1 | hyperfine |                yes |
| llms-from-scratch     |    4 |       20.01 |     14.86 |    1 |                       123.2 |     129.4 | hyperfine |                yes |
| readthedocs           |    4 |       19.44 |      9.92 |    1 |                       188.9 |     189.8 | hyperfine |                yes |
| polar                 |    4 |       27.42 |      9.27 |    1 |                       228.3 |     241.8 | hyperfine |                yes |
| beets                 |    4 |        2.87 |      1.98 |    1 |                        25.8 |      28.0 | hyperfine |                yes |
| ctfd                  |    4 |        3.89 |      2.72 |    1 |                        36.1 |      43.0 | hyperfine |                yes |
| babybuddy             |    4 |       17.08 |      5.48 |    1 |                        75.1 |      54.2 | hyperfine |                yes |
| inventree             |    4 |        47.8 |     28.08 |    1 |                       316.9 |     321.0 | hyperfine |                yes |
| yt-dlp                |    4 |       25.84 |     11.38 |    1 |                       207.3 |     224.3 | hyperfine |                yes |
| pint                  |    4 |        3.35 |      2.46 |    1 |                        42.2 |      47.8 | hyperfine |                yes |
| altair                |    4 |        7.11 |      7.17 |    1 |                        80.4 |      90.0 | hyperfine |                yes |
| seaborn               |    4 |         6.0 |      5.45 |    1 |                        68.3 |      81.6 | hyperfine |                yes |
| aiohttp               |    4 |        3.25 |      2.45 |    1 |                        28.6 |      30.7 | hyperfine |                yes |
| websockets            |    4 |        1.36 |      0.71 |    1 |                        13.0 |      15.0 | hyperfine |                yes |
| anyio                 |    4 |        1.61 |      1.39 |    1 |                        15.0 |      16.7 | hyperfine |                yes |
| zarr                  |    4 |        3.69 |      1.91 |    1 |                        36.5 |      40.1 | hyperfine |                yes |
| joblib                |    4 |        2.89 |      1.99 |    1 |                        31.0 |      35.3 | hyperfine |                yes |
| networkx              |    4 |       47.73 |     15.83 |    1 |                       296.8 |     297.5 | hyperfine |                yes |
| nibabel               |    4 |        9.79 |       5.2 |    1 |                        95.0 |     107.6 | hyperfine |                yes |
| narwhals              |    4 |        7.66 |      3.32 |    1 |                        77.2 |      87.7 | hyperfine |                yes |
| xarray                |    4 |        45.9 |     29.42 |    1 |                       387.5 |     408.7 | hyperfine |                yes |
| litestar              |    4 |        4.67 |      2.44 |    1 |                        48.7 |      53.6 | hyperfine |                yes |
| stripe                |    4 |       21.87 |      7.56 |    1 |                       229.2 |     238.2 | hyperfine |                yes |
| celery                |    4 |        11.0 |      7.55 |    1 |                        88.5 |      99.1 | hyperfine |                yes |
| optuna                |    4 |         9.1 |      5.37 |    1 |                        86.1 |      93.1 | hyperfine |                yes |
| dask                  |    4 |       57.03 |     28.53 |    1 |                       529.7 |     554.4 | hyperfine |                yes |
| mypy                  |    4 |       14.52 |      5.56 |    1 |                       148.2 |     151.5 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus             | tier                |   told |   held | differed | resting on the trace |                                                                            tests | seconds | untraced |
| ------------------ | ------------------- | -----: | -----: | -------: | -------------------: | -------------------------------------------------------------------------------: | ------: | -------: |
| django             |                     |        |        |          |                  483 |          Ran 17595 tests: FAILED (failures=5, skipped=1149, expected failures=5) |    64.6 |     60.4 |
| django             | certain             |    981 |    980 |        1 |                      |                                                                                  |         |          |
| django             | likely              |    397 |    396 |        1 |                      |                                                                                  |         |          |
| django             | guess               |    340 |    323 |       17 |                      |                                                                                  |         |          |
| django             | infer-union certain |    965 |    964 |        1 |                      |                                                                                  |         |          |
| django             | infer-union likely  |    387 |    386 |        1 |                      |                                                                                  |         |          |
| django             | infer-union guess   |    916 |    881 |       35 |                      |                                                                                  |         |          |
| sqlalchemy         |                     |        |        |          |                  149 |                                             29521 passed, 975 skipped, 1 warning |   126.4 |    117.3 |
| sqlalchemy         | certain             |  1,195 |  1,166 |       29 |                      |                                                                                  |         |          |
| sqlalchemy         | likely              |    207 |    203 |        4 |                      |                                                                                  |         |          |
| sqlalchemy         | guess               |    115 |    111 |        4 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union certain |  1,196 |  1,167 |       29 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union likely  |    222 |    218 |        4 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union guess   |    742 |    716 |       26 |                      |                                                                                  |         |          |
| pydantic           |                     |        |        |          |                    1 |                                  65 failed, 6900 passed, 350 skipped, 29 xfailed |   119.0 |     93.0 |
| pydantic           | certain             |    535 |    530 |        5 |                      |                                                                                  |         |          |
| pydantic           | likely              |     54 |     54 |        0 |                      |                                                                                  |         |          |
| pydantic           | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union certain |    535 |    530 |        5 |                      |                                                                                  |         |          |
| pydantic           | infer-union likely  |     54 |     54 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union guess   |    149 |    149 |        0 |                      |                                                                                  |         |          |
| pandas             |                     |        |        |          |                1,408 |                            165411 passed, 24659 skipped, 753 xfailed, 84 xpassed |   134.3 |    118.3 |
| pandas             | certain             | 13,978 | 13,850 |      128 |                      |                                                                                  |         |          |
| pandas             | likely              | 23,588 | 23,444 |      144 |                      |                                                                                  |         |          |
| pandas             | guess               |  2,606 |  2,560 |       46 |                      |                                                                                  |         |          |
| pandas             | infer-union certain | 13,972 | 13,844 |      128 |                      |                                                                                  |         |          |
| pandas             | infer-union likely  | 23,381 | 23,233 |      148 |                      |                                                                                  |         |          |
| pandas             | infer-union guess   |  5,367 |  5,224 |      143 |                      |                                                                                  |         |          |
| structlog          |                     |        |        |          |                    0 |                                    24 failed, 860 passed, 37 skipped, 2 warnings |     2.9 |      2.0 |
| structlog          | certain             |     64 |     64 |        0 |                      |                                                                                  |         |          |
| structlog          | likely              |      7 |      7 |        0 |                      |                                                                                  |         |          |
| structlog          | guess               |      5 |      5 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union certain |     64 |     64 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union likely  |      7 |      7 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union guess   |     25 |     25 |        0 |                      |                                                                                  |         |          |
| attrs              |                     |        |        |          |                    2 |                                      1 failed, 1382 passed, 2 skipped, 2 xfailed |     7.3 |      2.7 |
| attrs              | certain             |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | likely              |     11 |     11 |        0 |                      |                                                                                  |         |          |
| attrs              | guess               |      1 |      1 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union certain |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union likely  |     11 |     11 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union guess   |     18 |     16 |        2 |                      |                                                                                  |         |          |
| click              |                     |        |        |          |                    0 |                             1991 passed, 24 skipped, 31000 deselected, 1 xfailed |     8.1 |      5.6 |
| click              | certain             |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | likely              |     29 |     28 |        1 |                      |                                                                                  |         |          |
| click              | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| click              | infer-union certain |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | infer-union likely  |     26 |     25 |        1 |                      |                                                                                  |         |          |
| click              | infer-union guess   |     88 |     88 |        0 |                      |                                                                                  |         |          |
| hypercorn          |                     |        |        |          |                    0 |                                                             2 failed, 194 passed |     9.5 |     10.7 |
| hypercorn          | certain             |     63 |     63 |        0 |                      |                                                                                  |         |          |
| hypercorn          | likely              |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | guess               |      7 |      7 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union certain |     64 |     64 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union likely  |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union guess   |     41 |     40 |        1 |                      |                                                                                  |         |          |
| starlette          |                     |        |        |          |                    0 |                                                1271 passed, 2 skipped, 2 xfailed |    14.3 |     13.6 |
| starlette          | certain             |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | likely              |     65 |     65 |        0 |                      |                                                                                  |         |          |
| starlette          | guess               |     30 |     30 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union certain |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | infer-union likely  |     64 |     64 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union guess   |    120 |    120 |        0 |                      |                                                                                  |         |          |
| werkzeug           |                     |        |        |          |                    0 |                                       1 failed, 979 passed, 1 skipped, 1 warning |    10.8 |     16.9 |
| werkzeug           | certain             |    366 |    362 |        4 |                      |                                                                                  |         |          |
| werkzeug           | likely              |     57 |     57 |        0 |                      |                                                                                  |         |          |
| werkzeug           | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union certain |    367 |    363 |        4 |                      |                                                                                  |         |          |
| werkzeug           | infer-union likely  |     53 |     53 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union guess   |    168 |    168 |        0 |                      |                                                                                  |         |          |
| mkdocs             |                     |        |        |          |                   12 |                          Ran 724 tests: FAILED (failures=2, errors=2, skipped=4) |    10.1 |     13.2 |
| mkdocs             | certain             |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | likely              |    410 |    410 |        0 |                      |                                                                                  |         |          |
| mkdocs             | guess               |    125 |    125 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union certain |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | infer-union likely  |    411 |    411 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union guess   |    259 |    258 |        1 |                      |                                                                                  |         |          |
| httpx              |                     |        |        |          |                    0 |                                                 1 failed, 1416 passed, 1 skipped |     7.5 |      9.2 |
| httpx              | certain             |    187 |    187 |        0 |                      |                                                                                  |         |          |
| httpx              | likely              |     51 |     51 |        0 |                      |                                                                                  |         |          |
| httpx              | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union certain |    188 |    188 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union likely  |     52 |     52 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union guess   |    106 |    105 |        1 |                      |                                                                                  |         |          |
| black              |                     |        |        |          |                    0 |                                         519 passed, 1 skipped, 9 subtests passed |     7.9 |      7.1 |
| black              | certain             |    611 |    611 |        0 |                      |                                                                                  |         |          |
| black              | likely              |    110 |    110 |        0 |                      |                                                                                  |         |          |
| black              | guess               |     37 |     37 |        0 |                      |                                                                                  |         |          |
| black              | infer-union certain |    611 |    611 |        0 |                      |                                                                                  |         |          |
| black              | infer-union likely  |    107 |    107 |        0 |                      |                                                                                  |         |          |
| black              | infer-union guess   |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            |                     |        |        |          |                    0 |                                               3551 passed, 17 skipped, 4 xfailed |    25.3 |     14.3 |
| fastapi            | certain             |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| fastapi            | guess               |     23 |     23 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union certain |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union likely  |     32 |     32 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union guess   |     88 |     87 |        1 |                      |                                                                                  |         |          |
| cattrs             |                     |        |        |          |                    0 |                                                           994 passed, 15 xfailed |    18.1 |     23.5 |
| cattrs             | certain             |    106 |    104 |        2 |                      |                                                                                  |         |          |
| cattrs             | likely              |     29 |     29 |        0 |                      |                                                                                  |         |          |
| cattrs             | guess               |     13 |     13 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union certain |    103 |    101 |        2 |                      |                                                                                  |         |          |
| cattrs             | infer-union likely  |     28 |     28 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union guess   |     70 |     66 |        4 |                      |                                                                                  |         |          |
| pytest             |                     |        |        |          |                    9 |              46 failed, 4059 passed, 110 skipped, 14 xfailed, 1 xpassed, 1 error |    42.2 |     18.8 |
| pytest             | certain             |  1,110 |  1,099 |       11 |                      |                                                                                  |         |          |
| pytest             | likely              |    126 |    126 |        0 |                      |                                                                                  |         |          |
| pytest             | guess               |    106 |    106 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union certain |  1,110 |  1,099 |       11 |                      |                                                                                  |         |          |
| pytest             | infer-union likely  |    140 |    140 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union guess   |    413 |    411 |        2 |                      |                                                                                  |         |          |
| botocore           |                     |        |        |          |                  288 |                                                          4600 passed, 96 skipped |    58.7 |     58.7 |
| botocore           | certain             |    331 |    330 |        1 |                      |                                                                                  |         |          |
| botocore           | likely              |    159 |    159 |        0 |                      |                                                                                  |         |          |
| botocore           | guess               |    116 |    109 |        7 |                      |                                                                                  |         |          |
| botocore           | infer-union certain |    328 |    327 |        1 |                      |                                                                                  |         |          |
| botocore           | infer-union likely  |    157 |    156 |        1 |                      |                                                                                  |         |          |
| botocore           | infer-union guess   |    282 |    274 |        8 |                      |                                                                                  |         |          |
| uvicorn            |                     |        |        |          |                    0 |                                                          1350 passed, 12 skipped |    41.7 |     29.6 |
| uvicorn            | certain             |    170 |    166 |        4 |                      |                                                                                  |         |          |
| uvicorn            | likely              |     28 |     28 |        0 |                      |                                                                                  |         |          |
| uvicorn            | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union certain |    171 |    167 |        4 |                      |                                                                                  |         |          |
| uvicorn            | infer-union likely  |     29 |     29 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union guess   |     98 |     94 |        4 |                      |                                                                                  |         |          |
| mcp                |                     |        |        |          |                    0 |                                      3 failed, 6092 passed, 8 skipped, 1 xfailed |    18.3 |     16.6 |
| mcp                | certain             |    535 |    535 |        0 |                      |                                                                                  |         |          |
| mcp                | likely              |    142 |    141 |        1 |                      |                                                                                  |         |          |
| mcp                | guess               |     53 |     52 |        1 |                      |                                                                                  |         |          |
| mcp                | infer-union certain |    535 |    535 |        0 |                      |                                                                                  |         |          |
| mcp                | infer-union likely  |    143 |    142 |        1 |                      |                                                                                  |         |          |
| mcp                | infer-union guess   |    277 |    272 |        5 |                      |                                                                                  |         |          |
| requests           |                     |        |        |          |                    0 |                                   617 passed, 15 skipped, 1 xpassed, 18 warnings |    23.4 |     22.3 |
| requests           | certain             |     63 |     62 |        1 |                      |                                                                                  |         |          |
| requests           | likely              |     10 |     10 |        0 |                      |                                                                                  |         |          |
| requests           | guess               |      2 |      2 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union certain |     63 |     62 |        1 |                      |                                                                                  |         |          |
| requests           | infer-union likely  |      9 |      9 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union guess   |    117 |    117 |        0 |                      |                                                                                  |         |          |
| rich               |                     |        |        |          |                    0 |                                                           956 passed, 25 skipped |     6.1 |      5.8 |
| rich               | certain             |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | likely              |    150 |    150 |        0 |                      |                                                                                  |         |          |
| rich               | guess               |     69 |     68 |        1 |                      |                                                                                  |         |          |
| rich               | infer-union certain |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union likely  |    157 |    157 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union guess   |    428 |    427 |        1 |                      |                                                                                  |         |          |
| urllib3            |                     |        |        |          |                    0 |                                 2418 passed, 288 skipped, 4 xfailed, 71 warnings |    85.1 |     66.7 |
| urllib3            | certain             |    151 |    150 |        1 |                      |                                                                                  |         |          |
| urllib3            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| urllib3            | guess               |     13 |     12 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union certain |    151 |    150 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union likely  |     31 |     31 |        0 |                      |                                                                                  |         |          |
| urllib3            | infer-union guess   |     90 |     87 |        3 |                      |                                                                                  |         |          |
| sqlmodel           |                     |        |        |          |                    0 |                                                          268 passed, 41 warnings |    15.0 |      8.9 |
| sqlmodel           | certain             |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | likely              |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | guess               |      1 |      1 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union certain |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union likely  |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union guess   |      8 |      8 |        0 |                      |                                                                                  |         |          |
| marshmallow        |                     |        |        |          |                    0 |                                                                      1188 passed |     2.5 |      1.4 |
| marshmallow        | certain             |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | likely              |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union certain |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | infer-union likely  |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union guess   |     21 |     20 |        1 |                      |                                                                                  |         |          |
| pdm                |                     |        |        |          |                    0 |                                    1 failed, 1471 passed, 1 skipped, 60 warnings |    24.7 |     11.3 |
| pdm                | certain             |    936 |    933 |        3 |                      |                                                                                  |         |          |
| pdm                | likely              |    140 |    140 |        0 |                      |                                                                                  |         |          |
| pdm                | guess               |    100 |     99 |        1 |                      |                                                                                  |         |          |
| pdm                | infer-union certain |    937 |    934 |        3 |                      |                                                                                  |         |          |
| pdm                | infer-union likely  |    147 |    147 |        0 |                      |                                                                                  |         |          |
| pdm                | infer-union guess   |    424 |    421 |        3 |                      |                                                                                  |         |          |
| strawberry-graphql |                     |        |        |          |                    0 |          51 failed, 2521 passed, 3293 skipped, 7 xfailed, 35 warnings, 25 errors |    17.5 |     10.1 |
| strawberry-graphql | certain             |    422 |    416 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | likely              |    115 |    114 |        1 |                      |                                                                                  |         |          |
| strawberry-graphql | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union certain |    424 |    418 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union likely  |    114 |    112 |        2 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union guess   |    127 |    123 |        4 |                      |                                                                                  |         |          |
| pygments           |                     |        |        |          |                   88 |                                                          5330 passed, 16 skipped |    25.7 |     13.7 |
| pygments           | certain             |    290 |    290 |        0 |                      |                                                                                  |         |          |
| pygments           | likely              |     89 |     89 |        0 |                      |                                                                                  |         |          |
| pygments           | guess               |     62 |     62 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union certain |    285 |    285 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union likely  |     92 |     92 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union guess   |    180 |    180 |        0 |                      |                                                                                  |         |          |
| streamlink         |                     |        |        |          |                    8 |                                     15 failed, 7233 passed, 36 skipped, 9 errors |    20.2 |     30.0 |
| streamlink         | certain             |    295 |    293 |        2 |                      |                                                                                  |         |          |
| streamlink         | likely              |     48 |     48 |        0 |                      |                                                                                  |         |          |
| streamlink         | guess               |     45 |     45 |        0 |                      |                                                                                  |         |          |
| streamlink         | infer-union certain |    297 |    295 |        2 |                      |                                                                                  |         |          |
| streamlink         | infer-union likely  |     61 |     56 |        5 |                      |                                                                                  |         |          |
| streamlink         | infer-union guess   |    203 |    201 |        2 |                      |                                                                                  |         |          |
| sphinx             |                     |        |        |          |                    0 |                                   7 failed, 2394 passed, 23 skipped, 35 warnings |    16.4 |     13.0 |
| sphinx             | certain             |  2,183 |  2,151 |       32 |                      |                                                                                  |         |          |
| sphinx             | likely              |    452 |    452 |        0 |                      |                                                                                  |         |          |
| sphinx             | guess               |    191 |    186 |        5 |                      |                                                                                  |         |          |
| sphinx             | infer-union certain |  2,184 |  2,152 |       32 |                      |                                                                                  |         |          |
| sphinx             | infer-union likely  |    449 |    447 |        2 |                      |                                                                                  |         |          |
| sphinx             | infer-union guess   |    893 |    856 |       37 |                      |                                                                                  |         |          |
| tox                |                     |        |        |          |                    0 |                                     17 failed, 8525 passed, 31 skipped, 6 errors |    22.3 |     16.5 |
| tox                | certain             |    757 |    754 |        3 |                      |                                                                                  |         |          |
| tox                | likely              |     83 |     83 |        0 |                      |                                                                                  |         |          |
| tox                | guess               |     26 |     25 |        1 |                      |                                                                                  |         |          |
| tox                | infer-union certain |    759 |    756 |        3 |                      |                                                                                  |         |          |
| tox                | infer-union likely  |     87 |     87 |        0 |                      |                                                                                  |         |          |
| tox                | infer-union guess   |    253 |    250 |        3 |                      |                                                                                  |         |          |
| trio               |                     |        |        |          |                    0 |                                                871 passed, 23 skipped, 3 xfailed |    71.2 |     91.5 |
| trio               | certain             |    889 |    887 |        2 |                      |                                                                                  |         |          |
| trio               | likely              |    288 |    288 |        0 |                      |                                                                                  |         |          |
| trio               | guess               |     36 |     36 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union certain |    890 |    888 |        2 |                      |                                                                                  |         |          |
| trio               | infer-union likely  |    294 |    294 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union guess   |    469 |    463 |        6 |                      |                                                                                  |         |          |
| langchain-core     |                     |        |        |          |                    0 |              1 failed, 2409 passed, 20 skipped, 9 xfailed, 1 xpassed, 8 warnings |    15.1 |     15.5 |
| langchain-core     | certain             |  1,023 |  1,018 |        5 |                      |                                                                                  |         |          |
| langchain-core     | likely              |    136 |    136 |        0 |                      |                                                                                  |         |          |
| langchain-core     | guess               |     74 |     71 |        3 |                      |                                                                                  |         |          |
| langchain-core     | infer-union certain |  1,023 |  1,018 |        5 |                      |                                                                                  |         |          |
| langchain-core     | infer-union likely  |    144 |    144 |        0 |                      |                                                                                  |         |          |
| langchain-core     | infer-union guess   |    329 |    322 |        7 |                      |                                                                                  |         |          |
| mealie             |                     |        |        |          |                    4 |                                                          3974 passed, 18 skipped |    60.3 |     77.5 |
| mealie             | certain             |  1,137 |  1,128 |        9 |                      |                                                                                  |         |          |
| mealie             | likely              |    336 |    332 |        4 |                      |                                                                                  |         |          |
| mealie             | guess               |    113 |    113 |        0 |                      |                                                                                  |         |          |
| mealie             | infer-union certain |  1,135 |  1,126 |        9 |                      |                                                                                  |         |          |
| mealie             | infer-union likely  |    339 |    335 |        4 |                      |                                                                                  |         |          |
| mealie             | infer-union guess   |    661 |    614 |       47 |                      |                                                                                  |         |          |
| beets              |                     |        |        |          |                    0 |              3006 passed, 131 skipped, 11 xfailed, 9 warnings, 8 subtests passed |    20.1 |     20.5 |
| beets              | certain             |    610 |    608 |        2 |                      |                                                                                  |         |          |
| beets              | likely              |    108 |    108 |        0 |                      |                                                                                  |         |          |
| beets              | guess               |     69 |     64 |        5 |                      |                                                                                  |         |          |
| beets              | infer-union certain |    613 |    611 |        2 |                      |                                                                                  |         |          |
| beets              | infer-union likely  |    118 |    118 |        0 |                      |                                                                                  |         |          |
| beets              | infer-union guess   |    281 |    274 |        7 |                      |                                                                                  |         |          |
| yt-dlp             |                     |        |        |          |                   38 |                     913 passed, 402 skipped, 5861 deselected, 67 subtests passed |   123.5 |    144.6 |
| yt-dlp             | certain             |    363 |    362 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | likely              |     65 |     65 |        0 |                      |                                                                                  |         |          |
| yt-dlp             | guess               |     80 |     79 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union certain |    366 |    365 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union likely  |     64 |     63 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union guess   |    229 |    224 |        5 |                      |                                                                                  |         |          |
| pint               |                     |        |        |          |                    5 | 1 failed, 2289 passed, 590 skipped, 11 xfailed, 14 warnings, 298 subtests passed |    32.1 |     42.7 |
| pint               | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| pint               | likely              |     14 |     12 |        2 |                      |                                                                                  |         |          |
| pint               | guess               |     22 |     22 |        0 |                      |                                                                                  |         |          |
| pint               | infer-union certain |    219 |    216 |        3 |                      |                                                                                  |         |          |
| pint               | infer-union likely  |     15 |     13 |        2 |                      |                                                                                  |         |          |
| pint               | infer-union guess   |    125 |    124 |        1 |                      |                                                                                  |         |          |
| altair             |                     |        |        |          |                    6 |            28 failed, 1866 passed, 12 skipped, 6 xfailed, 4 xpassed, 92 warnings |    22.3 |     18.8 |
| altair             | certain             |    202 |    201 |        1 |                      |                                                                                  |         |          |
| altair             | likely              |     35 |     35 |        0 |                      |                                                                                  |         |          |
| altair             | guess               |      6 |      5 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union certain |    202 |    201 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union likely  |     37 |     37 |        0 |                      |                                                                                  |         |          |
| altair             | infer-union guess   |     77 |     75 |        2 |                      |                                                                                  |         |          |
| seaborn            |                     |        |        |          |                   53 |            20 failed, 2178 passed, 11 skipped, 6 xfailed, 958 warnings, 8 errors |    56.4 |     45.0 |
| seaborn            | certain             |    502 |    500 |        2 |                      |                                                                                  |         |          |
| seaborn            | likely              |    134 |    133 |        1 |                      |                                                                                  |         |          |
| seaborn            | guess               |    106 |    102 |        4 |                      |                                                                                  |         |          |
| seaborn            | infer-union certain |    501 |    499 |        2 |                      |                                                                                  |         |          |
| seaborn            | infer-union likely  |    129 |    129 |        0 |                      |                                                                                  |         |          |
| seaborn            | infer-union guess   |    336 |    325 |       11 |                      |                                                                                  |         |          |
| aiohttp            |                     |        |        |          |                    0 |                 3 failed, 4840 passed, 535 skipped, 2 xfailed, 4 subtests passed |   102.2 |     87.7 |
| aiohttp            | certain             |    537 |    519 |       18 |                      |                                                                                  |         |          |
| aiohttp            | likely              |    121 |    120 |        1 |                      |                                                                                  |         |          |
| aiohttp            | guess               |     81 |     75 |        6 |                      |                                                                                  |         |          |
| aiohttp            | infer-union certain |    539 |    521 |       18 |                      |                                                                                  |         |          |
| aiohttp            | infer-union likely  |    115 |    114 |        1 |                      |                                                                                  |         |          |
| aiohttp            | infer-union guess   |    367 |    358 |        9 |                      |                                                                                  |         |          |
| websockets         |                     |        |        |          |                    0 |                                                   Ran 2589 tests: OK (skipped=8) |    44.5 |     27.6 |
| websockets         | certain             |    260 |    259 |        1 |                      |                                                                                  |         |          |
| websockets         | likely              |     76 |     76 |        0 |                      |                                                                                  |         |          |
| websockets         | guess               |     28 |     28 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union certain |    262 |    261 |        1 |                      |                                                                                  |         |          |
| websockets         | infer-union likely  |     72 |     72 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union guess   |    123 |    123 |        0 |                      |                                                                                  |         |          |
| anyio              |                     |        |        |          |                    0 |                               3824 passed, 19 skipped, 388 deselected, 5 xfailed |   134.0 |    123.6 |
| anyio              | certain             |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | likely              |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union certain |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union likely  |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union guess   |      0 |      0 |        0 |                      |                                                                                  |         |          |
| zarr               |                     |        |        |          |                    0 |                                             8422 passed, 1205 skipped, 4 xfailed |   171.5 |    175.9 |
| zarr               | certain             |    779 |    766 |       13 |                      |                                                                                  |         |          |
| zarr               | likely              |     58 |     58 |        0 |                      |                                                                                  |         |          |
| zarr               | guess               |     32 |     30 |        2 |                      |                                                                                  |         |          |
| zarr               | infer-union certain |    779 |    766 |       13 |                      |                                                                                  |         |          |
| zarr               | infer-union likely  |     68 |     68 |        0 |                      |                                                                                  |         |          |
| zarr               | infer-union guess   |    362 |    353 |        9 |                      |                                                                                  |         |          |
| joblib             |                     |        |        |          |                   10 |                       10 failed, 1482 passed, 45 skipped, 4 xpassed, 90 warnings |   192.5 |    183.2 |
| joblib             | certain             |    127 |    127 |        0 |                      |                                                                                  |         |          |
| joblib             | likely              |     24 |     24 |        0 |                      |                                                                                  |         |          |
| joblib             | guess               |     21 |     21 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union certain |    125 |    125 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union likely  |     25 |     25 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union guess   |     77 |     74 |        3 |                      |                                                                                  |         |          |
| networkx           |                     |        |        |          |                  361 |                                            10083 passed, 62 skipped, 741 xfailed |    24.8 |     20.8 |
| networkx           | certain             |    933 |    932 |        1 |                      |                                                                                  |         |          |
| networkx           | likely              |    225 |    225 |        0 |                      |                                                                                  |         |          |
| networkx           | guess               |    120 |    116 |        4 |                      |                                                                                  |         |          |
| networkx           | infer-union certain |    930 |    929 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union likely  |    231 |    230 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union guess   |    711 |    663 |       48 |                      |                                                                                  |         |          |
| nibabel            |                     |        |        |          |                   79 |                  5279 passed, 303 skipped, 40 xfailed, 6 xpassed, 27001 warnings |    16.2 |     17.3 |
| nibabel            | certain             |    418 |    415 |        3 |                      |                                                                                  |         |          |
| nibabel            | likely              |    201 |    201 |        0 |                      |                                                                                  |         |          |
| nibabel            | guess               |    154 |    152 |        2 |                      |                                                                                  |         |          |
| nibabel            | infer-union certain |    418 |    415 |        3 |                      |                                                                                  |         |          |
| nibabel            | infer-union likely  |    207 |    205 |        2 |                      |                                                                                  |         |          |
| nibabel            | infer-union guess   |    420 |    395 |       25 |                      |                                                                                  |         |          |
| narwhals           |                     |        |        |          |                    0 |                               972 failed, 11116 passed, 235 skipped, 699 xfailed |    32.2 |     37.2 |
| narwhals           | certain             |    578 |    576 |        2 |                      |                                                                                  |         |          |
| narwhals           | likely              |     42 |     42 |        0 |                      |                                                                                  |         |          |
| narwhals           | guess               |     24 |     24 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union certain |    578 |    576 |        2 |                      |                                                                                  |         |          |
| narwhals           | infer-union likely  |     58 |     58 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union guess   |    307 |    297 |       10 |                      |                                                                                  |         |          |
| xarray             |                     |        |        |          |                   19 |  3 failed, 6333 passed, 9626 skipped, 11 xfailed, 4 xpassed, 1 warning, 3 errors |    19.1 |     27.3 |
| xarray             | certain             |    977 |    966 |       11 |                      |                                                                                  |         |          |
| xarray             | likely              |    145 |    144 |        1 |                      |                                                                                  |         |          |
| xarray             | guess               |    128 |    127 |        1 |                      |                                                                                  |         |          |
| xarray             | infer-union certain |    978 |    967 |       11 |                      |                                                                                  |         |          |
| xarray             | infer-union likely  |    161 |    159 |        2 |                      |                                                                                  |         |          |
| xarray             | infer-union guess   |    721 |    712 |        9 |                      |                                                                                  |         |          |
| litestar           |                     |        |        |          |                    0 |  6 failed, 5645 passed, 256 skipped, 13 xfailed, 30 xpassed, 3 warnings, 1 rerun |    23.2 |     36.7 |
| litestar           | certain             |    497 |    496 |        1 |                      |                                                                                  |         |          |
| litestar           | likely              |     97 |     97 |        0 |                      |                                                                                  |         |          |
| litestar           | guess               |     50 |     50 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union certain |    498 |    497 |        1 |                      |                                                                                  |         |          |
| litestar           | infer-union likely  |    102 |    102 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union guess   |    272 |    271 |        1 |                      |                                                                                  |         |          |
| celery             |                     |        |        |          |                   66 |                                     3 failed, 3521 passed, 36 skipped, 3 xfailed |    72.6 |     50.2 |
| celery             | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | likely              |     53 |     52 |        1 |                      |                                                                                  |         |          |
| celery             | guess               |     22 |     18 |        4 |                      |                                                                                  |         |          |
| celery             | infer-union certain |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | infer-union likely  |     52 |     51 |        1 |                      |                                                                                  |         |          |
| celery             | infer-union guess   |    163 |    143 |       20 |                      |                                                                                  |         |          |
| optuna             |                     |        |        |          |                    0 |                     263 failed, 4207 passed, 43 skipped, 336 warnings, 12 errors |   151.3 |    155.8 |
| optuna             | certain             |    700 |    700 |        0 |                      |                                                                                  |         |          |
| optuna             | likely              |    130 |    130 |        0 |                      |                                                                                  |         |          |
| optuna             | guess               |    145 |    145 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union certain |    702 |    702 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union likely  |    132 |    132 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union guess   |    519 |    516 |        3 |                      |                                                                                  |         |          |
| dask               |                     |        |        |          |                  156 |         5 failed, 16196 passed, 1089 skipped, 513 xfailed, 2 xpassed, 6 warnings |   154.7 |    137.8 |
| dask               | certain             |  1,079 |  1,072 |        7 |                      |                                                                                  |         |          |
| dask               | likely              |    200 |    198 |        2 |                      |                                                                                  |         |          |
| dask               | guess               |    178 |    174 |        4 |                      |                                                                                  |         |          |
| dask               | infer-union certain |  1,077 |  1,070 |        7 |                      |                                                                                  |         |          |
| dask               | infer-union likely  |    200 |    197 |        3 |                      |                                                                                  |         |          |
| dask               | infer-union guess   |    710 |    681 |       29 |                      |                                                                                  |         |          |
| mypy               |                     |        |        |          |                    0 |                        14464 passed, 366 skipped, 12 xfailed, 46 subtests passed |   303.0 |    261.6 |
| mypy               | certain             |  3,823 |  3,823 |        0 |                      |                                                                                  |         |          |
| mypy               | likely              |    812 |    812 |        0 |                      |                                                                                  |         |          |
| mypy               | guess               |    256 |    256 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union certain |  3,823 |  3,823 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union likely  |    835 |    835 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union guess   |  1,800 |  1,800 |        0 |                      |                                                                                  |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus             | shape                                        | no fix | traced | one type |
| ------------------ | -------------------------------------------- | -----: | -----: | -------: |
| django             | `call: chained .method()`                    |  1,352 |    949 |      602 |
| django             | `call: self.method()`                        |    978 |    654 |      415 |
| django             | `call: imported function`                    |    658 |    273 |      200 |
| django             | `call: param.method()`                       |    656 |    473 |      374 |
| django             | `call: local.method()`                       |    551 |    387 |      263 |
| django             | `empty list`                                 |    451 |      0 |        0 |
| django             | `copy: local`                                |    436 |    322 |      224 |
| django             | `attr: chained`                              |    406 |    280 |      183 |
| django             | `copy: param (unannotated)`                  |    350 |    241 |      143 |
| django             | `attr: self.x`                               |    342 |    269 |      142 |
| django             | `other constant`                             |    330 |     22 |       22 |
| django             | `None literal`                               |    318 |    103 |      103 |
| django             | `call: imported.attr()`                      |    301 |    146 |       97 |
| django             | `subscript: other`                           |    265 |    197 |      161 |
| django             | `dict (mixed/unknown elements)`              |    237 |    104 |       73 |
| django             | `empty dict`                                 |    202 |      0 |        0 |
| django             | `call: module function (unannotated)`        |    185 |    133 |       96 |
| django             | `tuple (mixed/unknown elements)`             |    176 |     95 |       72 |
| django             | `copy: imported`                             |    175 |      8 |        7 |
| django             | `call: builtin getattr()`                    |    174 |    153 |       70 |
| django             | `subscript: local[...]`                      |    173 |    110 |       90 |
| django             | `attr: local.x`                              |    170 |    129 |       92 |
| django             | `ListComp (unknown elements)`                |    165 |    119 |       81 |
| django             | `list (mixed/unknown elements)`              |    160 |     56 |       44 |
| django             | `conditional`                                |    157 |    127 |       64 |
| django             | `subscript: param[...]`                      |    136 |    111 |       93 |
| django             | `binop (unknown operands)`                   |    131 |     85 |       77 |
| django             | `attr: param.x`                              |    124 |    102 |       73 |
| django             | `boolop (or)`                                |    112 |     95 |       72 |
| django             | `call: builtin set()`                        |    109 |     16 |       12 |
| django             | `attr: imported.x`                           |    105 |     21 |       17 |
| django             | `call: imported class`                       |     95 |     14 |       14 |
| django             | `call: module.func()`                        |     95 |     69 |       59 |
| django             | `call: builtin enumerate()`                  |     85 |     67 |       38 |
| django             | `call: builtin sorted()`                     |     77 |     64 |       58 |
| django             | `call: builtin list()`                       |     62 |     48 |       35 |
| django             | `subscript: imported[...]`                   |     59 |     40 |       36 |
| django             | `DictComp (unknown elements)`                |     57 |     37 |       21 |
| django             | `call: builtin zip()`                        |     56 |     36 |       14 |
| django             | `call: other name`                           |     52 |     36 |       21 |
| django             | `call: local name`                           |     51 |     35 |       16 |
| django             | `call: builtin property()`                   |     49 |      0 |        0 |
| django             | `boolop (and)`                               |     42 |     29 |       21 |
| django             | `call: global.method()`                      |     42 |     29 |       17 |
| django             | `SetComp (unknown elements)`                 |     40 |     22 |       18 |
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
| django             | `call: builtin.method()`                     |      5 |      4 |        4 |
| django             | `call: param name`                           |      5 |      5 |        1 |
| django             | `await: call: param name`                    |      4 |      4 |        3 |
| django             | `call: builtin sum()`                        |      4 |      4 |        4 |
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
| sqlalchemy         | `call: chained .method()`                    |    932 |    450 |      306 |
| sqlalchemy         | `other constant`                             |    602 |      8 |        8 |
| sqlalchemy         | `attr: chained`                              |    569 |    280 |      212 |
| sqlalchemy         | `call: self.method()`                        |    537 |    292 |      161 |
| sqlalchemy         | `call: local.method()`                       |    520 |    272 |      171 |
| sqlalchemy         | `call: param.method()`                       |    446 |    268 |      161 |
| sqlalchemy         | `subscript: other`                           |    354 |    212 |      136 |
| sqlalchemy         | `copy: local`                                |    351 |    212 |      132 |
| sqlalchemy         | `attr: self.x`                               |    348 |    272 |      154 |
| sqlalchemy         | `call: imported function`                    |    334 |    160 |       93 |
| sqlalchemy         | `call: imported.attr()`                      |    317 |    166 |      111 |
| sqlalchemy         | `attr: param.x`                              |    312 |    249 |      153 |
| sqlalchemy         | `attr: local.x`                              |    258 |    200 |      128 |
| sqlalchemy         | `tuple (mixed/unknown elements)`             |    202 |    135 |       91 |
| sqlalchemy         | `copy: param (unannotated)`                  |    183 |    133 |       93 |
| sqlalchemy         | `subscript: local[...]`                      |    173 |     91 |       53 |
| sqlalchemy         | `None literal`                               |    172 |     73 |       73 |
| sqlalchemy         | `ListComp (unknown elements)`                |    156 |    118 |       71 |
| sqlalchemy         | `copy: modclass`                             |    147 |      1 |        1 |
| sqlalchemy         | `attr: imported.x`                           |    145 |     17 |       17 |
| sqlalchemy         | `copy: imported`                             |    118 |      1 |        1 |
| sqlalchemy         | `call: builtin list()`                       |    117 |     75 |       45 |
| sqlalchemy         | `empty list`                                 |    115 |      0 |        0 |
| sqlalchemy         | `call: module.func()`                        |    107 |     52 |       43 |
| sqlalchemy         | `copy: param (annotated)`                    |    106 |     87 |       51 |
| sqlalchemy         | `dict (mixed/unknown elements)`              |    103 |     16 |       14 |
| sqlalchemy         | `call: builtin getattr()`                    |    100 |     82 |       38 |
| sqlalchemy         | `call: param name`                           |     90 |     36 |       14 |
| sqlalchemy         | `empty dict`                                 |     82 |      0 |        0 |
| sqlalchemy         | `call: builtin set()`                        |     82 |     33 |       22 |
| sqlalchemy         | `binop (unknown operands)`                   |     81 |     43 |       32 |
| sqlalchemy         | `call: other name`                           |     76 |     58 |       35 |
| sqlalchemy         | `subscript: param[...]`                      |     74 |     59 |       36 |
| sqlalchemy         | `boolop (or)`                                |     73 |     59 |       47 |
| sqlalchemy         | `conditional`                                |     71 |     40 |       22 |
| sqlalchemy         | `call: local name`                           |     63 |     51 |       23 |
| sqlalchemy         | `copy: other`                                |     63 |     19 |       14 |
| sqlalchemy         | `list (mixed/unknown elements)`              |     62 |     18 |       10 |
| sqlalchemy         | `DictComp (unknown elements)`                |     60 |     37 |       15 |
| sqlalchemy         | `call: module function (unannotated)`        |     59 |     49 |       38 |
| sqlalchemy         | `call: builtin zip()`                        |     57 |     39 |       19 |
| sqlalchemy         | `copy: global`                               |     50 |      6 |        6 |
| sqlalchemy         | `call: builtin dict()`                       |     49 |     23 |       12 |
| sqlalchemy         | `call: builtin enumerate()`                  |     39 |     29 |        6 |
| sqlalchemy         | `call: builtin tuple()`                      |     38 |     15 |        5 |
| sqlalchemy         | `call: other.method()`                       |     36 |     20 |       10 |
| sqlalchemy         | `SetComp (unknown elements)`                 |     35 |     21 |       15 |
| sqlalchemy         | `call: imported class`                       |     33 |      7 |        7 |
| sqlalchemy         | `call: module function (annotated)`          |     32 |     30 |       14 |
| sqlalchemy         | `call: cls.method()`                         |     30 |     23 |       15 |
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
| sqlalchemy         | `GeneratorExp (unknown elements)`            |     13 |      7 |        7 |
| sqlalchemy         | `call: global.method()`                      |     13 |     11 |       10 |
| sqlalchemy         | `copy: moddef`                               |     13 |      0 |        0 |
| sqlalchemy         | `call: builtin sorted()`                     |     12 |      7 |        6 |
| sqlalchemy         | `subscript: global[...]`                     |     12 |     11 |        9 |
| sqlalchemy         | `call: global name`                          |     12 |     12 |        4 |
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
| pandas             | `call: chained .method()`                    |  3,738 |  2,766 |    2,447 |
| pandas             | `call: local.method()`                       |  3,402 |  2,580 |    2,284 |
| pandas             | `copy: param (unannotated)`                  |  1,952 |  1,734 |      793 |
| pandas             | `call: module.func()`                        |  1,752 |    793 |      690 |
| pandas             | `subscript: other`                           |  1,507 |  1,224 |    1,092 |
| pandas             | `call: imported function`                    |  1,423 |  1,022 |      864 |
| pandas             | `call: param.method()`                       |  1,196 |    792 |      584 |
| pandas             | `binop (unknown operands)`                   |  1,098 |    949 |      802 |
| pandas             | `subscript: local[...]`                      |    949 |    756 |      707 |
| pandas             | `call: param name`                           |    769 |    726 |      268 |
| pandas             | `list (mixed/unknown elements)`              |    753 |    508 |      376 |
| pandas             | `attr: chained`                              |    708 |    460 |      364 |
| pandas             | `call: imported class`                       |    640 |    550 |      545 |
| pandas             | `call: self.method()`                        |    577 |    386 |      233 |
| pandas             | `call: other callee`                         |    502 |    417 |      338 |
| pandas             | `conditional`                                |    465 |    378 |      201 |
| pandas             | `copy: local`                                |    395 |    258 |      181 |
| pandas             | `attr: local.x`                              |    389 |    280 |      219 |
| pandas             | `subscript: param[...]`                      |    384 |    276 |      167 |
| pandas             | `tuple (mixed/unknown elements)`             |    356 |    211 |      160 |
| pandas             | `ListComp (unknown elements)`                |    352 |    180 |      126 |
| pandas             | `compare`                                    |    347 |    272 |      251 |
| pandas             | `dict (mixed/unknown elements)`              |    313 |    198 |      172 |
| pandas             | `call: builtin getattr()`                    |    307 |    224 |      153 |
| pandas             | `call: builtin zip()`                        |    300 |    203 |      141 |
| pandas             | `call: local name`                           |    293 |    252 |      146 |
| pandas             | `call: imported.attr()`                      |    289 |    199 |      137 |
| pandas             | `attr: param.x`                              |    279 |    187 |       99 |
| pandas             | `empty list`                                 |    276 |      0 |        0 |
| pandas             | `call: module function (unannotated)`        |    273 |    137 |       81 |
| pandas             | `attr: self.x`                               |    270 |    189 |      101 |
| pandas             | `binop (one side literal)`                   |    253 |    199 |      177 |
| pandas             | `call: builtin enumerate()`                  |    232 |    155 |      106 |
| pandas             | `other constant`                             |    179 |     48 |       48 |
| pandas             | `call: builtin list()`                       |    170 |    125 |       85 |
| pandas             | `None literal`                               |    156 |    112 |      112 |
| pandas             | `Lambda`                                     |    120 |     75 |       75 |
| pandas             | `call: global.method()`                      |    118 |      4 |        2 |
| pandas             | `attr: module.x`                             |    116 |     79 |       77 |
| pandas             | `call: other name`                           |    113 |     75 |       53 |
| pandas             | `attr: imported.x`                           |     93 |     22 |       22 |
| pandas             | `empty dict`                                 |     90 |      0 |        0 |
| pandas             | `copy: imported`                             |     89 |     50 |       50 |
| pandas             | `call: module function (annotated)`          |     84 |     47 |       25 |
| pandas             | `copy: other`                                |     78 |      7 |        4 |
| pandas             | `GeneratorExp (unknown elements)`            |     70 |     60 |       60 |
| pandas             | `copy: param (annotated)`                    |     69 |     45 |       30 |
| pandas             | `call: capitalised`                          |     60 |     59 |       58 |
| pandas             | `copy: builtin`                              |     59 |     42 |       42 |
| pandas             | `DictComp (unknown elements)`                |     58 |     43 |       33 |
| pandas             | `call: builtin set()`                        |     49 |     18 |       13 |
| pandas             | `unaryop Invert`                             |     40 |     28 |       26 |
| pandas             | `call: other.method()`                       |     39 |     20 |       15 |
| pandas             | `boolop (and)`                               |     35 |     20 |       19 |
| pandas             | `call: builtin next()`                       |     35 |     28 |       20 |
| pandas             | `call: builtin divmod()`                     |     35 |     24 |       24 |
| pandas             | `boolop (or)`                                |     32 |     20 |       20 |
| pandas             | `call: builtin dict()`                       |     31 |     11 |        6 |
| pandas             | `call: builtin sorted()`                     |     26 |     20 |       19 |
| pandas             | `call: builtin type()`                       |     26 |     25 |        6 |
| pandas             | `call: builtin tuple()`                      |     25 |     16 |        8 |
| pandas             | `call: builtin slice()`                      |     25 |     22 |       22 |
| pandas             | `call: cls name`                             |     22 |     15 |        1 |
| pandas             | `call: builtin open()`                       |     20 |     13 |        6 |
| pandas             | `unaryop USub`                               |     19 |     14 |       14 |
| pandas             | `call: builtin max()`                        |     19 |     15 |       13 |
| pandas             | `copy: self`                                 |     18 |     16 |       10 |
| pandas             | `subscript: self[...]`                       |     18 |     16 |       10 |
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
| structlog          | `copy: local`                                |      5 |      4 |        4 |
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
| attrs              | `ListComp (unknown elements)`                |      8 |      5 |        4 |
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
| attrs              | `call: builtin zip()`                        |      3 |      1 |        0 |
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
| werkzeug           | `copy: local`                                |     30 |     18 |       13 |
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
| mkdocs             | `dict (mixed/unknown elements)`              |     43 |     33 |       33 |
| mkdocs             | `attr: param.x`                              |     36 |     31 |       30 |
| mkdocs             | `call: imported function`                    |     30 |     14 |       13 |
| mkdocs             | `call: chained .method()`                    |     29 |     19 |       17 |
| mkdocs             | `call: param.method()`                       |     29 |     21 |       18 |
| mkdocs             | `tuple (mixed/unknown elements)`             |     29 |     29 |        9 |
| mkdocs             | `call: local.method()`                       |     28 |     25 |       25 |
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
| black              | `subscript: other`                           |     36 |     30 |       16 |
| black              | `attr: local.x`                              |     34 |     30 |       22 |
| black              | `call: local.method()`                       |     31 |     29 |       20 |
| black              | `attr: chained`                              |     19 |     15 |       12 |
| black              | `copy: local`                                |     18 |     15 |       12 |
| black              | `call: chained .method()`                    |     17 |     14 |       12 |
| black              | `copy: builtin`                              |     16 |      0 |        0 |
| black              | `call: imported function`                    |     13 |      5 |        4 |
| black              | `subscript: local[...]`                      |     12 |     11 |       11 |
| black              | `boolop (and)`                               |     11 |      9 |        7 |
| black              | `conditional`                                |     10 |     10 |        6 |
| black              | `empty list`                                 |     10 |      0 |        0 |
| black              | `call: builtin enumerate()`                  |      8 |      8 |        4 |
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
| black              | `attr: self.x`                               |      3 |      2 |        2 |
| black              | `copy: imported`                             |      2 |      1 |        1 |
| black              | `call: builtin getattr()`                    |      2 |      2 |        0 |
| black              | `SetComp (unknown elements)`                 |      2 |      2 |        2 |
| black              | `ListComp (unknown elements)`                |      2 |      0 |        0 |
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
| fastapi            | `call: module function (annotated)`          |     41 |     26 |       11 |
| fastapi            | `call: chained .method()`                    |     41 |     39 |       18 |
| fastapi            | `call: imported function`                    |     38 |     30 |        7 |
| fastapi            | `call: local.method()`                       |     27 |     19 |       15 |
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
| fastapi            | `ListComp (unknown elements)`                |      5 |      4 |        2 |
| fastapi            | `attr: param.x`                              |      5 |      4 |        4 |
| fastapi            | `call: other callee`                         |      5 |      5 |        5 |
| fastapi            | `call: global.method()`                      |      5 |      3 |        2 |
| fastapi            | `call: builtin dict()`                       |      5 |      2 |        0 |
| fastapi            | `call: other.method()`                       |      4 |      4 |        3 |
| fastapi            | `await: call: module function (annotated)`   |      4 |      4 |        1 |
| fastapi            | `attr: modclass.x`                           |      4 |      0 |        0 |
| fastapi            | `tuple (mixed/unknown elements)`             |      3 |      3 |        1 |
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
| cattrs             | `call: imported function`                    |     54 |     44 |       15 |
| cattrs             | `attr: local.x`                              |     20 |     20 |       14 |
| cattrs             | `empty dict`                                 |     20 |      0 |        0 |
| cattrs             | `copy: local`                                |     19 |     19 |       10 |
| cattrs             | `call: builtin getattr()`                    |     18 |     17 |        5 |
| cattrs             | `empty list`                                 |     18 |      0 |        0 |
| cattrs             | `attr: param.x`                              |     15 |     15 |        7 |
| cattrs             | `call: chained .method()`                    |     13 |     11 |        7 |
| cattrs             | `copy: imported`                             |     11 |      3 |        3 |
| cattrs             | `conditional`                                |     10 |     10 |        5 |
| cattrs             | `attr: global.x`                             |      9 |      1 |        0 |
| cattrs             | `call: builtin set()`                        |      8 |      3 |        0 |
| cattrs             | `subscript: local[...]`                      |      8 |      6 |        5 |
| cattrs             | `call: local.method()`                       |      8 |      8 |        5 |
| cattrs             | `boolop (or)`                                |      7 |      6 |        1 |
| cattrs             | `SetComp (unknown elements)`                 |      7 |      7 |        0 |
| cattrs             | `copy: builtin`                              |      6 |      4 |        4 |
| cattrs             | `call: param.method()`                       |      6 |      5 |        4 |
| cattrs             | `subscript: other`                           |      6 |      5 |        0 |
| cattrs             | `call: builtin zip()`                        |      6 |      6 |        3 |
| cattrs             | `subscript: param[...]`                      |      6 |      6 |        4 |
| cattrs             | `copy: param (annotated)`                    |      6 |      6 |        3 |
| cattrs             | `None literal`                               |      6 |      6 |        6 |
| cattrs             | `call: module function (annotated)`          |      6 |      6 |        2 |
| cattrs             | `attr: imported.x`                           |      5 |      4 |        0 |
| cattrs             | `attr: chained`                              |      5 |      5 |        5 |
| cattrs             | `call: other.method()`                       |      5 |      5 |        3 |
| cattrs             | `dict (mixed/unknown elements)`              |      5 |      5 |        0 |
| cattrs             | `DictComp (unknown elements)`                |      4 |      2 |        1 |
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
| pytest             | `call: chained .method()`                    |    155 |    123 |       96 |
| pytest             | `call: self.method()`                        |     89 |     74 |       63 |
| pytest             | `attr: chained`                              |     66 |     52 |       46 |
| pytest             | `copy: local`                                |     61 |     45 |       34 |
| pytest             | `call: local.method()`                       |     55 |     40 |       33 |
| pytest             | `attr: param.x`                              |     53 |     43 |       33 |
| pytest             | `call: builtin getattr()`                    |     51 |     46 |       30 |
| pytest             | `call: param.method()`                       |     51 |     38 |       35 |
| pytest             | `empty list`                                 |     49 |      0 |        0 |
| pytest             | `call: module.func()`                        |     45 |     29 |       22 |
| pytest             | `attr: local.x`                              |     45 |     34 |       25 |
| pytest             | `subscript: other`                           |     42 |     30 |       20 |
| pytest             | `attr: self.x`                               |     28 |     25 |       15 |
| pytest             | `None literal`                               |     27 |     22 |       22 |
| pytest             | `conditional`                                |     27 |     22 |       15 |
| pytest             | `tuple (mixed/unknown elements)`             |     23 |     18 |       15 |
| pytest             | `copy: param (annotated)`                    |     23 |     17 |       10 |
| pytest             | `call: module function (annotated)`          |     22 |     21 |        7 |
| pytest             | `binop (unknown operands)`                   |     20 |     13 |       10 |
| pytest             | `call: imported class`                       |     19 |      5 |        5 |
| pytest             | `other constant`                             |     17 |      5 |        5 |
| pytest             | `boolop (or)`                                |     17 |     11 |       10 |
| pytest             | `call: other callee`                         |     17 |      3 |        3 |
| pytest             | `ListComp (unknown elements)`                |     15 |     10 |        8 |
| pytest             | `call: imported.attr()`                      |     15 |      9 |        8 |
| pytest             | `call: other name`                           |     14 |      8 |        6 |
| pytest             | `call: builtin list()`                       |     12 |     10 |        9 |
| pytest             | `call: module class`                         |     12 |      7 |        7 |
| pytest             | `call: imported function`                    |     11 |      9 |        8 |
| pytest             | `call: builtin enumerate()`                  |     10 |      6 |        2 |
| pytest             | `Yield`                                      |     10 |      7 |        7 |
| pytest             | `copy: other`                                |     10 |      1 |        1 |
| pytest             | `subscript: local[...]`                      |      9 |      6 |        4 |
| pytest             | `DictComp (unknown elements)`                |      9 |      6 |        4 |
| pytest             | `list (mixed/unknown elements)`              |      9 |      7 |        6 |
| pytest             | `call: builtin reversed()`                   |      9 |      8 |        5 |
| pytest             | `dict (mixed/unknown elements)`              |      8 |      4 |        4 |
| pytest             | `call: module function (unannotated)`        |      8 |      5 |        5 |
| pytest             | `call: builtin sorted()`                     |      8 |      5 |        5 |
| pytest             | `compare`                                    |      7 |      7 |        7 |
| pytest             | `unaryop USub`                               |      7 |      2 |        2 |
| pytest             | `attr: module.x`                             |      7 |      4 |        1 |
| pytest             | `subscript: global[...]`                     |      7 |      7 |        7 |
| pytest             | `subscript: param[...]`                      |      6 |      4 |        2 |
| pytest             | `binop (one side literal)`                   |      6 |      5 |        5 |
| pytest             | `-`                                          |      6 |      0 |        0 |
| pytest             | `copy: param (unannotated)`                  |      5 |      4 |        1 |
| pytest             | `empty dict`                                 |      5 |      0 |        0 |
| pytest             | `GeneratorExp (unknown elements)`            |      4 |      4 |        4 |
| pytest             | `call: builtin type()`                       |      4 |      3 |        0 |
| pytest             | `call: builtin zip()`                        |      4 |      4 |        3 |
| pytest             | `call: other.method()`                       |      4 |      4 |        3 |
| pytest             | `call: modclass.method()`                    |      4 |      4 |        4 |
| pytest             | `call: builtin.method()`                     |      4 |      2 |        1 |
| pytest             | `call: builtin dict()`                       |      3 |      3 |        2 |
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
| pytest             | `call: builtin open()`                       |      1 |      0 |        0 |
| pytest             | `call: global name`                          |      1 |      0 |        0 |
| pytest             | `SetComp (unknown elements)`                 |      1 |      1 |        0 |
| pytest             | `call: builtin object()`                     |      1 |      0 |        0 |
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
| botocore           | `call: self.method()`                        |    367 |    321 |      210 |
| botocore           | `call: chained .method()`                    |    345 |    292 |      183 |
| botocore           | `call: param.method()`                       |    245 |    215 |      145 |
| botocore           | `call: local.method()`                       |    233 |    196 |      120 |
| botocore           | `copy: param (unannotated)`                  |    100 |     92 |       66 |
| botocore           | `subscript: other`                           |     97 |     75 |       61 |
| botocore           | `call: imported function`                    |     84 |     66 |       55 |
| botocore           | `attr: param.x`                              |     79 |     73 |       36 |
| botocore           | `empty dict`                                 |     76 |      0 |        0 |
| botocore           | `subscript: local[...]`                      |     75 |     69 |       47 |
| botocore           | `copy: local`                                |     71 |     66 |       51 |
| botocore           | `dict (mixed/unknown elements)`              |     70 |     36 |       26 |
| botocore           | `subscript: param[...]`                      |     65 |     53 |       33 |
| botocore           | `attr: self.x`                               |     60 |     57 |       32 |
| botocore           | `attr: chained`                              |     55 |     38 |       33 |
| botocore           | `empty list`                                 |     48 |      0 |        0 |
| botocore           | `call: module.func()`                        |     37 |     26 |       14 |
| botocore           | `call: module function (unannotated)`        |     33 |     26 |       19 |
| botocore           | `binop (unknown operands)`                   |     30 |     26 |       22 |
| botocore           | `tuple (mixed/unknown elements)`             |     25 |     16 |       16 |
| botocore           | `None literal`                               |     25 |     20 |       20 |
| botocore           | `attr: local.x`                              |     24 |     22 |       16 |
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
| botocore           | `conditional`                                |      6 |      4 |        4 |
| botocore           | `call: builtin iter()`                       |      6 |      5 |        5 |
| botocore           | `DictComp (unknown elements)`                |      6 |      3 |        3 |
| botocore           | `call: builtin list()`                       |      5 |      3 |        3 |
| botocore           | `call: builtin zip()`                        |      5 |      5 |        2 |
| botocore           | `copy: builtin`                              |      5 |      0 |        0 |
| botocore           | `binop (one side literal)`                   |      4 |      3 |        3 |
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
| uvicorn            | `call: chained .method()`                    |     32 |     28 |       23 |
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
| uvicorn            | `copy: imported`                             |      4 |      2 |        2 |
| uvicorn            | `await: call: param name`                    |      4 |      4 |        0 |
| uvicorn            | `ListComp (unknown elements)`                |      4 |      3 |        3 |
| uvicorn            | `boolop (or)`                                |      4 |      3 |        3 |
| uvicorn            | `await: call: self.method()`                 |      4 |      2 |        0 |
| uvicorn            | `call: imported function`                    |      3 |      3 |        2 |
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
| mcp                | `call: chained .method()`                    |     73 |     66 |       39 |
| mcp                | `call: other callee`                         |     50 |     44 |       44 |
| mcp                | `call: imported function`                    |     46 |     39 |       21 |
| mcp                | `call: param.method()`                       |     42 |     41 |       15 |
| mcp                | `conditional`                                |     41 |     39 |       17 |
| mcp                | `call: module.func()`                        |     39 |     33 |       20 |
| mcp                | `copy: local`                                |     36 |     30 |       21 |
| mcp                | `call: local.method()`                       |     35 |     31 |       10 |
| mcp                | `call: module function (annotated)`          |     20 |     19 |        8 |
| mcp                | `attr: param.x`                              |     19 |     19 |        9 |
| mcp                | `call: imported class`                       |     18 |      6 |        6 |
| mcp                | `call: imported.attr()`                      |     17 |     17 |       13 |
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
| mcp                | `boolop (and)`                               |      4 |      4 |        3 |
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
| mcp                | `await: copy: param (annotated)`             |      1 |      1 |        0 |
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
| requests           | `copy: param (annotated)`                    |      8 |      5 |        5 |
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
| requests           | `call: imported class`                       |      3 |      2 |        2 |
| requests           | `binop (one side literal)`                   |      3 |      1 |        1 |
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
| pdm                | `call: chained .method()`                    |    142 |    118 |       95 |
| pdm                | `call: local.method()`                       |    107 |     82 |       71 |
| pdm                | `attr: chained`                              |     66 |     53 |       39 |
| pdm                | `call: module.func()`                        |     60 |     41 |       38 |
| pdm                | `call: imported function`                    |     56 |     50 |       48 |
| pdm                | `call: param.method()`                       |     53 |     47 |       36 |
| pdm                | `conditional`                                |     50 |     44 |       25 |
| pdm                | `tuple (mixed/unknown elements)`             |     40 |     12 |        8 |
| pdm                | `call: imported.attr()`                      |     35 |     32 |       26 |
| pdm                | `copy: local`                                |     33 |     28 |       23 |
| pdm                | `attr: local.x`                              |     30 |     25 |       11 |
| pdm                | `boolop (or)`                                |     30 |     27 |       22 |
| pdm                | `subscript: other`                           |     28 |     22 |       20 |
| pdm                | `attr: param.x`                              |     25 |     18 |       14 |
| pdm                | `dict (mixed/unknown elements)`              |     19 |     11 |       10 |
| pdm                | `attr: self.x`                               |     19 |     16 |        8 |
| pdm                | `ListComp (unknown elements)`                |     18 |     11 |       10 |
| pdm                | `other constant`                             |     17 |      3 |        3 |
| pdm                | `binop (unknown operands)`                   |     16 |      9 |        8 |
| pdm                | `copy: param (annotated)`                    |     16 |     13 |        5 |
| pdm                | `call: builtin list()`                       |     16 |     10 |        8 |
| pdm                | `call: builtin sorted()`                     |     15 |     10 |        9 |
| pdm                | `call: module function (annotated)`          |     14 |     11 |        9 |
| pdm                | `list (mixed/unknown elements)`              |     13 |     10 |       10 |
| pdm                | `call: builtin next()`                       |     13 |     11 |        8 |
| pdm                | `empty dict`                                 |     13 |      0 |        0 |
| pdm                | `empty list`                                 |     13 |      0 |        0 |
| pdm                | `call: cls.method()`                         |     12 |     12 |        0 |
| pdm                | `call: self.method()`                        |     11 |     11 |        9 |
| pdm                | `call: other name`                           |      9 |      6 |        5 |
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
| strawberry-graphql | `attr: chained`                              |     55 |     43 |       31 |
| strawberry-graphql | `call: builtin getattr()`                    |     43 |     31 |       14 |
| strawberry-graphql | `attr: param.x`                              |     42 |     34 |       21 |
| strawberry-graphql | `conditional`                                |     41 |     32 |        8 |
| strawberry-graphql | `call: self.method()`                        |     39 |     20 |       15 |
| strawberry-graphql | `call: local.method()`                       |     39 |     23 |       11 |
| strawberry-graphql | `attr: local.x`                              |     39 |     32 |       18 |
| strawberry-graphql | `subscript: other`                           |     34 |     21 |       17 |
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
| pygments           | `binop (one side literal)`                   |    102 |     19 |       19 |
| pygments           | `copy: param (unannotated)`                  |     97 |     88 |       88 |
| pygments           | `call: imported function`                    |     91 |     24 |       19 |
| pygments           | `call: local.method()`                       |     90 |     69 |       64 |
| pygments           | `call: param.method()`                       |     78 |     74 |       71 |
| pygments           | `attr: module.x`                             |     64 |      0 |        0 |
| pygments           | `call: chained .method()`                    |     63 |     50 |       41 |
| pygments           | `copy: local`                                |     60 |     45 |       41 |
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
| pygments           | `attr: param.x`                              |     14 |     14 |       11 |
| pygments           | `attr: global.x`                             |     14 |      0 |        0 |
| pygments           | `call: builtin enumerate()`                  |     13 |      9 |        9 |
| pygments           | `copy: modclass`                             |     13 |      2 |        2 |
| pygments           | `empty tuple`                                |     13 |      0 |        0 |
| pygments           | `call: builtin sorted()`                     |     12 |      2 |        2 |
| pygments           | `boolop (or)`                                |     11 |      8 |        7 |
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
| streamlink         | `call: chained .method()`                    |    258 |     54 |       46 |
| streamlink         | `copy: local`                                |    198 |     27 |       23 |
| streamlink         | `call: self.method()`                        |    159 |     34 |       30 |
| streamlink         | `Yield`                                      |    118 |      6 |        5 |
| streamlink         | `call: local.method()`                       |    117 |     31 |       27 |
| streamlink         | `call: imported function`                    |     71 |     40 |       37 |
| streamlink         | `call: imported.attr()`                      |     62 |      7 |        7 |
| streamlink         | `call: param.method()`                       |     38 |     23 |        7 |
| streamlink         | `boolop (or)`                                |     37 |     19 |       17 |
| streamlink         | `subscript: other`                           |     35 |      6 |        3 |
| streamlink         | `other constant`                             |     31 |      6 |        6 |
| streamlink         | `subscript: local[...]`                      |     31 |      5 |        4 |
| streamlink         | `attr: chained`                              |     28 |     17 |       16 |
| streamlink         | `call: module.func()`                        |     27 |     12 |       11 |
| streamlink         | `dict (mixed/unknown elements)`              |     25 |      2 |        2 |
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
| sphinx             | `call: chained .method()`                    |    404 |    301 |      232 |
| sphinx             | `other constant`                             |    356 |      4 |        4 |
| sphinx             | `call: imported function`                    |    242 |    112 |       92 |
| sphinx             | `call: local.method()`                       |    219 |    154 |      127 |
| sphinx             | `attr: chained`                              |    168 |    128 |      113 |
| sphinx             | `copy: local`                                |    159 |    123 |      106 |
| sphinx             | `call: imported.attr()`                      |    113 |     77 |       66 |
| sphinx             | `call: param.method()`                       |    112 |     93 |       59 |
| sphinx             | `subscript: other`                           |    105 |     86 |       74 |
| sphinx             | `empty list`                                 |    104 |      0 |        0 |
| sphinx             | `binop (unknown operands)`                   |     98 |     64 |       63 |
| sphinx             | `list (mixed/unknown elements)`              |     89 |     50 |       50 |
| sphinx             | `attr: self.x`                               |     82 |     67 |       65 |
| sphinx             | `subscript: local[...]`                      |     76 |     61 |       58 |
| sphinx             | `attr: local.x`                              |     73 |     63 |       48 |
| sphinx             | `copy: other`                                |     69 |      2 |        2 |
| sphinx             | `subscript: param[...]`                      |     66 |     59 |       55 |
| sphinx             | `tuple (mixed/unknown elements)`             |     65 |     24 |       19 |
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
| sphinx             | `binop (one side literal)`                   |     32 |     21 |       21 |
| sphinx             | `ListComp (unknown elements)`                |     31 |     23 |       21 |
| sphinx             | `copy: param (annotated)`                    |     29 |     22 |       12 |
| sphinx             | `conditional`                                |     28 |     24 |       20 |
| sphinx             | `call: other name`                           |     24 |     17 |        9 |
| sphinx             | `call: param name`                           |     24 |     20 |       18 |
| sphinx             | `empty dict`                                 |     21 |      0 |        0 |
| sphinx             | `call: imported class`                       |     19 |     17 |       17 |
| sphinx             | `attr: imported.x`                           |     18 |      5 |        5 |
| sphinx             | `call: local name`                           |     17 |      9 |        9 |
| sphinx             | `call: builtin sorted()`                     |     14 |     13 |       11 |
| sphinx             | `call: global.method()`                      |     14 |     12 |        9 |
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
| tox                | `call: chained .method()`                    |    112 |     95 |       80 |
| tox                | `call: local.method()`                       |     38 |     30 |       22 |
| tox                | `conditional`                                |     30 |     27 |       22 |
| tox                | `tuple (mixed/unknown elements)`             |     29 |     20 |       16 |
| tox                | `call: param.method()`                       |     29 |     27 |       13 |
| tox                | `subscript: other`                           |     27 |     22 |       21 |
| tox                | `attr: chained`                              |     26 |     22 |       21 |
| tox                | `call: imported function`                    |     24 |     21 |       17 |
| tox                | `copy: local`                                |     24 |     20 |       18 |
| tox                | `call: builtin getattr()`                    |     21 |     17 |       13 |
| tox                | `call: self.method()`                        |     18 |     17 |       12 |
| tox                | `call: module.func()`                        |     17 |     12 |        6 |
| tox                | `attr: self.x`                               |     16 |     15 |        6 |
| tox                | `copy: param (annotated)`                    |     16 |     14 |        8 |
| tox                | `boolop (or)`                                |     13 |     12 |        8 |
| tox                | `call: builtin set()`                        |     13 |     10 |       10 |
| tox                | `ListComp (unknown elements)`                |     10 |      8 |        8 |
| tox                | `subscript: local[...]`                      |     10 |      8 |        3 |
| tox                | `attr: local.x`                              |     10 |     10 |        8 |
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
| tox                | `attr: param.x`                              |      3 |      2 |        2 |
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
| tox                | `JoinedStr`                                  |      1 |      0 |        0 |
| tox                | `call: builtin vars()`                       |      1 |      0 |        0 |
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
| trio               | `call: chained .method()`                    |     35 |     28 |       19 |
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
| trio               | `call: other.method()`                       |     11 |     11 |        9 |
| trio               | `call: builtin getattr()`                    |     11 |     10 |        8 |
| trio               | `call: global.method()`                      |     11 |      9 |        9 |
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
| langchain-core     | `call: local.method()`                       |    185 |    158 |      105 |
| langchain-core     | `call: param.method()`                       |    125 |    109 |       66 |
| langchain-core     | `call: imported function`                    |    115 |     94 |       48 |
| langchain-core     | `call: chained .method()`                    |    112 |     75 |       47 |
| langchain-core     | `copy: local`                                |     87 |     71 |       38 |
| langchain-core     | `call: self.method()`                        |     69 |     39 |       19 |
| langchain-core     | `boolop (or)`                                |     56 |     46 |       29 |
| langchain-core     | `dict (mixed/unknown elements)`              |     54 |     37 |       18 |
| langchain-core     | `conditional`                                |     52 |     43 |       22 |
| langchain-core     | `copy: param (annotated)`                    |     50 |     34 |       18 |
| langchain-core     | `call: module function (annotated)`          |     46 |     33 |       12 |
| langchain-core     | `DictComp (unknown elements)`                |     43 |     32 |       19 |
| langchain-core     | `subscript: other`                           |     41 |     37 |       29 |
| langchain-core     | `empty list`                                 |     36 |      0 |        0 |
| langchain-core     | `ListComp (unknown elements)`                |     36 |     27 |       24 |
| langchain-core     | `attr: self.x`                               |     32 |     29 |       13 |
| langchain-core     | `call: module.func()`                        |     31 |     24 |       22 |
| langchain-core     | `call: imported class`                       |     31 |      6 |        6 |
| langchain-core     | `None literal`                               |     29 |     26 |       26 |
| langchain-core     | `list (mixed/unknown elements)`              |     28 |     20 |       16 |
| langchain-core     | `subscript: param[...]`                      |     28 |     23 |       13 |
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
| langchain-core     | `attr: param.x`                              |     12 |     10 |        5 |
| langchain-core     | `await: call: local.method()`                |     11 |      8 |        5 |
| langchain-core     | `call: other name`                           |     10 |      5 |        5 |
| langchain-core     | `call: other.method()`                       |     10 |      5 |        5 |
| langchain-core     | `call: builtin object()`                     |      8 |      5 |        5 |
| langchain-core     | `call: builtin next()`                       |      8 |      7 |        4 |
| langchain-core     | `call: builtin zip()`                        |      8 |      8 |        2 |
| langchain-core     | `call: global.method()`                      |      7 |      7 |        5 |
| langchain-core     | `copy: other`                                |      7 |      5 |        2 |
| langchain-core     | `call: builtin set()`                        |      7 |      3 |        3 |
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
| mealie             | `call: chained .method()`                    |    387 |    345 |      298 |
| mealie             | `call: imported class`                       |    116 |      5 |        4 |
| mealie             | `call: local.method()`                       |    100 |     72 |       54 |
| mealie             | `call: imported.attr()`                      |     92 |     60 |       57 |
| mealie             | `copy: local`                                |     92 |     83 |       79 |
| mealie             | `call: param.method()`                       |     88 |     81 |       61 |
| mealie             | `call: self.method()`                        |     61 |     48 |       37 |
| mealie             | `call: imported function`                    |     53 |     43 |       37 |
| mealie             | `call: module.func()`                        |     40 |     30 |       25 |
| mealie             | `ListComp (unknown elements)`                |     34 |     27 |       23 |
| mealie             | `conditional`                                |     33 |     30 |       18 |
| mealie             | `attr: chained`                              |     31 |     29 |       19 |
| mealie             | `boolop (or)`                                |     28 |     23 |       15 |
| mealie             | `copy: param (annotated)`                    |     25 |     19 |       11 |
| mealie             | `binop (unknown operands)`                   |     23 |     18 |       15 |
| mealie             | `attr: local.x`                              |     23 |     20 |       18 |
| mealie             | `dict (mixed/unknown elements)`              |     22 |     15 |       12 |
| mealie             | `subscript: other`                           |     22 |     18 |       16 |
| mealie             | `other constant`                             |     21 |      1 |        1 |
| mealie             | `attr: param.x`                              |     20 |     19 |       19 |
| mealie             | `empty list`                                 |     19 |      0 |        0 |
| mealie             | `attr: imported.x`                           |     16 |      3 |        3 |
| mealie             | `DictComp (unknown elements)`                |     16 |     11 |        9 |
| mealie             | `await: call: local.method()`                |     16 |     11 |        6 |
| mealie             | `call: builtin enumerate()`                  |     12 |     10 |        9 |
| mealie             | `subscript: local[...]`                      |     12 |      9 |        8 |
| mealie             | `binop (one side literal)`                   |     12 |      5 |        5 |
| mealie             | `call: builtin getattr()`                    |     11 |      7 |        5 |
| mealie             | `None literal`                               |     11 |      6 |        6 |
| mealie             | `call: global.method()`                      |     10 |      6 |        4 |
| mealie             | `list (mixed/unknown elements)`              |     10 |     10 |        7 |
| mealie             | `empty dict`                                 |     10 |      0 |        0 |
| mealie             | `call: other name`                           |     10 |     10 |        6 |
| mealie             | `SetComp (unknown elements)`                 |      9 |      8 |        8 |
| mealie             | `call: module function (unannotated)`        |      8 |      5 |        4 |
| mealie             | `copy: imported`                             |      8 |      3 |        3 |
| mealie             | `attr: self.x`                               |      8 |      8 |        3 |
| mealie             | `await: call: chained .method()`             |      8 |      6 |        2 |
| mealie             | `call: module function (annotated)`          |      5 |      3 |        3 |
| mealie             | `boolop (and)`                               |      5 |      5 |        5 |
| mealie             | `call: other callee`                         |      5 |      0 |        0 |
| mealie             | `call: builtin zip()`                        |      4 |      3 |        3 |
| mealie             | `await: call: other name`                    |      4 |      4 |        1 |
| mealie             | `-`                                          |      4 |      0 |        0 |
| mealie             | `call: capitalised`                          |      3 |      2 |        1 |
| mealie             | `subscript: param[...]`                      |      3 |      3 |        3 |
| mealie             | `call: builtin list()`                       |      3 |      3 |        3 |
| mealie             | `call: builtin divmod()`                     |      3 |      3 |        3 |
| mealie             | `GeneratorExp (unknown elements)`            |      3 |      3 |        3 |
| mealie             | `tuple (mixed/unknown elements)`             |      2 |      2 |        1 |
| mealie             | `copy: param (unannotated)`                  |      2 |      2 |        2 |
| mealie             | `compare`                                    |      2 |      2 |        2 |
| mealie             | `copy: other`                                |      2 |      2 |        2 |
| mealie             | `call: local name`                           |      2 |      2 |        1 |
| mealie             | `call: other.method()`                       |      2 |      2 |        2 |
| mealie             | `await: call: self.method()`                 |      2 |      2 |        1 |
| mealie             | `call: builtin reversed()`                   |      2 |      2 |        2 |
| mealie             | `call: builtin sorted()`                     |      2 |      2 |        2 |
| mealie             | `await: call: module.func()`                 |      2 |      0 |        0 |
| mealie             | `attr: global.x`                             |      1 |      0 |        0 |
| mealie             | `call: builtin.method()`                     |      1 |      0 |        0 |
| mealie             | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| mealie             | `await: call: param name`                    |      1 |      1 |        1 |
| mealie             | `call: builtin int()`                        |      1 |      1 |        1 |
| mealie             | `call: param name`                           |      1 |      1 |        0 |
| mealie             | `await: call: other.method()`                |      1 |      1 |        1 |
| mealie             | `copy: global`                               |      1 |      1 |        1 |
| mealie             | `call: module class`                         |      1 |      0 |        0 |
| mealie             | `call: builtin max()`                        |      1 |      1 |        1 |
| mealie             | `call: builtin next()`                       |      1 |      1 |        0 |
| mealie             | `call: modclass.method()`                    |      1 |      0 |        0 |
| mealie             | `call: cls.method()`                         |      1 |      1 |        1 |
| mealie             | `call: builtin set()`                        |      1 |      0 |        0 |
| mealie             | `attr: modclass.x`                           |      1 |      0 |        0 |
| beets              | `call: chained .method()`                    |     68 |     58 |       45 |
| beets              | `other constant`                             |     41 |      5 |        5 |
| beets              | `empty list`                                 |     34 |      0 |        0 |
| beets              | `call: local.method()`                       |     32 |     31 |       22 |
| beets              | `call: imported.attr()`                      |     27 |     21 |       19 |
| beets              | `call: module.func()`                        |     24 |     12 |       10 |
| beets              | `copy: local`                                |     24 |     19 |       16 |
| beets              | `binop (unknown operands)`                   |     20 |     12 |       11 |
| beets              | `conditional`                                |     20 |     19 |       14 |
| beets              | `call: param.method()`                       |     18 |     17 |        9 |
| beets              | `attr: param.x`                              |     17 |     16 |       15 |
| beets              | `tuple (mixed/unknown elements)`             |     16 |      6 |        5 |
| beets              | `attr: chained`                              |     16 |     13 |       12 |
| beets              | `attr: local.x`                              |     16 |     15 |       13 |
| beets              | `attr: self.x`                               |     15 |     15 |       12 |
| beets              | `call: builtin list()`                       |     15 |     14 |       14 |
| beets              | `ListComp (unknown elements)`                |     14 |      9 |        7 |
| beets              | `copy: param (annotated)`                    |     13 |     13 |       12 |
| beets              | `call: builtin set()`                        |     13 |      6 |        6 |
| beets              | `call: imported function`                    |     13 |      9 |        8 |
| beets              | `call: module function (annotated)`          |     12 |      9 |        8 |
| beets              | `call: self.method()`                        |     12 |     11 |        6 |
| beets              | `None literal`                               |     12 |     10 |       10 |
| beets              | `copy: builtin`                              |     10 |      0 |        0 |
| beets              | `attr: imported.x`                           |     10 |      2 |        1 |
| beets              | `subscript: other`                           |      9 |      9 |        9 |
| beets              | `DictComp (unknown elements)`                |      8 |      5 |        3 |
| beets              | `empty dict`                                 |      7 |      0 |        0 |
| beets              | `call: other name`                           |      6 |      6 |        4 |
| beets              | `subscript: local[...]`                      |      6 |      6 |        4 |
| beets              | `call: builtin enumerate()`                  |      5 |      5 |        4 |
| beets              | `boolop (or)`                                |      5 |      3 |        1 |
| beets              | `copy: other`                                |      5 |      3 |        3 |
| beets              | `SetComp (unknown elements)`                 |      5 |      4 |        4 |
| beets              | `call: builtin getattr()`                    |      5 |      2 |        1 |
| beets              | `dict (mixed/unknown elements)`              |      4 |      2 |        0 |
| beets              | `list (mixed/unknown elements)`              |      4 |      4 |        4 |
| beets              | `subscript: imported[...]`                   |      4 |      0 |        0 |
| beets              | `attr: modclass.x`                           |      3 |      1 |        1 |
| beets              | `copy: self`                                 |      3 |      2 |        2 |
| beets              | `call: builtin dict()`                       |      3 |      2 |        1 |
| beets              | `subscript: param[...]`                      |      3 |      3 |        2 |
| beets              | `binop (one side literal)`                   |      3 |      1 |        1 |
| beets              | `attr: module.x`                             |      3 |      3 |        3 |
| beets              | `call: builtin abs()`                        |      2 |      0 |        0 |
| beets              | `compare`                                    |      2 |      2 |        2 |
| beets              | `call: builtin iter()`                       |      2 |      2 |        2 |
| beets              | `call: local name`                           |      2 |      1 |        0 |
| beets              | `copy: imported`                             |      2 |      0 |        0 |
| beets              | `call: builtin tuple()`                      |      2 |      2 |        2 |
| beets              | `call: builtin next()`                       |      2 |      1 |        1 |
| beets              | `call: builtin sum()`                        |      2 |      2 |        1 |
| beets              | `call: builtin zip()`                        |      2 |      2 |        2 |
| beets              | `subscript: self[...]`                       |      1 |      1 |        1 |
| beets              | `subscript: builtin[...]`                    |      1 |      0 |        0 |
| beets              | `unaryop USub`                               |      1 |      0 |        0 |
| beets              | `set (mixed/unknown elements)`               |      1 |      1 |        1 |
| beets              | `Yield`                                      |      1 |      1 |        0 |
| beets              | `call: other.method()`                       |      1 |      1 |        1 |
| beets              | `attr: cls.x`                                |      1 |      0 |        0 |
| beets              | `copy: modclass`                             |      1 |      0 |        0 |
| beets              | `call: builtin max()`                        |      1 |      1 |        1 |
| beets              | `call: builtin reversed()`                   |      1 |      1 |        0 |
| beets              | `copy: param (unannotated)`                  |      1 |      1 |        0 |
| beets              | `call: imported class`                       |      1 |      1 |        0 |
| beets              | `call: global.method()`                      |      1 |      1 |        1 |
| beets              | `call: builtin compile()`                    |      1 |      1 |        1 |
| beets              | `call: other callee`                         |      1 |      1 |        0 |
| beets              | `call: builtin len()`                        |      1 |      1 |        1 |
| yt-dlp             | `call: self.method()`                        |  5,717 |     88 |       64 |
| yt-dlp             | `call: imported function`                    |  2,673 |     78 |       64 |
| yt-dlp             | `list (mixed/unknown elements)`              |  1,768 |     15 |       15 |
| yt-dlp             | `call: local.method()`                       |  1,549 |     87 |       60 |
| yt-dlp             | `call: chained .method()`                    |  1,345 |     77 |       66 |
| yt-dlp             | `boolop (or)`                                |  1,013 |     37 |       33 |
| yt-dlp             | `other constant`                             |    752 |      4 |        4 |
| yt-dlp             | `subscript: other`                           |    736 |     10 |        8 |
| yt-dlp             | `empty list`                                 |    693 |      0 |        0 |
| yt-dlp             | `subscript: local[...]`                      |    561 |     19 |       19 |
| yt-dlp             | `dict (mixed/unknown elements)`              |    554 |     26 |       21 |
| yt-dlp             | `tuple (mixed/unknown elements)`             |    494 |     40 |       34 |
| yt-dlp             | `copy: local`                                |    481 |     37 |       29 |
| yt-dlp             | `call: module.func()`                        |    346 |     49 |       42 |
| yt-dlp             | `None literal`                               |    336 |     13 |       13 |
| yt-dlp             | `call: param.method()`                       |    303 |     78 |       63 |
| yt-dlp             | `empty dict`                                 |    263 |      0 |        0 |
| yt-dlp             | `conditional`                                |    233 |     42 |       32 |
| yt-dlp             | `ListComp (unknown elements)`                |    177 |      9 |        8 |
| yt-dlp             | `call: other name`                           |    163 |     39 |       32 |
| yt-dlp             | `call: module function (unannotated)`        |    147 |     48 |       40 |
| yt-dlp             | `copy: param (unannotated)`                  |    140 |     55 |       50 |
| yt-dlp             | `binop (one side literal)`                   |    120 |      9 |        9 |
| yt-dlp             | `call: other.method()`                       |    115 |     12 |        8 |
| yt-dlp             | `subscript: param[...]`                      |    114 |     21 |       20 |
| yt-dlp             | `call: builtin enumerate()`                  |    108 |     20 |       14 |
| yt-dlp             | `binop (unknown operands)`                   |     97 |     19 |       18 |
| yt-dlp             | `call: builtin next()`                       |     74 |      9 |        6 |
| yt-dlp             | `compare`                                    |     71 |      6 |        6 |
| yt-dlp             | `attr: chained`                              |     66 |      3 |        3 |
| yt-dlp             | `call: imported.attr()`                      |     63 |     12 |        8 |
| yt-dlp             | `call: builtin set()`                        |     56 |      2 |        2 |
| yt-dlp             | `Lambda`                                     |     43 |     10 |       10 |
| yt-dlp             | `call: builtin list()`                       |     41 |      7 |        6 |
| yt-dlp             | `boolop (and)`                               |     33 |      4 |        4 |
| yt-dlp             | `DictComp (unknown elements)`                |     32 |      5 |        5 |
| yt-dlp             | `attr: self.x`                               |     30 |     10 |        9 |
| yt-dlp             | `attr: module.x`                             |     30 |      0 |        0 |
| yt-dlp             | `copy: other`                                |     24 |      8 |        7 |
| yt-dlp             | `GeneratorExp (unknown elements)`            |     24 |      2 |        2 |
| yt-dlp             | `attr: local.x`                              |     21 |      2 |        2 |
| yt-dlp             | `call: builtin tuple()`                      |     20 |      5 |        4 |
| yt-dlp             | `call: modclass.method()`                    |     19 |      2 |        2 |
| yt-dlp             | `call: builtin map()`                        |     16 |      3 |        2 |
| yt-dlp             | `call: imported class`                       |     15 |      3 |        3 |
| yt-dlp             | `call: builtin dict()`                       |     14 |      3 |        2 |
| yt-dlp             | `call: local name`                           |     14 |      2 |        2 |
| yt-dlp             | `call: builtin zip()`                        |     13 |      7 |        6 |
| yt-dlp             | `attr: imported.x`                           |     13 |      3 |        3 |
| yt-dlp             | `call: cls.method()`                         |     13 |      1 |        1 |
| yt-dlp             | `JoinedStr`                                  |     12 |      0 |        0 |
| yt-dlp             | `call: builtin sorted()`                     |     11 |      2 |        2 |
| yt-dlp             | `call: builtin getattr()`                    |     10 |      1 |        0 |
| yt-dlp             | `call: builtin open()`                       |      9 |      1 |        1 |
| yt-dlp             | `copy: imported`                             |      8 |      1 |        1 |
| yt-dlp             | `attr: other.x`                              |      8 |      3 |        3 |
| yt-dlp             | `call: param name`                           |      8 |      3 |        3 |
| yt-dlp             | `copy: modclass`                             |      8 |      1 |        1 |
| yt-dlp             | `call: other callee`                         |      7 |      3 |        0 |
| yt-dlp             | `call: builtin divmod()`                     |      7 |      3 |        3 |
| yt-dlp             | `set (mixed/unknown elements)`               |      6 |      1 |        1 |
| yt-dlp             | `attr: param.x`                              |      6 |      3 |        2 |
| yt-dlp             | `copy: builtin`                              |      6 |      0 |        0 |
| yt-dlp             | `call: builtin reversed()`                   |      6 |      2 |        2 |
| yt-dlp             | `call: builtin.method()`                     |      6 |      1 |        1 |
| yt-dlp             | `call: builtin min()`                        |      5 |      3 |        3 |
| yt-dlp             | `empty tuple`                                |      5 |      0 |        0 |
| yt-dlp             | `call: builtin filter()`                     |      5 |      1 |        0 |
| yt-dlp             | `subscript: other[...]`                      |      4 |      3 |        2 |
| yt-dlp             | `SetComp (unknown elements)`                 |      4 |      1 |        1 |
| yt-dlp             | `call: builtin max()`                        |      4 |      1 |        1 |
| yt-dlp             | `call: builtin pow()`                        |      4 |      1 |        1 |
| yt-dlp             | `attr: modclass.x`                           |      3 |      0 |        0 |
| yt-dlp             | `copy: self`                                 |      3 |      3 |        3 |
| yt-dlp             | `call: builtin iter()`                       |      3 |      1 |        1 |
| yt-dlp             | `copy: global`                               |      3 |      1 |        1 |
| yt-dlp             | `call: builtin range()`                      |      3 |      3 |        3 |
| yt-dlp             | `call: str-literal.method()`                 |      2 |      0 |        0 |
| yt-dlp             | `call: cls name`                             |      2 |      1 |        1 |
| yt-dlp             | `call: builtin object()`                     |      2 |      0 |        0 |
| yt-dlp             | `call: builtin staticmethod()`               |      2 |      0 |        0 |
| yt-dlp             | `call: capitalised`                          |      2 |      0 |        0 |
| yt-dlp             | `attr: global.x`                             |      2 |      0 |        0 |
| yt-dlp             | `subscript: self[...]`                       |      2 |      2 |        2 |
| yt-dlp             | `subscript: imported[...]`                   |      1 |      0 |        0 |
| yt-dlp             | `call: builtin float()`                      |      1 |      1 |        1 |
| yt-dlp             | `attr: builtin.x`                            |      1 |      0 |        0 |
| yt-dlp             | `await: call: local.method()`                |      1 |      0 |        0 |
| yt-dlp             | `subscript: global[...]`                     |      1 |      0 |        0 |
| yt-dlp             | `call: builtin str()`                        |      1 |      0 |        0 |
| yt-dlp             | `call: builtin int()`                        |      1 |      0 |        0 |
| yt-dlp             | `call: builtin sum()`                        |      1 |      1 |        1 |
| yt-dlp             | `call: builtin frozenset()`                  |      1 |      0 |        0 |
| yt-dlp             | `copy: param (annotated)`                    |      1 |      1 |        0 |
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
| altair             | `call: chained .method()`                    |     57 |     27 |       16 |
| altair             | `call: param.method()`                       |     46 |     42 |       32 |
| altair             | `call: local.method()`                       |     46 |     38 |       17 |
| altair             | `call: module function (annotated)`          |     23 |     18 |       12 |
| altair             | `call: module.func()`                        |     22 |     13 |       11 |
| altair             | `copy: param (annotated)`                    |     21 |     15 |        9 |
| altair             | `call: imported function`                    |     20 |     14 |       14 |
| altair             | `conditional`                                |     17 |     12 |       10 |
| altair             | `call: builtin getattr()`                    |     15 |     13 |        5 |
| altair             | `call: imported.attr()`                      |     12 |      8 |        7 |
| altair             | `attr: param.x`                              |     12 |     11 |        8 |
| altair             | `copy: local`                                |     11 |      9 |        4 |
| altair             | `attr: local.x`                              |     10 |      6 |        5 |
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
| altair             | `attr: self.x`                               |      5 |      4 |        2 |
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
| seaborn            | `call: self.method()`                        |    142 |    131 |       99 |
| seaborn            | `call: local.method()`                       |    126 |    110 |       91 |
| seaborn            | `call: chained .method()`                    |    124 |    113 |       96 |
| seaborn            | `call: param.method()`                       |    124 |    116 |       65 |
| seaborn            | `call: module.func()`                        |     87 |     70 |       65 |
| seaborn            | `call: imported function`                    |     86 |     71 |       56 |
| seaborn            | `tuple (mixed/unknown elements)`             |     80 |     56 |       45 |
| seaborn            | `binop (unknown operands)`                   |     79 |     71 |       58 |
| seaborn            | `subscript: other`                           |     70 |     62 |       52 |
| seaborn            | `copy: param (unannotated)`                  |     68 |     49 |       35 |
| seaborn            | `copy: local`                                |     59 |     49 |       36 |
| seaborn            | `empty list`                                 |     55 |      0 |        0 |
| seaborn            | `attr: self.x`                               |     49 |     47 |       23 |
| seaborn            | `conditional`                                |     48 |     42 |       25 |
| seaborn            | `ListComp (unknown elements)`                |     45 |     43 |       39 |
| seaborn            | `subscript: local[...]`                      |     42 |     39 |       28 |
| seaborn            | `attr: chained`                              |     39 |     31 |       28 |
| seaborn            | `call: local name`                           |     39 |     39 |       36 |
| seaborn            | `subscript: imported[...]`                   |     33 |      1 |        0 |
| seaborn            | `dict (mixed/unknown elements)`              |     32 |     30 |       12 |
| seaborn            | `empty dict`                                 |     30 |      0 |        0 |
| seaborn            | `binop (one side literal)`                   |     30 |     22 |       20 |
| seaborn            | `call: builtin getattr()`                    |     29 |     24 |       10 |
| seaborn            | `call: builtin enumerate()`                  |     29 |     25 |       21 |
| seaborn            | `call: builtin zip()`                        |     29 |     28 |       23 |
| seaborn            | `subscript: param[...]`                      |     26 |     25 |       22 |
| seaborn            | `None literal`                               |     25 |     12 |       12 |
| seaborn            | `call: param name`                           |     25 |     25 |       20 |
| seaborn            | `list (mixed/unknown elements)`              |     25 |     21 |       19 |
| seaborn            | `DictComp (unknown elements)`                |     25 |     22 |       18 |
| seaborn            | `call: builtin dict()`                       |     24 |     22 |       10 |
| seaborn            | `other constant`                             |     20 |      9 |        9 |
| seaborn            | `call: module function (unannotated)`        |     16 |     15 |        5 |
| seaborn            | `call: imported.attr()`                      |     15 |     11 |       10 |
| seaborn            | `compare`                                    |     14 |     12 |       12 |
| seaborn            | `attr: local.x`                              |     13 |     13 |       13 |
| seaborn            | `call: other name`                           |     12 |      7 |        6 |
| seaborn            | `attr: param.x`                              |     10 |      8 |        7 |
| seaborn            | `boolop (or)`                                |      9 |      9 |        7 |
| seaborn            | `call: builtin min()`                        |      8 |      8 |        5 |
| seaborn            | `boolop (and)`                               |      7 |      6 |        5 |
| seaborn            | `call: builtin tuple()`                      |      7 |      7 |        3 |
| seaborn            | `subscript: self[...]`                       |      7 |      3 |        3 |
| seaborn            | `call: builtin list()`                       |      6 |      6 |        5 |
| seaborn            | `attr: module.x`                             |      6 |      6 |        6 |
| seaborn            | `copy: param (annotated)`                    |      5 |      5 |        3 |
| seaborn            | `call: builtin max()`                        |      5 |      5 |        4 |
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
| seaborn            | `call: builtin reversed()`                   |      1 |      1 |        1 |
| seaborn            | `call: builtin slice()`                      |      1 |      1 |        1 |
| seaborn            | `copy: builtin`                              |      1 |      0 |        0 |
| seaborn            | `call: builtin str()`                        |      1 |      0 |        0 |
| seaborn            | `call: builtin map()`                        |      1 |      1 |        1 |
| seaborn            | `call: self name`                            |      1 |      1 |        1 |
| aiohttp            | `call: chained .method()`                    |    106 |    100 |       68 |
| aiohttp            | `attr: self.x`                               |     80 |     76 |       41 |
| aiohttp            | `other constant`                             |     74 |      2 |        2 |
| aiohttp            | `call: local.method()`                       |     66 |     59 |       43 |
| aiohttp            | `call: module.func()`                        |     43 |     28 |       26 |
| aiohttp            | `attr: local.x`                              |     34 |     31 |       21 |
| aiohttp            | `copy: local`                                |     27 |     27 |       21 |
| aiohttp            | `attr: chained`                              |     25 |     14 |       11 |
| aiohttp            | `conditional`                                |     25 |     23 |       13 |
| aiohttp            | `attr: param.x`                              |     25 |     23 |       10 |
| aiohttp            | `tuple (mixed/unknown elements)`             |     19 |     12 |       10 |
| aiohttp            | `subscript: other`                           |     18 |     17 |       17 |
| aiohttp            | `call: self.method()`                        |     16 |     14 |       11 |
| aiohttp            | `call: param.method()`                       |     16 |     16 |       10 |
| aiohttp            | `copy: param (annotated)`                    |     15 |     15 |       10 |
| aiohttp            | `binop (unknown operands)`                   |     15 |      9 |        7 |
| aiohttp            | `await: call: chained .method()`             |     15 |     10 |        8 |
| aiohttp            | `None literal`                               |     14 |      8 |        8 |
| aiohttp            | `await: call: local.method()`                |     14 |      5 |        2 |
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
| zarr               | `binop (unknown operands)`                   |     57 |     33 |       28 |
| zarr               | `call: param name`                           |     53 |     52 |       37 |
| zarr               | `call: local.method()`                       |     52 |     44 |       26 |
| zarr               | `copy: local`                                |     50 |     37 |       28 |
| zarr               | `call: self.method()`                        |     42 |     28 |       14 |
| zarr               | `attr: chained`                              |     41 |     18 |       17 |
| zarr               | `call: module.func()`                        |     40 |     31 |       31 |
| zarr               | `subscript: param[...]`                      |     31 |     30 |       26 |
| zarr               | `call: builtin tuple()`                      |     31 |     25 |       24 |
| zarr               | `subscript: other`                           |     29 |     22 |       20 |
| zarr               | `subscript: local[...]`                      |     25 |     20 |       12 |
| zarr               | `call: module function (annotated)`          |     23 |     18 |        6 |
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
| zarr               | `call: builtin enumerate()`                  |      6 |      5 |        5 |
| zarr               | `compare`                                    |      6 |      6 |        6 |
| zarr               | `JoinedStr`                                  |      6 |      2 |        2 |
| zarr               | `attr: local.x`                              |      5 |      4 |        4 |
| zarr               | `call: global.method()`                      |      5 |      5 |        5 |
| zarr               | `list (mixed/unknown elements)`              |      5 |      2 |        2 |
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
| zarr               | `subscript: self[...]`                       |      3 |      3 |        3 |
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
| networkx           | `call: module.func()`                        |  4,473 |    579 |      501 |
| networkx           | `call: local.method()`                       |    780 |    401 |      307 |
| networkx           | `call: imported function`                    |    725 |    200 |      142 |
| networkx           | `copy: local`                                |    667 |    467 |      335 |
| networkx           | `call: param.method()`                       |    603 |    482 |      369 |
| networkx           | `copy: param (unannotated)`                  |    503 |    370 |      215 |
| networkx           | `call: module function (unannotated)`        |    480 |    352 |      257 |
| networkx           | `call: chained .method()`                    |    450 |    215 |      161 |
| networkx           | `binop (unknown operands)`                   |    383 |    317 |      277 |
| networkx           | `call: builtin list()`                       |    373 |    150 |      103 |
| networkx           | `call: self.method()`                        |    333 |    113 |       55 |
| networkx           | `subscript: other`                           |    326 |    213 |      146 |
| networkx           | `subscript: local[...]`                      |    307 |    263 |      194 |
| networkx           | `attr: self.x`                               |    296 |     75 |       34 |
| networkx           | `list (mixed/unknown elements)`              |    276 |     97 |       60 |
| networkx           | `call: builtin set()`                        |    274 |    121 |       82 |
| networkx           | `ListComp (unknown elements)`                |    267 |    159 |      113 |
| networkx           | `call: builtin sorted()`                     |    256 |     42 |       35 |
| networkx           | `DictComp (unknown elements)`                |    219 |    118 |       55 |
| networkx           | `empty dict`                                 |    219 |      0 |        0 |
| networkx           | `tuple (mixed/unknown elements)`             |    218 |    128 |       86 |
| networkx           | `empty list`                                 |    198 |      0 |        0 |
| networkx           | `call: local name`                           |    168 |     73 |       62 |
| networkx           | `dict (mixed/unknown elements)`              |    168 |     74 |       46 |
| networkx           | `call: imported.attr()`                      |    157 |      4 |        4 |
| networkx           | `call: param name`                           |    157 |     21 |       15 |
| networkx           | `call: builtin zip()`                        |    144 |     72 |       53 |
| networkx           | `subscript: param[...]`                      |    142 |    113 |       85 |
| networkx           | `attr: local.x`                              |    139 |     56 |       51 |
| networkx           | `call: builtin dict()`                       |    137 |     71 |       38 |
| networkx           | `call: builtin sum()`                        |    126 |     80 |       72 |
| networkx           | `conditional`                                |    126 |     85 |       47 |
| networkx           | `call: other name`                           |    123 |     93 |       55 |
| networkx           | `GeneratorExp (unknown elements)`            |    106 |     74 |       73 |
| networkx           | `attr: param.x`                              |    105 |     91 |       70 |
| networkx           | `binop (one side literal)`                   |    102 |     79 |       78 |
| networkx           | `SetComp (unknown elements)`                 |     95 |     51 |       33 |
| networkx           | `attr: module.x`                             |     91 |     30 |       30 |
| networkx           | `call: builtin enumerate()`                  |     87 |     71 |       47 |
| networkx           | `call: builtin next()`                       |     79 |     67 |       45 |
| networkx           | `attr: chained`                              |     79 |     30 |       25 |
| networkx           | `call: global.method()`                      |     71 |      0 |        0 |
| networkx           | `other constant`                             |     69 |     53 |       53 |
| networkx           | `call: builtin.method()`                     |     61 |     40 |       28 |
| networkx           | `call: builtin min()`                        |     60 |     56 |       42 |
| networkx           | `None literal`                               |     60 |     50 |       50 |
| networkx           | `copy: global`                               |     58 |      0 |        0 |
| networkx           | `call: capitalised`                          |     53 |      6 |        5 |
| networkx           | `call: builtin max()`                        |     47 |     43 |       39 |
| networkx           | `set (mixed/unknown elements)`               |     45 |     29 |       12 |
| networkx           | `copy: other`                                |     32 |     19 |        9 |
| networkx           | `call: other.method()`                       |     28 |     25 |       17 |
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
| networkx           | `call: builtin type()`                       |      1 |      1 |        1 |
| networkx           | `call: builtin compile()`                    |      1 |      1 |        1 |
| networkx           | `call: builtin getattr()`                    |      1 |      0 |        0 |
| networkx           | `call: cls name`                             |      1 |      0 |        0 |
| nibabel            | `call: chained .method()`                    |    408 |    124 |      111 |
| nibabel            | `tuple (mixed/unknown elements)`             |    337 |     67 |       33 |
| nibabel            | `call: imported function`                    |    334 |     40 |       28 |
| nibabel            | `call: local.method()`                       |    311 |     65 |       60 |
| nibabel            | `call: module.func()`                        |    305 |     75 |       67 |
| nibabel            | `call: self.method()`                        |    256 |     80 |       53 |
| nibabel            | `subscript: other`                           |    217 |    113 |      105 |
| nibabel            | `binop (unknown operands)`                   |    208 |     88 |       69 |
| nibabel            | `call: imported.attr()`                      |    206 |      7 |        6 |
| nibabel            | `attr: self.x`                               |    171 |     67 |       58 |
| nibabel            | `call: module function (unannotated)`        |    158 |     66 |       43 |
| nibabel            | `copy: local`                                |    122 |     36 |       24 |
| nibabel            | `attr: local.x`                              |    114 |     23 |       18 |
| nibabel            | `call: local name`                           |    105 |      4 |        2 |
| nibabel            | `copy: imported`                             |    105 |      3 |        1 |
| nibabel            | `call: param.method()`                       |    102 |     73 |       61 |
| nibabel            | `subscript: local[...]`                      |     95 |     52 |       45 |
| nibabel            | `attr: chained`                              |     82 |     14 |        9 |
| nibabel            | `list (mixed/unknown elements)`              |     78 |      4 |        4 |
| nibabel            | `attr: param.x`                              |     76 |     47 |       39 |
| nibabel            | `copy: global`                               |     76 |      2 |        2 |
| nibabel            | `call: builtin zip()`                        |     67 |     19 |       19 |
| nibabel            | `subscript: param[...]`                      |     57 |     42 |       30 |
| nibabel            | `copy: param (unannotated)`                  |     57 |     47 |       28 |
| nibabel            | `binop (one side literal)`                   |     56 |     27 |       24 |
| nibabel            | `other constant`                             |     56 |     11 |       11 |
| nibabel            | `ListComp (unknown elements)`                |     55 |     16 |       14 |
| nibabel            | `call: param name`                           |     55 |      4 |        0 |
| nibabel            | `empty list`                                 |     52 |      0 |        0 |
| nibabel            | `empty dict`                                 |     52 |      0 |        0 |
| nibabel            | `call: builtin enumerate()`                  |     46 |     30 |       24 |
| nibabel            | `conditional`                                |     42 |     24 |       18 |
| nibabel            | `call: global name`                          |     38 |      0 |        0 |
| nibabel            | `call: capitalised`                          |     32 |      0 |        0 |
| nibabel            | `None literal`                               |     31 |     12 |       12 |
| nibabel            | `dict (mixed/unknown elements)`              |     30 |      3 |        2 |
| nibabel            | `compare`                                    |     30 |     14 |       14 |
| nibabel            | `call: imported class`                       |     30 |      5 |        5 |
| nibabel            | `call: builtin dict()`                       |     26 |      5 |        4 |
| nibabel            | `attr: module.x`                             |     26 |      3 |        3 |
| nibabel            | `copy: modclass`                             |     24 |      0 |        0 |
| nibabel            | `call: builtin list()`                       |     21 |      3 |        3 |
| nibabel            | `call: global.method()`                      |     21 |      2 |        0 |
| nibabel            | `attr: imported.x`                           |     20 |      0 |        0 |
| nibabel            | `call: builtin getattr()`                    |     18 |      8 |        4 |
| nibabel            | `attr: modclass.x`                           |     17 |      0 |        0 |
| nibabel            | `call: other.method()`                       |     16 |      5 |        5 |
| nibabel            | `call: builtin tuple()`                      |     16 |     10 |       10 |
| nibabel            | `subscript: imported[...]`                   |     16 |      1 |        0 |
| nibabel            | `subscript: global[...]`                     |     13 |      2 |        1 |
| nibabel            | `copy: other`                                |     12 |      2 |        1 |
| nibabel            | `copy: self`                                 |     11 |     11 |        5 |
| nibabel            | `copy: param (annotated)`                    |     11 |     10 |        7 |
| nibabel            | `call: builtin next()`                       |      9 |      8 |        8 |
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
| nibabel            | `copy: moddef`                               |      2 |      2 |        2 |
| nibabel            | `subscript: other[...]`                      |      2 |      2 |        2 |
| nibabel            | `attr: global.x`                             |      2 |      0 |        0 |
| nibabel            | `call: builtin abs()`                        |      1 |      1 |        0 |
| nibabel            | `call: builtin range()`                      |      1 |      1 |        1 |
| nibabel            | `call: builtin len()`                        |      1 |      0 |        0 |
| nibabel            | `unaryop USub`                               |      1 |      0 |        0 |
| nibabel            | `call: builtin iter()`                       |      1 |      1 |        1 |
| nibabel            | `set (mixed/unknown elements)`               |      1 |      0 |        0 |
| nibabel            | `Lambda`                                     |      1 |      0 |        0 |
| nibabel            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| narwhals           | `call: chained .method()`                    |    212 |    168 |      147 |
| narwhals           | `call: imported function`                    |    204 |    127 |       89 |
| narwhals           | `conditional`                                |    133 |    116 |       73 |
| narwhals           | `attr: chained`                              |    131 |    109 |       86 |
| narwhals           | `call: module.func()`                        |    129 |    113 |      108 |
| narwhals           | `call: local.method()`                       |     98 |     87 |       69 |
| narwhals           | `attr: self.x`                               |     89 |     82 |       73 |
| narwhals           | `call: self.method()`                        |     82 |     69 |       59 |
| narwhals           | `call: param.method()`                       |     75 |     47 |       26 |
| narwhals           | `ListComp (unknown elements)`                |     65 |     50 |       38 |
| narwhals           | `tuple (mixed/unknown elements)`             |     59 |     50 |       32 |
| narwhals           | `call: module function (annotated)`          |     55 |     34 |       32 |
| narwhals           | `attr: param.x`                              |     45 |     40 |       29 |
| narwhals           | `binop (unknown operands)`                   |     38 |     31 |       31 |
| narwhals           | `call: imported class`                       |     38 |      7 |        7 |
| narwhals           | `GeneratorExp (unknown elements)`            |     28 |     22 |       22 |
| narwhals           | `attr: local.x`                              |     27 |     23 |       22 |
| narwhals           | `attr: imported.x`                           |     24 |      1 |        1 |
| narwhals           | `call: builtin list()`                       |     19 |     15 |       15 |
| narwhals           | `call: other.method()`                       |     19 |     17 |       10 |
| narwhals           | `copy: param (annotated)`                    |     18 |     18 |        8 |
| narwhals           | `copy: local`                                |     18 |     16 |       12 |
| narwhals           | `subscript: other`                           |     17 |     15 |       13 |
| narwhals           | `call: builtin tuple()`                      |     16 |     16 |       12 |
| narwhals           | `DictComp (unknown elements)`                |     15 |     13 |        4 |
| narwhals           | `subscript: local[...]`                      |     12 |     12 |        9 |
| narwhals           | `dict (mixed/unknown elements)`              |     12 |      6 |        6 |
| narwhals           | `binop (one side literal)`                   |     12 |     11 |       11 |
| narwhals           | `attr: other.x`                              |     12 |     12 |       12 |
| narwhals           | `call: builtin zip()`                        |     11 |     10 |        7 |
| narwhals           | `call: local name`                           |     11 |     11 |       11 |
| narwhals           | `call: other name`                           |     10 |     10 |        5 |
| narwhals           | `call: builtin len()`                        |     10 |      9 |        9 |
| narwhals           | `boolop (or)`                                |      9 |      5 |        4 |
| narwhals           | `empty list`                                 |      9 |      0 |        0 |
| narwhals           | `call: builtin getattr()`                    |      9 |      5 |        4 |
| narwhals           | `call: imported.attr()`                      |      8 |      4 |        4 |
| narwhals           | `compare`                                    |      7 |      6 |        5 |
| narwhals           | `attr: module.x`                             |      6 |      1 |        1 |
| narwhals           | `other constant`                             |      6 |      4 |        4 |
| narwhals           | `call: global.method()`                      |      6 |      6 |        3 |
| narwhals           | `unaryop Invert`                             |      5 |      4 |        4 |
| narwhals           | `call: builtin next()`                       |      5 |      4 |        2 |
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
| xarray             | `call: chained .method()`                    |  1,017 |    170 |      110 |
| xarray             | `call: module.func()`                        |    970 |     73 |       69 |
| xarray             | `call: imported function`                    |    846 |    174 |      119 |
| xarray             | `binop (unknown operands)`                   |    737 |     95 |       78 |
| xarray             | `call: local.method()`                       |    690 |    100 |       69 |
| xarray             | `call: module function (unannotated)`        |    393 |     66 |       45 |
| xarray             | `call: param.method()`                       |    325 |    153 |      107 |
| xarray             | `call: self.method()`                        |    309 |    104 |       92 |
| xarray             | `subscript: local[...]`                      |    298 |     30 |       22 |
| xarray             | `subscript: other`                           |    250 |     41 |       34 |
| xarray             | `attr: chained`                              |    227 |     44 |       35 |
| xarray             | `ListComp (unknown elements)`                |    203 |     74 |       60 |
| xarray             | `dict (mixed/unknown elements)`              |    202 |     10 |        8 |
| xarray             | `call: imported.attr()`                      |    179 |     51 |       32 |
| xarray             | `call: param name`                           |    170 |      6 |        4 |
| xarray             | `list (mixed/unknown elements)`              |    154 |     20 |       18 |
| xarray             | `conditional`                                |    149 |     56 |       38 |
| xarray             | `copy: local`                                |    147 |     55 |       42 |
| xarray             | `DictComp (unknown elements)`                |    146 |     55 |       41 |
| xarray             | `call: builtin zip()`                        |    144 |     47 |       34 |
| xarray             | `attr: local.x`                              |    131 |     43 |       33 |
| xarray             | `empty dict`                                 |    120 |      0 |        0 |
| xarray             | `copy: param (unannotated)`                  |    116 |     40 |       27 |
| xarray             | `call: local name`                           |    114 |      6 |        3 |
| xarray             | `binop (one side literal)`                   |    108 |      9 |        9 |
| xarray             | `call: imported class`                       |     97 |      5 |        4 |
| xarray             | `attr: self.x`                               |     83 |     40 |       31 |
| xarray             | `call: builtin tuple()`                      |     83 |     43 |       35 |
| xarray             | `attr: param.x`                              |     82 |     35 |       27 |
| xarray             | `call: builtin getattr()`                    |     80 |     29 |       15 |
| xarray             | `empty list`                                 |     80 |      0 |        0 |
| xarray             | `call: other name`                           |     80 |     10 |       10 |
| xarray             | `subscript: param[...]`                      |     76 |     28 |       12 |
| xarray             | `call: builtin dict()`                       |     72 |     13 |        5 |
| xarray             | `call: module function (annotated)`          |     71 |     27 |       17 |
| xarray             | `call: other callee`                         |     65 |      9 |        3 |
| xarray             | `tuple (mixed/unknown elements)`             |     61 |      9 |        7 |
| xarray             | `call: builtin set()`                        |     55 |     20 |       15 |
| xarray             | `compare`                                    |     53 |     19 |       18 |
| xarray             | `other constant`                             |     52 |      1 |        1 |
| xarray             | `copy: param (annotated)`                    |     43 |     26 |       18 |
| xarray             | `call: global.method()`                      |     41 |      1 |        1 |
| xarray             | `call: builtin list()`                       |     40 |     18 |       15 |
| xarray             | `call: builtin enumerate()`                  |     40 |     17 |        9 |
| xarray             | `copy: imported`                             |     39 |      0 |        0 |
| xarray             | `attr: global.x`                             |     36 |      0 |        0 |
| xarray             | `Lambda`                                     |     32 |     20 |       20 |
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
| litestar           | `call: imported function`                    |     84 |     63 |       44 |
| litestar           | `call: chained .method()`                    |     78 |     63 |       42 |
| litestar           | `conditional`                                |     62 |     58 |       35 |
| litestar           | `subscript: other`                           |     56 |     50 |       32 |
| litestar           | `call: local.method()`                       |     55 |     41 |       27 |
| litestar           | `call: param.method()`                       |     54 |     36 |       22 |
| litestar           | `call: builtin getattr()`                    |     47 |     43 |       15 |
| litestar           | `attr: self.x`                               |     34 |     32 |       13 |
| litestar           | `attr: chained`                              |     34 |     30 |       17 |
| litestar           | `await: call: self.method()`                 |     33 |     31 |       25 |
| litestar           | `call: self.method()`                        |     33 |     29 |       19 |
| litestar           | `attr: local.x`                              |     28 |     20 |       13 |
| litestar           | `attr: param.x`                              |     27 |     18 |        7 |
| litestar           | `copy: local`                                |     25 |     18 |       14 |
| litestar           | `boolop (or)`                                |     24 |     21 |       16 |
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
| litestar           | `list (mixed/unknown elements)`              |      5 |      3 |        3 |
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
| optuna             | `call: chained .method()`                    |    209 |    158 |      123 |
| optuna             | `call: module.func()`                        |    166 |    137 |      127 |
| optuna             | `call: imported.attr()`                      |    108 |     41 |       41 |
| optuna             | `binop (unknown operands)`                   |     87 |     76 |       74 |
| optuna             | `call: imported function`                    |     79 |      5 |        3 |
| optuna             | `empty list`                                 |     71 |      0 |        0 |
| optuna             | `attr: param.x`                              |     65 |     59 |       51 |
| optuna             | `call: local.method()`                       |     62 |     35 |       28 |
| optuna             | `subscript: other`                           |     54 |     43 |       37 |
| optuna             | `call: module function (annotated)`          |     36 |     31 |       30 |
| optuna             | `subscript: param[...]`                      |     35 |     35 |       33 |
| optuna             | `call: builtin zip()`                        |     35 |     24 |       18 |
| optuna             | `call: imported class`                       |     35 |      0 |        0 |
| optuna             | `call: param.method()`                       |     33 |     16 |       13 |
| optuna             | `subscript: local[...]`                      |     32 |     28 |       25 |
| optuna             | `ListComp (unknown elements)`                |     31 |     23 |       21 |
| optuna             | `attr: chained`                              |     29 |     17 |       13 |
| optuna             | `binop (one side literal)`                   |     28 |     26 |       26 |
| optuna             | `conditional`                                |     28 |     20 |       13 |
| optuna             | `None literal`                               |     28 |      5 |        5 |
| optuna             | `attr: local.x`                              |     28 |     16 |       13 |
| optuna             | `tuple (mixed/unknown elements)`             |     24 |     15 |       12 |
| optuna             | `compare`                                    |     23 |     22 |       22 |
| optuna             | `empty dict`                                 |     21 |      0 |        0 |
| optuna             | `call: global.method()`                      |     20 |      0 |        0 |
| optuna             | `copy: local`                                |     18 |      5 |        5 |
| optuna             | `call: builtin enumerate()`                  |     15 |      8 |        7 |
| optuna             | `call: other name`                           |     13 |      6 |        6 |
| optuna             | `other constant`                             |     12 |      4 |        4 |
| optuna             | `DictComp (unknown elements)`                |     11 |      6 |        1 |
| optuna             | `list (mixed/unknown elements)`              |     10 |      5 |        5 |
| optuna             | `copy: param (annotated)`                    |     10 |      5 |        3 |
| optuna             | `unaryop USub`                               |      9 |      9 |        8 |
| optuna             | `call: self.method()`                        |      9 |      7 |        6 |
| optuna             | `call: builtin max()`                        |      9 |      6 |        3 |
| optuna             | `attr: self.x`                               |      8 |      8 |        4 |
| optuna             | `dict (mixed/unknown elements)`              |      7 |      2 |        2 |
| optuna             | `call: builtin getattr()`                    |      6 |      4 |        4 |
| optuna             | `call: builtin set()`                        |      6 |      5 |        5 |
| optuna             | `unaryop Invert`                             |      5 |      4 |        4 |
| optuna             | `subscript: imported[...]`                   |      5 |      0 |        0 |
| optuna             | `call: builtin list()`                       |      4 |      0 |        0 |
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
| dask               | `call: module.func()`                        |  3,793 |    126 |      116 |
| dask               | `call: imported function`                    |  1,740 |    333 |      247 |
| dask               | `call: chained .method()`                    |  1,372 |    177 |      147 |
| dask               | `call: local.method()`                       |  1,363 |    161 |      102 |
| dask               | `call: global.method()`                      |    692 |     11 |        9 |
| dask               | `call: module function (unannotated)`        |    489 |    214 |      152 |
| dask               | `call: param.method()`                       |    470 |    211 |      141 |
| dask               | `dict (mixed/unknown elements)`              |    445 |     55 |       44 |
| dask               | `binop (unknown operands)`                   |    407 |    214 |      171 |
| dask               | `copy: param (unannotated)`                  |    390 |    157 |      104 |
| dask               | `list (mixed/unknown elements)`              |    359 |     59 |       34 |
| dask               | `ListComp (unknown elements)`                |    346 |    192 |      138 |
| dask               | `subscript: other`                           |    331 |     87 |       66 |
| dask               | `empty list`                                 |    296 |      0 |        0 |
| dask               | `tuple (mixed/unknown elements)`             |    266 |     83 |       73 |
| dask               | `subscript: local[...]`                      |    247 |     98 |       71 |
| dask               | `call: builtin zip()`                        |    234 |    119 |       92 |
| dask               | `copy: local`                                |    232 |    109 |       79 |
| dask               | `call: builtin list()`                       |    211 |    109 |       82 |
| dask               | `binop (one side literal)`                   |    195 |     29 |       29 |
| dask               | `empty dict`                                 |    192 |      0 |        0 |
| dask               | `subscript: param[...]`                      |    180 |    113 |       88 |
| dask               | `attr: chained`                              |    177 |     75 |       55 |
| dask               | `DictComp (unknown elements)`                |    168 |     88 |       66 |
| dask               | `call: module class`                         |    168 |      6 |        5 |
| dask               | `attr: self.x`                               |    164 |    128 |       60 |
| dask               | `call: other callee`                         |    152 |     22 |       14 |
| dask               | `conditional`                                |    148 |     81 |       46 |
| dask               | `call: builtin getattr()`                    |    146 |     33 |       19 |
| dask               | `call: local name`                           |    143 |     34 |       18 |
| dask               | `attr: local.x`                              |    141 |     67 |       52 |
| dask               | `call: builtin enumerate()`                  |    135 |     92 |       67 |
| dask               | `call: param name`                           |    131 |     25 |       10 |
| dask               | `call: self.method()`                        |    129 |    111 |       62 |
| dask               | `attr: imported.x`                           |    112 |      1 |        1 |
| dask               | `other constant`                             |    100 |     25 |       25 |
| dask               | `attr: param.x`                              |     97 |     66 |       47 |
| dask               | `call: builtin tuple()`                      |     95 |     57 |       43 |
| dask               | `call: builtin set()`                        |     82 |     21 |       15 |
| dask               | `call: builtin staticmethod()`               |     79 |      0 |        0 |
| dask               | `call: builtin dict()`                       |     72 |     19 |        9 |
| dask               | `call: imported.attr()`                      |     70 |     34 |       22 |
| dask               | `None literal`                               |     67 |     36 |       36 |
| dask               | `attr: module.x`                             |     59 |      1 |        1 |
| dask               | `boolop (or)`                                |     56 |     46 |       38 |
| dask               | `Lambda`                                     |     53 |      3 |        3 |
| dask               | `call: other name`                           |     51 |     20 |       14 |
| dask               | `compare`                                    |     48 |     18 |       17 |
| dask               | `call: imported class`                       |     46 |     10 |       10 |
| dask               | `call: module function (annotated)`          |     31 |     28 |        9 |
| dask               | `call: builtin sorted()`                     |     31 |     18 |        9 |
| dask               | `GeneratorExp (unknown elements)`            |     31 |     14 |       14 |
| dask               | `call: builtin max()`                        |     30 |     23 |       17 |
| dask               | `SetComp (unknown elements)`                 |     28 |     21 |       16 |
| dask               | `copy: other`                                |     19 |      6 |        5 |
| dask               | `call: builtin type()`                       |     19 |     13 |        2 |
| dask               | `call: builtin divmod()`                     |     18 |     14 |       14 |
| dask               | `await: call: param.method()`                |     17 |      0 |        0 |
| dask               | `call: builtin sum()`                        |     16 |      4 |        4 |
| dask               | `copy: builtin`                              |     15 |      1 |        0 |
| dask               | `copy: param (annotated)`                    |     14 |     13 |        6 |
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
| dask               | `call: builtin int()`                        |      3 |      2 |        2 |
| dask               | `subscript: self[...]`                       |      3 |      3 |        3 |
| dask               | `boolop (and)`                               |      3 |      2 |        2 |
| dask               | `call: builtin.method()`                     |      2 |      1 |        1 |
| dask               | `call: builtin abs()`                        |      2 |      2 |        2 |
| dask               | `call: builtin vars()`                       |      2 |      0 |        0 |
| dask               | `attr: cls.x`                                |      2 |      2 |        1 |
| dask               | `unaryop USub`                               |      2 |      1 |        1 |
| dask               | `call: cls name`                             |      1 |      0 |        0 |
| dask               | `call: builtin property()`                   |      1 |      0 |        0 |
| dask               | `attr: builtin.x`                            |      1 |      1 |        1 |
| dask               | `call: builtin any()`                        |      1 |      0 |        0 |
| dask               | `await: call: chained .method()`             |      1 |      0 |        0 |
| dask               | `call: builtin reversed()`                   |      1 |      1 |        1 |
| dask               | `call: builtin len()`                        |      1 |      1 |        1 |
| dask               | `call: builtin frozenset()`                  |      1 |      1 |        0 |
| dask               | `await: call: local.method()`                |      1 |      0 |        0 |
| mypy               | `call: imported function`                    |    391 |    282 |      106 |
| mypy               | `call: chained .method()`                    |    302 |    197 |      130 |
| mypy               | `attr: chained`                              |    249 |    166 |      131 |
| mypy               | `copy: local`                                |    234 |    152 |       97 |
| mypy               | `empty list`                                 |    223 |      0 |        0 |
| mypy               | `attr: local.x`                              |    222 |    134 |       97 |
| mypy               | `attr: param.x`                              |    207 |    174 |       93 |
| mypy               | `subscript: other`                           |    194 |    123 |       77 |
| mypy               | `call: local.method()`                       |    167 |    109 |       78 |
| mypy               | `call: self.method()`                        |    143 |    105 |       58 |
| mypy               | `call: param.method()`                       |     96 |     78 |       46 |
| mypy               | `None literal`                               |     91 |     66 |       66 |
| mypy               | `conditional`                                |     89 |     60 |       34 |
| mypy               | `ListComp (unknown elements)`                |     84 |     50 |       33 |
| mypy               | `binop (unknown operands)`                   |     75 |     34 |       27 |
| mypy               | `call: module.func()`                        |     73 |     28 |       17 |
| mypy               | `call: builtin zip()`                        |     71 |     51 |       22 |
| mypy               | `call: module function (annotated)`          |     70 |     45 |       22 |
| mypy               | `attr: self.x`                               |     62 |     53 |       37 |
| mypy               | `copy: param (annotated)`                    |     61 |     52 |       36 |
| mypy               | `subscript: local[...]`                      |     59 |     43 |       27 |
| mypy               | `subscript: param[...]`                      |     56 |     34 |       27 |
| mypy               | `call: builtin enumerate()`                  |     49 |     45 |       21 |
| mypy               | `tuple (mixed/unknown elements)`             |     48 |     31 |       24 |
| mypy               | `boolop (or)`                                |     47 |     34 |       29 |
| mypy               | `other constant`                             |     42 |     11 |       11 |
| mypy               | `call: builtin set()`                        |     40 |      8 |        7 |
| mypy               | `boolop (and)`                               |     33 |     28 |       26 |
| mypy               | `call: builtin sorted()`                     |     32 |     11 |       11 |
| mypy               | `list (mixed/unknown elements)`              |     32 |     12 |        8 |
| mypy               | `call: imported.attr()`                      |     27 |     19 |       13 |
| mypy               | `empty dict`                                 |     27 |      0 |        0 |
| mypy               | `SetComp (unknown elements)`                 |     27 |     14 |       13 |
| mypy               | `call: builtin list()`                       |     23 |     12 |        9 |
| mypy               | `DictComp (unknown elements)`                |     22 |     13 |        9 |
| mypy               | `call: builtin getattr()`                    |     21 |     15 |        7 |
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
| mypy               | `subscript: imported[...]`                   |      7 |      6 |        5 |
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

| corpus             | run                                               | same as released | summary                                                               | new failures | gone | named | skipped anew | skipped no more |
| ------------------ | ------------------------------------------------- | ---------------- | --------------------------------------------------------------------- | -----------: | ---: | ----: | -----------: | --------------: |
| django             | released                                          |                  | 5 expected failures, 2 failures, 17,595 ran, 1,149 skipped            |              |      |       |              |                 |
| django             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| django             | infer-union                                       | True             | 5 expected failures, 2 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| sqlalchemy         | released (from mega-12-19-2026-0325)              |                  | 29,521 passed, 975 skipped                                            |              |      |       |              |                 |
| sqlalchemy         | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sqlalchemy         | infer-union                                       | True             | 29,521 passed, 975 skipped                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | released (from mega-12-19-2026-0325)              |                  | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      |              |      |       |              |                 |
| pydantic           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pydantic           | infer-union                                       | True             | 65 failed, 6,900 passed, 350 skipped, 29 xfailed                      |            0 |    0 |     0 |            0 |               0 |
| pandas             | released (from mega-12-19-2026-0325)              |                  | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               |              |      |       |              |                 |
| pandas             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pandas             | infer-union                                       | True             | 165,411 passed, 24,659 skipped, 753 xfailed, 84 xpassed               |            0 |    0 |     0 |            0 |               0 |
| structlog          | released (from mega-12-19-2026-0325)              |                  | 24 failed, 860 passed, 37 skipped                                     |              |      |       |              |                 |
| structlog          | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| structlog          | infer-union                                       | True             | 24 failed, 860 passed, 37 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| attrs              | released (from mega-12-19-2026-0325)              |                  | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          |              |      |       |              |                 |
| attrs              | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| attrs              | infer-union                                       | True             | 1 failed, 1,382 passed, 2 skipped, 2 xfailed                          |            0 |    0 |     0 |            0 |               0 |
| click              | released (from mega-12-19-2026-0325)              |                  | 1,991 passed, 24 skipped, 1 xfailed                                   |              |      |       |              |                 |
| click              | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| click              | infer-union                                       | True             | 1,991 passed, 24 skipped, 1 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | released (from mega-12-19-2026-0325)              |                  | 2 failed, 194 passed                                                  |              |      |       |              |                 |
| hypercorn          | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| hypercorn          | infer-union                                       | True             | 2 failed, 194 passed                                                  |            0 |    0 |     0 |            0 |               0 |
| starlette          | released (from mega-12-19-2026-0325)              |                  | 1,271 passed, 2 skipped, 2 xfailed                                    |              |      |       |              |                 |
| starlette          | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| starlette          | infer-union                                       | True             | 1,271 passed, 2 skipped, 2 xfailed                                    |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | released (from mega-12-19-2026-0325)              |                  | 1 failed, 979 passed, 1 skipped                                       |              |      |       |              |                 |
| werkzeug           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| werkzeug           | infer-union                                       | True             | 1 failed, 979 passed, 1 skipped                                       |            0 |    0 |     0 |            0 |               0 |
| mkdocs             | released (from mega-12-19-2026-0325)              |                  | 2 errors, 2 failures, 724 ran, 4 skipped                              |              |      |       |              |                 |
| mkdocs             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mkdocs             | infer-union                                       | True             | 2 errors, 2 failures, 724 ran, 4 skipped                              |            0 |    0 |     0 |              |                 |
| httpx              | released (from mega-12-19-2026-0325)              |                  | 1 failed, 1,416 passed, 1 skipped                                     |              |      |       |              |                 |
| httpx              | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| httpx              | infer-union                                       | True             | 1 failed, 1,416 passed, 1 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| black              | released (from mega-12-19-2026-0325)              |                  | 519 passed, 1 skipped                                                 |              |      |       |              |                 |
| black              | fix-certain                                       | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | fix-likely                                        | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| black              | infer-basedpyright                                | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-pyrefly                                     | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-trace                                       | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-ty                                          | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| black              | infer-union                                       | True             | 1 failed, 518 passed, 1 skipped                                       |            0 |    0 |     1 |            0 |               0 |
| fastapi            | released (from mega-12-19-2026-0325)              |                  | 3,551 passed, 17 skipped, 4 xfailed                                   |              |      |       |              |                 |
| fastapi            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| fastapi            | infer-union                                       | True             | 3,551 passed, 17 skipped, 4 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| cattrs             | released (from mega-12-19-2026-0325)              |                  | 994 passed, 15 xfailed                                                |              |      |       |              |                 |
| cattrs             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| cattrs             | infer-union                                       | True             | 994 passed, 15 xfailed                                                |            0 |    0 |     0 |            0 |               0 |
| pytest             | released (from mega-12-19-2026-0325)              |                  | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  |              |      |       |              |                 |
| pytest             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pytest             | infer-union                                       | True             | 1 error, 46 failed, 4,059 passed, 110 skipped, 14 xfailed, 1 xpassed  |            0 |    0 |     0 |            0 |               0 |
| botocore           | released (from mega-12-19-2026-0325)              |                  | 4,600 passed, 96 skipped                                              |              |      |       |              |                 |
| botocore           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| botocore           | infer-union                                       | True             | 4,600 passed, 96 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | released (from mega-12-19-2026-0325)              |                  | 1,350 passed, 12 skipped                                              |              |      |       |              |                 |
| uvicorn            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| uvicorn            | infer-union                                       | True             | 1,350 passed, 12 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| mcp                | released                                          |                  | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          |              |      |       |              |                 |
| mcp                | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mcp                | infer-union                                       | True             | 3 failed, 6,092 passed, 8 skipped, 1 xfailed                          |            0 |    0 |     0 |            0 |               0 |
| requests           | released (from mega-12-19-2026-0325)              |                  | 617 passed, 15 skipped, 1 xpassed                                     |              |      |       |              |                 |
| requests           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| requests           | infer-union                                       | True             | 617 passed, 15 skipped, 1 xpassed                                     |            0 |    0 |     0 |            0 |               0 |
| rich               | released (from mega-12-19-2026-1958)              |                  | 956 passed, 25 skipped                                                |              |      |       |              |                 |
| rich               | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| rich               | infer-union                                       | True             | 956 passed, 25 skipped                                                |            0 |    0 |     0 |            0 |               0 |
| urllib3            | released (from mega-12-19-2026-0325)              |                  | 2,418 passed, 288 skipped, 4 xfailed                                  |              |      |       |              |                 |
| urllib3            | fix-certain                                       | True             | as fix-likely's (implied)                                             |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-likely                                        | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-basedpyright                                | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-pyrefly                                     | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-trace                                       | True             | 1 error, 2,417 passed, 288 skipped, 4 xfailed                         |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-ty                                          | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-union                                       | False            | 2 error, 2,416 passed, 288 skipped, 4 xfailed                         |            2 |    0 |     0 |            0 |               0 |
| sqlmodel           | released (from mega-12-19-2026-1958)              |                  | 268 passed                                                            |              |      |       |              |                 |
| sqlmodel           | fix-certain                                       | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-likely                                        | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-basedpyright                                | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-pyrefly                                     | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-trace                                       | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-ty                                          | True             | as infer-basedpyright's (implied)                                     |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-union                                       | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| marshmallow        | released (from mega-12-19-2026-0325)              |                  | 1,188 passed                                                          |              |      |       |              |                 |
| marshmallow        | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| marshmallow        | infer-union                                       | True             | 1,188 passed                                                          |            0 |    0 |     0 |            0 |               0 |
| pdm                | released (from mega-12-19-2026-0325)              |                  | 1 failed, 1,471 passed, 1 skipped                                     |              |      |       |              |                 |
| pdm                | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pdm                | infer-union                                       | True             | 1 failed, 1,471 passed, 1 skipped                                     |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | released                                          |                  | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           |              |      |       |              |                 |
| strawberry-graphql | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| strawberry-graphql | infer-union                                       | True             | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           |            0 |    0 |     0 |            0 |               0 |
| pygments           | released (from mega-12-19-2026-0325)              |                  | 5,330 passed, 16 skipped                                              |              |      |       |              |                 |
| pygments           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pygments           | infer-union                                       | True             | 5,330 passed, 16 skipped                                              |            0 |    0 |     0 |            0 |               0 |
| streamlink         | released (from mega-12-19-2026-0325)              |                  | 9 error, 15 failed, 7,233 passed, 36 skipped                          |              |      |       |              |                 |
| streamlink         | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| streamlink         | infer-union                                       | True             | 9 error, 15 failed, 7,233 passed, 36 skipped                          |            0 |    0 |     0 |            0 |               0 |
| sphinx             | released (from mega-12-19-2026-1958)              |                  | 7 failed, 2,394 passed, 23 skipped                                    |              |      |       |              |                 |
| sphinx             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| sphinx             | infer-union                                       | True             | 7 failed, 2,394 passed, 23 skipped                                    |            0 |    0 |     0 |            0 |               0 |
| tox                | released (from mega-12-19-2026-0325)              |                  | 6 error, 17 failed, 8,525 passed, 31 skipped                          |              |      |       |              |                 |
| tox                | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| tox                | infer-union                                       | True             | 6 error, 17 failed, 8,525 passed, 31 skipped                          |            0 |    0 |     0 |            0 |               0 |
| trio               | released (from mega-12-19-2026-0325)              |                  | 871 passed, 23 skipped, 3 xfailed                                     |              |      |       |              |                 |
| trio               | fix-certain                                       | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-likely                                        | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-basedpyright                                | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-pyrefly                                     | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-trace                                       | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-ty                                          | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| trio               | infer-union                                       | True             | 1 failed, 870 passed, 23 skipped, 3 xfailed                           |            0 |    0 |     1 |            0 |               0 |
| langchain-core     | released                                          |                  | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              |              |      |       |              |                 |
| langchain-core     | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| langchain-core     | infer-union                                       | True             | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              |            0 |    0 |     0 |            0 |               0 |
| healthchecks       | released                                          |                  | 1,796 ran                                                             |              |      |       |              |                 |
| healthchecks       | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-union                                       | True             | 1,796 ran                                                             |            0 |    0 |     0 |              |                 |
| mealie             | released (from alt-12-19-2026-0937)               |                  | 3,974 passed, 18 skipped                                              |              |      |       |              |                 |
| mealie             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| mealie             | infer-union                                       | True             | 3,974 passed, 18 skipped                                              |            0 |    0 |     0 |              |                 |
| beets              | released (from alt-apps-extended-12-19-2026-1420) |                  | 3,006 passed, 131 skipped, 11 xfailed                                 |              |      |       |              |                 |
| beets              | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| beets              | infer-union                                       | True             | 3,006 passed, 131 skipped, 11 xfailed                                 |            0 |    0 |     0 |              |                 |
| babybuddy          | released                                          |                  | 450 ran                                                               |              |      |       |              |                 |
| babybuddy          | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| babybuddy          | infer-union                                       | True             | 450 ran                                                               |            0 |    0 |     0 |              |                 |
| inventree          | released                                          |                  |                                                                       |              |      |       |              |                 |
| inventree          | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| inventree          | infer-union                                       | True             |                                                                       |            0 |    0 |     0 |              |                 |
| yt-dlp             | released (from alt-apps-extended-12-19-2026-1034) |                  | 913 passed, 402 skipped                                               |              |      |       |              |                 |
| yt-dlp             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| yt-dlp             | infer-union                                       | True             | 913 passed, 402 skipped                                               |            0 |    0 |     0 |              |                 |
| pint               | released (from mega-12-19-2026-0325)              |                  | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       |              |      |       |              |                 |
| pint               | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| pint               | infer-union                                       | True             | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       |            0 |    0 |     0 |            0 |               0 |
| altair             | released (from mega-12-19-2026-0325)              |                  | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |              |      |       |              |                 |
| altair             | fix-certain                                       | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-likely                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-basedpyright                                | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-pyrefly                                     | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-trace                                       | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-ty                                          | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-union                                       | True             | 28 failed, 1,866 passed, 12 skipped, 7 xfailed, 3 xpassed             |            0 |    0 |     0 |            0 |               0 |
| seaborn            | released                                          |                  | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               |              |      |       |              |                 |
| seaborn            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| seaborn            | infer-union                                       | True             | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | released (from mega-12-19-2026-0325)              |                  | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        |              |      |       |              |                 |
| aiohttp            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| aiohttp            | infer-union                                       | True             | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        |            0 |    0 |     0 |            0 |               0 |
| websockets         | released (from mega-12-19-2026-0325)              |                  | 2,589 ran, 8 skipped                                                  |              |      |       |              |                 |
| websockets         | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| websockets         | infer-union                                       | True             | 2,589 ran, 8 skipped                                                  |            0 |    0 |     0 |              |                 |
| anyio              | released (from mega-12-19-2026-0325)              |                  | 3,824 passed, 19 skipped, 5 xfailed                                   |              |      |       |              |                 |
| anyio              | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| anyio              | infer-union                                       | True             | 3,824 passed, 19 skipped, 5 xfailed                                   |            0 |    0 |     0 |            0 |               0 |
| zarr               | released (from mega-12-19-2026-0325)              |                  | 8,422 passed, 1,205 skipped, 4 xfailed                                |              |      |       |              |                 |
| zarr               | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| zarr               | infer-union                                       | True             | 8,422 passed, 1,205 skipped, 4 xfailed                                |            0 |    0 |     0 |            0 |               0 |
| joblib             | released                                          |                  | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         |              |      |       |              |                 |
| joblib             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| joblib             | infer-union                                       | True             | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         |            0 |    0 |     0 |            0 |               0 |
| networkx           | released (from mega-12-19-2026-0325)              |                  | 10,083 passed, 62 skipped, 741 xfailed                                |              |      |       |              |                 |
| networkx           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| networkx           | infer-union                                       | True             | 10,083 passed, 62 skipped, 741 xfailed                                |            0 |    0 |     0 |            0 |               0 |
| nibabel            | released (from mega-12-19-2026-1958)              |                  | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      |              |      |       |              |                 |
| nibabel            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| nibabel            | infer-union                                       | True             | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      |            0 |    0 |     0 |            0 |               0 |
| narwhals           | released (from mega-12-19-2026-0325)              |                  | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   |              |      |       |              |                 |
| narwhals           | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| narwhals           | infer-union                                       | True             | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   |            0 |    0 |     0 |            0 |               0 |
| xarray             | released                                          |                  | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed |              |      |       |              |                 |
| xarray             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| xarray             | infer-union                                       | True             | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed |            0 |    0 |     0 |            0 |               0 |
| litestar           | released                                          |                  | 7 failed, 5,644 passed, 256 skipped, 13 xfailed, 30 xpassed           |              |      |       |              |                 |
| litestar           | fix-certain                                       | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-likely                                        | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-basedpyright                                | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-pyrefly                                     | True             | 6 failed, 5,645 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-trace                                       | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-ty                                          | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-union                                       | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| celery             | released (from mega-12-19-2026-0325)              |                  | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         |              |      |       |              |                 |
| celery             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| celery             | infer-union                                       | True             | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         |            0 |    0 |     0 |            0 |               0 |
| optuna             | released                                          |                  | 12 error, 263 failed, 4,207 passed, 43 skipped                        |              |      |       |              |                 |
| optuna             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| optuna             | infer-union                                       | True             | 12 error, 263 failed, 4,207 passed, 43 skipped                        |            0 |    0 |     0 |            0 |               0 |
| dask               | released                                          |                  | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        |              |      |       |              |                 |
| dask               | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| dask               | infer-union                                       | True             | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        |            0 |    0 |     0 |            0 |               0 |
| mypy               | released (from mega-12-19-2026-0325)              |                  | 14,464 passed, 366 skipped, 12 xfailed                                |              |      |       |              |                 |
| mypy               | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| mypy               | infer-union                                       | True             | 14,464 passed, 366 skipped, 12 xfailed                                |            0 |    0 |     0 |            0 |               0 |

Each package's own type checks: its errors as released, then those new and gone:

| corpus             | run                | errors | new | gone |                                                      change |
| ------------------ | ------------------ | -----: | --: | ---: | ----------------------------------------------------------: |
| sqlalchemy         | released           |      0 |     |      |                                                             |
| sqlalchemy         | fix-certain        |      1 |   1 |    0 |    184 files changed, 2319 insertions(+), 1770 deletions(-) |
| sqlalchemy         | fix-likely         |      1 |   1 |    0 |    195 files changed, 2826 insertions(+), 2220 deletions(-) |
| sqlalchemy         | fix-unsafe         |      1 |   1 |    0 |    206 files changed, 3510 insertions(+), 2866 deletions(-) |
| sqlalchemy         | infer-basedpyright |      4 |   4 |    0 |    210 files changed, 4241 insertions(+), 3552 deletions(-) |
| sqlalchemy         | infer-pyrefly      |      4 |   4 |    0 |    211 files changed, 4513 insertions(+), 3602 deletions(-) |
| sqlalchemy         | infer-trace        |      7 |   7 |    0 |    208 files changed, 3709 insertions(+), 3003 deletions(-) |
| sqlalchemy         | infer-ty           |      3 |   3 |    0 |    208 files changed, 4192 insertions(+), 3398 deletions(-) |
| sqlalchemy         | infer-union        |     11 |  11 |    0 |    214 files changed, 4877 insertions(+), 3875 deletions(-) |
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
| pandas             | fix-certain        |    261 |   3 |    1 | 1081 files changed, 19806 insertions(+), 16313 deletions(-) |
| pandas             | fix-likely         |    263 |   5 |    1 | 1204 files changed, 48161 insertions(+), 43697 deletions(-) |
| pandas             | fix-unsafe         |    270 |  12 |    1 | 1214 files changed, 51086 insertions(+), 46403 deletions(-) |
| pandas             | infer-basedpyright |    290 |  32 |    1 | 1220 files changed, 53480 insertions(+), 48562 deletions(-) |
| pandas             | infer-pyrefly      |    292 |  34 |    1 | 1223 files changed, 54447 insertions(+), 49164 deletions(-) |
| pandas             | infer-trace        |    270 |  12 |    1 | 1218 files changed, 52386 insertions(+), 47622 deletions(-) |
| pandas             | infer-ty           |    274 |  16 |    1 | 1222 files changed, 53402 insertions(+), 48416 deletions(-) |
| pandas             | infer-union        |    308 |  50 |    1 | 1228 files changed, 56213 insertions(+), 50774 deletions(-) |
| structlog          | released           |      8 |     |      |                                                             |
| structlog          | fix-certain        |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | fix-likely         |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | fix-unsafe         |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | infer-basedpyright |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-pyrefly      |      8 |   0 |    0 |       16 files changed, 161 insertions(+), 118 deletions(-) |
| structlog          | infer-trace        |      8 |   0 |    0 |       16 files changed, 140 insertions(+), 106 deletions(-) |
| structlog          | infer-ty           |      8 |   0 |    0 |       16 files changed, 151 insertions(+), 116 deletions(-) |
| structlog          | infer-union        |      8 |   0 |    0 |       16 files changed, 174 insertions(+), 130 deletions(-) |
| click              | released           |      0 |     |      |                                                             |
| click              | fix-certain        |      0 |   0 |    0 |       15 files changed, 380 insertions(+), 294 deletions(-) |
| click              | fix-likely         |      0 |   0 |    0 |       15 files changed, 380 insertions(+), 294 deletions(-) |
| click              | fix-unsafe         |      0 |   0 |    0 |       15 files changed, 380 insertions(+), 294 deletions(-) |
| click              | infer-basedpyright |      0 |   0 |    0 |       15 files changed, 445 insertions(+), 350 deletions(-) |
| click              | infer-pyrefly      |      0 |   0 |    0 |       15 files changed, 468 insertions(+), 365 deletions(-) |
| click              | infer-trace        |      0 |   0 |    0 |       15 files changed, 380 insertions(+), 294 deletions(-) |
| click              | infer-ty           |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-union        |      0 |   0 |    0 |       15 files changed, 473 insertions(+), 369 deletions(-) |
| hypercorn          | released           |     12 |     |      |                                                             |
| hypercorn          | fix-certain        |     12 |   0 |    0 |       25 files changed, 213 insertions(+), 146 deletions(-) |
| hypercorn          | fix-likely         |     12 |   0 |    0 |       25 files changed, 213 insertions(+), 146 deletions(-) |
| hypercorn          | fix-unsafe         |     12 |   0 |    0 |       25 files changed, 213 insertions(+), 146 deletions(-) |
| hypercorn          | infer-basedpyright |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-pyrefly      |     14 |   2 |    0 |       26 files changed, 269 insertions(+), 174 deletions(-) |
| hypercorn          | infer-trace        |     12 |   0 |    0 |       25 files changed, 213 insertions(+), 146 deletions(-) |
| hypercorn          | infer-ty           |     14 |   2 |    0 |       25 files changed, 253 insertions(+), 173 deletions(-) |
| hypercorn          | infer-union        |     14 |   2 |    0 |       26 files changed, 274 insertions(+), 178 deletions(-) |
| starlette          | released           |      0 |     |      |                                                             |
| starlette          | fix-certain        |      0 |   0 |    0 |       33 files changed, 460 insertions(+), 356 deletions(-) |
| starlette          | fix-likely         |      0 |   0 |    0 |       33 files changed, 460 insertions(+), 356 deletions(-) |
| starlette          | fix-unsafe         |      0 |   0 |    0 |       33 files changed, 460 insertions(+), 356 deletions(-) |
| starlette          | infer-basedpyright |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-pyrefly      |      0 |   0 |    0 |       33 files changed, 536 insertions(+), 413 deletions(-) |
| starlette          | infer-trace        |      0 |   0 |    0 |       33 files changed, 460 insertions(+), 356 deletions(-) |
| starlette          | infer-ty           |      0 |   0 |    0 |       33 files changed, 534 insertions(+), 415 deletions(-) |
| starlette          | infer-union        |      0 |   0 |    0 |       33 files changed, 571 insertions(+), 439 deletions(-) |
| werkzeug           | released           |      0 |     |      |                                                             |
| werkzeug           | fix-certain        |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | fix-likely         |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | fix-unsafe         |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | infer-basedpyright |      0 |   0 |    0 |       45 files changed, 824 insertions(+), 575 deletions(-) |
| werkzeug           | infer-pyrefly      |      0 |   0 |    0 |       45 files changed, 908 insertions(+), 595 deletions(-) |
| werkzeug           | infer-trace        |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | infer-ty           |      0 |   0 |    0 |       45 files changed, 851 insertions(+), 582 deletions(-) |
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
| uvicorn            | fix-certain        |      0 |   0 |    0 |       27 files changed, 313 insertions(+), 232 deletions(-) |
| uvicorn            | fix-likely         |      0 |   0 |    0 |       27 files changed, 313 insertions(+), 232 deletions(-) |
| uvicorn            | fix-unsafe         |      0 |   0 |    0 |       27 files changed, 313 insertions(+), 232 deletions(-) |
| uvicorn            | infer-basedpyright |      4 |   4 |    0 |       29 files changed, 405 insertions(+), 312 deletions(-) |
| uvicorn            | infer-pyrefly      |      0 |   0 |    0 |       29 files changed, 409 insertions(+), 305 deletions(-) |
| uvicorn            | infer-trace        |      0 |   0 |    0 |       27 files changed, 313 insertions(+), 232 deletions(-) |
| uvicorn            | infer-ty           |      0 |   0 |    0 |       29 files changed, 388 insertions(+), 299 deletions(-) |
| uvicorn            | infer-union        |      4 |   4 |    0 |       29 files changed, 420 insertions(+), 315 deletions(-) |
| mcp                | released           |      0 |     |      |                                                             |
| mcp                | fix-certain        |      0 |   0 |    0 |       80 files changed, 979 insertions(+), 697 deletions(-) |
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
| rich               | fix-likely         |      4 |   4 |    0 |      92 files changed, 1391 insertions(+), 981 deletions(-) |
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
| marshmallow        | infer-ty           |      0 |   0 |    0 |        9 files changed, 125 insertions(+), 104 deletions(-) |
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
| streamlink         | fix-certain        |     12 |  12 |    0 |     180 files changed, 1393 insertions(+), 738 deletions(-) |
| streamlink         | fix-likely         |     15 |  15 |    0 |     183 files changed, 1547 insertions(+), 866 deletions(-) |
| streamlink         | fix-unsafe         |     24 |  24 |    0 |    185 files changed, 2014 insertions(+), 1302 deletions(-) |
| streamlink         | infer-basedpyright |     25 |  25 |    0 |    197 files changed, 2328 insertions(+), 1586 deletions(-) |
| streamlink         | infer-pyrefly      |     24 |  24 |    0 |    187 files changed, 2295 insertions(+), 1461 deletions(-) |
| streamlink         | infer-trace        |     24 |  24 |    0 |    185 files changed, 2023 insertions(+), 1308 deletions(-) |
| streamlink         | infer-ty           |     24 |  24 |    0 |    186 files changed, 2247 insertions(+), 1437 deletions(-) |
| streamlink         | infer-union        |     25 |  25 |    0 |    197 files changed, 2475 insertions(+), 1612 deletions(-) |
| sphinx             | released           |      3 |     |      |                                                             |
| sphinx             | fix-certain        |      4 |   1 |    0 |    196 files changed, 3530 insertions(+), 2395 deletions(-) |
| sphinx             | fix-likely         |      4 |   1 |    0 |    198 files changed, 4117 insertions(+), 2880 deletions(-) |
| sphinx             | fix-unsafe         |      4 |   1 |    0 |    213 files changed, 4499 insertions(+), 3182 deletions(-) |
| sphinx             | infer-basedpyright |      4 |   1 |    0 |    216 files changed, 5241 insertions(+), 3851 deletions(-) |
| sphinx             | infer-pyrefly      |      5 |   2 |    0 |    217 files changed, 5471 insertions(+), 3906 deletions(-) |
| sphinx             | infer-trace        |      4 |   1 |    0 |    213 files changed, 4499 insertions(+), 3182 deletions(-) |
| sphinx             | infer-ty           |      4 |   1 |    0 |    217 files changed, 5354 insertions(+), 3873 deletions(-) |
| sphinx             | infer-union        |      4 |   1 |    0 |    217 files changed, 5520 insertions(+), 3950 deletions(-) |
| trio               | released           |      1 |     |      |                                                             |
| trio               | fix-certain        |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | fix-likely         |      1 |   0 |    0 |    108 files changed, 1518 insertions(+), 1001 deletions(-) |
| trio               | fix-unsafe         |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | infer-basedpyright |      1 |   0 |    0 |    115 files changed, 1879 insertions(+), 1301 deletions(-) |
| trio               | infer-pyrefly      |      1 |   0 |    0 |    115 files changed, 2115 insertions(+), 1346 deletions(-) |
| trio               | infer-trace        |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | infer-ty           |      1 |   0 |    0 |    115 files changed, 2004 insertions(+), 1282 deletions(-) |
| trio               | infer-union        |      1 |   0 |    0 |    116 files changed, 2148 insertions(+), 1374 deletions(-) |
| langchain-core     | released           |      0 |     |      |                                                             |
| langchain-core     | fix-certain        |      1 |   1 |    0 |    147 files changed, 1790 insertions(+), 1338 deletions(-) |
| langchain-core     | fix-likely         |      1 |   1 |    0 |    150 files changed, 1992 insertions(+), 1512 deletions(-) |
| langchain-core     | fix-unsafe         |      1 |   1 |    0 |    150 files changed, 2115 insertions(+), 1601 deletions(-) |
| langchain-core     | infer-basedpyright |      2 |   2 |    0 |    152 files changed, 2372 insertions(+), 1825 deletions(-) |
| langchain-core     | infer-pyrefly      |      7 |   7 |    0 |    152 files changed, 2475 insertions(+), 1847 deletions(-) |
| langchain-core     | infer-trace        |      1 |   1 |    0 |    150 files changed, 2115 insertions(+), 1601 deletions(-) |
| langchain-core     | infer-ty           |      1 |   1 |    0 |    151 files changed, 2383 insertions(+), 1806 deletions(-) |
| langchain-core     | infer-union        |      7 |   7 |    0 |    152 files changed, 2515 insertions(+), 1874 deletions(-) |
| healthchecks       | released           |      1 |     |      |                                                             |
| healthchecks       | fix-certain        |      2 |   1 |    0 |    251 files changed, 1865 insertions(+), 1370 deletions(-) |
| healthchecks       | fix-likely         |      4 |   3 |    0 |    274 files changed, 2402 insertions(+), 1879 deletions(-) |
| healthchecks       | fix-unsafe         |      7 |   6 |    0 |    511 files changed, 4368 insertions(+), 3453 deletions(-) |
| healthchecks       | infer-basedpyright |     10 |   9 |    0 |    514 files changed, 4749 insertions(+), 3729 deletions(-) |
| healthchecks       | infer-pyrefly      |     10 |   9 |    0 |    515 files changed, 4820 insertions(+), 3771 deletions(-) |
| healthchecks       | infer-ty           |      8 |   7 |    0 |    514 files changed, 4807 insertions(+), 3749 deletions(-) |
| healthchecks       | infer-union        |     10 |   9 |    0 |    515 files changed, 4877 insertions(+), 3798 deletions(-) |
| mealie             | released           |      0 |     |      |                                                             |
| mealie             | fix-certain        |      0 |   0 |    0 |    277 files changed, 2208 insertions(+), 1288 deletions(-) |
| mealie             | fix-likely         |      8 |   8 |    0 |    313 files changed, 2816 insertions(+), 1793 deletions(-) |
| mealie             | fix-unsafe         |      9 |   9 |    0 |    317 files changed, 3040 insertions(+), 1945 deletions(-) |
| mealie             | infer-basedpyright |     16 |  16 |    0 |    326 files changed, 3732 insertions(+), 2418 deletions(-) |
| mealie             | infer-pyrefly      |     17 |  17 |    0 |    325 files changed, 3856 insertions(+), 2452 deletions(-) |
| mealie             | infer-trace        |      9 |   9 |    0 |    319 files changed, 3048 insertions(+), 1948 deletions(-) |
| mealie             | infer-ty           |     10 |  10 |    0 |    325 files changed, 3647 insertions(+), 2344 deletions(-) |
| mealie             | infer-union        |     17 |  17 |    0 |    327 files changed, 3906 insertions(+), 2486 deletions(-) |
| beets              | released           |      0 |     |      |                                                             |
| beets              | fix-certain        |      0 |   0 |    0 |       59 files changed, 843 insertions(+), 534 deletions(-) |
| beets              | fix-likely         |      7 |   7 |    0 |       60 files changed, 992 insertions(+), 654 deletions(-) |
| beets              | fix-unsafe         |     18 |  18 |    0 |      60 files changed, 1101 insertions(+), 736 deletions(-) |
| beets              | infer-basedpyright |     12 |  12 |    0 |      60 files changed, 1322 insertions(+), 924 deletions(-) |
| beets              | infer-pyrefly      |      8 |   8 |    0 |      61 files changed, 1379 insertions(+), 935 deletions(-) |
| beets              | infer-trace        |     18 |  18 |    0 |      60 files changed, 1102 insertions(+), 737 deletions(-) |
| beets              | infer-ty           |     12 |  12 |    0 |      60 files changed, 1344 insertions(+), 928 deletions(-) |
| beets              | infer-union        |      8 |   8 |    0 |      61 files changed, 1411 insertions(+), 962 deletions(-) |
| pint               | released           |    659 |     |      |                                                             |
| pint               | fix-certain        |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-likely         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-unsafe         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | infer-basedpyright |    661 |   2 |    0 |      81 files changed, 1324 insertions(+), 983 deletions(-) |
| pint               | infer-pyrefly      |    660 |   1 |    0 |     81 files changed, 1468 insertions(+), 1042 deletions(-) |
| pint               | infer-trace        |    662 |   3 |    0 |      78 files changed, 1038 insertions(+), 764 deletions(-) |
| pint               | infer-ty           |    660 |   2 |    1 |      79 files changed, 1204 insertions(+), 899 deletions(-) |
| pint               | infer-union        |    664 |   6 |    1 |     81 files changed, 1534 insertions(+), 1077 deletions(-) |
| altair             | released           |      1 |     |      |                                                             |
| altair             | fix-certain        |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | fix-likely         |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | fix-unsafe         |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | infer-basedpyright |      5 |   4 |    0 |       40 files changed, 578 insertions(+), 454 deletions(-) |
| altair             | infer-pyrefly      |      4 |   3 |    0 |       40 files changed, 599 insertions(+), 458 deletions(-) |
| altair             | infer-trace        |      2 |   1 |    0 |       40 files changed, 489 insertions(+), 388 deletions(-) |
| altair             | infer-ty           |      4 |   3 |    0 |       40 files changed, 561 insertions(+), 440 deletions(-) |
| altair             | infer-union        |      6 |   5 |    0 |       40 files changed, 620 insertions(+), 474 deletions(-) |
| seaborn            | released           |     39 |     |      |                                                             |
| seaborn            | fix-certain        |     39 |   0 |    0 |       46 files changed, 869 insertions(+), 658 deletions(-) |
| seaborn            | fix-likely         |     39 |   0 |    0 |       46 files changed, 869 insertions(+), 658 deletions(-) |
| seaborn            | fix-unsafe         |     39 |   0 |    0 |      48 files changed, 1196 insertions(+), 940 deletions(-) |
| seaborn            | infer-basedpyright |     39 |   0 |    0 |      48 files changed, 1196 insertions(+), 940 deletions(-) |
| seaborn            | infer-pyrefly      |     39 |   0 |    0 |      48 files changed, 1212 insertions(+), 931 deletions(-) |
| seaborn            | infer-trace        |     39 |   0 |    0 |      47 files changed, 1088 insertions(+), 836 deletions(-) |
| seaborn            | infer-ty           |     39 |   0 |    0 |      47 files changed, 1113 insertions(+), 873 deletions(-) |
| seaborn            | infer-union        |     39 |   0 |    0 |     48 files changed, 1372 insertions(+), 1056 deletions(-) |
| websockets         | released           |      0 |     |      |                                                             |
| websockets         | fix-certain        |      0 |   0 |    0 |       39 files changed, 380 insertions(+), 250 deletions(-) |
| websockets         | fix-likely         |      1 |   1 |    0 |       39 files changed, 482 insertions(+), 325 deletions(-) |
| websockets         | fix-unsafe         |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-basedpyright |      4 |   4 |    0 |       40 files changed, 641 insertions(+), 467 deletions(-) |
| websockets         | infer-pyrefly      |      1 |   1 |    0 |       40 files changed, 641 insertions(+), 459 deletions(-) |
| websockets         | infer-trace        |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-ty           |      1 |   1 |    0 |       40 files changed, 651 insertions(+), 464 deletions(-) |
| websockets         | infer-union        |      2 |   2 |    0 |       40 files changed, 670 insertions(+), 482 deletions(-) |
| networkx           | released           |      0 |     |      |                                                             |
| networkx           | fix-certain        |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | fix-likely         |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | fix-unsafe         |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | infer-basedpyright |      0 |   0 |    0 |    476 files changed, 8099 insertions(+), 6711 deletions(-) |
| networkx           | infer-pyrefly      |      0 |   0 |    0 |    472 files changed, 7604 insertions(+), 6307 deletions(-) |
| networkx           | infer-trace        |      0 |   0 |    0 |    476 files changed, 7294 insertions(+), 6022 deletions(-) |
| networkx           | infer-ty           |      0 |   0 |    0 |    466 files changed, 7306 insertions(+), 6132 deletions(-) |
| networkx           | infer-union        |      0 |   0 |    0 |    488 files changed, 9067 insertions(+), 7222 deletions(-) |
| nibabel            | released           |     12 |     |      |                                                             |
| nibabel            | fix-certain        |     12 |   0 |    0 |    184 files changed, 2097 insertions(+), 1396 deletions(-) |
| nibabel            | fix-likely         |     13 |   1 |    0 |    196 files changed, 3000 insertions(+), 2205 deletions(-) |
| nibabel            | fix-unsafe         |     13 |   1 |    0 |    200 files changed, 3664 insertions(+), 2802 deletions(-) |
| nibabel            | infer-basedpyright |     15 |   3 |    0 |    203 files changed, 4319 insertions(+), 3333 deletions(-) |
| nibabel            | infer-pyrefly      |     16 |   4 |    0 |    204 files changed, 4846 insertions(+), 3652 deletions(-) |
| nibabel            | infer-trace        |     14 |   2 |    0 |    200 files changed, 3760 insertions(+), 2868 deletions(-) |
| nibabel            | infer-ty           |     14 |   2 |    0 |    201 files changed, 4269 insertions(+), 3279 deletions(-) |
| nibabel            | infer-union        |     18 |   6 |    0 |    205 files changed, 5103 insertions(+), 3851 deletions(-) |
| narwhals           | released           |     19 |     |      |                                                             |
| narwhals           | fix-certain        |     20 |   1 |    0 |     100 files changed, 1159 insertions(+), 946 deletions(-) |
| narwhals           | fix-likely         |     20 |   1 |    0 |    100 files changed, 1244 insertions(+), 1022 deletions(-) |
| narwhals           | fix-unsafe         |     21 |   2 |    0 |    101 files changed, 1305 insertions(+), 1063 deletions(-) |
| narwhals           | infer-basedpyright |     22 |   3 |    0 |    101 files changed, 1895 insertions(+), 1556 deletions(-) |
| narwhals           | infer-pyrefly      |     34 |  15 |    0 |    102 files changed, 1871 insertions(+), 1490 deletions(-) |
| narwhals           | infer-trace        |     21 |   2 |    0 |    101 files changed, 1305 insertions(+), 1063 deletions(-) |
| narwhals           | infer-ty           |     26 |   7 |    0 |    102 files changed, 1815 insertions(+), 1461 deletions(-) |
| narwhals           | infer-union        |     31 |  12 |    0 |    102 files changed, 2011 insertions(+), 1612 deletions(-) |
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
| optuna             | fix-certain        |     52 |   0 |    0 |    141 files changed, 1692 insertions(+), 1165 deletions(-) |
| optuna             | fix-likely         |     52 |   0 |    0 |    144 files changed, 1931 insertions(+), 1365 deletions(-) |
| optuna             | fix-unsafe         |     53 |   1 |    0 |    145 files changed, 2161 insertions(+), 1565 deletions(-) |
| optuna             | infer-basedpyright |     53 |   1 |    0 |    164 files changed, 2550 insertions(+), 1884 deletions(-) |
| optuna             | infer-pyrefly      |     57 |   5 |    0 |    164 files changed, 2718 insertions(+), 1989 deletions(-) |
| optuna             | infer-trace        |     53 |   1 |    0 |    145 files changed, 2161 insertions(+), 1565 deletions(-) |
| optuna             | infer-ty           |     55 |   3 |    0 |    162 files changed, 2554 insertions(+), 1879 deletions(-) |
| optuna             | infer-union        |     57 |   5 |    0 |    164 files changed, 2783 insertions(+), 2030 deletions(-) |
| mypy               | released           |      0 |     |      |                                                             |
| mypy               | fix-certain        |      0 |   0 |    0 |    161 files changed, 6048 insertions(+), 3692 deletions(-) |
| mypy               | fix-likely         |     14 |  14 |    0 |    167 files changed, 7410 insertions(+), 4901 deletions(-) |
| mypy               | fix-unsafe         |     14 |  14 |    0 |    168 files changed, 7812 insertions(+), 5198 deletions(-) |
| mypy               | infer-basedpyright |     16 |  16 |    0 |    170 files changed, 9543 insertions(+), 6745 deletions(-) |
| mypy               | infer-pyrefly      |     16 |  16 |    0 |   170 files changed, 10084 insertions(+), 6900 deletions(-) |
| mypy               | infer-trace        |     14 |  14 |    0 |    168 files changed, 7812 insertions(+), 5198 deletions(-) |
| mypy               | infer-ty           |     18 |  18 |    0 |    170 files changed, 9853 insertions(+), 6918 deletions(-) |
| mypy               | infer-union        |     19 |  19 |    0 |   170 files changed, 10175 insertions(+), 6960 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus                | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| --------------------- | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| standard library      | check                    |    63.1 |         2.1 |  0.0 |    0.34 |          2 |     3.47 | False |
| standard library      | fix-certain              |   143.5 |       404.1 |  2.8 |    3.28 |          3 |     4.17 | False |
| standard library      | fix-likely               |   234.7 |       544.0 |  2.3 |    4.21 |          3 |     5.37 | False |
| standard library      | fix-unsafe               |   222.0 |       518.7 |  2.3 |    4.19 |          3 |     5.35 | False |
| standard library      | infer-basedpyright       |   234.1 |       586.8 |  2.5 |    4.22 |          2 |      7.0 | False |
| standard library      | infer-ty                 |   259.0 |       725.8 |  2.8 |    9.43 |          1 |     1.75 | False |
| standard library      | infer-pyrefly            |   257.9 |       604.4 |  2.3 |    4.48 |          2 |      5.2 | False |
| standard library      | census                   |    94.0 |       188.8 |  2.0 |    2.76 |          2 |     3.47 | False |
| standard library      | coverage                 |    12.6 |        44.3 |  3.5 |    1.48 |          4 |     1.85 | False |
| standard library      | timing                   |   222.5 |       305.3 |  1.4 |     2.7 |          2 |      3.4 | False |
| django                | check                    |     0.6 |         0.4 |  0.7 |    0.07 |          3 |     1.29 | False |
| django                | fix-certain              |    28.9 |        73.7 |  2.6 |    1.19 |          3 |     1.47 | False |
| django                | fix-likely               |    29.3 |        78.9 |  2.7 |    1.37 |          3 |     1.72 | False |
| django                | fix-unsafe               |    72.9 |        96.9 |  1.3 |    1.37 |          2 |     1.81 | False |
| django                | infer-basedpyright       |    83.8 |       116.9 |  1.4 |     1.4 |          1 |     2.28 | False |
| django                | infer-ty                 |    75.2 |       110.5 |  1.5 |     1.4 |          1 |     1.64 | False |
| django                | infer-pyrefly            |    82.4 |       122.7 |  1.5 |    1.47 |          1 |     1.78 | False |
| django                | census                   |    14.2 |        28.7 |  2.0 |    1.03 |          3 |     1.29 | False |
| django                | coverage                 |     2.4 |         6.4 |  2.7 |    0.36 |          3 |     0.45 | False |
| django                | timing                   |    57.5 |        54.1 |  0.9 |    1.03 |          2 |     1.29 | False |
| django                | traced                   |   100.7 |       604.5 |  6.0 |    7.32 |          8 |     9.25 | False |
| django                | tests-released           |    60.7 |       428.7 |  7.1 |    4.32 |          8 |     5.12 | False |
| django                | tests-fix-certain        |     0.2 |         0.2 |  1.0 |    0.04 |          8 |     6.36 | False |
| django                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.36 | False |
| django                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.36 | False |
| django                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.36 | False |
| django                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.36 | False |
| django                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.04 |          8 |     6.36 | False |
| django                | tests-infer-trace        |     0.2 |         0.2 |  1.0 |    0.04 |          8 |     6.36 | False |
| django                | infer-union              |   141.0 |       429.8 |  3.0 |    5.15 |          1 |     2.18 | False |
| django                | tests-infer-union        |    53.2 |       455.5 |  8.6 |    5.81 |         10 |     7.95 | False |
| django                | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| sqlalchemy            | check                    |    12.4 |        26.1 |  2.1 |    0.88 |          2 |      1.1 | False |
| sqlalchemy            | fix-certain              |    56.1 |        79.7 |  1.4 |    0.98 |          2 |     1.22 | False |
| sqlalchemy            | fix-likely               |    60.4 |       105.9 |  1.8 |    1.21 |          2 |     1.52 | False |
| sqlalchemy            | fix-unsafe               |    70.5 |        99.3 |  1.4 |     1.2 |          2 |      1.5 | False |
| sqlalchemy            | infer-basedpyright       |    59.8 |       114.6 |  1.9 |    1.25 |          2 |     1.62 | False |
| sqlalchemy            | infer-ty                 |    61.4 |       113.7 |  1.9 |    1.25 |          2 |     1.56 | False |
| sqlalchemy            | infer-pyrefly            |    51.6 |       106.6 |  2.1 |    1.29 |          1 |     0.78 | False |
| sqlalchemy            | census                   |    11.4 |         3.3 |  0.3 |     0.1 |          2 |      1.1 | False |
| sqlalchemy            | coverage                 |     3.0 |         7.8 |  2.6 |    0.41 |          3 |     0.51 | False |
| sqlalchemy            | timing                   |    35.2 |        47.2 |  1.3 |    0.89 |          2 |      1.1 | False |
| sqlalchemy            | traced                   |   158.6 |       965.0 |  6.1 |    5.14 |          8 |     6.45 | False |
| sqlalchemy            | tests-released           |   117.7 |       860.8 |  7.3 |    4.55 |          8 |     5.98 | False |
| sqlalchemy            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.62 | False |
| sqlalchemy            | infer-union              |   125.0 |       343.4 |  2.7 |    5.18 |          1 |     1.88 | False |
| sqlalchemy            | tests-infer-union        |   108.4 |      1004.3 |  9.3 |     5.8 |          8 |     7.62 | False |
| sqlalchemy            | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| sqlalchemy            | types-released           |     7.0 |         6.0 |  0.9 |    0.34 |          1 |     0.42 | False |
| sqlalchemy            | types-fix-certain        |     7.4 |         6.6 |  0.9 |    0.33 |          1 |     0.41 | False |
| sqlalchemy            | types-fix-likely         |     5.8 |         5.5 |  0.9 |    0.31 |          1 |     0.39 | False |
| sqlalchemy            | types-fix-unsafe         |     7.0 |         6.2 |  0.9 |    0.31 |          1 |     0.39 | False |
| sqlalchemy            | types-infer-basedpyright |     8.2 |         7.2 |  0.9 |    0.33 |          1 |     0.39 | False |
| sqlalchemy            | types-infer-ty           |     7.9 |         7.0 |  0.9 |    0.31 |          1 |      0.4 | False |
| sqlalchemy            | types-infer-pyrefly      |     8.1 |         7.1 |  0.9 |     0.3 |          1 |     0.42 | False |
| sqlalchemy            | types-infer-trace        |     8.1 |         7.4 |  0.9 |    0.33 |          1 |      0.4 | False |
| sqlalchemy            | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| pydantic              | check                    |     3.0 |         5.8 |  1.9 |    0.32 |          2 |      0.4 | False |
| pydantic              | fix-certain              |     6.4 |        16.1 |  2.5 |    0.44 |          3 |     0.54 | False |
| pydantic              | fix-likely               |     8.0 |        17.9 |  2.2 |    0.49 |          3 |     0.61 | False |
| pydantic              | fix-unsafe               |     8.6 |        17.8 |  2.1 |    0.46 |          2 |     0.72 | False |
| pydantic              | infer-basedpyright       |    11.0 |        21.0 |  1.9 |    0.52 |          1 |     0.32 | False |
| pydantic              | infer-ty                 |    10.4 |        20.5 |  2.0 |    0.46 |          1 |     0.29 | False |
| pydantic              | infer-pyrefly            |    10.4 |        21.6 |  2.1 |    0.62 |          1 |     0.32 | False |
| pydantic              | census                   |     0.8 |         0.7 |  0.9 |    0.05 |          2 |      0.4 | False |
| pydantic              | coverage                 |     1.2 |         2.4 |  2.0 |    0.23 |          2 |     0.29 | False |
| pydantic              | timing                   |     6.4 |         9.0 |  1.4 |    0.32 |          2 |      0.4 | False |
| pydantic              | traced                   |   137.4 |        75.5 |  0.5 |    0.57 |          1 |     0.69 | False |
| pydantic              | tests-released           |    93.4 |        45.8 |  0.5 |    0.36 |          1 |     0.45 | False |
| pydantic              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.45 | False |
| pydantic              | infer-union              |    15.7 |        24.9 |  1.6 |    0.47 |          1 |     0.29 | False |
| pydantic              | tests-infer-union        |    74.4 |        43.8 |  0.6 |    0.33 |          1 |      0.4 | False |
| pydantic              | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| pydantic              | types-released           |    11.5 |        15.5 |  1.3 |    0.55 |          2 |     0.66 | False |
| pydantic              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.69 | False |
| pydantic              | types-fix-likely         |     0.4 |         0.3 |  0.7 |    0.04 |          2 |     0.69 | False |
| pydantic              | types-fix-unsafe         |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     0.69 | False |
| pydantic              | types-infer-basedpyright |    13.0 |        17.9 |  1.4 |    0.56 |          2 |     0.67 | False |
| pydantic              | types-infer-ty           |    11.8 |        16.8 |  1.4 |    0.55 |          2 |     0.67 | False |
| pydantic              | types-infer-pyrefly      |    12.2 |        17.0 |  1.4 |    0.56 |          2 |     0.69 | False |
| pydantic              | types-infer-trace        |    11.6 |        16.3 |  1.4 |    0.53 |          2 |      0.7 | False |
| pydantic              | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| pandas                | check                    |    76.6 |       233.7 |  3.1 |    3.06 |          3 |     3.82 | False |
| pandas                | fix-certain              |   153.7 |       479.0 |  3.1 |    3.23 |          4 |     4.07 | False |
| pandas                | fix-likely               |   302.3 |       874.1 |  2.9 |    4.23 |          4 |     5.27 | False |
| pandas                | fix-unsafe               |   314.4 |       880.1 |  2.8 |    4.24 |          3 |     5.27 | False |
| pandas                | infer-basedpyright       |   675.5 |      1657.4 |  2.5 |   10.73 |          3 |    13.04 | False |
| pandas                | infer-ty                 |   378.7 |      1222.3 |  3.2 |    8.21 |          3 |    10.09 | False |
| pandas                | infer-pyrefly            |   344.1 |      1037.1 |  3.0 |    9.41 |          3 |    11.75 | False |
| pandas                | census                   |    34.2 |        15.1 |  0.4 |    0.39 |          3 |     3.82 | False |
| pandas                | coverage                 |     5.8 |        20.3 |  3.5 |    0.86 |          4 |     1.07 | False |
| pandas                | timing                   |   402.7 |       431.5 |  1.1 |    3.07 |          2 |     3.81 | False |
| pandas                | traced                   |   356.2 |      1697.5 |  4.8 |   15.33 |          6 |    19.74 | False |
| pandas                | tests-released           |   118.7 |       826.9 |  7.0 |   14.62 |          9 |     18.4 | False |
| pandas                | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    15.16 | False |
| pandas                | infer-union              |   614.6 |      1905.3 |  3.1 |   10.04 |          4 |    12.64 | False |
| pandas                | tests-infer-union        |   136.6 |       729.5 |  5.3 |   14.24 |          7 |    18.33 | False |
| pandas                | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |     0.11 | False |
| pandas                | types-released           |    74.5 |        95.5 |  1.3 |    2.16 |          2 |     2.75 | False |
| pandas                | types-fix-certain        |    75.5 |       112.7 |  1.5 |    2.33 |          2 |     2.95 | False |
| pandas                | types-fix-likely         |    54.0 |        89.5 |  1.7 |    2.26 |          2 |     2.85 | False |
| pandas                | types-fix-unsafe         |    71.5 |       105.9 |  1.5 |    2.24 |          2 |     3.04 | False |
| pandas                | types-infer-basedpyright |    93.5 |       111.5 |  1.2 |    2.24 |          2 |     2.95 | False |
| pandas                | types-infer-ty           |    70.9 |       104.1 |  1.5 |    2.27 |          2 |     2.85 | False |
| pandas                | types-infer-pyrefly      |    77.4 |       103.5 |  1.3 |    2.29 |          2 |     2.67 | False |
| pandas                | types-infer-trace        |    53.3 |        80.9 |  1.5 |    2.31 |          2 |     2.75 | False |
| pandas                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| twisted               | check                    |    10.0 |        25.8 |  2.6 |    0.78 |          3 |     0.95 | False |
| twisted               | fix-certain              |    17.2 |        49.6 |  2.9 |     0.9 |          3 |     1.15 | False |
| twisted               | fix-likely               |    24.0 |        67.2 |  2.8 |    1.08 |          3 |     1.34 | False |
| twisted               | fix-unsafe               |    22.6 |        64.5 |  2.9 |    1.06 |          3 |     1.32 | False |
| twisted               | infer-basedpyright       |    43.3 |        88.4 |  2.0 |    1.14 |          1 |     0.71 | False |
| twisted               | infer-ty                 |    48.5 |        86.0 |  1.8 |    1.13 |          1 |      0.7 | False |
| twisted               | infer-pyrefly            |    25.0 |        73.1 |  2.9 |    1.13 |          1 |     0.47 | False |
| twisted               | census                   |     5.0 |         4.6 |  0.9 |    0.13 |          3 |     0.95 | False |
| twisted               | coverage                 |     2.6 |         6.7 |  2.6 |    0.39 |          3 |     0.49 | False |
| twisted               | timing                   |    39.1 |        48.2 |  1.2 |    0.77 |          2 |     0.94 | False |
| pip                   | check                    |     9.1 |        18.9 |  2.1 |    0.65 |          3 |     0.81 | False |
| pip                   | fix-certain              |    12.0 |        32.5 |  2.7 |    0.75 |          3 |     0.92 | False |
| pip                   | fix-likely               |    19.8 |        52.9 |  2.7 |    0.87 |          3 |     1.09 | False |
| pip                   | fix-unsafe               |    16.8 |        39.2 |  2.3 |    0.87 |          3 |     1.07 | False |
| pip                   | infer-basedpyright       |    44.2 |        80.1 |  1.8 |    0.91 |          1 |     0.57 | False |
| pip                   | infer-ty                 |    25.8 |        59.4 |  2.3 |    0.89 |          1 |     0.56 | False |
| pip                   | infer-pyrefly            |    26.9 |        63.3 |  2.4 |    0.88 |          1 |     0.55 | False |
| pip                   | census                   |     2.6 |         2.4 |  0.9 |    0.11 |          3 |     0.81 | False |
| pip                   | coverage                 |     1.4 |         3.4 |  2.4 |    0.35 |          3 |     0.44 | False |
| pip                   | timing                   |    16.2 |        23.6 |  1.5 |    0.64 |          2 |     0.79 | False |
| handson-ml3           | check                    |     2.1 |         5.5 |  2.6 |    0.49 |          3 |     0.67 | False |
| handson-ml3           | fix-certain              |     5.8 |        20.0 |  3.4 |    0.93 |          4 |     1.11 | False |
| handson-ml3           | fix-likely               |     8.4 |        25.3 |  3.0 |    0.94 |          4 |     1.16 | False |
| handson-ml3           | fix-unsafe               |    10.4 |        19.5 |  1.9 |    0.84 |          4 |     1.09 | False |
| handson-ml3           | infer-basedpyright       |     7.0 |        21.8 |  3.1 |    0.85 |          2 |     0.62 | False |
| handson-ml3           | infer-ty                 |     7.4 |        23.5 |  3.2 |    0.85 |          1 |     0.34 | False |
| handson-ml3           | infer-pyrefly            |     7.6 |        23.5 |  3.1 |    0.87 |          2 |     0.54 | False |
| handson-ml3           | census                   |     0.6 |         0.5 |  0.8 |    0.08 |          3 |     0.67 | False |
| handson-ml3           | coverage                 |     1.4 |         3.0 |  2.1 |     0.5 |          2 |     0.62 | False |
| handson-ml3           | timing                   |     5.4 |         8.1 |  1.5 |    0.47 |          2 |     0.59 | False |
| machine-learning-book | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          3 |     1.59 | False |
| machine-learning-book | fix-certain              |    29.0 |        95.7 |  3.3 |    1.82 |          4 |     2.36 | False |
| machine-learning-book | fix-likely               |    58.2 |       173.1 |  3.0 |    2.06 |          3 |     2.25 | False |
| machine-learning-book | fix-unsafe               |    31.2 |        99.4 |  3.2 |    1.76 |          3 |     2.24 | False |
| machine-learning-book | infer-basedpyright       |    53.2 |       169.7 |  3.2 |    1.81 |          3 |     3.14 | False |
| machine-learning-book | infer-ty                 |    44.5 |       124.3 |  2.8 |     1.9 |          2 |     1.56 | False |
| machine-learning-book | infer-pyrefly            |    56.8 |       170.8 |  3.0 |    1.91 |          4 |     2.42 | False |
| machine-learning-book | census                   |    13.1 |        29.2 |  2.2 |    1.46 |          3 |     1.59 | False |
| machine-learning-book | coverage                 |     6.0 |        10.8 |  1.8 |    1.13 |          4 |     1.32 | False |
| machine-learning-book | timing                   |    48.9 |        46.7 |  1.0 |     1.5 |          2 |     1.57 | False |
| structlog             | check                    |     0.8 |         0.9 |  1.1 |    0.18 |          2 |     0.22 | False |
| structlog             | fix-certain              |     2.6 |         4.2 |  1.6 |    0.27 |          2 |     0.32 | False |
| structlog             | fix-likely               |     1.8 |         3.2 |  1.8 |    0.27 |          2 |     0.34 | False |
| structlog             | fix-unsafe               |     2.8 |         3.6 |  1.3 |    0.27 |          1 |     0.26 | False |
| structlog             | infer-basedpyright       |     3.4 |         4.4 |  1.3 |    0.24 |          1 |      0.3 | False |
| structlog             | infer-ty                 |     4.0 |         4.4 |  1.1 |    0.23 |          1 |     0.34 | False |
| structlog             | infer-pyrefly            |     2.8 |         3.8 |  1.4 |    0.27 |          1 |     0.34 | False |
| structlog             | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.22 | False |
| structlog             | coverage                 |     0.8 |         0.8 |  1.0 |    0.16 |          1 |      0.2 | False |
| structlog             | timing                   |     2.0 |         1.9 |  0.9 |    0.18 |          1 |     0.22 | False |
| structlog             | traced                   |     5.4 |         6.0 |  1.1 |    0.27 |          1 |     0.31 | False |
| structlog             | tests-released           |     2.4 |         2.0 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog             | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-trace        |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | infer-union              |     9.2 |         5.2 |  0.6 |    0.22 |          1 |     0.27 | False |
| structlog             | tests-infer-union        |     3.8 |         2.3 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog             | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| structlog             | types-released           |     0.8 |         0.5 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog             | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | types-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | types-infer-basedpyright |     1.0 |         0.5 |  0.5 |    0.08 |          1 |      0.1 | False |
| structlog             | types-infer-ty           |     0.6 |         0.4 |  0.7 |    0.08 |          1 |     0.11 | False |
| structlog             | types-infer-pyrefly      |     1.0 |         0.4 |  0.4 |    0.08 |          1 |      0.1 | False |
| structlog             | types-infer-trace        |     0.6 |         0.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog             | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| attrs                 | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| attrs                 | fix-certain              |     2.8 |         4.0 |  1.4 |     0.3 |          2 |     0.34 | False |
| attrs                 | fix-likely               |     2.2 |         3.0 |  1.4 |    0.29 |          2 |     0.36 | False |
| attrs                 | fix-unsafe               |     3.3 |         3.3 |  1.0 |     0.3 |          1 |     0.34 | False |
| attrs                 | infer-basedpyright       |     5.2 |         4.2 |  0.8 |    0.22 |          1 |     0.17 | False |
| attrs                 | infer-ty                 |     3.7 |         3.6 |  1.0 |    0.28 |          1 |     0.29 | False |
| attrs                 | infer-pyrefly            |     3.9 |         3.7 |  0.9 |    0.29 |          1 |     0.36 | False |
| attrs                 | census                   |     1.6 |         1.2 |  0.7 |    0.17 |          1 |     0.21 | False |
| attrs                 | coverage                 |     0.8 |         0.7 |  0.9 |    0.16 |          1 |      0.2 | False |
| attrs                 | timing                   |     1.8 |         1.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| attrs                 | traced                   |     9.0 |        25.1 |  2.8 |    0.76 |          5 |     0.95 | False |
| attrs                 | tests-released           |     3.0 |        14.7 |  4.9 |     0.6 |          6 |     0.75 | False |
| attrs                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     0.75 | False |
| attrs                 | infer-union              |     3.7 |         4.3 |  1.2 |    0.22 |          1 |     0.16 | False |
| attrs                 | tests-infer-union        |     6.2 |        18.4 |  3.0 |     0.6 |          5 |     0.72 | False |
| attrs                 | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| click                 | check                    |     0.4 |         0.1 |  0.2 |    0.03 |          2 |     0.24 | False |
| click                 | fix-certain              |     1.6 |         3.4 |  2.1 |    0.32 |          2 |      0.4 | False |
| click                 | fix-likely               |     3.0 |         5.0 |  1.7 |    0.31 |          2 |      0.4 | False |
| click                 | fix-unsafe               |     3.6 |         5.4 |  1.5 |    0.31 |          2 |     0.41 | False |
| click                 | infer-basedpyright       |     3.4 |         5.7 |  1.7 |    0.25 |          1 |     0.37 | False |
| click                 | infer-ty                 |     3.6 |         5.7 |  1.6 |    0.33 |          1 |     0.19 | False |
| click                 | infer-pyrefly            |     6.3 |         5.8 |  0.9 |     0.3 |          1 |     0.37 | False |
| click                 | census                   |     1.4 |         1.7 |  1.2 |     0.2 |          2 |     0.24 | False |
| click                 | coverage                 |     0.8 |         1.0 |  1.2 |    0.18 |          2 |     0.21 | False |
| click                 | timing                   |     2.4 |         2.8 |  1.2 |     0.2 |          2 |     0.24 | False |
| click                 | traced                   |    12.5 |        12.6 |  1.0 |    0.31 |          1 |     0.39 | False |
| click                 | tests-released           |     6.0 |         5.7 |  1.0 |    0.17 |          1 |     0.21 | False |
| click                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-ty           |     1.5 |         0.4 |  0.3 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| click                 | infer-union              |     4.4 |         6.5 |  1.5 |    0.24 |          1 |      0.4 | False |
| click                 | tests-infer-union        |     7.1 |         5.9 |  0.8 |    0.17 |          1 |     0.21 | False |
| click                 | tests                    |     0.6 |         0.3 |  0.5 |     0.1 |          1 |      0.1 | False |
| click                 | types-released           |     1.5 |         0.7 |  0.5 |    0.13 |          1 |     0.16 | False |
| click                 | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click                 | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click                 | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| click                 | types-infer-basedpyright |     1.2 |         0.6 |  0.5 |     0.1 |          1 |     0.12 | False |
| click                 | types-infer-ty           |     1.0 |         0.6 |  0.6 |     0.1 |          1 |     0.12 | False |
| click                 | types-infer-pyrefly      |     0.6 |         0.5 |  0.8 |     0.1 |          1 |     0.12 | False |
| click                 | types-infer-trace        |     1.0 |         0.7 |  0.7 |     0.1 |          1 |     0.16 | False |
| click                 | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| hypercorn             | check                    |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.24 | False |
| hypercorn             | fix-certain              |     2.2 |         3.6 |  1.6 |    0.28 |          2 |     0.35 | False |
| hypercorn             | fix-likely               |     1.6 |         3.2 |  2.0 |    0.28 |          3 |     0.35 | False |
| hypercorn             | fix-unsafe               |     4.8 |         4.7 |  1.0 |    0.28 |          2 |     0.35 | False |
| hypercorn             | infer-basedpyright       |     7.1 |         5.8 |  0.8 |    0.26 |          1 |     0.31 | False |
| hypercorn             | infer-ty                 |     2.4 |         4.2 |  1.8 |    0.28 |          1 |     0.36 | False |
| hypercorn             | infer-pyrefly            |     3.5 |         4.8 |  1.4 |    0.28 |          1 |     0.14 | False |
| hypercorn             | census                   |     1.2 |         1.5 |  1.2 |    0.19 |          1 |     0.24 | False |
| hypercorn             | coverage                 |     0.8 |         0.8 |  1.0 |    0.16 |          1 |      0.2 | False |
| hypercorn             | timing                   |     1.6 |         1.9 |  1.2 |    0.19 |          2 |     0.24 | False |
| hypercorn             | traced                   |    13.7 |         6.8 |  0.5 |    0.29 |          1 |     0.36 | False |
| hypercorn             | tests-released           |    11.7 |         1.8 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-basedpyright |     0.8 |         0.3 |  0.4 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | infer-union              |     6.3 |         5.9 |  0.9 |    0.23 |          1 |     0.15 | False |
| hypercorn             | tests-infer-union        |     8.2 |         1.6 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn             | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| hypercorn             | types-released           |     1.6 |         1.0 |  0.6 |    0.12 |          1 |     0.15 | False |
| hypercorn             | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| hypercorn             | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| hypercorn             | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| hypercorn             | types-infer-basedpyright |     1.2 |         0.9 |  0.8 |    0.12 |          1 |     0.15 | False |
| hypercorn             | types-infer-ty           |     0.6 |         0.4 |  0.7 |    0.09 |          1 |     0.11 | False |
| hypercorn             | types-infer-pyrefly      |     1.2 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| hypercorn             | types-infer-trace        |     2.9 |         1.4 |  0.5 |    0.11 |          1 |     0.12 | False |
| hypercorn             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| starlette             | check                    |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     0.25 | False |
| starlette             | fix-certain              |     2.2 |         4.9 |  2.2 |    0.29 |          2 |     0.36 | False |
| starlette             | fix-likely               |     1.6 |         3.3 |  2.1 |    0.29 |          3 |     0.36 | False |
| starlette             | fix-unsafe               |     3.6 |         5.1 |  1.4 |    0.29 |          2 |     0.36 | False |
| starlette             | infer-basedpyright       |     6.7 |         7.0 |  1.0 |    0.27 |          1 |     0.34 | False |
| starlette             | infer-ty                 |     5.0 |         5.9 |  1.2 |    0.29 |          1 |     0.36 | False |
| starlette             | infer-pyrefly            |     4.5 |         5.7 |  1.3 |    0.29 |          1 |     0.36 | False |
| starlette             | census                   |     1.2 |         1.6 |  1.3 |     0.2 |          2 |     0.25 | False |
| starlette             | coverage                 |     0.8 |         1.0 |  1.2 |    0.17 |          1 |     0.21 | False |
| starlette             | timing                   |     2.2 |         2.8 |  1.3 |     0.2 |          2 |     0.25 | False |
| starlette             | traced                   |    18.1 |        13.3 |  0.7 |    0.31 |          1 |     0.37 | False |
| starlette             | tests-released           |    14.3 |         7.3 |  0.5 |    0.23 |          1 |     0.29 | False |
| starlette             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-fix-likely         |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-basedpyright |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-ty           |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-pyrefly      |     0.7 |         0.3 |  0.4 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | infer-union              |     5.5 |         7.0 |  1.3 |    0.25 |          1 |     0.18 | False |
| starlette             | tests-infer-union        |    17.3 |         7.4 |  0.4 |    0.23 |          1 |     0.29 | False |
| starlette             | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| starlette             | types-released           |     1.4 |         1.2 |  0.9 |    0.15 |          1 |     0.21 | False |
| starlette             | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.21 | False |
| starlette             | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| starlette             | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| starlette             | types-infer-basedpyright |     3.1 |         2.0 |  0.6 |    0.14 |          1 |     0.16 | False |
| starlette             | types-infer-ty           |     1.0 |         0.6 |  0.6 |     0.1 |          1 |     0.12 | False |
| starlette             | types-infer-pyrefly      |     1.6 |         1.3 |  0.8 |    0.13 |          1 |     0.16 | False |
| starlette             | types-infer-trace        |     1.8 |         1.5 |  0.8 |    0.13 |          1 |     0.19 | False |
| starlette             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| werkzeug              | check                    |     1.6 |         2.7 |  1.7 |    0.22 |          2 |     0.27 | False |
| werkzeug              | fix-certain              |     2.6 |         6.0 |  2.3 |    0.32 |          3 |      0.4 | False |
| werkzeug              | fix-likely               |     3.0 |         7.7 |  2.6 |    0.33 |          3 |     0.41 | False |
| werkzeug              | fix-unsafe               |     4.4 |         8.6 |  2.0 |    0.32 |          3 |     0.41 | False |
| werkzeug              | infer-basedpyright       |     5.0 |         9.9 |  2.0 |    0.32 |          1 |     0.21 | False |
| werkzeug              | infer-ty                 |     4.0 |         8.9 |  2.2 |    0.33 |          1 |     0.29 | False |
| werkzeug              | infer-pyrefly            |     4.0 |         9.0 |  2.2 |    0.33 |          1 |     0.33 | False |
| werkzeug              | census                   |     0.8 |         0.6 |  0.7 |    0.04 |          2 |     0.27 | False |
| werkzeug              | coverage                 |     0.8 |         1.3 |  1.6 |    0.18 |          2 |     0.22 | False |
| werkzeug              | timing                   |     4.0 |         5.0 |  1.2 |    0.22 |          2 |     0.27 | False |
| werkzeug              | traced                   |    16.0 |        17.6 |  1.1 |    0.35 |          1 |     0.45 | False |
| werkzeug              | tests-released           |    17.8 |         8.1 |  0.5 |    0.17 |          1 |     0.22 | False |
| werkzeug              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-basedpyright |     0.7 |         0.3 |  0.4 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-ty           |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-pyrefly      |     0.7 |         0.3 |  0.4 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | infer-union              |     5.8 |        11.1 |  1.9 |    0.28 |          1 |     0.19 | False |
| werkzeug              | tests-infer-union        |     8.4 |         7.0 |  0.8 |    0.17 |          1 |     0.21 | False |
| werkzeug              | tests                    |     0.7 |         0.4 |  0.6 |     0.1 |          1 |      0.1 | False |
| werkzeug              | types-released           |     1.1 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-infer-basedpyright |     1.2 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-ty           |     1.4 |         0.9 |  0.6 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-pyrefly      |     1.3 |         1.0 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-trace        |     1.1 |         0.8 |  0.7 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| mkdocs                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.36 | False |
| mkdocs                | fix-certain              |     2.6 |         5.7 |  2.2 |    0.36 |          3 |     0.45 | False |
| mkdocs                | fix-likely               |     4.8 |        10.3 |  2.1 |    0.38 |          2 |     0.45 | False |
| mkdocs                | fix-unsafe               |     6.6 |        11.2 |  1.7 |    0.39 |          2 |     0.45 | False |
| mkdocs                | infer-basedpyright       |    19.0 |        26.6 |  1.4 |    1.23 |          1 |     0.79 | False |
| mkdocs                | infer-ty                 |    12.3 |        15.9 |  1.3 |    0.65 |          1 |     0.76 | False |
| mkdocs                | infer-pyrefly            |     8.8 |        13.3 |  1.5 |    0.64 |          1 |      0.4 | False |
| mkdocs                | census                   |     2.6 |         4.0 |  1.5 |    0.29 |          2 |     0.36 | False |
| mkdocs                | coverage                 |     0.8 |         1.3 |  1.6 |     0.2 |          2 |     0.25 | False |
| mkdocs                | timing                   |     3.8 |         5.1 |  1.3 |    0.29 |          2 |     0.36 | False |
| mkdocs                | traced                   |    14.8 |        12.7 |  0.9 |    0.37 |          1 |     0.51 | False |
| mkdocs                | tests-released           |    13.8 |         2.8 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-ty           |     1.1 |         0.3 |  0.3 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-trace        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.1 | False |
| mkdocs                | infer-union              |    14.4 |        29.7 |  2.1 |    1.25 |          1 |     0.74 | False |
| mkdocs                | tests-infer-union        |    10.2 |         2.4 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs                | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| httpx                 | check                    |     1.0 |         1.3 |  1.3 |     0.2 |          2 |     0.25 | False |
| httpx                 | fix-certain              |     1.6 |         3.2 |  2.0 |    0.28 |          2 |     0.35 | False |
| httpx                 | fix-likely               |     2.4 |         4.4 |  1.8 |    0.28 |          2 |     0.35 | False |
| httpx                 | fix-unsafe               |     2.2 |         4.2 |  1.9 |    0.28 |          2 |     0.35 | False |
| httpx                 | infer-basedpyright       |     6.5 |         6.2 |  1.0 |    0.25 |          1 |     0.16 | False |
| httpx                 | infer-ty                 |     6.6 |         6.1 |  0.9 |    0.29 |          1 |     0.21 | False |
| httpx                 | infer-pyrefly            |     6.9 |         6.8 |  1.0 |    0.31 |          1 |     0.35 | False |
| httpx                 | census                   |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     0.25 | False |
| httpx                 | coverage                 |     0.8 |         0.9 |  1.1 |    0.16 |          1 |      0.2 | False |
| httpx                 | timing                   |     2.6 |         2.6 |  1.0 |     0.2 |          1 |     0.25 | False |
| httpx                 | traced                   |    10.6 |        10.2 |  1.0 |    0.31 |          1 |     0.37 | False |
| httpx                 | tests-released           |     9.6 |         5.7 |  0.6 |    0.23 |          1 |     0.29 | False |
| httpx                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-ty           |     0.8 |         0.3 |  0.4 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | infer-union              |     4.5 |         6.2 |  1.4 |    0.27 |          1 |     0.35 | False |
| httpx                 | tests-infer-union        |     6.8 |         4.9 |  0.7 |    0.22 |          1 |     0.27 | False |
| httpx                 | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| httpx                 | types-released           |     8.2 |         6.2 |  0.8 |    0.25 |          1 |      0.3 | False |
| httpx                 | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.03 |          1 |      0.3 | False |
| httpx                 | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.3 | False |
| httpx                 | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.3 | False |
| httpx                 | types-infer-basedpyright |     6.9 |         5.9 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-ty           |     6.6 |         6.1 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-pyrefly      |     6.2 |         5.8 |  0.9 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-trace        |     7.1 |         6.0 |  0.8 |     0.2 |          1 |     0.25 | False |
| httpx                 | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| black                 | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.26 | False |
| black                 | fix-certain              |     2.1 |         4.9 |  2.3 |    0.33 |          3 |     0.41 | False |
| black                 | fix-likely               |     3.8 |         7.4 |  1.9 |    0.32 |          3 |      0.4 | False |
| black                 | fix-unsafe               |     3.2 |         6.3 |  2.0 |    0.32 |          3 |      0.4 | False |
| black                 | infer-basedpyright       |     6.3 |         7.9 |  1.3 |    0.31 |          1 |     0.87 | False |
| black                 | infer-ty                 |     5.0 |         7.7 |  1.5 |    0.33 |          1 |     0.25 | False |
| black                 | infer-pyrefly            |     4.6 |         7.4 |  1.6 |    0.33 |          1 |     0.26 | False |
| black                 | census                   |     1.6 |         2.4 |  1.5 |    0.21 |          2 |     0.26 | False |
| black                 | coverage                 |     0.8 |         1.1 |  1.4 |    0.18 |          2 |     0.22 | False |
| black                 | timing                   |     3.0 |         3.6 |  1.2 |    0.21 |          2 |     0.26 | False |
| black                 | traced                   |    10.4 |        61.7 |  5.9 |    0.94 |          7 |     1.15 | False |
| black                 | tests-released           |     7.4 |        44.3 |  6.0 |     0.8 |          8 |     0.99 | False |
| black                 | tests-fix-certain        |     4.6 |        30.4 |  6.6 |    0.78 |          8 |     0.94 | False |
| black                 | tests-fix-likely         |     4.4 |        30.4 |  6.9 |    0.77 |          8 |     0.92 | False |
| black                 | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |      1.0 | False |
| black                 | tests-infer-basedpyright |     4.4 |        30.4 |  6.9 |    0.76 |          8 |     0.95 | False |
| black                 | tests-infer-ty           |     4.8 |        30.2 |  6.3 |    0.75 |          8 |     0.92 | False |
| black                 | tests-infer-pyrefly      |     5.2 |        34.4 |  6.6 |    0.78 |          8 |     0.95 | False |
| black                 | tests-infer-trace        |     6.4 |        44.0 |  6.9 |    0.75 |          8 |     0.96 | False |
| black                 | infer-union              |     2.8 |         5.4 |  1.9 |    0.27 |          2 |     0.85 | False |
| black                 | tests-infer-union        |     6.2 |        40.1 |  6.5 |     0.8 |          8 |     0.96 | False |
| black                 | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| fastapi               | check                    |     1.8 |         2.3 |  1.3 |    0.26 |          2 |     0.32 | False |
| fastapi               | fix-certain              |     4.0 |         5.9 |  1.5 |    0.34 |          2 |     0.42 | False |
| fastapi               | fix-likely               |     6.4 |         9.4 |  1.5 |    0.53 |          2 |     0.66 | False |
| fastapi               | fix-unsafe               |     5.6 |         8.2 |  1.5 |    0.37 |          1 |     0.46 | False |
| fastapi               | infer-basedpyright       |    12.9 |        12.5 |  1.0 |    0.46 |          1 |     0.46 | False |
| fastapi               | infer-ty                 |     9.9 |        10.8 |  1.1 |    0.45 |          1 |     0.59 | False |
| fastapi               | infer-pyrefly            |     6.0 |         8.6 |  1.4 |    0.38 |          1 |     0.46 | False |
| fastapi               | census                   |     0.6 |         0.4 |  0.7 |    0.05 |          2 |     0.32 | False |
| fastapi               | coverage                 |     0.8 |         1.0 |  1.2 |    0.18 |          2 |     0.22 | False |
| fastapi               | timing                   |     2.8 |         3.2 |  1.1 |    0.26 |          2 |     0.32 | False |
| fastapi               | traced                   |    31.6 |       126.3 |  4.0 |    2.36 |          7 |      2.9 | False |
| fastapi               | tests-released           |    14.6 |        92.9 |  6.4 |     2.1 |          8 |     2.65 | False |
| fastapi               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.62 | False |
| fastapi               | infer-union              |     6.2 |         9.1 |  1.5 |    0.38 |          2 |     0.47 | False |
| fastapi               | tests-infer-union        |    14.0 |        93.5 |  6.7 |    2.08 |          8 |     2.61 | False |
| fastapi               | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| cattrs                | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.26 | False |
| cattrs                | fix-certain              |     2.0 |         3.5 |  1.8 |    0.28 |          2 |     0.34 | False |
| cattrs                | fix-likely               |     2.4 |         4.2 |  1.8 |    0.27 |          2 |     0.29 | False |
| cattrs                | fix-unsafe               |     5.2 |         4.8 |  0.9 |    0.27 |          1 |     0.35 | False |
| cattrs                | infer-basedpyright       |     4.8 |         5.7 |  1.2 |    0.24 |          1 |     0.31 | False |
| cattrs                | infer-ty                 |     4.6 |         5.2 |  1.1 |    0.28 |          1 |     0.35 | False |
| cattrs                | infer-pyrefly            |     3.0 |         4.8 |  1.6 |    0.28 |          1 |     0.17 | False |
| cattrs                | census                   |     1.6 |         1.8 |  1.1 |    0.21 |          2 |     0.26 | False |
| cattrs                | coverage                 |     1.0 |         0.8 |  0.8 |    0.16 |          1 |      0.2 | False |
| cattrs                | timing                   |     2.4 |         2.4 |  1.0 |    0.21 |          2 |     0.26 | False |
| cattrs                | traced                   |    20.8 |       127.1 |  6.1 |    1.36 |          8 |     1.67 | False |
| cattrs                | tests-released           |    23.8 |       123.5 |  5.2 |    1.01 |          7 |     1.27 | False |
| cattrs                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.26 | False |
| cattrs                | infer-union              |     5.9 |         5.9 |  1.0 |    0.25 |          1 |     0.14 | False |
| cattrs                | tests-infer-union        |    17.8 |       126.8 |  7.1 |     1.0 |          8 |     1.26 | False |
| cattrs                | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| pytest                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.37 | False |
| pytest                | fix-certain              |     6.2 |        12.5 |  2.0 |    0.41 |          3 |     0.51 | False |
| pytest                | fix-likely               |     6.2 |        14.3 |  2.3 |    0.43 |          2 |     0.54 | False |
| pytest                | fix-unsafe               |    10.0 |        16.6 |  1.7 |    0.41 |          2 |     0.52 | False |
| pytest                | infer-basedpyright       |    26.8 |        41.6 |  1.6 |    1.78 |          1 |     0.27 | False |
| pytest                | infer-ty                 |    20.7 |        22.7 |  1.1 |    0.75 |          1 |     0.26 | False |
| pytest                | infer-pyrefly            |    14.7 |        21.2 |  1.4 |    0.89 |          1 |     0.27 | False |
| pytest                | census                   |     3.6 |         5.5 |  1.5 |    0.31 |          2 |     0.37 | False |
| pytest                | coverage                 |     1.2 |         2.2 |  1.8 |    0.23 |          2 |     0.29 | False |
| pytest                | timing                   |     6.2 |         8.1 |  1.3 |    0.31 |          2 |     0.37 | False |
| pytest                | traced                   |    47.5 |       325.7 |  6.9 |    1.86 |          8 |      2.3 | False |
| pytest                | tests-released           |    19.0 |       137.7 |  7.2 |    1.35 |          8 |     1.72 | False |
| pytest                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.72 | False |
| pytest                | infer-union              |    23.3 |        52.8 |  2.3 |    1.79 |          3 |     0.56 | False |
| pytest                | tests-infer-union        |    18.2 |       130.1 |  7.1 |    1.37 |          8 |     1.72 | False |
| pytest                | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| botocore              | check                    |     1.0 |         0.3 |  0.3 |    0.04 |          2 |     0.41 | False |
| botocore              | fix-certain              |     6.6 |        15.2 |  2.3 |    0.44 |          3 |     0.54 | False |
| botocore              | fix-likely               |     5.6 |        14.1 |  2.5 |    0.43 |          3 |     0.54 | False |
| botocore              | fix-unsafe               |    22.0 |        20.9 |  0.9 |    0.43 |          2 |     0.56 | False |
| botocore              | infer-basedpyright       |    21.7 |        24.8 |  1.1 |    0.47 |          1 |     0.28 | False |
| botocore              | infer-ty                 |    25.1 |        23.4 |  0.9 |    0.44 |          1 |     0.27 | False |
| botocore              | infer-pyrefly            |    21.3 |        22.9 |  1.1 |    0.44 |          1 |     0.27 | False |
| botocore              | census                   |     4.6 |         7.6 |  1.7 |    0.34 |          2 |     0.41 | False |
| botocore              | coverage                 |     1.0 |         1.7 |  1.7 |    0.22 |          2 |     0.27 | False |
| botocore              | timing                   |     5.6 |         7.4 |  1.3 |    0.34 |          2 |     0.41 | False |
| botocore              | traced                   |    67.5 |       124.6 |  1.8 |     5.2 |          3 |     6.44 | False |
| botocore              | tests-released           |    59.3 |        98.5 |  1.7 |    4.92 |          3 |     6.26 | False |
| botocore              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          4 |     6.02 | False |
| botocore              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.02 | False |
| botocore              | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.04 |          4 |     6.04 | False |
| botocore              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.06 | False |
| botocore              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.04 |          4 |     6.04 | False |
| botocore              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.02 | False |
| botocore              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.04 |          5 |     6.05 | False |
| botocore              | infer-union              |    50.7 |        91.2 |  1.8 |    1.82 |          1 |     1.13 | False |
| botocore              | tests-infer-union        |    53.4 |        87.5 |  1.6 |    4.96 |          3 |     6.17 | False |
| botocore              | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| uvicorn               | check                    |     1.6 |         1.8 |  1.1 |     0.2 |          1 |     0.25 | False |
| uvicorn               | fix-certain              |     2.6 |         4.9 |  1.9 |    0.29 |          2 |     0.36 | False |
| uvicorn               | fix-likely               |     1.8 |         3.8 |  2.1 |    0.29 |          3 |     0.36 | False |
| uvicorn               | fix-unsafe               |     4.4 |         5.5 |  1.2 |    0.29 |          1 |     0.35 | False |
| uvicorn               | infer-basedpyright       |     6.1 |         7.1 |  1.2 |    0.27 |          1 |     0.35 | False |
| uvicorn               | infer-ty                 |     6.0 |         6.7 |  1.1 |    0.29 |          1 |     0.36 | False |
| uvicorn               | infer-pyrefly            |     3.6 |         5.9 |  1.6 |    0.29 |          1 |     0.18 | False |
| uvicorn               | census                   |     0.8 |         0.3 |  0.4 |    0.04 |          1 |     0.25 | False |
| uvicorn               | coverage                 |     0.6 |         0.8 |  1.3 |    0.17 |          2 |     0.21 | False |
| uvicorn               | timing                   |     2.0 |         2.4 |  1.2 |     0.2 |          2 |     0.25 | False |
| uvicorn               | traced                   |    44.8 |        29.2 |  0.7 |    0.98 |          1 |     1.22 | False |
| uvicorn               | tests-released           |    30.2 |        21.1 |  0.7 |    0.82 |          1 |     1.04 | False |
| uvicorn               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | infer-union              |     6.0 |         7.3 |  1.2 |    0.25 |          1 |     0.16 | False |
| uvicorn               | tests-infer-union        |    29.9 |        20.5 |  0.7 |    0.78 |          1 |     1.01 | False |
| uvicorn               | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| uvicorn               | types-released           |     1.7 |         1.2 |  0.7 |    0.14 |          1 |     0.17 | False |
| uvicorn               | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-infer-basedpyright |     1.2 |         0.8 |  0.7 |    0.13 |          1 |     0.17 | False |
| uvicorn               | types-infer-ty           |     1.0 |         0.9 |  0.9 |    0.12 |          1 |     0.15 | False |
| uvicorn               | types-infer-pyrefly      |     1.4 |         1.2 |  0.9 |    0.12 |          1 |     0.15 | False |
| uvicorn               | types-infer-trace        |     1.8 |         1.5 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mcp                   | check                    |     2.0 |         3.8 |  1.9 |    0.29 |          2 |     0.36 | False |
| mcp                   | fix-certain              |     4.0 |         9.2 |  2.3 |    0.36 |          3 |     0.45 | False |
| mcp                   | fix-likely               |     5.2 |        12.5 |  2.4 |    0.45 |          3 |     0.56 | False |
| mcp                   | fix-unsafe               |     5.4 |        12.3 |  2.3 |    0.39 |          2 |     0.59 | False |
| mcp                   | infer-basedpyright       |     9.2 |        16.4 |  1.8 |    0.53 |          1 |     0.28 | False |
| mcp                   | infer-ty                 |     7.2 |        14.6 |  2.0 |    0.45 |          1 |     0.28 | False |
| mcp                   | infer-pyrefly            |     6.4 |        14.0 |  2.2 |    0.45 |          1 |     0.29 | False |
| mcp                   | census                   |     0.6 |         0.5 |  0.8 |    0.04 |          2 |     0.36 | False |
| mcp                   | coverage                 |     1.0 |         1.6 |  1.6 |     0.2 |          2 |     0.25 | False |
| mcp                   | timing                   |     4.6 |         6.2 |  1.3 |    0.29 |          2 |     0.36 | False |
| mcp                   | traced                   |    22.4 |        94.6 |  4.2 |    2.08 |          6 |     2.59 | False |
| mcp                   | tests-released           |    17.0 |        73.8 |  4.3 |    1.84 |          5 |     2.29 | False |
| mcp                   | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.29 | False |
| mcp                   | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.29 | False |
| mcp                   | infer-union              |    10.0 |        17.7 |  1.8 |    0.46 |          1 |     0.19 | False |
| mcp                   | tests-infer-union        |    17.8 |        64.0 |  3.6 |    1.79 |          5 |     2.24 | False |
| mcp                   | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| mcp                   | types-released           |    30.7 |        28.7 |  0.9 |    1.25 |          1 |     1.57 | False |
| mcp                   | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          2 |      1.6 | False |
| mcp                   | types-fix-likely         |    15.4 |        23.1 |  1.5 |    1.28 |          1 |     1.51 | False |
| mcp                   | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     1.57 | False |
| mcp                   | types-infer-basedpyright |    15.6 |        23.3 |  1.5 |    1.28 |          2 |     1.56 | False |
| mcp                   | types-infer-ty           |    15.8 |        23.7 |  1.5 |    1.26 |          2 |     1.55 | False |
| mcp                   | types-infer-pyrefly      |    15.6 |        23.4 |  1.5 |    1.26 |          2 |     1.57 | False |
| mcp                   | types-infer-trace        |    22.4 |        29.0 |  1.3 |    1.28 |          2 |     1.56 | False |
| mcp                   | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| requests              | check                    |     1.2 |         1.3 |  1.1 |    0.18 |          2 |     0.22 | False |
| requests              | fix-certain              |     2.0 |         3.2 |  1.6 |    0.27 |          2 |     0.34 | False |
| requests              | fix-likely               |     2.0 |         3.1 |  1.6 |    0.27 |          2 |     0.34 | False |
| requests              | fix-unsafe               |     2.4 |         3.6 |  1.5 |    0.27 |          2 |     0.34 | False |
| requests              | infer-basedpyright       |     3.8 |         4.6 |  1.2 |    0.24 |          1 |     0.15 | False |
| requests              | infer-ty                 |     5.2 |         5.1 |  1.0 |    0.28 |          1 |     0.36 | False |
| requests              | infer-pyrefly            |     5.4 |         5.1 |  0.9 |    0.27 |          1 |     0.34 | False |
| requests              | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.22 | False |
| requests              | coverage                 |     0.8 |         0.8 |  1.0 |    0.16 |          1 |      0.2 | False |
| requests              | timing                   |     1.6 |         1.8 |  1.1 |    0.18 |          1 |     0.22 | False |
| requests              | traced                   |    26.4 |        14.7 |  0.6 |    0.64 |          1 |      0.8 | False |
| requests              | tests-released           |    22.8 |         8.4 |  0.4 |     0.5 |          1 |     0.62 | False |
| requests              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-basedpyright |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-pyrefly      |     0.8 |         0.3 |  0.4 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | infer-union              |     4.6 |         5.2 |  1.1 |    0.25 |          1 |     0.14 | False |
| requests              | tests-infer-union        |    22.8 |         7.5 |  0.3 |     0.5 |          1 |     0.62 | False |
| requests              | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| requests              | types-released           |     2.4 |         3.5 |  1.5 |    0.36 |          1 |     0.46 | False |
| requests              | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.46 | False |
| requests              | types-fix-likely         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.46 | False |
| requests              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.46 | False |
| requests              | types-infer-basedpyright |     2.2 |         3.6 |  1.6 |    0.36 |          2 |     0.45 | False |
| requests              | types-infer-ty           |     2.4 |         3.5 |  1.5 |    0.37 |          2 |     0.45 | False |
| requests              | types-infer-pyrefly      |     2.2 |         3.3 |  1.5 |    0.36 |          2 |     0.45 | False |
| requests              | types-infer-trace        |     2.2 |         3.4 |  1.5 |    0.35 |          2 |     0.45 | False |
| requests              | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| rich                  | check                    |     1.0 |         0.2 |  0.2 |    0.04 |          3 |     0.31 | False |
| rich                  | fix-certain              |     3.9 |         8.9 |  2.3 |    0.37 |          3 |     0.46 | False |
| rich                  | fix-likely               |     3.5 |         9.0 |  2.6 |    0.39 |          3 |     0.49 | False |
| rich                  | fix-unsafe               |     3.4 |         9.8 |  2.9 |     0.4 |          3 |     0.46 | False |
| rich                  | infer-basedpyright       |     8.0 |        15.1 |  1.9 |    0.36 |          1 |     0.15 | False |
| rich                  | infer-ty                 |     7.6 |        15.0 |  2.0 |    0.38 |          1 |     0.25 | False |
| rich                  | infer-pyrefly            |     7.1 |        14.3 |  2.0 |    0.37 |          1 |     0.17 | False |
| rich                  | census                   |     1.8 |         3.2 |  1.8 |    0.25 |          3 |     0.31 | False |
| rich                  | coverage                 |     1.6 |         1.9 |  1.2 |    0.21 |          1 |     0.26 | False |
| rich                  | timing                   |     4.8 |         6.3 |  1.3 |    0.25 |          2 |     0.31 | False |
| rich                  | traced                   |    11.6 |        15.4 |  1.3 |    0.42 |          1 |     0.54 | False |
| rich                  | tests-released           |     6.4 |         2.6 |  0.4 |    0.11 |          1 |     0.14 | False |
| rich                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-pyrefly      |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.12 | False |
| rich                  | infer-union              |     6.9 |        14.6 |  2.1 |    0.38 |          2 |      0.5 | False |
| rich                  | tests-infer-union        |     6.5 |         3.3 |  0.5 |    0.11 |          1 |     0.12 | False |
| rich                  | tests                    |     1.0 |         0.5 |  0.5 |     0.1 |          1 |      0.1 | False |
| rich                  | types-released           |     2.2 |         2.0 |  0.9 |    0.15 |          1 |     0.21 | False |
| rich                  | types-fix-certain        |     2.6 |         2.2 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich                  | types-fix-likely         |     1.8 |         1.6 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-fix-unsafe         |     2.8 |         2.2 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-basedpyright |     1.8 |         1.6 |  0.9 |    0.15 |          1 |      0.2 | False |
| rich                  | types-infer-ty           |     3.5 |         2.9 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-pyrefly      |    21.1 |         2.0 |  0.1 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-trace        |     1.8 |         1.5 |  0.8 |    0.15 |          1 |     0.19 | False |
| rich                  | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| urllib3               | check                    |     0.6 |         0.2 |  0.3 |    0.03 |          2 |     0.25 | False |
| urllib3               | fix-certain              |     2.0 |         4.2 |  2.1 |     0.3 |          2 |     0.39 | False |
| urllib3               | fix-likely               |     3.2 |         5.5 |  1.7 |    0.24 |          3 |     0.36 | False |
| urllib3               | fix-unsafe               |     5.1 |         5.8 |  1.1 |     0.3 |          2 |     0.37 | False |
| urllib3               | infer-basedpyright       |     4.1 |         6.5 |  1.6 |    0.24 |          1 |     0.18 | False |
| urllib3               | infer-ty                 |     3.4 |         6.2 |  1.8 |     0.3 |          1 |     0.18 | False |
| urllib3               | infer-pyrefly            |     3.4 |         5.9 |  1.7 |    0.31 |          1 |     0.19 | False |
| urllib3               | census                   |     1.4 |         1.9 |  1.4 |     0.2 |          2 |     0.25 | False |
| urllib3               | coverage                 |     1.0 |         1.1 |  1.1 |    0.17 |          1 |     0.21 | False |
| urllib3               | timing                   |     2.4 |         3.0 |  1.2 |     0.2 |          2 |     0.25 | False |
| urllib3               | traced                   |    89.7 |        20.4 |  0.2 |    0.33 |          1 |     0.41 | False |
| urllib3               | tests-released           |    67.5 |        12.3 |  0.2 |    0.19 |          1 |     0.26 | False |
| urllib3               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-fix-likely         |    65.2 |        13.4 |  0.2 |    0.17 |          1 |     0.21 | False |
| urllib3               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-infer-basedpyright |    67.6 |        12.0 |  0.2 |    0.17 |          1 |     0.21 | False |
| urllib3               | tests-infer-ty           |    65.9 |        11.3 |  0.2 |    0.17 |          1 |     0.21 | False |
| urllib3               | tests-infer-pyrefly      |    67.4 |        11.6 |  0.2 |    0.17 |          1 |     0.21 | False |
| urllib3               | tests-infer-trace        |    69.3 |        11.8 |  0.2 |    0.17 |          1 |     0.21 | False |
| urllib3               | infer-union              |     4.6 |         6.9 |  1.5 |    0.25 |          1 |     0.16 | False |
| urllib3               | tests-infer-union        |    87.1 |        13.5 |  0.2 |    0.19 |          1 |     0.22 | False |
| urllib3               | tests                    |    61.1 |        11.1 |  0.2 |    0.23 |          1 |      0.1 | False |
| urllib3               | types-released           |     2.4 |         1.9 |  0.8 |    0.25 |          1 |     0.31 | False |
| urllib3               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3               | types-fix-likely         |     1.8 |         1.6 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.31 | False |
| urllib3               | types-infer-basedpyright |     1.4 |         1.2 |  0.9 |     0.2 |          1 |     0.25 | False |
| urllib3               | types-infer-ty           |     2.2 |         1.8 |  0.8 |     0.2 |          1 |     0.25 | False |
| urllib3               | types-infer-pyrefly      |    21.0 |         1.7 |  0.1 |    0.21 |          1 |     0.24 | False |
| urllib3               | types-infer-trace        |     2.6 |         2.0 |  0.8 |    0.21 |          1 |     0.26 | False |
| urllib3               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| sqlmodel              | check                    |     1.4 |         1.6 |  1.1 |    0.24 |          2 |     0.29 | False |
| sqlmodel              | fix-certain              |     2.4 |         3.6 |  1.5 |    0.25 |          2 |     0.31 | False |
| sqlmodel              | fix-likely               |     2.8 |         4.2 |  1.5 |    0.29 |          2 |     0.37 | False |
| sqlmodel              | fix-unsafe               |     5.6 |         4.7 |  0.8 |    0.29 |          1 |     0.36 | False |
| sqlmodel              | infer-basedpyright       |    10.3 |         7.7 |  0.7 |     0.4 |          1 |     0.49 | False |
| sqlmodel              | infer-ty                 |     7.1 |         4.9 |  0.7 |     0.3 |          1 |     0.37 | False |
| sqlmodel              | infer-pyrefly            |     7.4 |         5.9 |  0.8 |    0.36 |          1 |     0.45 | False |
| sqlmodel              | census                   |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.29 | False |
| sqlmodel              | coverage                 |     0.8 |         0.7 |  0.9 |    0.15 |          1 |     0.19 | False |
| sqlmodel              | timing                   |     2.0 |         2.3 |  1.1 |    0.24 |          2 |      0.3 | False |
| sqlmodel              | traced                   |    20.9 |        13.2 |  0.6 |    0.34 |          1 |     0.41 | False |
| sqlmodel              | tests-released           |     9.4 |         6.4 |  0.7 |    0.24 |          1 |     0.34 | False |
| sqlmodel              | tests-fix-certain        |     5.8 |         5.6 |  1.0 |    0.21 |          1 |     0.26 | False |
| sqlmodel              | tests-fix-likely         |     6.0 |         5.8 |  1.0 |    0.22 |          1 |     0.26 | False |
| sqlmodel              | tests-fix-unsafe         |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.27 | False |
| sqlmodel              | tests-infer-basedpyright |     8.5 |         6.9 |  0.8 |    0.21 |          1 |     0.27 | False |
| sqlmodel              | tests-infer-ty           |     1.1 |         0.3 |  0.3 |    0.03 |          1 |      0.3 | False |
| sqlmodel              | tests-infer-pyrefly      |     7.6 |         7.2 |  0.9 |    0.21 |          1 |     0.27 | False |
| sqlmodel              | tests-infer-trace        |     6.0 |         5.8 |  1.0 |    0.21 |          1 |     0.27 | False |
| sqlmodel              | infer-union              |     5.2 |         6.3 |  1.2 |    0.35 |          1 |     0.22 | False |
| sqlmodel              | tests-infer-union        |    12.6 |         7.1 |  0.6 |    0.24 |          1 |     0.26 | False |
| sqlmodel              | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| marshmallow           | check                    |     1.4 |         1.1 |  0.8 |    0.18 |          1 |     0.22 | False |
| marshmallow           | fix-certain              |     2.7 |         2.9 |  1.1 |    0.28 |          1 |     0.34 | False |
| marshmallow           | fix-likely               |     2.0 |         2.7 |  1.4 |    0.28 |          2 |     0.37 | False |
| marshmallow           | fix-unsafe               |     3.0 |         3.1 |  1.0 |    0.29 |          1 |     0.36 | False |
| marshmallow           | infer-basedpyright       |     6.6 |         4.3 |  0.7 |    0.27 |          1 |     0.31 | False |
| marshmallow           | infer-ty                 |     3.6 |         3.6 |  1.0 |    0.29 |          1 |     0.17 | False |
| marshmallow           | infer-pyrefly            |     3.8 |         3.7 |  1.0 |    0.29 |          1 |     0.37 | False |
| marshmallow           | census                   |     0.6 |         0.3 |  0.5 |    0.04 |          1 |     0.22 | False |
| marshmallow           | coverage                 |     0.9 |         0.8 |  0.9 |    0.16 |          1 |      0.2 | False |
| marshmallow           | timing                   |     2.2 |         1.7 |  0.8 |    0.18 |          1 |     0.22 | False |
| marshmallow           | traced                   |     5.2 |         5.2 |  1.0 |    0.28 |          1 |     0.37 | False |
| marshmallow           | tests-released           |     1.8 |         1.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| marshmallow           | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-basedpyright |     0.7 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-ty           |     0.7 |         0.3 |  0.4 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | infer-union              |     5.0 |         4.6 |  0.9 |    0.23 |          1 |     0.31 | False |
| marshmallow           | tests-infer-union        |     2.3 |         1.5 |  0.7 |    0.08 |          1 |      0.1 | False |
| marshmallow           | tests                    |     0.8 |         0.6 |  0.7 |     0.1 |          1 |      0.1 | False |
| marshmallow           | types-released           |     2.0 |         1.2 |  0.6 |    0.11 |          1 |     0.16 | False |
| marshmallow           | types-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.16 | False |
| marshmallow           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| marshmallow           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| marshmallow           | types-infer-basedpyright |     0.8 |         0.5 |  0.6 |    0.08 |          1 |      0.1 | False |
| marshmallow           | types-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | types-infer-pyrefly      |     1.0 |         0.5 |  0.5 |    0.08 |          1 |     0.16 | False |
| marshmallow           | types-infer-trace        |     2.4 |         1.6 |  0.7 |     0.1 |          1 |     0.12 | False |
| marshmallow           | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| textual               | check                    |     0.5 |         0.3 |  0.6 |    0.05 |          2 |     0.54 | False |
| textual               | fix-certain              |     7.6 |        20.4 |  2.7 |    0.56 |          3 |     0.64 | False |
| textual               | fix-likely               |    11.0 |        30.6 |  2.8 |    0.57 |          3 |     0.71 | False |
| textual               | fix-unsafe               |     7.8 |        23.0 |  2.9 |    0.54 |          3 |     0.67 | False |
| textual               | infer-basedpyright       |    15.3 |        35.8 |  2.3 |     0.6 |          1 |     1.54 | False |
| textual               | infer-ty                 |    14.0 |        36.0 |  2.6 |    0.58 |          1 |     0.57 | False |
| textual               | infer-pyrefly            |    12.0 |        31.3 |  2.6 |    0.58 |          1 |     0.62 | False |
| textual               | census                   |     5.8 |         9.9 |  1.7 |    0.43 |          2 |     0.54 | False |
| textual               | coverage                 |     1.2 |         2.7 |  2.3 |    0.26 |          3 |     0.32 | False |
| textual               | timing                   |    13.8 |        20.3 |  1.5 |    0.43 |          2 |     0.54 | False |
| pdm                   | check                    |     2.8 |         4.9 |  1.8 |    0.49 |          2 |     0.61 | False |
| pdm                   | fix-certain              |    10.7 |        16.0 |  1.5 |    0.53 |          2 |     0.66 | False |
| pdm                   | fix-likely               |    13.6 |        20.7 |  1.5 |    0.59 |          2 |     0.74 | False |
| pdm                   | fix-unsafe               |    11.6 |        18.9 |  1.6 |    0.57 |          2 |     0.71 | False |
| pdm                   | infer-basedpyright       |    16.8 |        21.6 |  1.3 |    0.58 |          1 |     0.36 | False |
| pdm                   | infer-ty                 |    17.2 |        21.8 |  1.3 |    0.59 |          1 |     0.36 | False |
| pdm                   | infer-pyrefly            |    17.5 |        24.2 |  1.4 |    0.66 |          1 |     0.41 | False |
| pdm                   | census                   |     1.2 |         0.9 |  0.8 |    0.05 |          2 |     0.61 | False |
| pdm                   | coverage                 |     1.0 |         1.9 |  1.9 |    0.21 |          2 |     0.25 | False |
| pdm                   | timing                   |     8.0 |        10.2 |  1.3 |     0.5 |          2 |     0.61 | False |
| pdm                   | traced                   |    34.0 |       129.3 |  3.8 |    1.54 |          7 |     2.01 | False |
| pdm                   | tests-released           |    11.6 |        70.7 |  6.1 |    1.21 |          7 |     1.51 | False |
| pdm                   | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      1.5 | False |
| pdm                   | infer-union              |     6.6 |        13.5 |  2.0 |    0.59 |          2 |     0.74 | False |
| pdm                   | tests-infer-union        |    19.8 |       108.6 |  5.5 |    1.21 |          8 |      1.5 | False |
| pdm                   | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| strawberry-graphql    | check                    |     2.4 |         5.1 |  2.1 |     0.4 |          3 |      0.5 | False |
| strawberry-graphql    | fix-certain              |     9.3 |        15.9 |  1.7 |    0.52 |          2 |     0.65 | False |
| strawberry-graphql    | fix-likely               |     9.3 |        20.2 |  2.2 |    0.66 |          3 |     0.82 | False |
| strawberry-graphql    | fix-unsafe               |    17.3 |        23.2 |  1.3 |    0.64 |          1 |      0.8 | False |
| strawberry-graphql    | infer-basedpyright       |    14.3 |        23.2 |  1.6 |    0.68 |          1 |     0.42 | False |
| strawberry-graphql    | infer-ty                 |    13.1 |        22.9 |  1.7 |     0.7 |          1 |     0.44 | False |
| strawberry-graphql    | infer-pyrefly            |     9.4 |        19.2 |  2.0 |    0.57 |          1 |     0.35 | False |
| strawberry-graphql    | census                   |     0.8 |         0.6 |  0.7 |    0.04 |          3 |      0.5 | False |
| strawberry-graphql    | coverage                 |     1.0 |         1.7 |  1.7 |     0.2 |          2 |     0.25 | False |
| strawberry-graphql    | timing                   |     7.6 |        10.0 |  1.3 |     0.4 |          2 |      0.5 | False |
| strawberry-graphql    | traced                   |    24.2 |       116.9 |  4.8 |    1.52 |          6 |     1.89 | False |
| strawberry-graphql    | tests-released           |    10.4 |        66.0 |  6.3 |    1.27 |          8 |     1.59 | False |
| strawberry-graphql    | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | infer-union              |    18.0 |        22.6 |  1.3 |    0.69 |          1 |     0.28 | False |
| strawberry-graphql    | tests-infer-union        |    14.0 |        80.9 |  5.8 |    1.24 |          8 |     1.55 | False |
| strawberry-graphql    | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| strawberry-graphql    | types-released           |     2.2 |         1.7 |  0.8 |    0.23 |          1 |     0.31 | False |
| strawberry-graphql    | types-fix-certain        |     0.8 |         0.2 |  0.2 |    0.04 |          1 |     0.25 | False |
| strawberry-graphql    | types-fix-likely         |     0.6 |         0.2 |  0.3 |    0.04 |          1 |     0.25 | False |
| strawberry-graphql    | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.25 | False |
| strawberry-graphql    | types-infer-basedpyright |     3.0 |         2.3 |  0.8 |    0.19 |          1 |     0.24 | False |
| strawberry-graphql    | types-infer-ty           |     2.2 |         1.9 |  0.9 |    0.22 |          1 |     0.24 | False |
| strawberry-graphql    | types-infer-pyrefly      |     2.4 |         2.1 |  0.9 |    0.19 |          1 |     0.25 | False |
| strawberry-graphql    | types-infer-trace        |     2.8 |         1.5 |  0.5 |    0.21 |          1 |     0.26 | False |
| strawberry-graphql    | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| pygments              | check                    |     3.8 |         9.4 |  2.5 |    0.44 |          3 |     0.55 | False |
| pygments              | fix-certain              |     6.6 |        19.9 |  3.0 |    0.57 |          4 |     0.71 | False |
| pygments              | fix-likely               |    13.0 |        31.3 |  2.4 |    0.59 |          3 |     0.74 | False |
| pygments              | fix-unsafe               |    14.8 |        32.7 |  2.2 |    0.61 |          3 |     0.76 | False |
| pygments              | infer-basedpyright       |    15.6 |        36.6 |  2.3 |    0.65 |          1 |     0.41 | False |
| pygments              | infer-ty                 |    21.8 |        38.2 |  1.8 |    0.65 |          1 |     0.27 | False |
| pygments              | infer-pyrefly            |    24.1 |        40.6 |  1.7 |    0.66 |          1 |     0.27 | False |
| pygments              | census                   |     4.4 |         2.2 |  0.5 |    0.07 |          3 |     0.55 | False |
| pygments              | coverage                 |     1.6 |         3.6 |  2.2 |     0.3 |          3 |     0.39 | False |
| pygments              | timing                   |    11.6 |        17.1 |  1.5 |    0.44 |          2 |     0.55 | False |
| pygments              | traced                   |    46.0 |        56.1 |  1.2 |    0.71 |          1 |     0.89 | False |
| pygments              | tests-released           |    14.2 |        12.6 |  0.9 |    0.29 |          1 |     0.37 | False |
| pygments              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.36 | False |
| pygments              | infer-union              |    83.1 |       181.6 |  2.2 |    1.97 |          1 |     1.09 | False |
| pygments              | tests-infer-union        |    11.6 |        11.2 |  1.0 |    0.29 |          1 |     0.36 | False |
| pygments              | tests                    |     0.5 |         0.4 |  0.8 |     0.1 |          1 |      0.1 | False |
| streamlink            | check                    |     3.0 |         6.7 |  2.2 |    0.34 |          3 |     0.42 | False |
| streamlink            | fix-certain              |     6.8 |        16.8 |  2.5 |    0.45 |          3 |     0.55 | False |
| streamlink            | fix-likely               |    10.2 |        23.7 |  2.3 |     0.5 |          3 |     0.64 | False |
| streamlink            | fix-unsafe               |    11.5 |        22.0 |  1.9 |    0.45 |          2 |     0.62 | False |
| streamlink            | infer-basedpyright       |    26.8 |        71.6 |  2.7 |    2.84 |          1 |     0.34 | False |
| streamlink            | infer-ty                 |    18.4 |        32.8 |  1.8 |     1.0 |          1 |     0.33 | False |
| streamlink            | infer-pyrefly            |    18.2 |        31.9 |  1.8 |    1.14 |          1 |     0.33 | False |
| streamlink            | census                   |     1.2 |         1.0 |  0.8 |    0.06 |          3 |     0.42 | False |
| streamlink            | coverage                 |     1.0 |         2.4 |  2.4 |    0.24 |          2 |      0.3 | False |
| streamlink            | timing                   |     6.8 |         9.9 |  1.5 |    0.34 |          2 |     0.42 | False |
| streamlink            | traced                   |    31.5 |        38.9 |  1.2 |    0.54 |          1 |     0.69 | False |
| streamlink            | tests-released           |    30.9 |        14.1 |  0.5 |     0.2 |          1 |     0.26 | False |
| streamlink            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | infer-union              |    59.2 |       155.1 |  2.6 |    2.47 |          1 |     0.34 | False |
| streamlink            | tests-infer-union        |    14.4 |        12.2 |  0.8 |     0.2 |          1 |     0.25 | False |
| streamlink            | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| streamlink            | types-released           |    15.3 |         8.2 |  0.5 |     0.4 |          1 |     0.47 | False |
| streamlink            | types-fix-certain        |     6.2 |         5.7 |  0.9 |    0.37 |          1 |     0.45 | False |
| streamlink            | types-fix-likely         |     4.8 |         4.6 |  1.0 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-fix-unsafe         |     8.2 |         7.0 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-basedpyright |     6.6 |         6.2 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-ty           |     9.1 |         7.8 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-pyrefly      |    10.5 |         8.7 |  0.8 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-trace        |     7.5 |         6.3 |  0.8 |    0.36 |          1 |     0.45 | False |
| streamlink            | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| sphinx                | check                    |     0.4 |         0.3 |  0.7 |    0.06 |          3 |     0.59 | False |
| sphinx                | fix-certain              |    12.7 |        38.6 |  3.0 |    0.65 |          3 |     0.76 | False |
| sphinx                | fix-likely               |    18.1 |        51.7 |  2.9 |    0.82 |          3 |     1.01 | False |
| sphinx                | fix-unsafe               |    17.6 |        47.8 |  2.7 |    0.73 |          3 |      0.9 | False |
| sphinx                | infer-basedpyright       |    80.4 |       126.1 |  1.6 |    3.62 |          1 |     0.57 | False |
| sphinx                | infer-ty                 |    29.0 |        70.0 |  2.4 |    1.66 |          1 |     0.35 | False |
| sphinx                | infer-pyrefly            |    20.1 |        61.3 |  3.0 |    1.79 |          1 |     0.34 | False |
| sphinx                | census                   |     6.6 |        15.4 |  2.3 |    0.47 |          3 |     0.59 | False |
| sphinx                | coverage                 |     1.6 |         3.8 |  2.4 |    0.29 |          3 |     0.36 | False |
| sphinx                | timing                   |    15.2 |        24.0 |  1.6 |    0.47 |          2 |     0.59 | False |
| sphinx                | traced                   |    27.5 |       154.3 |  5.6 |     1.7 |          6 |      2.1 | False |
| sphinx                | tests-released           |    13.2 |        97.0 |  7.3 |    1.34 |          8 |     1.69 | False |
| sphinx                | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.65 | False |
| sphinx                | infer-union              |    32.4 |       152.6 |  4.7 |    3.38 |          2 |     0.71 | False |
| sphinx                | tests-infer-union        |    13.0 |        87.9 |  6.8 |    1.35 |          8 |     1.65 | False |
| sphinx                | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| sphinx                | types-released           |    12.9 |         7.4 |  0.6 |    0.33 |          1 |     0.41 | False |
| sphinx                | types-fix-certain        |     6.2 |         5.9 |  1.0 |    0.27 |          1 |     0.34 | False |
| sphinx                | types-fix-likely         |     4.2 |         4.1 |  1.0 |    0.27 |          1 |     0.34 | False |
| sphinx                | types-fix-unsafe         |     0.6 |         0.4 |  0.7 |    0.04 |          1 |     0.41 | False |
| sphinx                | types-infer-basedpyright |     5.4 |         5.2 |  1.0 |    0.26 |          1 |     0.32 | False |
| sphinx                | types-infer-ty           |     5.4 |         5.1 |  0.9 |    0.26 |          1 |     0.32 | False |
| sphinx                | types-infer-pyrefly      |     6.2 |         6.0 |  1.0 |    0.29 |          1 |     0.36 | False |
| sphinx                | types-infer-trace        |     4.1 |         3.9 |  1.0 |    0.29 |          1 |     0.34 | False |
| sphinx                | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| tox                   | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.32 | False |
| tox                   | fix-certain              |     3.8 |         8.8 |  2.3 |    0.34 |          3 |     0.42 | False |
| tox                   | fix-likely               |     6.0 |        12.4 |  2.1 |     0.4 |          3 |      0.5 | False |
| tox                   | fix-unsafe               |     6.6 |        12.1 |  1.8 |    0.38 |          2 |     0.55 | False |
| tox                   | infer-basedpyright       |    12.2 |        15.8 |  1.3 |     0.5 |          1 |     1.08 | False |
| tox                   | infer-ty                 |     6.4 |        12.7 |  2.0 |    0.36 |          1 |     0.44 | False |
| tox                   | infer-pyrefly            |     7.8 |        13.3 |  1.7 |    0.42 |          1 |     0.26 | False |
| tox                   | census                   |     1.8 |         3.1 |  1.7 |    0.26 |          2 |     0.32 | False |
| tox                   | coverage                 |     0.8 |         1.4 |  1.7 |    0.19 |          2 |     0.24 | False |
| tox                   | timing                   |     6.0 |         6.7 |  1.1 |    0.26 |          2 |     0.32 | False |
| tox                   | traced                   |    25.6 |       143.0 |  5.6 |    1.62 |          6 |     1.89 | False |
| tox                   | tests-released           |    16.8 |        89.6 |  5.3 |    1.39 |          8 |      1.7 | False |
| tox                   | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.75 | False |
| tox                   | infer-union              |     6.0 |        13.7 |  2.3 |    0.42 |          2 |     0.52 | False |
| tox                   | tests-infer-union        |    26.4 |       135.9 |  5.1 |    1.36 |          8 |     1.75 | False |
| tox                   | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| trio                  | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.42 | False |
| trio                  | fix-certain              |     8.3 |        15.6 |  1.9 |    0.48 |          2 |      0.6 | False |
| trio                  | fix-likely               |    10.8 |        22.3 |  2.1 |    0.67 |          3 |     0.84 | False |
| trio                  | fix-unsafe               |    12.1 |        19.9 |  1.6 |    0.54 |          2 |     0.77 | False |
| trio                  | infer-basedpyright       |    14.8 |        21.0 |  1.4 |    0.54 |          1 |     0.95 | False |
| trio                  | infer-ty                 |    27.2 |        28.6 |  1.1 |    0.77 |          1 |     0.77 | False |
| trio                  | infer-pyrefly            |    14.4 |        20.9 |  1.5 |    0.57 |          1 |     0.74 | False |
| trio                  | census                   |     3.8 |         6.7 |  1.8 |    0.34 |          2 |     0.42 | False |
| trio                  | coverage                 |     1.0 |         1.7 |  1.7 |    0.22 |          2 |     0.27 | False |
| trio                  | timing                   |     5.2 |         7.4 |  1.4 |    0.34 |          2 |     0.42 | False |
| trio                  | traced                   |    81.9 |        64.1 |  0.8 |    0.67 |          1 |     0.81 | False |
| trio                  | tests-released           |    92.1 |        44.6 |  0.5 |    0.62 |          1 |     0.81 | False |
| trio                  | tests-fix-certain        |    64.4 |        40.4 |  0.6 |    0.61 |          1 |     0.76 | False |
| trio                  | tests-fix-likely         |    57.9 |        43.2 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio                  | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.77 | False |
| trio                  | tests-infer-basedpyright |    57.4 |        39.0 |  0.7 |    0.62 |          1 |     0.77 | False |
| trio                  | tests-infer-ty           |    63.5 |        40.6 |  0.6 |    0.62 |          1 |     0.76 | False |
| trio                  | tests-infer-pyrefly      |    59.3 |        39.9 |  0.7 |    0.61 |          1 |     0.79 | False |
| trio                  | tests-infer-trace        |    55.3 |        38.7 |  0.7 |    0.57 |          1 |     0.71 | False |
| trio                  | infer-union              |    16.7 |        24.3 |  1.5 |    0.55 |          1 |     0.93 | False |
| trio                  | tests-infer-union        |    64.1 |        40.7 |  0.6 |    0.62 |          1 |     0.76 | False |
| trio                  | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| trio                  | types-released           |     1.8 |         2.4 |  1.3 |    0.25 |          2 |     0.31 | False |
| trio                  | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.3 | False |
| trio                  | types-fix-likely         |     1.6 |         2.4 |  1.5 |    0.24 |          2 |     0.29 | False |
| trio                  | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |      0.3 | False |
| trio                  | types-infer-basedpyright |     1.4 |         2.2 |  1.6 |    0.24 |          2 |      0.3 | False |
| trio                  | types-infer-ty           |     1.8 |         3.0 |  1.7 |    0.25 |          2 |     0.31 | False |
| trio                  | types-infer-pyrefly      |     3.0 |         3.6 |  1.2 |    0.27 |          2 |      0.3 | False |
| trio                  | types-infer-trace        |     2.0 |         3.5 |  1.8 |    0.27 |          2 |     0.32 | False |
| trio                  | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| langchain-core        | check                    |     3.6 |         7.1 |  2.0 |    0.41 |          2 |     0.51 | False |
| langchain-core        | fix-certain              |    10.8 |        19.3 |  1.8 |     0.6 |          2 |     0.74 | False |
| langchain-core        | fix-likely               |    19.7 |        32.7 |  1.7 |    0.85 |          3 |     1.06 | False |
| langchain-core        | fix-unsafe               |    12.3 |        24.8 |  2.0 |    0.66 |          2 |     0.82 | False |
| langchain-core        | infer-basedpyright       |    28.6 |        38.6 |  1.3 |    0.94 |          2 |     4.12 | False |
| langchain-core        | infer-ty                 |    23.7 |        42.4 |  1.8 |    1.56 |          1 |     1.02 | False |
| langchain-core        | infer-pyrefly            |    18.9 |        33.1 |  1.8 |    0.85 |          2 |     2.31 | False |
| langchain-core        | census                   |     1.6 |         1.0 |  0.6 |    0.06 |          2 |     0.51 | False |
| langchain-core        | coverage                 |     1.0 |         2.1 |  2.1 |    0.24 |          3 |      0.3 | False |
| langchain-core        | timing                   |     7.0 |        10.0 |  1.4 |    0.41 |          2 |     0.51 | False |
| langchain-core        | traced                   |    27.5 |        85.7 |  3.1 |    1.49 |          5 |     1.82 | False |
| langchain-core        | tests-released           |    16.2 |        40.8 |  2.5 |    1.19 |          5 |     1.49 | False |
| langchain-core        | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     1.49 | False |
| langchain-core        | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     1.49 | False |
| langchain-core        | infer-union              |    16.2 |        33.2 |  2.0 |    0.87 |          4 |     3.87 | False |
| langchain-core        | tests-infer-union        |     6.0 |        26.8 |  4.5 |    1.15 |          6 |     1.44 | False |
| langchain-core        | tests                    |     0.8 |         0.4 |  0.5 |     0.1 |          1 |      0.1 | False |
| langchain-core        | types-released           |     6.0 |         4.0 |  0.7 |    0.31 |          1 |     0.39 | False |
| langchain-core        | types-fix-certain        |     3.2 |         3.1 |  1.0 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-fix-likely         |     3.6 |         3.5 |  1.0 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.34 | False |
| langchain-core        | types-infer-basedpyright |     3.0 |         2.8 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-infer-ty           |     3.0 |         2.9 |  1.0 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-infer-pyrefly      |     3.8 |         3.6 |  0.9 |    0.26 |          1 |     0.32 | False |
| langchain-core        | types-infer-trace        |     4.8 |         3.6 |  0.8 |    0.28 |          1 |     0.34 | False |
| langchain-core        | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| matplotlib            | check                    |    18.4 |         0.4 |  0.0 |     0.1 |          3 |     1.95 | False |
| matplotlib            | fix-certain              |   123.1 |       242.9 |  2.0 |    1.84 |          3 |     2.35 | False |
| matplotlib            | fix-likely               |   102.8 |       261.6 |  2.5 |    2.02 |          3 |     2.59 | False |
| matplotlib            | fix-unsafe               |   110.2 |       254.0 |  2.3 |    2.03 |          3 |     2.57 | False |
| matplotlib            | infer-basedpyright       |   201.1 |       518.4 |  2.6 |    7.87 |          1 |     3.07 | False |
| matplotlib            | infer-ty                 |   165.1 |       369.4 |  2.2 |    3.94 |          1 |     2.49 | False |
| matplotlib            | infer-pyrefly            |   207.4 |       386.2 |  1.9 |    4.51 |          1 |     2.77 | False |
| matplotlib            | census                   |    37.7 |        85.6 |  2.3 |     1.5 |          3 |     1.95 | False |
| matplotlib            | coverage                 |     2.8 |         7.4 |  2.6 |    0.48 |          3 |      0.6 | False |
| matplotlib            | timing                   |   132.3 |       169.9 |  1.3 |    1.49 |          2 |     1.94 | False |
| healthchecks          | check                    |     3.2 |         8.9 |  2.8 |     0.6 |          3 |     0.72 | False |
| healthchecks          | fix-certain              |     9.6 |        25.6 |  2.7 |    0.76 |          3 |     0.92 | False |
| healthchecks          | fix-likely               |    17.9 |        47.8 |  2.7 |    0.99 |          3 |      1.2 | False |
| healthchecks          | fix-unsafe               |    14.7 |        37.1 |  2.5 |    0.85 |          3 |     1.04 | False |
| healthchecks          | infer-basedpyright       |    33.1 |        98.4 |  3.0 |    3.36 |          1 |      1.4 | False |
| healthchecks          | infer-ty                 |    21.7 |        58.4 |  2.7 |    1.55 |          1 |     0.96 | False |
| healthchecks          | infer-pyrefly            |    20.5 |        58.4 |  2.8 |    1.76 |          1 |     1.09 | False |
| healthchecks          | census                   |     4.0 |         1.1 |  0.3 |    0.06 |          3 |     0.72 | False |
| healthchecks          | coverage                 |     1.6 |         3.2 |  2.0 |    0.23 |          2 |     0.29 | False |
| healthchecks          | timing                   |    12.8 |        19.1 |  1.5 |     0.6 |          2 |     0.72 | False |
| healthchecks          | tests-released           |    22.1 |        17.5 |  0.8 |    0.18 |          1 |     0.17 | False |
| healthchecks          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| healthchecks          | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| healthchecks          | infer-union              |    49.0 |       137.4 |  2.8 |    2.66 |          1 |     1.08 | False |
| healthchecks          | tests-infer-union        |    18.6 |        16.3 |  0.9 |    0.14 |          1 |     0.19 | False |
| healthchecks          | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| healthchecks          | types-released           |     8.2 |         4.8 |  0.6 |    0.35 |          1 |     0.37 | False |
| healthchecks          | types-fix-certain        |     4.6 |         4.1 |  0.9 |    0.29 |          1 |     0.35 | False |
| healthchecks          | types-fix-likely         |     3.8 |         3.6 |  0.9 |    0.33 |          1 |     0.39 | False |
| healthchecks          | types-fix-unsafe         |     5.3 |         4.7 |  0.9 |    0.33 |          1 |     0.36 | False |
| healthchecks          | types-infer-basedpyright |     3.4 |         3.2 |  0.9 |    0.28 |          1 |     0.35 | False |
| healthchecks          | types-infer-ty           |     4.2 |         4.1 |  1.0 |    0.28 |          1 |     0.35 | False |
| healthchecks          | types-infer-pyrefly      |     5.7 |         4.7 |  0.8 |    0.29 |          1 |     0.41 | False |
| healthchecks          | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| healthchecks          | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mealie                | check                    |    11.6 |        19.7 |  1.7 |    1.82 |          2 |     2.25 | False |
| mealie                | fix-certain              |    83.6 |        81.6 |  1.0 |    2.24 |          1 |     2.71 | False |
| mealie                | fix-likely               |    41.3 |        74.9 |  1.8 |    2.35 |          2 |     2.94 | False |
| mealie                | fix-unsafe               |    46.0 |        76.6 |  1.7 |    2.34 |          2 |     2.92 | False |
| mealie                | infer-basedpyright       |    62.4 |        83.3 |  1.3 |    2.35 |          1 |     1.47 | False |
| mealie                | infer-ty                 |    61.0 |        83.9 |  1.4 |    2.35 |          1 |     1.46 | False |
| mealie                | infer-pyrefly            |    57.9 |        83.4 |  1.4 |    2.35 |          1 |     1.46 | False |
| mealie                | census                   |    10.4 |         1.0 |  0.1 |    0.05 |          2 |     2.25 | False |
| mealie                | coverage                 |     1.2 |         2.7 |  2.3 |    0.24 |          3 |     0.29 | False |
| mealie                | timing                   |    70.8 |        44.3 |  0.6 |    1.83 |          1 |     2.26 | False |
| mealie                | traced                   |    99.2 |       345.9 |  3.5 |    4.56 |          5 |     5.49 | False |
| mealie                | tests-released           |    77.7 |       318.4 |  4.1 |    3.97 |          2 |      9.4 | False |
| mealie                | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-fix-likely         |     0.6 |         0.2 |  0.3 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | infer-union              |    44.9 |        82.1 |  1.8 |    2.36 |          2 |     2.95 | False |
| mealie                | tests-infer-union        |    79.8 |       312.9 |  3.9 |    4.14 |          5 |     5.04 | False |
| mealie                | tests                    |     0.4 |         0.3 |  0.7 |     0.1 |          1 |      0.1 | False |
| mealie                | types-released           |     2.6 |         1.9 |  0.7 |    0.22 |          1 |     0.25 | False |
| mealie                | types-fix-certain        |     2.2 |         2.0 |  0.9 |    0.19 |          1 |     0.24 | False |
| mealie                | types-fix-likely         |     2.5 |         1.9 |  0.8 |    0.17 |          1 |     0.22 | False |
| mealie                | types-fix-unsafe         |     2.0 |         0.9 |  0.5 |    0.14 |          1 |     0.17 | False |
| mealie                | types-infer-basedpyright |     3.1 |         2.5 |  0.8 |    0.17 |          1 |     0.25 | False |
| mealie                | types-infer-ty           |     2.0 |         1.8 |  0.9 |    0.22 |          1 |     0.21 | False |
| mealie                | types-infer-pyrefly      |     1.8 |         1.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| mealie                | types-infer-trace        |     2.6 |         2.1 |  0.8 |    0.18 |          1 |     0.22 | False |
| mealie                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| llms-from-scratch     | check                    |     5.8 |         0.3 |  0.1 |    0.06 |          2 |     0.94 | False |
| llms-from-scratch     | fix-certain              |    17.2 |        33.0 |  1.9 |    0.88 |          2 |      1.1 | False |
| llms-from-scratch     | fix-likely               |    39.0 |        71.7 |  1.8 |    0.99 |          2 |     1.24 | False |
| llms-from-scratch     | fix-unsafe               |    19.2 |        38.0 |  2.0 |    0.93 |          2 |     1.16 | False |
| llms-from-scratch     | infer-basedpyright       |    34.6 |        50.8 |  1.5 |    0.94 |          1 |     1.58 | False |
| llms-from-scratch     | infer-ty                 |    23.7 |        46.8 |  2.0 |    0.94 |          1 |     0.77 | False |
| llms-from-scratch     | infer-pyrefly            |    26.2 |        46.8 |  1.8 |    0.99 |          1 |     0.86 | False |
| llms-from-scratch     | census                   |     9.8 |        16.0 |  1.6 |    0.75 |          2 |     0.94 | False |
| llms-from-scratch     | coverage                 |     1.2 |         2.7 |  2.3 |    0.28 |          3 |     0.35 | False |
| llms-from-scratch     | timing                   |    35.5 |        33.9 |  1.0 |    0.75 |          1 |     0.94 | False |
| readthedocs           | check                    |     8.0 |        18.2 |  2.3 |    1.31 |          3 |     1.65 | False |
| readthedocs           | fix-certain              |    22.5 |        54.2 |  2.4 |     1.5 |          2 |     1.94 | False |
| readthedocs           | fix-likely               |    35.3 |        96.5 |  2.7 |    1.82 |          3 |     2.27 | False |
| readthedocs           | fix-unsafe               |    26.1 |        70.1 |  2.7 |    1.68 |          3 |     2.09 | False |
| readthedocs           | infer-basedpyright       |    52.4 |        99.0 |  1.9 |    1.84 |          1 |     1.12 | False |
| readthedocs           | infer-ty                 |    45.4 |        96.2 |  2.1 |    1.81 |          1 |     1.12 | False |
| readthedocs           | infer-pyrefly            |    52.5 |        98.5 |  1.9 |    1.79 |          1 |     1.11 | False |
| readthedocs           | census                   |     3.2 |         2.0 |  0.6 |     0.1 |          3 |     1.65 | False |
| readthedocs           | coverage                 |     1.8 |         4.7 |  2.6 |    0.34 |          3 |     0.42 | False |
| readthedocs           | timing                   |    29.9 |        42.2 |  1.4 |    1.32 |          2 |     1.65 | False |
| polar                 | check                    |     6.8 |         0.4 |  0.1 |    0.08 |          3 |     1.31 | False |
| polar                 | fix-certain              |    24.3 |        72.3 |  3.0 |     1.3 |          3 |     1.62 | False |
| polar                 | fix-likely               |    32.0 |        97.0 |  3.0 |    1.78 |          4 |      2.2 | False |
| polar                 | fix-unsafe               |    34.0 |        99.7 |  2.9 |    1.57 |          4 |     1.95 | False |
| polar                 | infer-basedpyright       |   218.7 |       297.8 |  1.4 |    3.78 |          1 |     0.77 | False |
| polar                 | infer-ty                 |    71.3 |       166.4 |  2.3 |    3.07 |          1 |     0.78 | False |
| polar                 | infer-pyrefly            |    55.6 |       150.1 |  2.7 |    3.41 |          1 |     1.17 | False |
| polar                 | census                   |    13.0 |        32.2 |  2.5 |    1.06 |          3 |     1.31 | False |
| polar                 | coverage                 |     3.0 |         9.1 |  3.0 |    0.46 |          3 |     0.57 | False |
| polar                 | timing                   |    37.1 |        53.1 |  1.4 |    1.06 |          2 |     1.31 | False |
| beets                 | check                    |     1.8 |         3.5 |  1.9 |    0.29 |          2 |     0.36 | False |
| beets                 | fix-certain              |     5.5 |        10.1 |  1.8 |    0.37 |          2 |     0.45 | False |
| beets                 | fix-likely               |     7.4 |        13.3 |  1.8 |    0.44 |          2 |     0.56 | False |
| beets                 | fix-unsafe               |    12.2 |        14.2 |  1.2 |    0.39 |          2 |     0.49 | False |
| beets                 | infer-basedpyright       |     8.1 |        13.5 |  1.7 |     0.4 |          1 |     0.28 | False |
| beets                 | infer-ty                 |    11.5 |        15.0 |  1.3 |    0.47 |          1 |     0.24 | False |
| beets                 | infer-pyrefly            |     8.4 |        13.2 |  1.6 |    0.39 |          1 |     0.24 | False |
| beets                 | census                   |     0.8 |         0.6 |  0.7 |    0.04 |          2 |     0.36 | False |
| beets                 | coverage                 |     1.0 |         1.6 |  1.6 |     0.2 |          2 |     0.25 | False |
| beets                 | timing                   |     5.2 |         7.5 |  1.4 |    0.29 |          2 |     0.36 | False |
| beets                 | traced                   |    24.0 |       106.8 |  4.5 |    2.05 |          6 |     2.46 | False |
| beets                 | tests-released           |    21.1 |        78.1 |  3.7 |     1.8 |          1 |      2.9 | False |
| beets                 | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-basedpyright |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | infer-union              |     9.1 |        14.8 |  1.6 |     0.4 |          1 |     0.17 | False |
| beets                 | tests-infer-union        |    13.4 |        75.2 |  5.6 |    1.79 |          7 |     2.14 | False |
| beets                 | tests                    |     0.8 |         0.4 |  0.5 |     0.1 |          1 |      0.1 | False |
| beets                 | types-released           |     4.2 |         3.2 |  0.8 |    0.26 |          1 |     0.27 | False |
| beets                 | types-fix-certain        |     4.6 |         3.6 |  0.8 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-likely         |     4.4 |         3.5 |  0.8 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-unsafe         |     4.0 |         3.5 |  0.9 |    0.22 |          1 |     0.14 | False |
| beets                 | types-infer-basedpyright |     2.6 |         2.5 |  1.0 |    0.22 |          1 |     0.27 | False |
| beets                 | types-infer-ty           |     3.2 |         3.0 |  0.9 |    0.22 |          1 |     0.27 | False |
| beets                 | types-infer-pyrefly      |     2.6 |         2.5 |  1.0 |    0.21 |          1 |     0.26 | False |
| beets                 | types-infer-trace        |     3.7 |         3.0 |  0.8 |    0.24 |          1 |     0.27 | False |
| beets                 | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| ctfd                  | check                    |     4.4 |         6.1 |  1.4 |     0.5 |          2 |     0.62 | False |
| ctfd                  | fix-certain              |     7.4 |        12.7 |  1.7 |    0.58 |          2 |     0.72 | False |
| ctfd                  | fix-likely               |     7.2 |        14.3 |  2.0 |    0.62 |          2 |     0.77 | False |
| ctfd                  | fix-unsafe               |    11.6 |        20.9 |  1.8 |    0.62 |          2 |     0.77 | False |
| ctfd                  | infer-basedpyright       |     9.6 |        18.3 |  1.9 |    0.63 |          1 |     1.56 | False |
| ctfd                  | infer-ty                 |     9.8 |        18.5 |  1.9 |    0.63 |          1 |     0.57 | False |
| ctfd                  | infer-pyrefly            |     9.8 |        18.1 |  1.8 |    0.63 |          1 |     0.62 | False |
| ctfd                  | census                   |     4.0 |         0.8 |  0.2 |    0.05 |          2 |     0.62 | False |
| ctfd                  | coverage                 |     1.2 |         1.6 |  1.3 |     0.2 |          1 |     0.25 | False |
| ctfd                  | timing                   |     7.0 |         9.0 |  1.3 |     0.5 |          2 |     0.62 | False |
| babybuddy             | check                    |     5.1 |         7.7 |  1.5 |    0.64 |          2 |      0.8 | False |
| babybuddy             | fix-certain              |    13.1 |        18.7 |  1.4 |    0.77 |          2 |     0.97 | False |
| babybuddy             | fix-likely               |    14.5 |        25.7 |  1.8 |    0.87 |          2 |     1.09 | False |
| babybuddy             | fix-unsafe               |    10.5 |        21.4 |  2.0 |    0.81 |          2 |     1.01 | False |
| babybuddy             | infer-basedpyright       |    18.9 |        29.5 |  1.6 |    0.93 |          1 |     0.54 | False |
| babybuddy             | infer-ty                 |    22.7 |        28.5 |  1.3 |    0.87 |          1 |     0.54 | False |
| babybuddy             | infer-pyrefly            |    21.3 |        29.2 |  1.4 |    0.87 |          1 |     0.54 | False |
| babybuddy             | census                   |     1.0 |         0.8 |  0.8 |    0.05 |          2 |      0.8 | False |
| babybuddy             | coverage                 |     1.0 |         1.6 |  1.6 |    0.21 |          2 |     0.26 | False |
| babybuddy             | timing                   |    23.4 |        17.7 |  0.8 |    0.66 |          1 |     0.81 | False |
| babybuddy             | tests-released           |    46.9 |        37.6 |  0.8 |    0.26 |          1 |     0.25 | False |
| babybuddy             | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.26 | False |
| babybuddy             | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| babybuddy             | infer-union              |    16.3 |        31.1 |  1.9 |    0.94 |          1 |     0.55 | False |
| babybuddy             | tests-infer-union        |    35.3 |        31.8 |  0.9 |    0.23 |          1 |     0.26 | False |
| babybuddy             | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| inventree             | check                    |    10.8 |         0.4 |  0.0 |    0.08 |          3 |     2.29 | False |
| inventree             | fix-certain              |    44.7 |        94.5 |  2.1 |    2.18 |          2 |     2.71 | False |
| inventree             | fix-likely               |    97.5 |       152.3 |  1.6 |    2.49 |          2 |      3.1 | False |
| inventree             | fix-unsafe               |    82.3 |       146.3 |  1.8 |    2.49 |          2 |     2.99 | False |
| inventree             | infer-basedpyright       |   180.7 |       304.0 |  1.7 |    6.66 |          1 |     1.58 | False |
| inventree             | infer-ty                 |   117.1 |       199.2 |  1.7 |    4.22 |          1 |     1.57 | False |
| inventree             | infer-pyrefly            |   115.0 |       189.8 |  1.7 |     3.9 |          1 |     1.59 | False |
| inventree             | census                   |    18.4 |        36.7 |  2.0 |    1.82 |          3 |     2.29 | False |
| inventree             | coverage                 |     2.0 |         5.5 |  2.8 |    0.39 |          3 |     0.47 | False |
| inventree             | timing                   |    76.6 |        86.3 |  1.1 |    1.81 |          2 |     2.29 | False |
| inventree             | tests-released           |   900.9 |       717.7 |  0.8 |    0.71 |          1 |     0.74 | False |
| inventree             | tests-fix-certain        |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-fix-likely         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-infer-basedpyright |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-infer-ty           |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-infer-pyrefly      |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.92 | False |
| inventree             | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| inventree             | infer-union              |   208.8 |       412.8 |  2.0 |    5.44 |          1 |     1.61 | False |
| inventree             | tests-infer-union        |   901.0 |       687.6 |  0.8 |    0.64 |          1 |     0.92 | False |
| inventree             | tests                    |     1.0 |         0.6 |  0.6 |     0.1 |          1 |      0.1 | False |
| yt-dlp                | check                    |     9.8 |         0.5 |  0.1 |    0.09 |          3 |     1.19 | False |
| yt-dlp                | fix-certain              |    31.9 |        70.4 |  2.2 |     1.1 |          2 |     1.34 | False |
| yt-dlp                | fix-likely               |    48.7 |        95.0 |  2.0 |    1.32 |          3 |     1.65 | False |
| yt-dlp                | fix-unsafe               |    40.1 |        89.7 |  2.2 |    1.38 |          2 |     1.72 | False |
| yt-dlp                | infer-basedpyright       |    45.7 |       111.3 |  2.4 |    1.46 |          2 |     1.79 | False |
| yt-dlp                | infer-ty                 |    53.7 |       103.3 |  1.9 |    1.43 |          1 |     0.89 | False |
| yt-dlp                | infer-pyrefly            |    57.5 |       114.4 |  2.0 |    1.45 |          2 |      1.8 | False |
| yt-dlp                | census                   |    18.8 |        30.9 |  1.6 |    0.94 |          3 |     1.19 | False |
| yt-dlp                | coverage                 |     2.8 |         8.8 |  3.1 |    0.47 |          3 |     0.59 | False |
| yt-dlp                | timing                   |    37.7 |        50.6 |  1.3 |    0.94 |          2 |     1.19 | False |
| yt-dlp                | traced                   |   178.5 |       175.3 |  1.0 |    1.48 |          1 |     1.77 | False |
| yt-dlp                | tests-released           |   145.6 |        82.5 |  0.6 |    0.29 |          1 |      1.0 | False |
| yt-dlp                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-unsafe         |     1.1 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-basedpyright |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-pyrefly      |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-trace        |     1.1 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | infer-union              |   101.6 |       151.2 |  1.5 |    1.51 |          1 |     0.94 | False |
| yt-dlp                | tests-infer-union        |   105.9 |        63.8 |  0.6 |    0.26 |          1 |     0.32 | False |
| yt-dlp                | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| pint                  | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.52 | False |
| pint                  | fix-certain              |     7.4 |        14.8 |  2.0 |    0.47 |          2 |     0.57 | False |
| pint                  | fix-likely               |     9.2 |        18.5 |  2.0 |    0.52 |          3 |     0.65 | False |
| pint                  | fix-unsafe               |    14.2 |        21.4 |  1.5 |    0.52 |          2 |      0.7 | False |
| pint                  | infer-basedpyright       |    17.8 |        25.7 |  1.4 |    0.57 |          1 |     1.71 | False |
| pint                  | infer-ty                 |    29.7 |        25.3 |  0.9 |    0.55 |          1 |     0.35 | False |
| pint                  | infer-pyrefly            |    27.5 |        24.9 |  0.9 |    0.53 |          1 |      0.8 | False |
| pint                  | census                   |     5.0 |         8.6 |  1.7 |    0.42 |          2 |     0.52 | False |
| pint                  | coverage                 |     1.0 |         1.8 |  1.8 |    0.23 |          2 |     0.29 | False |
| pint                  | timing                   |     6.2 |         8.5 |  1.4 |    0.42 |          2 |     0.52 | False |
| pint                  | traced                   |    47.5 |        51.6 |  1.1 |    0.53 |          1 |     0.66 | False |
| pint                  | tests-released           |    43.2 |        30.9 |  0.7 |    0.15 |          1 |      0.2 | False |
| pint                  | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-pyrefly      |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.19 | False |
| pint                  | infer-union              |    21.0 |        29.7 |  1.4 |    0.58 |          1 |     1.36 | False |
| pint                  | tests-infer-union        |    34.4 |        30.7 |  0.9 |    0.15 |          1 |     0.19 | False |
| pint                  | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| pint                  | types-released           |     5.8 |         9.5 |  1.6 |    0.54 |          2 |     0.67 | False |
| pint                  | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.67 | False |
| pint                  | types-fix-likely         |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     0.67 | False |
| pint                  | types-fix-unsafe         |     5.6 |         9.3 |  1.7 |    0.55 |          2 |      0.7 | False |
| pint                  | types-infer-basedpyright |     7.8 |        13.3 |  1.7 |    0.54 |          2 |     0.67 | False |
| pint                  | types-infer-ty           |    10.6 |        15.4 |  1.5 |    0.54 |          2 |     0.69 | False |
| pint                  | types-infer-pyrefly      |     7.0 |        10.0 |  1.4 |    0.54 |          2 |     0.69 | False |
| pint                  | types-infer-trace        |     6.6 |         9.8 |  1.5 |    0.55 |          2 |     0.67 | False |
| pint                  | types                    |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| altair                | check                    |     8.4 |        12.0 |  1.4 |    0.86 |          2 |     1.07 | False |
| altair                | fix-certain              |    19.3 |        26.6 |  1.4 |    0.98 |          2 |     1.22 | False |
| altair                | fix-likely               |    20.0 |        28.3 |  1.4 |    1.05 |          2 |     1.31 | False |
| altair                | fix-unsafe               |    28.0 |        32.2 |  1.2 |    1.06 |          1 |     1.41 | False |
| altair                | infer-basedpyright       |    36.4 |        38.8 |  1.1 |    1.15 |          1 |     0.72 | False |
| altair                | infer-ty                 |    33.5 |        35.1 |  1.0 |    1.06 |          2 |     1.32 | False |
| altair                | infer-pyrefly            |    44.5 |        47.0 |  1.1 |    1.17 |          1 |      1.4 | False |
| altair                | census                   |     1.0 |         0.8 |  0.8 |    0.11 |          2 |     1.07 | False |
| altair                | coverage                 |     1.6 |         2.5 |  1.6 |    0.29 |          2 |     0.36 | False |
| altair                | timing                   |    14.6 |        16.9 |  1.2 |    0.86 |          2 |     1.07 | False |
| altair                | traced                   |    39.1 |       172.4 |  4.4 |    4.51 |          6 |     6.59 | False |
| altair                | tests-released           |    19.2 |       123.3 |  6.4 |    3.71 |          8 |     5.74 | False |
| altair                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     4.77 | False |
| altair                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     4.77 | False |
| altair                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     4.77 | False |
| altair                | tests-infer-basedpyright |    18.6 |       134.5 |  7.2 |    3.81 |          8 |     4.69 | False |
| altair                | tests-infer-ty           |    21.8 |       148.6 |  6.8 |     4.9 |          8 |     4.62 | False |
| altair                | tests-infer-pyrefly      |    17.4 |       118.5 |  6.8 |    3.95 |          8 |     4.64 | False |
| altair                | tests-infer-trace        |    20.6 |       148.6 |  7.2 |    3.85 |          8 |     4.67 | False |
| altair                | infer-union              |    23.1 |        33.9 |  1.5 |    1.17 |          2 |     3.25 | False |
| altair                | tests-infer-union        |    22.4 |       152.1 |  6.8 |    4.23 |          7 |     4.77 | False |
| altair                | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| altair                | types-released           |    11.7 |         7.0 |  0.6 |    0.43 |          1 |     0.52 | False |
| altair                | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.52 | False |
| altair                | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.52 | False |
| altair                | types-fix-unsafe         |     2.8 |         2.8 |  1.0 |    0.38 |          1 |     0.47 | False |
| altair                | types-infer-basedpyright |     4.8 |         4.8 |  1.0 |    0.39 |          1 |     0.49 | False |
| altair                | types-infer-ty           |     5.4 |         5.3 |  1.0 |    0.38 |          1 |     0.47 | False |
| altair                | types-infer-pyrefly      |    13.1 |         9.2 |  0.7 |    0.38 |          1 |     0.47 | False |
| altair                | types-infer-trace        |     4.3 |         4.2 |  1.0 |    0.41 |          1 |     0.49 | False |
| altair                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| seaborn               | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.97 | False |
| seaborn               | fix-certain              |    16.7 |        26.6 |  1.6 |    0.93 |          2 |     1.16 | False |
| seaborn               | fix-likely               |    16.8 |        29.6 |  1.8 |    0.98 |          2 |     1.22 | False |
| seaborn               | fix-unsafe               |    42.1 |        32.8 |  0.8 |    0.97 |          2 |     1.21 | False |
| seaborn               | infer-basedpyright       |    43.2 |        45.1 |  1.0 |     1.1 |          1 |     2.03 | False |
| seaborn               | infer-ty                 |    23.8 |        36.0 |  1.5 |    0.99 |          1 |     0.92 | False |
| seaborn               | infer-pyrefly            |    24.7 |        37.6 |  1.5 |     1.0 |          1 |     1.04 | False |
| seaborn               | census                   |     6.8 |         9.7 |  1.4 |    0.78 |          2 |     0.97 | False |
| seaborn               | coverage                 |     1.2 |         1.9 |  1.6 |    0.21 |          2 |     0.26 | False |
| seaborn               | timing                   |    11.8 |        15.2 |  1.3 |    0.78 |          2 |     0.97 | False |
| seaborn               | traced                   |    78.0 |       471.2 |  6.0 |    3.37 |          8 |     4.27 | False |
| seaborn               | tests-released           |    45.3 |       413.1 |  9.1 |    3.11 |          8 |     3.84 | False |
| seaborn               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | infer-union              |    91.4 |       144.7 |  1.6 |    2.99 |          2 |     3.95 | False |
| seaborn               | tests-infer-union        |    42.3 |       412.0 |  9.7 |    3.09 |          8 |     3.89 | False |
| seaborn               | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| seaborn               | types-released           |     1.4 |         1.1 |  0.8 |    0.17 |          1 |     0.21 | False |
| seaborn               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| seaborn               | types-fix-likely         |     1.4 |         1.1 |  0.8 |    0.16 |          1 |      0.2 | False |
| seaborn               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| seaborn               | types-infer-basedpyright |     1.4 |         0.9 |  0.6 |    0.15 |          1 |     0.19 | False |
| seaborn               | types-infer-ty           |     1.0 |         0.7 |  0.7 |    0.15 |          1 |     0.19 | False |
| seaborn               | types-infer-pyrefly      |    20.3 |         1.0 |  0.0 |    0.17 |          1 |     0.19 | False |
| seaborn               | types-infer-trace        |     1.2 |         1.0 |  0.8 |    0.15 |          1 |     0.19 | False |
| seaborn               | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| aiohttp               | check                    |     2.0 |         3.6 |  1.8 |    0.26 |          2 |     0.32 | False |
| aiohttp               | fix-certain              |     5.6 |        13.3 |  2.4 |    0.37 |          3 |     0.45 | False |
| aiohttp               | fix-likely               |     6.0 |        13.5 |  2.2 |    0.44 |          2 |     0.55 | False |
| aiohttp               | fix-unsafe               |     7.1 |        13.8 |  1.9 |    0.38 |          2 |     0.49 | False |
| aiohttp               | infer-basedpyright       |    12.4 |        18.5 |  1.5 |    0.43 |          1 |     0.27 | False |
| aiohttp               | infer-ty                 |    16.7 |        20.4 |  1.2 |    0.59 |          1 |     0.36 | False |
| aiohttp               | infer-pyrefly            |    13.3 |        17.6 |  1.3 |    0.43 |          1 |     0.27 | False |
| aiohttp               | census                   |     1.4 |         0.6 |  0.4 |    0.04 |          2 |     0.32 | False |
| aiohttp               | coverage                 |     0.8 |         1.6 |  2.0 |    0.21 |          2 |     0.25 | False |
| aiohttp               | timing                   |     6.0 |         7.3 |  1.2 |    0.26 |          2 |     0.32 | False |
| aiohttp               | traced                   |   109.5 |       723.4 |  6.6 |    2.99 |          1 |     3.74 | False |
| aiohttp               | tests-released           |    88.1 |       645.8 |  7.3 |    2.61 |          1 |     3.25 | False |
| aiohttp               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | infer-union              |    10.7 |        20.1 |  1.9 |     0.5 |          1 |     0.31 | False |
| aiohttp               | tests-infer-union        |   102.6 |       608.8 |  5.9 |    2.58 |          1 |     3.22 | False |
| aiohttp               | tests                    |     0.6 |         0.3 |  0.5 |     0.1 |          1 |      0.1 | False |
| websockets            | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.27 | False |
| websockets            | fix-certain              |     2.4 |         5.0 |  2.1 |    0.31 |          2 |     0.39 | False |
| websockets            | fix-likely               |     3.4 |         7.1 |  2.1 |    0.31 |          3 |     0.39 | False |
| websockets            | fix-unsafe               |     3.5 |         6.8 |  1.9 |    0.31 |          2 |     0.44 | False |
| websockets            | infer-basedpyright       |     7.8 |         9.9 |  1.3 |    0.33 |          1 |     0.35 | False |
| websockets            | infer-ty                 |    11.6 |         8.9 |  0.8 |    0.31 |          1 |     0.21 | False |
| websockets            | infer-pyrefly            |    10.7 |         8.8 |  0.8 |    0.32 |          1 |      0.2 | False |
| websockets            | census                   |     1.8 |         2.7 |  1.5 |    0.22 |          2 |     0.27 | False |
| websockets            | coverage                 |     0.6 |         1.0 |  1.7 |    0.18 |          2 |     0.22 | False |
| websockets            | timing                   |     2.4 |         3.2 |  1.3 |    0.22 |          2 |     0.27 | False |
| websockets            | traced                   |    50.4 |        16.8 |  0.3 |    0.36 |          1 |     0.44 | False |
| websockets            | tests-released           |    28.0 |         5.9 |  0.2 |    0.16 |          1 |     0.19 | False |
| websockets            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| websockets            | infer-union              |     4.0 |         8.6 |  2.1 |    0.29 |          1 |     0.18 | False |
| websockets            | tests-infer-union        |    32.4 |         5.7 |  0.2 |    0.15 |          1 |     0.19 | False |
| websockets            | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| websockets            | types-released           |     1.0 |         0.7 |  0.7 |    0.12 |          1 |     0.15 | False |
| websockets            | types-fix-certain        |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types-fix-likely         |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| websockets            | types-infer-basedpyright |     1.6 |         1.2 |  0.7 |    0.11 |          1 |     0.15 | False |
| websockets            | types-infer-ty           |     1.2 |         0.8 |  0.7 |    0.12 |          1 |     0.14 | False |
| websockets            | types-infer-pyrefly      |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types-infer-trace        |     1.2 |         0.9 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| anyio                 | check                    |     1.4 |         2.2 |  1.6 |    0.23 |          2 |     0.29 | False |
| anyio                 | fix-certain              |     3.6 |         6.1 |  1.7 |    0.32 |          2 |      0.4 | False |
| anyio                 | fix-likely               |     3.8 |         7.4 |  1.9 |    0.32 |          2 |      0.4 | False |
| anyio                 | fix-unsafe               |    10.2 |         8.7 |  0.9 |    0.32 |          2 |     0.39 | False |
| anyio                 | infer-basedpyright       |     7.0 |         9.8 |  1.4 |    0.37 |          1 |      0.4 | False |
| anyio                 | infer-ty                 |     7.6 |         9.9 |  1.3 |    0.36 |          1 |     0.22 | False |
| anyio                 | infer-pyrefly            |     5.2 |         8.4 |  1.6 |    0.32 |          1 |     0.23 | False |
| anyio                 | census                   |     0.6 |         0.5 |  0.8 |    0.04 |          2 |     0.29 | False |
| anyio                 | coverage                 |     1.0 |         1.3 |  1.3 |    0.18 |          1 |     0.22 | False |
| anyio                 | timing                   |     3.6 |         4.3 |  1.2 |    0.23 |          2 |     0.29 | False |
| anyio                 | traced                   |   138.6 |        59.5 |  0.4 |    0.36 |          1 |     0.45 | False |
| anyio                 | tests-released           |   124.2 |        50.8 |  0.4 |    0.29 |          1 |     0.34 | False |
| anyio                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-ty           |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | infer-union              |     4.8 |         8.5 |  1.8 |    0.32 |          1 |      0.4 | False |
| anyio                 | tests-infer-union        |   136.6 |        49.7 |  0.4 |    0.27 |          1 |     0.34 | False |
| anyio                 | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| zarr                  | check                    |     2.0 |         4.6 |  2.3 |    0.33 |          2 |     0.41 | False |
| zarr                  | fix-certain              |     4.8 |        12.0 |  2.5 |    0.42 |          3 |     0.52 | False |
| zarr                  | fix-likely               |     6.6 |        16.2 |  2.5 |    0.47 |          3 |     0.59 | False |
| zarr                  | fix-unsafe               |    12.3 |        18.2 |  1.5 |    0.47 |          2 |     0.71 | False |
| zarr                  | infer-basedpyright       |    25.3 |        25.8 |  1.0 |    0.67 |          1 |     1.69 | False |
| zarr                  | infer-ty                 |    20.6 |        22.0 |  1.1 |    0.57 |          1 |     0.76 | False |
| zarr                  | infer-pyrefly            |    21.8 |        23.3 |  1.1 |    0.66 |          1 |     0.81 | False |
| zarr                  | census                   |     0.6 |         0.5 |  0.8 |    0.05 |          2 |     0.41 | False |
| zarr                  | coverage                 |     0.8 |         1.7 |  2.1 |    0.21 |          2 |     0.26 | False |
| zarr                  | timing                   |     6.0 |         8.3 |  1.4 |    0.33 |          2 |     0.41 | False |
| zarr                  | traced                   |   189.7 |       265.0 |  1.4 |    2.56 |          2 |     3.05 | False |
| zarr                  | tests-released           |   176.8 |       234.0 |  1.3 |    2.26 |          2 |      2.9 | False |
| zarr                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | tests-infer-trace        |     0.8 |         0.4 |  0.5 |    0.03 |          4 |     2.86 | False |
| zarr                  | infer-union              |    13.1 |        23.9 |  1.8 |    0.58 |          1 |     0.84 | False |
| zarr                  | tests-infer-union        |   107.4 |       206.9 |  1.9 |    2.29 |          4 |     2.86 | False |
| zarr                  | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| joblib                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.46 | False |
| joblib                | fix-certain              |     5.0 |         9.7 |  1.9 |    0.42 |          2 |     0.52 | False |
| joblib                | fix-likely               |     6.4 |        12.6 |  2.0 |    0.45 |          2 |     0.56 | False |
| joblib                | fix-unsafe               |    11.4 |        13.8 |  1.2 |    0.45 |          2 |     0.61 | False |
| joblib                | infer-basedpyright       |    11.0 |        15.9 |  1.4 |    0.49 |          1 |      0.3 | False |
| joblib                | infer-ty                 |     8.0 |        13.7 |  1.7 |    0.46 |          1 |     0.28 | False |
| joblib                | infer-pyrefly            |     8.6 |        14.1 |  1.6 |    0.46 |          1 |     0.29 | False |
| joblib                | census                   |     4.2 |         5.6 |  1.3 |    0.37 |          2 |     0.46 | False |
| joblib                | coverage                 |     0.6 |         1.1 |  1.8 |    0.21 |          2 |     0.25 | False |
| joblib                | timing                   |     5.2 |         6.7 |  1.3 |    0.37 |          2 |     0.46 | False |
| joblib                | traced                   |   201.3 |       453.8 |  2.3 |    1.13 |          1 |     1.36 | False |
| joblib                | tests-released           |   183.6 |       439.7 |  2.4 |    1.08 |          1 |     1.31 | False |
| joblib                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.32 | False |
| joblib                | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     1.32 | False |
| joblib                | infer-union              |    14.0 |        18.8 |  1.3 |    0.47 |          1 |     0.29 | False |
| joblib                | tests-infer-union        |   211.5 |       427.6 |  2.0 |    1.08 |          1 |     1.32 | False |
| joblib                | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| networkx              | check                    |    12.4 |        29.5 |  2.4 |     1.3 |          3 |     1.66 | False |
| networkx              | fix-certain              |    34.4 |        85.9 |  2.5 |    1.51 |          3 |     1.89 | False |
| networkx              | fix-likely               |    39.7 |       101.9 |  2.6 |    1.83 |          3 |      2.3 | False |
| networkx              | fix-unsafe               |    71.1 |       128.1 |  1.8 |    1.82 |          2 |     2.27 | False |
| networkx              | infer-basedpyright       |    99.7 |       152.7 |  1.5 |    1.99 |          1 |     3.86 | False |
| networkx              | infer-ty                 |    87.0 |       141.4 |  1.6 |    1.85 |          1 |     1.91 | False |
| networkx              | infer-pyrefly            |   100.7 |       153.0 |  1.5 |    1.85 |          1 |     2.46 | False |
| networkx              | census                   |    14.4 |         4.6 |  0.3 |    0.13 |          3 |     1.66 | False |
| networkx              | coverage                 |     2.6 |         6.5 |  2.5 |    0.41 |          3 |     0.51 | False |
| networkx              | timing                   |    64.0 |        63.5 |  1.0 |    1.29 |          2 |     1.64 | False |
| networkx              | traced                   |    67.3 |       312.0 |  4.6 |    2.46 |          5 |     3.04 | False |
| networkx              | tests-released           |    21.0 |       203.8 |  9.7 |    2.18 |          8 |     2.92 | False |
| networkx              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     2.67 | False |
| networkx              | infer-union              |   172.3 |       675.1 |  3.9 |    5.89 |          2 |     2.95 | False |
| networkx              | tests-infer-union        |    28.5 |       237.8 |  8.3 |    2.18 |          8 |     2.67 | False |
| networkx              | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| networkx              | types-released           |     5.9 |         3.2 |  0.5 |    0.35 |          1 |     0.42 | False |
| networkx              | types-fix-certain        |     0.4 |         0.3 |  0.7 |    0.05 |          1 |     0.39 | False |
| networkx              | types-fix-likely         |     0.6 |         0.4 |  0.7 |    0.05 |          1 |     0.39 | False |
| networkx              | types-fix-unsafe         |     4.4 |         3.8 |  0.9 |    0.26 |          1 |     0.32 | False |
| networkx              | types-infer-basedpyright |     3.0 |         2.9 |  1.0 |    0.34 |          1 |     0.39 | False |
| networkx              | types-infer-ty           |     2.6 |         2.6 |  1.0 |     0.3 |          1 |     0.41 | False |
| networkx              | types-infer-pyrefly      |     2.6 |         2.6 |  1.0 |    0.31 |          1 |     0.39 | False |
| networkx              | types-infer-trace        |     4.7 |         3.4 |  0.7 |    0.31 |          1 |     0.37 | False |
| networkx              | types                    |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     0.04 | False |
| nibabel               | check                    |     6.0 |        13.8 |  2.3 |    0.63 |          3 |     0.79 | False |
| nibabel               | fix-certain              |    11.6 |        28.4 |  2.4 |    0.71 |          3 |     0.89 | False |
| nibabel               | fix-likely               |    18.2 |        44.7 |  2.5 |    0.84 |          3 |     1.05 | False |
| nibabel               | fix-unsafe               |    55.1 |        46.7 |  0.8 |    0.81 |          2 |     1.01 | False |
| nibabel               | infer-basedpyright       |    30.7 |        54.6 |  1.8 |    0.89 |          1 |     2.66 | False |
| nibabel               | infer-ty                 |    54.3 |        54.5 |  1.0 |    0.85 |          1 |     1.31 | False |
| nibabel               | infer-pyrefly            |    23.4 |        49.1 |  2.1 |    0.85 |          1 |     1.34 | False |
| nibabel               | census                   |     7.2 |         2.0 |  0.3 |    0.07 |          3 |     0.79 | False |
| nibabel               | coverage                 |     1.6 |         3.3 |  2.1 |    0.27 |          2 |     0.32 | False |
| nibabel               | timing                   |    15.2 |        22.6 |  1.5 |    0.63 |          2 |     0.79 | False |
| nibabel               | traced                   |    30.3 |       133.2 |  4.4 |    1.11 |          5 |     1.37 | False |
| nibabel               | tests-released           |    17.6 |        92.0 |  5.2 |    0.95 |          8 |     1.25 | False |
| nibabel               | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.25 | False |
| nibabel               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| nibabel               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.26 | False |
| nibabel               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| nibabel               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.27 | False |
| nibabel               | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          7 |     1.27 | False |
| nibabel               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.26 | False |
| nibabel               | infer-union              |    29.4 |        61.1 |  2.1 |    0.87 |          1 |     1.32 | False |
| nibabel               | tests-infer-union        |    18.4 |        92.8 |  5.0 |    0.96 |          8 |     1.17 | False |
| nibabel               | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| nibabel               | types-released           |     3.6 |         2.4 |  0.7 |    0.18 |          1 |     0.22 | False |
| nibabel               | types-fix-certain        |     3.0 |         2.6 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-fix-likely         |     3.2 |         2.4 |  0.7 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-fix-unsafe         |     2.6 |         1.5 |  0.6 |    0.14 |          1 |     0.17 | False |
| nibabel               | types-infer-basedpyright |     2.0 |         1.7 |  0.8 |    0.18 |          1 |      0.2 | False |
| nibabel               | types-infer-ty           |     3.5 |         2.9 |  0.8 |    0.16 |          1 |     0.21 | False |
| nibabel               | types-infer-pyrefly      |     1.6 |         1.5 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-infer-trace        |     4.0 |         2.6 |  0.7 |    0.17 |          1 |     0.21 | False |
| nibabel               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| narwhals              | check                    |     4.0 |         9.5 |  2.4 |    0.54 |          2 |     0.66 | False |
| narwhals              | fix-certain              |     8.4 |        21.0 |  2.5 |    0.54 |          3 |     0.67 | False |
| narwhals              | fix-likely               |    23.1 |        55.2 |  2.4 |    1.07 |          3 |     1.32 | False |
| narwhals              | fix-unsafe               |    27.7 |        44.1 |  1.6 |    1.06 |          2 |     1.31 | False |
| narwhals              | infer-basedpyright       |    24.7 |        45.8 |  1.9 |    1.07 |          1 |     1.89 | False |
| narwhals              | infer-ty                 |    28.6 |        49.6 |  1.7 |    1.16 |          1 |     1.61 | False |
| narwhals              | infer-pyrefly            |    22.5 |        44.9 |  2.0 |    1.09 |          1 |     1.72 | False |
| narwhals              | census                   |     1.2 |         1.1 |  0.9 |    0.05 |          2 |     0.66 | False |
| narwhals              | coverage                 |     1.4 |         2.6 |  1.9 |    0.23 |          2 |     0.29 | False |
| narwhals              | timing                   |    11.4 |        16.2 |  1.4 |    0.54 |          2 |     0.67 | False |
| narwhals              | traced                   |    50.5 |       217.6 |  4.3 |    3.21 |          6 |     4.05 | False |
| narwhals              | tests-released           |    37.4 |       194.9 |  5.2 |    2.91 |          6 |     5.82 | False |
| narwhals              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | infer-union              |    16.9 |        39.5 |  2.3 |    1.08 |          1 |     1.29 | False |
| narwhals              | tests-infer-union        |    27.8 |       169.9 |  6.1 |    2.92 |          7 |      3.7 | False |
| narwhals              | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| narwhals              | types-released           |    26.1 |        51.5 |  2.0 |    1.63 |          2 |     1.94 | False |
| narwhals              | types-fix-certain        |    18.5 |        39.4 |  2.1 |    1.59 |          2 |     1.97 | False |
| narwhals              | types-fix-likely         |    20.1 |        38.7 |  1.9 |     1.6 |          2 |     1.95 | False |
| narwhals              | types-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     1.94 | False |
| narwhals              | types-infer-basedpyright |    54.1 |        96.8 |  1.8 |    1.57 |          2 |     1.94 | False |
| narwhals              | types-infer-ty           |    22.6 |        46.1 |  2.0 |    1.57 |          3 |     1.97 | False |
| narwhals              | types-infer-pyrefly      |    22.5 |        48.2 |  2.1 |    1.69 |          2 |     1.95 | False |
| narwhals              | types-infer-trace        |    15.4 |        34.7 |  2.3 |    1.59 |          2 |     1.99 | False |
| narwhals              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| xarray                | check                    |    29.5 |        60.8 |  2.1 |    1.36 |          2 |      1.7 | False |
| xarray                | fix-certain              |    71.4 |       125.5 |  1.8 |    1.55 |          2 |     1.94 | False |
| xarray                | fix-likely               |   108.3 |       173.8 |  1.6 |    1.79 |          3 |     2.24 | False |
| xarray                | fix-unsafe               |   122.0 |       166.8 |  1.4 |     1.8 |          2 |     2.36 | False |
| xarray                | infer-basedpyright       |   112.6 |       197.1 |  1.8 |    1.85 |          1 |     4.49 | False |
| xarray                | infer-ty                 |   107.6 |       189.5 |  1.8 |     1.9 |          1 |     2.45 | False |
| xarray                | infer-pyrefly            |   113.9 |       194.5 |  1.7 |    1.84 |          2 |     5.27 | False |
| xarray                | census                   |    19.8 |         6.2 |  0.3 |    0.17 |          2 |      1.7 | False |
| xarray                | coverage                 |     2.6 |         7.3 |  2.8 |    0.48 |          3 |      0.6 | False |
| xarray                | timing                   |    75.8 |        98.3 |  1.3 |    1.35 |          2 |      1.7 | False |
| xarray                | traced                   |   103.8 |       253.0 |  2.4 |    2.08 |          4 |     2.59 | False |
| xarray                | tests-released           |    28.0 |       108.5 |  3.9 |    1.97 |          7 |      2.5 | False |
| xarray                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      2.5 | False |
| xarray                | infer-union              |   256.7 |       596.7 |  2.3 |    6.76 |          1 |     3.01 | False |
| xarray                | tests-infer-union        |    16.8 |       110.1 |  6.6 |    1.97 |          8 |     2.46 | False |
| xarray                | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| litestar              | check                    |     5.8 |         8.2 |  1.4 |    0.46 |          2 |     0.57 | False |
| litestar              | fix-certain              |     8.6 |        18.3 |  2.1 |    0.69 |          3 |     0.86 | False |
| litestar              | fix-likely               |    11.5 |        23.1 |  2.0 |    0.93 |          2 |     1.16 | False |
| litestar              | fix-unsafe               |    15.5 |        23.4 |  1.5 |    0.74 |          2 |     1.01 | False |
| litestar              | infer-basedpyright       |    31.5 |        37.7 |  1.2 |    1.03 |          1 |     1.22 | False |
| litestar              | infer-ty                 |    17.1 |        26.0 |  1.5 |    0.75 |          1 |     0.47 | False |
| litestar              | infer-pyrefly            |    17.1 |        27.9 |  1.6 |    0.95 |          1 |     0.59 | False |
| litestar              | census                   |     1.0 |         0.7 |  0.7 |    0.04 |          2 |     0.57 | False |
| litestar              | coverage                 |     1.4 |         2.6 |  1.9 |    0.22 |          2 |     0.26 | False |
| litestar              | timing                   |     7.4 |        10.4 |  1.4 |    0.46 |          2 |     0.57 | False |
| litestar              | traced                   |    29.8 |       136.2 |  4.6 |    4.24 |          6 |     5.35 | False |
| litestar              | tests-released           |    37.3 |       124.8 |  3.3 |    3.77 |          6 |      4.8 | False |
| litestar              | tests-fix-certain        |    28.8 |       121.0 |  4.2 |    3.78 |          6 |      4.8 | False |
| litestar              | tests-fix-likely         |    30.8 |       139.4 |  4.5 |    3.83 |          6 |      4.8 | False |
| litestar              | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          6 |      4.8 | False |
| litestar              | tests-infer-basedpyright |    26.6 |       138.7 |  5.2 |    3.68 |          6 |      4.8 | False |
| litestar              | tests-infer-ty           |    23.8 |       136.4 |  5.7 |    3.72 |          6 |      4.8 | False |
| litestar              | tests-infer-pyrefly      |    28.8 |       147.5 |  5.1 |    3.68 |          6 |      4.8 | False |
| litestar              | tests-infer-trace        |    24.2 |       122.5 |  5.1 |    3.79 |          6 |      4.8 | False |
| litestar              | infer-union              |    10.0 |        21.0 |  2.1 |    0.96 |          2 |      1.2 | False |
| litestar              | tests-infer-union        |    25.9 |       127.9 |  4.9 |     3.8 |          7 |     4.74 | False |
| litestar              | tests                    |    25.6 |       143.7 |  5.6 |    3.87 |          1 |      0.1 | False |
| litestar              | types-released           |    65.7 |        71.7 |  1.1 |    2.02 |          1 |     2.51 | False |
| litestar              | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.04 |          1 |     2.51 | False |
| litestar              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     2.51 | False |
| litestar              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     2.51 | False |
| litestar              | types-infer-basedpyright |    43.3 |        66.8 |  1.5 |     1.9 |          2 |     2.29 | False |
| litestar              | types-infer-ty           |    37.9 |        61.9 |  1.6 |    1.89 |          2 |     2.36 | False |
| litestar              | types-infer-pyrefly      |    49.9 |        72.3 |  1.4 |    1.87 |          2 |     2.36 | False |
| litestar              | types-infer-trace        |    35.6 |        49.2 |  1.4 |    1.87 |          2 |     2.35 | False |
| litestar              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| stripe                | check                    |     8.8 |        24.0 |  2.7 |    0.73 |          3 |     0.91 | False |
| stripe                | fix-certain              |    19.2 |        56.8 |  3.0 |    0.94 |          3 |     1.17 | False |
| stripe                | fix-likely               |    23.6 |        63.9 |  2.7 |    1.04 |          3 |      1.3 | False |
| stripe                | fix-unsafe               |    22.6 |        67.0 |  3.0 |    1.06 |          3 |     1.32 | False |
| stripe                | infer-basedpyright       |    62.7 |        99.7 |  1.6 |    1.34 |          1 |     0.84 | False |
| stripe                | infer-ty                 |    49.7 |        90.3 |  1.8 |    1.13 |          1 |     0.71 | False |
| stripe                | infer-pyrefly            |    61.1 |        99.8 |  1.6 |     1.3 |          1 |     0.82 | False |
| stripe                | census                   |     2.4 |         2.1 |  0.9 |    0.07 |          3 |     0.91 | False |
| stripe                | coverage                 |     3.1 |         9.1 |  2.9 |    0.38 |          4 |     0.47 | False |
| stripe                | timing                   |    29.8 |        42.5 |  1.4 |    0.73 |          2 |     0.91 | False |
| celery                | check                    |     2.6 |         0.1 |  0.0 |    0.04 |          2 |     1.21 | False |
| celery                | fix-certain              |    18.4 |        29.6 |  1.6 |    1.19 |          2 |      1.5 | False |
| celery                | fix-likely               |    20.4 |        36.5 |  1.8 |    1.27 |          2 |     1.59 | False |
| celery                | fix-unsafe               |    22.5 |        32.9 |  1.5 |    1.25 |          2 |     1.56 | False |
| celery                | infer-basedpyright       |    47.8 |        42.7 |  0.9 |    1.32 |          1 |     0.78 | False |
| celery                | infer-ty                 |    54.6 |        43.9 |  0.8 |    1.32 |          1 |     0.78 | False |
| celery                | infer-pyrefly            |    61.1 |        47.5 |  0.8 |    1.31 |          1 |     0.78 | False |
| celery                | census                   |     6.6 |        10.2 |  1.5 |    0.98 |          2 |     1.21 | False |
| celery                | coverage                 |     0.8 |         1.8 |  2.2 |    0.22 |          2 |     0.27 | False |
| celery                | timing                   |    19.1 |        21.7 |  1.1 |    0.98 |          1 |     1.25 | False |
| celery                | traced                   |   116.6 |       110.5 |  0.9 |     3.9 |          2 |      4.9 | False |
| celery                | tests-released           |    50.8 |        61.4 |  1.2 |    3.44 |          2 |     5.17 | False |
| celery                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | infer-union              |    37.9 |        49.1 |  1.3 |    1.28 |          1 |      0.8 | False |
| celery                | tests-infer-union        |    45.6 |        50.6 |  1.1 |    3.28 |          2 |     4.17 | False |
| celery                | tests                    |     0.6 |         0.5 |  0.8 |     0.1 |          1 |      0.1 | False |
| optuna                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.96 | False |
| optuna                | fix-certain              |    15.6 |        29.0 |  1.9 |    1.21 |          2 |     1.51 | False |
| optuna                | fix-likely               |    22.8 |        49.3 |  2.2 |    1.68 |          2 |     2.09 | False |
| optuna                | fix-unsafe               |    65.6 |        65.3 |  1.0 |    1.42 |          2 |      1.7 | False |
| optuna                | infer-basedpyright       |    58.5 |        65.6 |  1.1 |    2.13 |          1 |     2.29 | False |
| optuna                | infer-ty                 |    30.9 |        55.7 |  1.8 |    1.75 |          1 |     1.71 | False |
| optuna                | infer-pyrefly            |    28.0 |        51.1 |  1.8 |    1.68 |          2 |     3.77 | False |
| optuna                | census                   |     6.6 |        12.2 |  1.8 |    0.77 |          2 |     0.96 | False |
| optuna                | coverage                 |     1.2 |         2.1 |  1.8 |    0.21 |          2 |     0.26 | False |
| optuna                | timing                   |    14.8 |        20.0 |  1.4 |    0.77 |          2 |     0.96 | False |
| optuna                | traced                   |   163.4 |      1578.2 |  9.7 |    4.75 |          8 |     6.06 | False |
| optuna                | tests-released           |   156.0 |      1324.8 |  8.5 |    4.03 |          8 |     5.04 | False |
| optuna                | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-ty           |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | infer-union              |    29.5 |        55.6 |  1.9 |    1.69 |          3 |     5.57 | False |
| optuna                | tests-infer-union        |   143.9 |      1212.0 |  8.4 |    3.87 |          8 |     4.76 | False |
| optuna                | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |     0.11 | False |
| optuna                | types-released           |    11.3 |         7.0 |  0.6 |    0.51 |          1 |     0.62 | False |
| optuna                | types-fix-certain        |     5.6 |         5.3 |  0.9 |    0.37 |          1 |     0.46 | False |
| optuna                | types-fix-likely         |     5.8 |         5.4 |  0.9 |    0.37 |          1 |     0.46 | False |
| optuna                | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.62 | False |
| optuna                | types-infer-basedpyright |     7.1 |         6.2 |  0.9 |    0.38 |          1 |     0.47 | False |
| optuna                | types-infer-ty           |     5.0 |         4.8 |  1.0 |    0.37 |          1 |     0.49 | False |
| optuna                | types-infer-pyrefly      |     5.4 |         5.2 |  1.0 |    0.39 |          1 |     0.47 | False |
| optuna                | types-infer-trace        |     6.5 |         5.3 |  0.8 |    0.46 |          1 |     0.46 | False |
| optuna                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| dask                  | check                    |    23.2 |        52.6 |  2.3 |    1.72 |          2 |     2.15 | False |
| dask                  | fix-certain              |    59.6 |       131.7 |  2.2 |    1.94 |          3 |     2.44 | False |
| dask                  | fix-likely               |    94.0 |       206.7 |  2.2 |    2.36 |          2 |     3.05 | False |
| dask                  | fix-unsafe               |   101.9 |       195.9 |  1.9 |    2.23 |          2 |     2.86 | False |
| dask                  | infer-basedpyright       |   182.1 |       484.6 |  2.7 |    8.49 |          1 |     4.48 | False |
| dask                  | infer-ty                 |   146.6 |       324.9 |  2.2 |    4.56 |          1 |     2.91 | False |
| dask                  | infer-pyrefly            |   127.7 |       289.7 |  2.3 |    5.35 |          1 |     3.33 | False |
| dask                  | census                   |    12.4 |         4.8 |  0.4 |    0.14 |          2 |     2.15 | False |
| dask                  | coverage                 |     2.4 |         7.2 |  3.0 |    0.48 |          3 |     0.59 | False |
| dask                  | timing                   |    86.1 |       114.6 |  1.3 |    1.71 |          2 |     2.16 | False |
| dask                  | traced                   |   206.1 |      1316.9 |  6.4 |    4.48 |          8 |      5.7 | False |
| dask                  | tests-released           |   138.1 |      1058.3 |  7.7 |     4.7 |          8 |     6.04 | False |
| dask                  | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.04 | False |
| dask                  | infer-union              |   275.4 |       915.7 |  3.3 |    8.05 |          1 |     3.47 | False |
| dask                  | tests-infer-union        |   159.1 |      1120.7 |  7.0 |    4.68 |          7 |     5.24 | False |
| dask                  | tests                    |     0.6 |         0.4 |  0.7 |     0.1 |          1 |      0.1 | False |
| mypy                  | check                    |     7.2 |        22.2 |  3.1 |    0.54 |          3 |     0.67 | False |
| mypy                  | fix-certain              |    18.4 |        60.3 |  3.3 |    0.78 |          4 |     0.99 | False |
| mypy                  | fix-likely               |    18.2 |        61.6 |  3.4 |    0.98 |          3 |     1.22 | False |
| mypy                  | fix-unsafe               |    30.3 |        71.3 |  2.4 |    0.91 |          3 |      1.2 | False |
| mypy                  | infer-basedpyright       |    29.7 |        79.4 |  2.7 |    0.98 |          3 |     1.24 | False |
| mypy                  | infer-ty                 |    21.9 |        68.9 |  3.1 |    1.01 |          1 |     0.59 | False |
| mypy                  | infer-pyrefly            |    27.4 |        76.3 |  2.8 |    0.96 |          2 |      0.8 | False |
| mypy                  | census                   |     9.6 |         3.1 |  0.3 |     0.1 |          3 |     0.67 | False |
| mypy                  | coverage                 |     2.6 |         6.5 |  2.5 |    0.37 |          3 |     0.47 | False |
| mypy                  | timing                   |    20.4 |        32.4 |  1.6 |    0.55 |          2 |     0.67 | False |
| mypy                  | traced                   |   317.4 |      2225.1 |  7.0 |    6.23 |          8 |     7.95 | False |
| mypy                  | tests-released           |   262.0 |      1931.9 |  7.4 |    5.86 |          8 |     7.55 | False |
| mypy                  | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     7.81 | False |
| mypy                  | infer-union              |    21.6 |        65.0 |  3.0 |    1.03 |          2 |      1.3 | False |
| mypy                  | tests-infer-union        |   329.8 |      2233.5 |  6.8 |    5.93 |          6 |     7.81 | False |
| mypy                  | tests                    |     0.8 |         0.5 |  0.6 |     0.1 |          1 |      0.1 | False |
| mypy                  | types-released           |    10.4 |        26.2 |  2.5 |    0.62 |          3 |     0.77 | False |
| mypy                  | types-fix-certain        |    14.0 |        30.3 |  2.2 |    0.63 |          3 |     0.62 | False |
| mypy                  | types-fix-likely         |    10.4 |        22.5 |  2.2 |     0.5 |          3 |     0.61 | False |
| mypy                  | types-fix-unsafe         |     0.8 |         0.5 |  0.6 |    0.05 |          3 |     0.77 | False |
| mypy                  | types-infer-basedpyright |    10.6 |        26.8 |  2.5 |    0.61 |          3 |     0.77 | False |
| mypy                  | types-infer-ty           |     7.0 |        16.2 |  2.3 |    0.49 |          3 |     0.61 | False |
| mypy                  | types-infer-pyrefly      |    10.1 |        22.0 |  2.2 |     0.5 |          3 |     0.61 | False |
| mypy                  | types-infer-trace        |    11.9 |        28.2 |  2.4 |    0.62 |          3 |     0.77 | False |
| mypy                  | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |

The likely fixes the unsafe fixes leave out or write otherwise, where there are any (the fixes
interact, so unsafe isn't likely with more):

| corpus                | likely | absent from unsafe | annotated otherwise |
| --------------------- | -----: | -----------------: | ------------------: |
| machine-learning-book |  1,121 |                  0 |                   1 |
| matplotlib            |  9,830 |                  0 |                   1 |
| xarray                | 10,544 |                  0 |                   1 |

The fixes whose bindings typed after aren't those typed before and those fixed, where they differ (a
fix that didn't make its binding typed):

| corpus | fix                | typed before | fixed | typed after | short |
| ------ | ------------------ | -----------: | ----: | ----------: | ----: |
| sphinx | certain            |          929 | 3,441 |       4,369 |     1 |
| sphinx | likely             |          929 | 4,021 |       4,949 |     1 |
| sphinx | unsafe             |          929 | 4,387 |       5,315 |     1 |
| sphinx | infer-basedpyright |          929 | 5,100 |       6,028 |     1 |
| sphinx | infer-ty           |          929 | 5,217 |       6,145 |     1 |
| sphinx | infer-pyrefly      |          929 | 5,329 |       6,257 |     1 |
| sphinx | infer-trace        |          929 | 4,387 |       5,315 |     1 |
| mypy   | unsafe             |        2,300 | 7,504 |       9,803 |     1 |
| mypy   | infer-basedpyright |        2,300 | 9,138 |      11,436 |     2 |
| mypy   | infer-ty           |        2,300 | 9,445 |      11,743 |     2 |
| mypy   | infer-pyrefly      |        2,300 | 9,662 |      11,960 |     2 |
| mypy   | infer-trace        |        2,300 | 7,504 |       9,803 |     1 |

Each suite's traced tests beside its released tests, a sample of its flakiness:

| corpus             | released                                                              | traced                                                                | same failures |
| ------------------ | --------------------------------------------------------------------- | --------------------------------------------------------------------- | ------------- |
| django             | 5 expected failures, 2 failures, 17,595 ran, 1,149 skipped            | 5 expected failures, 5 failures, 17,595 ran, 1,149 skipped            | False         |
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
| rich               | 956 passed, 25 skipped                                                | 956 passed, 25 skipped                                                | True          |
| urllib3            | 2,418 passed, 288 skipped, 4 xfailed                                  | 2,418 passed, 288 skipped, 4 xfailed                                  | True          |
| sqlmodel           | 268 passed                                                            | 268 passed                                                            | True          |
| marshmallow        | 1,188 passed                                                          | 1,188 passed                                                          | True          |
| pdm                | 1 failed, 1,471 passed, 1 skipped                                     | 1 failed, 1,471 passed, 1 skipped                                     | True          |
| strawberry-graphql | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           | 25 error, 51 failed, 2,521 passed, 3,293 skipped, 7 xfailed           | False         |
| pygments           | 5,330 passed, 16 skipped                                              | 5,330 passed, 16 skipped                                              | True          |
| streamlink         | 9 error, 15 failed, 7,233 passed, 36 skipped                          | 9 error, 15 failed, 7,233 passed, 36 skipped                          | True          |
| sphinx             | 7 failed, 2,394 passed, 23 skipped                                    | 7 failed, 2,394 passed, 23 skipped                                    | True          |
| tox                | 6 error, 17 failed, 8,525 passed, 31 skipped                          | 6 error, 17 failed, 8,525 passed, 31 skipped                          | True          |
| trio               | 871 passed, 23 skipped, 3 xfailed                                     | 871 passed, 23 skipped, 3 xfailed                                     | True          |
| langchain-core     | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              | 1 failed, 2,409 passed, 20 skipped, 9 xfailed, 1 xpassed              | False         |
| mealie             | 3,974 passed, 18 skipped                                              | 3,974 passed, 18 skipped                                              | True          |
| beets              | 3,006 passed, 131 skipped, 11 xfailed                                 | 3,006 passed, 131 skipped, 11 xfailed                                 | True          |
| yt-dlp             | 913 passed, 402 skipped                                               | 913 passed, 402 skipped                                               | True          |
| pint               | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | True          |
| altair             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | True          |
| seaborn            | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | False         |
| aiohttp            | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | True          |
| websockets         | 2,589 ran, 8 skipped                                                  | 2,589 ran, 8 skipped                                                  | True          |
| anyio              | 3,824 passed, 19 skipped, 5 xfailed                                   | 3,824 passed, 19 skipped, 5 xfailed                                   | True          |
| zarr               | 8,422 passed, 1,205 skipped, 4 xfailed                                | 8,422 passed, 1,205 skipped, 4 xfailed                                | True          |
| joblib             | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         | 10 failed, 1,482 passed, 45 skipped, 4 xpassed                        | False         |
| networkx           | 10,083 passed, 62 skipped, 741 xfailed                                | 10,083 passed, 62 skipped, 741 xfailed                                | True          |
| nibabel            | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      | True          |
| narwhals           | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | True          |
| xarray             | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed | 3 error, 3 failed, 6,333 passed, 9,626 skipped, 11 xfailed, 4 xpassed | False         |
| litestar           | 7 failed, 5,644 passed, 256 skipped, 13 xfailed, 30 xpassed           | 6 failed, 5,645 passed, 256 skipped, 13 xfailed, 30 xpassed           | False         |
| celery             | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | True          |
| optuna             | 12 error, 263 failed, 4,207 passed, 43 skipped                        | 12 error, 263 failed, 4,207 passed, 43 skipped                        | False         |
| dask               | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | 5 failed, 16,196 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | False         |
| mypy               | 14,464 passed, 366 skipped, 12 xfailed                                | 14,464 passed, 366 skipped, 12 xfailed                                | True          |

- standard library, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from
  the store, so its seconds measure less of the checker
- standard library, mega+dev, infer-ty: held 9.43 GB beside other steps
- standard library, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- standard library, mega+dev, infer-pyrefly: pyrefly's hints for 6 of 6 rounds came from the store,
  so its seconds measure less of the checker
- django, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- django, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- django, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- sqlalchemy, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- pydantic, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pydantic, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- pydantic, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, infer-basedpyright: held 10.73 GB beside other steps
- pandas, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 6 rounds came from the store,
  so its seconds measure less of the checker
- pandas, mega+dev, infer-ty: held 8.21 GB beside other steps
- pandas, mega+dev, infer-ty: ty's hints for 3 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, infer-pyrefly: held 9.41 GB beside other steps
- pandas, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, traced: held 15.33 GB beside other steps
- pandas, mega+dev, tests-released: held 14.62 GB beside other steps
- pandas, mega+dev, infer-union: held 10.04 GB beside other steps
- pandas, mega+dev, infer-union: basedpyright's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: pyrefly's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: ty's hints for 3 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, tests-infer-union: held 14.24 GB beside other steps
- twisted, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- twisted, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- twisted, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pip, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pip, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pip, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- handson-ml3, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- handson-ml3, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- handson-ml3, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- machine-learning-book, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came
  from the store, so its seconds measure less of the checker
- machine-learning-book, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so
  its seconds measure less of the checker
- machine-learning-book, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- structlog, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- structlog, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- structlog, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- structlog, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- structlog, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- structlog, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- attrs, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- attrs, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- attrs, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, mega+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, mega+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- attrs, mega+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- click, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- click, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- click, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- hypercorn, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- hypercorn, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- starlette, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- starlette, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- werkzeug, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- werkzeug, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 4 rounds came from the store,
  so its seconds measure less of the checker
- mkdocs, mega+dev, infer-ty: ty's hints for 3 of 4 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: basedpyright's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: ty's hints for 3 of 4 rounds came from the store, so its seconds
  measure less of the checker
- httpx, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- httpx, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- httpx, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- httpx, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- httpx, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- black, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- black, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- black, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- black, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- black, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- fastapi, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- cattrs, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- cattrs, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- cattrs, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, mega+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, mega+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- cattrs, mega+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- pytest, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 4 rounds came from the store,
  so its seconds measure less of the checker
- pytest, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pytest, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: ty's hints for 2 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- botocore, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- botocore, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- botocore, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- botocore, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- uvicorn, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- uvicorn, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- uvicorn, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- uvicorn, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mcp, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- mcp, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- mcp, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mcp, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- requests, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- requests, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- requests, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- requests, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- rich, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- rich, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- urllib3, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- sqlmodel, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- marshmallow, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- marshmallow, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- textual, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- textual, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- textual, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pdm, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pdm, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pdm, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- strawberry-graphql, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from
  the store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the
  store, so its seconds measure less of the checker
- pygments, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pygments, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pygments, mega+dev, infer-union: basedpyright's hints for 2 of 6 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-union: pyrefly's hints for 2 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pygments, mega+dev, infer-union: ty's hints for 2 of 6 rounds came from the store, so its seconds
  measure less of the checker
- streamlink, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 4 rounds came from the
  store, so its seconds measure less of the checker
- streamlink, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- streamlink, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- streamlink, mega+dev, infer-union: basedpyright's hints for 1 of 4 rounds came from the store, so
  its seconds measure less of the checker
- streamlink, mega+dev, infer-union: pyrefly's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- streamlink, mega+dev, infer-union: ty's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- sphinx, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- sphinx, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sphinx, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- tox, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds measure
  less of the checker
- tox, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- tox, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- tox, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- tox, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- trio, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- trio, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- trio, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- trio, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- langchain-core, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- langchain-core, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- langchain-core, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- matplotlib, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- matplotlib, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- matplotlib, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- healthchecks, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- healthchecks, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- healthchecks, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- healthchecks, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- healthchecks, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- healthchecks, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- mealie, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mealie, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- llms-from-scratch, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from
  the store, so its seconds measure less of the checker
- llms-from-scratch, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- llms-from-scratch, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- readthedocs, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- readthedocs, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- readthedocs, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- polar, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- polar, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- polar, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- beets, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- beets, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- ctfd, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- ctfd, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- ctfd, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- babybuddy, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- babybuddy, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- babybuddy, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- babybuddy, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- babybuddy, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- babybuddy, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- inventree, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- inventree, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- inventree, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- inventree, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- inventree, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- inventree, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- yt-dlp, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- yt-dlp, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- yt-dlp, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: basedpyright's hints for 6 of 6 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: pyrefly's hints for 6 of 6 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: ty's hints for 6 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pint, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pint, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pint, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: basedpyright's hints for 6 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: pyrefly's hints for 6 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pint, mega+dev, infer-union: ty's hints for 6 of 6 rounds came from the store, so its seconds
  measure less of the checker
- altair, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- altair, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- altair, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- seaborn, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- seaborn, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- seaborn, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- aiohttp, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- aiohttp, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- aiohttp, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: basedpyright's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- websockets, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- websockets, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- websockets, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- websockets, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so
  its seconds measure less of the checker
- websockets, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- websockets, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the store,
  so its seconds measure less of the checker
- anyio, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- anyio, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: basedpyright's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: pyrefly's hints for 2 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- zarr, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- zarr, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- zarr, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- zarr, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- joblib, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- joblib, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- joblib, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- networkx, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the
  store, so its seconds measure less of the checker
- networkx, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- networkx, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- networkx, mega+dev, infer-union: basedpyright's hints for 2 of 6 rounds came from the store, so
  its seconds measure less of the checker
- networkx, mega+dev, infer-union: pyrefly's hints for 2 of 6 rounds came from the store, so its
  seconds measure less of the checker
- networkx, mega+dev, infer-union: ty's hints for 2 of 6 rounds came from the store, so its seconds
  measure less of the checker
- nibabel, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- nibabel, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- nibabel, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- narwhals, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- narwhals, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- narwhals, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- narwhals, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- narwhals, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- narwhals, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- xarray, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- xarray, mega+dev, infer-ty: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- xarray, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- litestar, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- litestar, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- litestar, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- litestar, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- litestar, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- litestar, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- stripe, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- stripe, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- stripe, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- celery, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- celery, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- optuna, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- optuna, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- optuna, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-basedpyright: held 8.49 GB beside other steps
- dask, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store, so
  its seconds measure less of the checker
- dask, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds measure
  less of the checker
- dask, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- dask, mega+dev, infer-union: held 8.05 GB beside other steps
- dask, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- dask, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- mypy, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its seconds measure
  less of the checker
- mypy, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mypy, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mypy, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
