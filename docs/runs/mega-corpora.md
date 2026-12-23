# Mega corpora

The run `mega` (`python -m tests.corpus`) on mega: constricter 0.4.7.dev1+gfa6079225.d20261118
(`34348a83641a`), Python 3.14.7, on 16CPU/60GB (Linux): `--jobs=4`, each step a process of its own,
started once the CPUs it's expected to keep busy and the memory it's expected to hold are free. The
run took 114 minutes. Timings don't compare across machines, nor their seconds across runs, taken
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
| pydantic              | mega+dev    |   0 / 3,117 |      2,677 / 639 |     3,117 / 199 |   3,316 / 0 |   1,204 (36.3%) |     158 (4.8%) |     414 (12.5%) |      0 |    0 |            0 |
| pandas                | mega+dev    |  0 / 77,794 |   75,015 / 2,916 |    77,794 / 137 |  77,931 / 0 |  18,373 (23.6%) | 27,823 (35.7%) |  30,710 (39.4%) |      0 |    0 |            0 |
| twisted               | mega+dev    |  0 / 17,874 |   16,525 / 1,349 |      17,874 / 0 |  17,874 / 0 |   2,435 (13.6%) |  3,851 (21.5%) |   4,830 (27.0%) |      0 |    0 |            0 |
| pip                   | mega+dev    |   0 / 8,923 |    7,773 / 1,150 |       8,923 / 0 |   8,923 / 0 |   2,243 (25.1%) |     642 (7.2%) |   1,344 (15.1%) |      0 |    0 |            0 |
| handson-ml3           | mega+dev    |   0 / 1,952 |      1,831 / 121 |       1,952 / 0 |   1,952 / 0 |     284 (14.5%) |    288 (14.8%) |     294 (15.1%) |      0 |    0 |            0 |
| machine-learning-book | mega+dev    |   0 / 3,316 |      2,982 / 334 |       3,316 / 0 |   3,316 / 0 |     608 (18.3%) |    515 (15.5%) |     620 (18.7%) |      0 |    0 |            0 |
| structlog             | mega+dev    |     0 / 316 |         269 / 60 |        316 / 13 |     329 / 0 |      98 (29.8%) |      17 (5.2%) |       28 (8.5%) |      0 |    0 |            0 |
| attrs                 | mega+dev    |     0 / 394 |         343 / 53 |         394 / 2 |     396 / 0 |      93 (23.5%) |      11 (2.8%) |       14 (3.5%) |      0 |    0 |            0 |
| click                 | mega+dev    |     0 / 607 |         549 / 87 |        607 / 29 |     636 / 0 |     311 (48.9%) |      37 (5.8%) |      65 (10.2%) |      0 |    0 |            0 |
| hypercorn             | mega+dev    |     0 / 355 |         288 / 75 |         355 / 8 |     363 / 0 |     137 (37.7%) |      25 (6.9%) |      59 (16.3%) |      0 |    0 |            0 |
| starlette             | mega+dev    |     0 / 744 |        645 / 117 |        744 / 18 |     762 / 0 |     322 (42.3%) |     78 (10.2%) |     117 (15.4%) |      0 |    0 |            0 |
| werkzeug              | mega+dev    |   0 / 1,293 |      1,058 / 251 |      1,293 / 16 |   1,309 / 0 |     545 (41.6%) |      84 (6.4%) |     139 (10.6%) |      0 |    0 |            0 |
| mkdocs                | mega+dev    |   0 / 2,331 |      2,133 / 206 |       2,331 / 8 |   2,339 / 0 |     828 (35.4%) |    467 (20.0%) |     583 (24.9%) |      0 |    0 |            0 |
| httpx                 | mega+dev    |     0 / 569 |        457 / 113 |         569 / 1 |     570 / 0 |     240 (42.1%) |     70 (12.3%) |      84 (14.7%) |      0 |    0 |            0 |
| black                 | mega+dev    |   0 / 1,273 |      1,041 / 241 |       1,273 / 9 |   1,282 / 0 |     714 (55.7%) |    134 (10.5%) |     170 (13.3%) |      0 |    0 |            0 |
| fastapi               | mega+dev    |     0 / 742 |        637 / 208 |       742 / 103 |     845 / 0 |     265 (31.4%) |      45 (5.3%) |       71 (8.4%) |      0 |    0 |            0 |
| cattrs                | mega+dev    |     0 / 520 |         450 / 80 |        520 / 10 |     530 / 0 |     114 (21.5%) |      40 (7.5%) |      53 (10.0%) |      0 |    0 |            0 |
| pytest                | mega+dev    |   0 / 3,000 |      2,530 / 512 |      3,000 / 42 |   3,042 / 0 |   1,385 (45.5%) |     167 (5.5%) |     314 (10.3%) |      0 |    0 |            0 |
| botocore              | mega+dev    |   0 / 3,786 |      3,419 / 369 |       3,786 / 2 |   3,788 / 0 |     548 (14.5%) |     205 (5.4%) |     651 (17.2%) |      0 |    0 |            0 |
| uvicorn               | mega+dev    |     0 / 489 |         418 / 86 |        489 / 15 |     504 / 0 |     236 (46.8%) |      33 (6.5%) |      57 (11.3%) |      0 |    0 |            0 |
| mcp                   | mega+dev    |   0 / 1,720 |      1,547 / 286 |     1,720 / 113 |   1,833 / 0 |     720 (39.3%) |     167 (9.1%) |     248 (13.5%) |      0 |    0 |            0 |
| requests              | mega+dev    |     0 / 399 |         337 / 72 |        399 / 10 |     409 / 0 |      96 (23.5%) |      11 (2.7%) |       16 (3.9%) |      0 |    0 |            0 |
| rich                  | mega+dev    |   0 / 2,178 |      1,920 / 271 |      2,178 / 13 |   2,191 / 0 |   1,022 (46.6%) |    308 (14.1%) |     433 (19.8%) |      0 |    0 |            0 |
| urllib3               | mega+dev    |     0 / 636 |         577 / 65 |         636 / 6 |     642 / 0 |     260 (40.5%) |      43 (6.7%) |      79 (12.3%) |      0 |    0 |            0 |
| sqlmodel              | mega+dev    |     0 / 125 |         107 / 35 |        125 / 17 |     142 / 0 |       11 (7.7%) |       5 (3.5%) |       10 (7.0%) |      0 |    0 |            0 |
| marshmallow           | mega+dev    |     0 / 302 |         252 / 73 |        302 / 23 |     325 / 0 |      51 (15.7%) |       5 (1.5%) |      52 (16.0%) |      0 |    0 |            0 |
| textual               | mega+dev    |   0 / 6,483 |      5,765 / 775 |      6,483 / 57 |   6,540 / 0 |   2,836 (43.4%) |     534 (8.2%) |     782 (12.0%) |      0 |    0 |            0 |
| pdm                   | mega+dev    |   0 / 2,713 |      2,296 / 458 |      2,713 / 41 |   2,754 / 0 |   1,247 (45.3%) |     231 (8.4%) |     368 (13.4%) |      0 |    0 |            0 |
| strawberry-graphql    | mega+dev    |   0 / 1,806 |      1,563 / 383 |     1,806 / 140 |   1,946 / 0 |     662 (34.0%) |     191 (9.8%) |     241 (12.4%) |      0 |    0 |            0 |
| pygments              | mega+dev    |   0 / 7,666 |      7,127 / 539 |       7,666 / 0 |   7,666 / 0 |      736 (9.6%) |     122 (1.6%) |   4,617 (60.2%) |      0 |    0 |            0 |
| streamlink            | mega+dev    |   0 / 3,029 |      2,719 / 358 |      3,029 / 48 |   3,077 / 0 |     894 (29.1%) |     149 (4.8%) |     602 (19.6%) |      0 |    0 |            0 |
| sphinx                | mega+dev    |   0 / 7,978 |    6,636 / 1,447 |     7,977 / 106 |   8,083 / 0 |   3,441 (42.6%) |     580 (7.2%) |     946 (11.7%) |      0 |    0 |            0 |
| tox                   | mega+dev    |   0 / 1,762 |      1,476 / 309 |      1,762 / 23 |   1,785 / 0 |     998 (55.9%) |     112 (6.3%) |      162 (9.1%) |      0 |    0 |            0 |
| trio                  | mega+dev    |   0 / 2,984 |      2,739 / 286 |      2,984 / 41 |   3,025 / 0 |   1,117 (36.9%) |    336 (11.1%) |     393 (13.0%) |      0 |    0 |            0 |
| langchain-core        | mega+dev    |   0 / 3,730 |      3,098 / 830 |     3,730 / 198 |   3,928 / 0 |   1,705 (43.4%) |     196 (5.0%) |      311 (7.9%) |      0 |    0 |            0 |
| matplotlib            | mega+dev    |  0 / 24,083 |   21,856 / 2,239 |     24,083 / 12 |  24,095 / 0 |   7,664 (31.8%) |   2,166 (9.0%) |   3,546 (14.7%) |      0 |    0 |            0 |
| healthchecks          | mega+dev    |   0 / 5,650 |      5,454 / 204 |       5,650 / 8 |   5,658 / 0 |   1,597 (28.2%) |     534 (9.4%) |   2,165 (38.3%) |      0 |    0 |            0 |
| mealie                | mega+dev    |   0 / 4,027 |      3,497 / 606 |      4,027 / 76 |   4,103 / 0 |   1,731 (42.2%) |    530 (12.9%) |     707 (17.2%) |      0 |    0 |            0 |
| llms-from-scratch     | mega+dev    |   0 / 9,909 |      8,998 / 911 |       9,909 / 0 |   9,909 / 0 |   1,992 (20.1%) |     727 (7.3%) |      841 (8.5%) |      0 |    0 |            0 |
| readthedocs           | mega+dev    |  0 / 14,145 |     13,466 / 682 |      14,145 / 3 |  14,148 / 0 |   1,606 (11.4%) |     725 (5.1%) |   3,000 (21.2%) |      0 |    0 |            0 |
| polar                 | mega+dev    |  0 / 16,539 |   15,139 / 1,722 |    16,539 / 322 |  16,861 / 0 |   5,511 (32.7%) |     809 (4.8%) |    1,313 (7.8%) |      0 |    0 |            0 |
| beets                 | mega+dev    |   0 / 1,694 |      1,402 / 321 |      1,694 / 29 |   1,723 / 0 |     806 (46.8%) |     148 (8.6%) |     250 (14.5%) |      0 |    0 |            0 |
| ctfd                  | mega+dev    |   0 / 2,851 |      2,684 / 171 |       2,851 / 4 |   2,855 / 0 |     305 (10.7%) |     262 (9.2%) |     561 (19.6%) |      0 |    0 |            0 |
| babybuddy             | mega+dev    |   0 / 3,020 |      2,872 / 149 |       3,020 / 1 |   3,021 / 0 |      251 (8.3%) |     164 (5.4%) |     446 (14.8%) |      0 |    0 |            0 |
| inventree             | mega+dev    |  0 / 17,295 |   15,595 / 1,738 |     17,295 / 38 |  17,333 / 0 |   2,648 (15.3%) |     606 (3.5%) |   2,919 (16.8%) |      0 |    0 |            0 |
| yt-dlp                | mega+dev    |  0 / 28,738 |   26,303 / 2,439 |      28,738 / 4 |  28,742 / 0 |    2,176 (7.6%) |     470 (1.6%) |   4,631 (16.1%) |      0 |    0 |            0 |
| pint                  | mega+dev    |   0 / 3,078 |      2,781 / 313 |      3,078 / 16 |   3,094 / 0 |     650 (21.0%) |     280 (9.0%) |     328 (10.6%) |      0 |    0 |            0 |
| altair                | mega+dev    |   0 / 1,700 |      1,570 / 198 |      1,700 / 68 |   1,768 / 0 |     389 (22.0%) |      52 (2.9%) |       65 (3.7%) |      0 |    0 |            0 |
| seaborn               | mega+dev    |   0 / 2,895 |      2,525 / 396 |      2,895 / 26 |   2,921 / 0 |     658 (22.5%) |     165 (5.6%) |     310 (10.6%) |      0 |    0 |            0 |
| aiohttp               | mega+dev    |   0 / 1,859 |      1,662 / 215 |      1,859 / 18 |   1,877 / 0 |     722 (38.5%) |     160 (8.5%) |     274 (14.6%) |      0 |    0 |            0 |
| websockets            | mega+dev    |     0 / 791 |         706 / 85 |         791 / 0 |     791 / 0 |     364 (46.0%) |     87 (11.0%) |     130 (16.4%) |      0 |    0 |            0 |
| anyio                 | mega+dev    |     0 / 715 |        638 / 110 |        715 / 33 |     748 / 0 |     230 (30.7%) |      41 (5.5%) |       69 (9.2%) |      0 |    0 |            0 |
| zarr                  | mega+dev    |   0 / 2,411 |      2,041 / 431 |      2,411 / 61 |   2,472 / 0 |   1,169 (47.3%) |      79 (3.2%) |      137 (5.5%) |      0 |    0 |            0 |
| joblib                | mega+dev    |   0 / 2,239 |      2,081 / 159 |       2,239 / 1 |   2,240 / 0 |     525 (23.4%) |     200 (8.9%) |     308 (13.8%) |      0 |    0 |            0 |
| networkx              | mega+dev    |  0 / 22,456 |   19,235 / 3,228 |      22,456 / 7 |  22,463 / 0 |   3,977 (17.7%) |  2,274 (10.1%) |   2,674 (11.9%) |      0 |    0 |            0 |
| nibabel               | mega+dev    |   0 / 8,466 |    7,434 / 1,038 |       8,466 / 6 |   8,472 / 0 |   1,877 (22.2%) |    887 (10.5%) |   1,518 (17.9%) |      0 |    0 |            0 |
| narwhals              | mega+dev    |   0 / 3,112 |      3,006 / 173 |      3,112 / 67 |   3,179 / 0 |   1,100 (34.6%) |      81 (2.5%) |      132 (4.2%) |      0 |    0 |            0 |
| xarray                | mega+dev    |  0 / 21,344 |   19,745 / 1,874 |    21,344 / 275 |  21,619 / 0 |   4,829 (22.3%) |  5,788 (26.8%) |   6,727 (31.1%) |      0 |    0 |            0 |
| litestar              | mega+dev    |   0 / 1,909 |      1,599 / 488 |     1,909 / 178 |   2,087 / 0 |     655 (31.4%) |     127 (6.1%) |      201 (9.6%) |      0 |    0 |            0 |
| stripe                | mega+dev    |   0 / 3,357 |      3,308 / 919 |     3,357 / 870 |   4,227 / 0 |     781 (18.5%) |     167 (4.0%) |     671 (15.9%) |      0 |    0 |            0 |
| celery                | mega+dev    |   0 / 3,749 |      3,416 / 333 |       3,749 / 0 |   3,749 / 0 |     508 (13.6%) |     153 (4.1%) |      372 (9.9%) |      0 |    0 |            0 |
| optuna                | mega+dev    |   0 / 3,595 |      3,149 / 478 |      3,595 / 32 |   3,627 / 0 |   1,584 (43.7%) |     235 (6.5%) |     451 (12.4%) |      0 |    0 |            0 |
| dask                  | mega+dev    |  0 / 24,173 |   22,480 / 1,774 |     24,173 / 81 |  24,254 / 0 |   3,278 (13.5%) |   2,106 (8.7%) |   3,398 (14.0%) |      0 |    0 |            0 |
| mypy                  | mega+dev    |  0 / 11,401 |    9,204 / 2,301 |    11,401 / 105 |  11,506 / 0 |   5,790 (50.3%) |  1,330 (11.6%) |   1,731 (15.0%) |      0 |    0 |            0 |
| **Total**             | mega+dev    | 0 / 563,937 | 510,722 / 57,774 | 563,936 / 4,561 | 568,497 / 0 | 144,424 (25.4%) | 68,305 (12.0%) | 108,096 (19.0%) |      0 |    0 |            1 |

Annotation coverage (`--coverage` with `all-scopes`, counted by this checkout for every version):
the share of bindings typed as released, after `--fix`, after `--fix --likely` and after
`--fix --unsafe-fixes`, and how much the first and the last raised it: in percentage points, and as
a share of the bindings that were untyped:

| Corpus                | constricter | Typed as released | After `--fix` | After `--likely` | After `--unsafe-fixes` |           Raised by `--fix` |         Raised with guesses |
| --------------------- | ----------- | ----------------: | ------------: | ---------------: | ---------------------: | --------------------------: | --------------------------: |
| standard library      | mega+dev    |              1.2% |         33.7% |            40.6% |                  46.2% | +32.6 pts, 32.9% of untyped | +45.0 pts, 45.5% of untyped |
| django                | mega+dev    |              0.0% |         15.3% |            20.5% |                  32.1% | +15.3 pts, 15.3% of untyped | +32.1 pts, 32.1% of untyped |
| sqlalchemy            | mega+dev    |             15.3% |         29.6% |            32.7% |                  37.1% | +14.3 pts, 16.9% of untyped | +21.9 pts, 25.8% of untyped |
| pydantic              | mega+dev    |             22.4% |         52.4% |            56.3% |                  62.7% | +30.0 pts, 38.6% of untyped | +40.3 pts, 51.9% of untyped |
| pandas                | mega+dev    |              1.6% |         24.8% |            60.0% |                  63.7% | +23.2 pts, 23.6% of untyped | +62.1 pts, 63.1% of untyped |
| twisted               | mega+dev    |              0.0% |         13.6% |            35.2% |                  40.6% | +13.6 pts, 13.6% of untyped | +40.6 pts, 40.6% of untyped |
| pip                   | mega+dev    |              1.5% |         26.3% |            33.3% |                  41.1% | +24.7 pts, 25.1% of untyped | +39.6 pts, 40.2% of untyped |
| handson-ml3           | mega+dev    |              0.0% |         14.5% |            29.3% |                  29.6% | +14.5 pts, 14.5% of untyped | +29.6 pts, 29.6% of untyped |
| machine-learning-book | mega+dev    |              0.0% |         18.3% |            33.9% |                  37.0% | +18.3 pts, 18.3% of untyped | +37.0 pts, 37.0% of untyped |
| structlog             | mega+dev    |             25.6% |         48.7% |            52.7% |                  55.3% | +23.1 pts, 31.0% of untyped | +29.6 pts, 39.9% of untyped |
| attrs                 | mega+dev    |              0.8% |         24.2% |            27.0% |                  27.8% | +23.5 pts, 23.7% of untyped | +27.0 pts, 27.2% of untyped |
| click                 | mega+dev    |             31.5% |         66.5% |            70.7% |                  73.8% | +35.1 pts, 51.2% of untyped | +42.4 pts, 61.8% of untyped |
| hypercorn             | mega+dev    |             32.4% |         58.5% |            63.2% |                  69.7% | +26.1 pts, 38.6% of untyped | +37.3 pts, 55.2% of untyped |
| starlette             | mega+dev    |             10.3% |         49.1% |            58.5% |                  63.2% | +38.8 pts, 43.3% of untyped | +53.0 pts, 59.0% of untyped |
| werkzeug              | mega+dev    |             14.3% |         50.4% |            56.0% |                  59.6% | +36.1 pts, 42.2% of untyped | +45.3 pts, 52.9% of untyped |
| mkdocs                | mega+dev    |              4.5% |         38.4% |            57.6% |                  62.3% | +33.9 pts, 35.5% of untyped | +57.8 pts, 60.5% of untyped |
| httpx                 | mega+dev    |              6.3% |         45.8% |            57.3% |                  59.6% | +39.5 pts, 42.2% of untyped | +53.4 pts, 56.9% of untyped |
| black                 | mega+dev    |             15.9% |         63.1% |            71.9% |                  74.3% | +47.2 pts, 56.1% of untyped | +58.4 pts, 69.4% of untyped |
| fastapi               | mega+dev    |             42.0% |         62.7% |            66.2% |                  68.3% | +20.7 pts, 35.7% of untyped | +26.3 pts, 45.3% of untyped |
| cattrs                | mega+dev    |              7.0% |         27.4% |            34.5% |                  36.9% | +20.4 pts, 21.9% of untyped | +29.9 pts, 32.1% of untyped |
| pytest                | mega+dev    |             12.1% |         52.7% |            57.5% |                  61.8% | +40.5 pts, 46.1% of untyped | +49.7 pts, 56.6% of untyped |
| botocore              | mega+dev    |              0.5% |         14.9% |            20.3% |                  32.0% | +14.4 pts, 14.5% of untyped | +31.5 pts, 31.7% of untyped |
| uvicorn               | mega+dev    |             23.6% |         60.5% |            65.6% |                  69.4% | +36.9 pts, 48.3% of untyped | +45.8 pts, 59.9% of untyped |
| mcp                   | mega+dev    |             30.7% |         59.7% |            66.5% |                  69.7% | +29.0 pts, 41.9% of untyped | +39.0 pts, 56.3% of untyped |
| requests              | mega+dev    |             28.6% |         45.8% |            47.8% |                  48.7% | +17.2 pts, 24.1% of untyped | +20.0 pts, 28.1% of untyped |
| rich                  | mega+dev    |             13.4% |         54.1% |            66.3% |                  71.3% | +40.6 pts, 46.9% of untyped | +57.8 pts, 66.8% of untyped |
| urllib3               | mega+dev    |             25.8% |         56.3% |            61.3% |                  65.5% | +30.4 pts, 41.0% of untyped | +39.6 pts, 53.5% of untyped |
| sqlmodel              | mega+dev    |             23.8% |         30.5% |            33.5% |                  36.6% |   +6.7 pts, 8.8% of untyped | +12.8 pts, 16.8% of untyped |
| marshmallow           | mega+dev    |             20.1% |         33.6% |            34.9% |                  47.4% | +13.5 pts, 16.9% of untyped | +27.2 pts, 34.1% of untyped |
| textual               | mega+dev    |             15.6% |         52.5% |            59.5% |                  62.7% | +36.9 pts, 43.7% of untyped | +47.1 pts, 55.8% of untyped |
| pdm                   | mega+dev    |             11.7% |         52.2% |            59.7% |                  64.2% | +40.5 pts, 45.9% of untyped | +52.5 pts, 59.4% of untyped |
| strawberry-graphql    | mega+dev    |             30.1% |         55.7% |            63.1% |                  65.0% | +25.6 pts, 36.7% of untyped | +35.0 pts, 50.0% of untyped |
| pygments              | mega+dev    |              0.0% |          9.6% |            11.2% |                  69.8% |   +9.6 pts, 9.6% of untyped | +69.8 pts, 69.8% of untyped |
| streamlink            | mega+dev    |             42.8% |         59.6% |            62.5% |                  71.0% | +16.9 pts, 29.5% of untyped | +28.3 pts, 49.4% of untyped |
| sphinx                | mega+dev    |             10.4% |         49.1% |            55.6% |                  59.7% | +38.6 pts, 43.2% of untyped | +49.3 pts, 55.0% of untyped |
| tox                   | mega+dev    |             16.0% |         63.6% |            68.9% |                  71.3% | +47.6 pts, 56.6% of untyped | +55.3 pts, 65.8% of untyped |
| trio                  | mega+dev    |             15.0% |         46.7% |            56.2% |                  57.8% | +31.6 pts, 37.2% of untyped | +42.8 pts, 50.3% of untyped |
| langchain-core        | mega+dev    |             20.6% |         56.9% |            61.1% |                  63.5% | +36.3 pts, 45.7% of untyped | +42.9 pts, 54.0% of untyped |
| matplotlib            | mega+dev    |              0.7% |         32.3% |            41.3% |                  46.9% | +31.6 pts, 31.8% of untyped | +46.2 pts, 46.5% of untyped |
| healthchecks          | mega+dev    |              3.7% |         31.0% |            40.1% |                  67.8% | +27.2 pts, 28.3% of untyped | +64.1 pts, 66.6% of untyped |
| mealie                | mega+dev    |             36.9% |         64.0% |            72.3% |                  75.1% | +27.1 pts, 43.0% of untyped | +38.2 pts, 60.5% of untyped |
| llms-from-scratch     | mega+dev    |              0.1% |         20.2% |            27.5% |                  28.7% | +20.1 pts, 20.1% of untyped | +28.6 pts, 28.6% of untyped |
| readthedocs           | mega+dev    |              0.9% |         12.1% |            17.2% |                  33.1% | +11.3 pts, 11.4% of untyped | +32.3 pts, 32.6% of untyped |
| polar                 | mega+dev    |             34.8% |         56.5% |            59.7% |                  61.7% | +21.7 pts, 33.3% of untyped | +26.9 pts, 41.3% of untyped |
| beets                 | mega+dev    |             17.8% |         56.9% |            64.1% |                  69.0% | +39.1 pts, 47.6% of untyped | +51.3 pts, 62.3% of untyped |
| ctfd                  | mega+dev    |              3.5% |         13.9% |            22.7% |                  32.8% | +10.3 pts, 10.7% of untyped | +29.3 pts, 30.4% of untyped |
| babybuddy             | mega+dev    |              0.3% |          8.6% |            14.0% |                  23.3% |   +8.3 pts, 8.3% of untyped | +23.0 pts, 23.1% of untyped |
| inventree             | mega+dev    |              1.8% |         16.9% |            20.3% |                  33.4% | +15.0 pts, 15.3% of untyped | +31.6 pts, 32.2% of untyped |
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
| xarray                | mega+dev    |              4.6% |         26.2% |            52.1% |                  56.3% | +21.6 pts, 22.6% of untyped | +51.7 pts, 54.1% of untyped |
| litestar              | mega+dev    |             44.9% |         63.9% |            67.5% |                  69.7% | +18.9 pts, 34.4% of untyped | +24.7 pts, 44.9% of untyped |
| stripe                | mega+dev    |             89.5% |         92.0% |            92.5% |                  94.1% |  +2.4 pts, 23.3% of untyped |  +4.5 pts, 43.3% of untyped |
| celery                | mega+dev    |              0.4% |         13.9% |            18.0% |                  23.8% | +13.5 pts, 13.6% of untyped | +23.4 pts, 23.5% of untyped |
| optuna                | mega+dev    |              7.5% |         48.2% |            54.3% |                  59.8% | +40.7 pts, 44.0% of untyped | +52.3 pts, 56.6% of untyped |
| dask                  | mega+dev    |              1.1% |         14.5% |            23.1% |                  28.4% | +13.4 pts, 13.6% of untyped | +27.3 pts, 27.6% of untyped |
| mypy                  | mega+dev    |             16.8% |         59.0% |            68.8% |                  71.7% | +42.3 pts, 50.8% of untyped | +54.9 pts, 66.0% of untyped |
| **Total**             | mega+dev    |             10.9% |         33.7% |            44.5% |                  50.8% | +22.8 pts, 25.6% of untyped | +39.9 pts, 44.8% of untyped |

Each fix on a copy: by tier, and with `--infer-with` each type checker or a trace:

| corpus                | fix                |  fixed | certain | likely |  guess | broken | left |  typed | bindings | seconds |
| --------------------- | ------------------ | -----: | ------: | -----: | -----: | -----: | ---: | -----: | -------: | ------: |
| standard library      | certain            | 37,451 |  37,451 |        |        |      0 |    0 | 38,780 |  115,001 |   113.5 |
| standard library      | likely             | 45,354 |  37,961 |  7,393 |        |      0 |    0 | 46,683 |  115,001 |   161.4 |
| standard library      | unsafe             | 51,745 |  37,459 |  7,383 |  6,903 |      0 |    0 | 53,074 |  115,001 |   155.9 |
| standard library      | infer-basedpyright | 59,326 |  37,460 |  7,456 | 14,410 |      0 |    4 | 60,655 |  115,001 |   337.8 |
| standard library      | infer-ty           | 57,509 |  37,489 |  7,482 | 12,538 |      0 |    1 | 58,838 |  115,001 |   224.5 |
| standard library      | infer-pyrefly      | 59,766 |  37,450 |  7,522 | 14,794 |      0 |    9 | 61,095 |  115,001 |   315.4 |
| django                | certain            |  2,628 |   2,628 |        |        |      0 |    0 |  2,633 |   17,221 |    19.5 |
| django                | likely             |  3,521 |   2,642 |    879 |        |      0 |    1 |  3,526 |   17,221 |    27.6 |
| django                | unsafe             |  5,525 |   2,629 |    877 |  2,019 |      0 |    0 |  5,530 |   17,221 |    27.5 |
| django                | infer-basedpyright |  5,915 |   2,622 |    870 |  2,423 |      0 |    0 |  5,920 |   17,221 |    99.8 |
| django                | infer-ty           |  5,730 |   2,629 |    874 |  2,227 |      0 |    0 |  5,735 |   17,221 |    59.4 |
| django                | infer-pyrefly      |  6,199 |   2,617 |    875 |  2,707 |      0 |    0 |  6,204 |   17,221 |    66.8 |
| django                | infer-trace        |  6,068 |   2,629 |    890 |  2,549 |      0 |    0 |  6,073 |   17,221 |    21.2 |
| sqlalchemy            | certain            |  2,193 |   2,193 |        |        |      0 |    0 |  4,528 |   15,304 |    25.9 |
| sqlalchemy            | likely             |  2,669 |   2,201 |    468 |        |      0 |    0 |  5,004 |   15,304 |    27.5 |
| sqlalchemy            | unsafe             |  3,346 |   2,193 |    468 |    685 |      0 |    0 |  5,681 |   15,304 |    38.5 |
| sqlalchemy            | infer-basedpyright |  3,897 |   2,195 |    491 |  1,211 |      0 |    0 |  6,232 |   15,304 |   111.7 |
| sqlalchemy            | infer-ty           |  3,993 |   2,196 |    482 |  1,315 |      0 |    0 |  6,328 |   15,304 |    57.2 |
| sqlalchemy            | infer-pyrefly      |  4,251 |   2,195 |    490 |  1,566 |      0 |    0 |  6,586 |   15,304 |    57.6 |
| sqlalchemy            | infer-trace        |  3,497 |   2,193 |    469 |    835 |      0 |    0 |  5,832 |   15,304 |    23.0 |
| pydantic              | certain            |  1,204 |   1,204 |        |        |      0 |    0 |  2,106 |    4,019 |     2.5 |
| pydantic              | likely             |  1,362 |   1,209 |    153 |        |      0 |    0 |  2,264 |    4,019 |     4.8 |
| pydantic              | unsafe             |  1,618 |   1,204 |    152 |    262 |      0 |    0 |  2,520 |    4,019 |     6.2 |
| pydantic              | infer-basedpyright |  1,831 |   1,205 |    147 |    479 |      0 |    0 |  2,733 |    4,019 |    40.5 |
| pydantic              | infer-ty           |  1,776 |   1,205 |    144 |    427 |      0 |    0 |  2,678 |    4,019 |    11.1 |
| pydantic              | infer-pyrefly      |  1,864 |   1,205 |    146 |    513 |      0 |    0 |  2,766 |    4,019 |    13.6 |
| pydantic              | infer-trace        |  1,619 |   1,204 |    152 |    263 |      0 |    0 |  2,521 |    4,019 |    12.4 |
| pandas                | certain            | 18,373 |  18,373 |        |        |      0 |    0 | 19,642 |   79,062 |   111.1 |
| pandas                | likely             | 46,196 |  18,627 | 27,569 |        |      0 |    0 | 47,465 |   79,062 |   304.0 |
| pandas                | unsafe             | 49,083 |  18,372 | 27,513 |  3,198 |      0 |    0 | 50,352 |   79,062 |   311.9 |
| pandas                | infer-basedpyright | 50,981 |  18,360 | 27,428 |  5,193 |      0 |    0 | 52,250 |   79,062 |   645.3 |
| pandas                | infer-ty           | 51,019 |  18,372 | 27,457 |  5,190 |      0 |    0 | 52,288 |   79,062 |   365.8 |
| pandas                | infer-pyrefly      | 51,979 |  18,357 | 27,425 |  6,197 |      0 |    0 | 53,248 |   79,062 |   306.6 |
| pandas                | infer-trace        | 50,330 |  18,374 | 27,357 |  4,599 |      0 |    0 | 51,599 |   79,062 |   195.5 |
| twisted               | certain            |  2,435 |   2,435 |        |        |      0 |    0 |  2,435 |   17,874 |     8.2 |
| twisted               | likely             |  6,286 |   2,479 |  3,807 |        |      0 |    0 |  6,286 |   17,874 |    14.8 |
| twisted               | unsafe             |  7,265 |   2,434 |  3,806 |  1,025 |      0 |    0 |  7,265 |   17,874 |    13.8 |
| twisted               | infer-basedpyright |  8,588 |   2,435 |  3,804 |  2,349 |      0 |    0 |  8,588 |   17,874 |   101.9 |
| twisted               | infer-ty           |  7,642 |   2,434 |  3,803 |  1,405 |      0 |    0 |  7,642 |   17,874 |    47.5 |
| twisted               | infer-pyrefly      |  8,462 |   2,434 |  3,806 |  2,222 |      0 |    0 |  8,462 |   17,874 |    48.4 |
| pip                   | certain            |  2,243 |   2,243 |        |        |      0 |    0 |  2,380 |    9,064 |     5.9 |
| pip                   | likely             |  2,885 |   2,261 |    624 |        |      0 |    0 |  3,022 |    9,064 |    10.1 |
| pip                   | unsafe             |  3,587 |   2,243 |    624 |    720 |      0 |    0 |  3,724 |    9,064 |     9.3 |
| pip                   | infer-basedpyright |  4,290 |   2,244 |    617 |  1,429 |      0 |    0 |  4,427 |    9,064 |    55.1 |
| pip                   | infer-ty           |  3,869 |   2,244 |    621 |  1,004 |      0 |    1 |  4,006 |    9,064 |    31.3 |
| pip                   | infer-pyrefly      |  4,193 |   2,242 |    629 |  1,322 |      0 |    0 |  4,330 |    9,064 |    27.0 |
| handson-ml3           | certain            |    284 |     284 |        |        |      0 |    0 |    284 |    1,952 |     1.7 |
| handson-ml3           | likely             |    572 |     286 |    286 |        |      0 |    0 |    572 |    1,952 |     2.7 |
| handson-ml3           | unsafe             |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     2.2 |
| handson-ml3           | infer-basedpyright |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     3.3 |
| handson-ml3           | infer-ty           |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     4.7 |
| handson-ml3           | infer-pyrefly      |    578 |     284 |    286 |      8 |      0 |    0 |    578 |    1,952 |     3.4 |
| machine-learning-book | certain            |    608 |     608 |        |        |      0 |    0 |    608 |    3,316 |    13.5 |
| machine-learning-book | likely             |  1,123 |     614 |    509 |        |      0 |    0 |  1,123 |    3,316 |    23.3 |
| machine-learning-book | unsafe             |  1,228 |     608 |    507 |    113 |      0 |    0 |  1,228 |    3,316 |    16.8 |
| machine-learning-book | infer-basedpyright |  1,254 |     607 |    510 |    137 |      0 |    0 |  1,254 |    3,316 |    28.1 |
| machine-learning-book | infer-ty           |  1,241 |     607 |    509 |    125 |      0 |    0 |  1,241 |    3,316 |    22.4 |
| machine-learning-book | infer-pyrefly      |  1,249 |     607 |    508 |    134 |      0 |    0 |  1,249 |    3,316 |    24.9 |
| structlog             | certain            |     98 |      98 |        |        |      0 |    0 |    207 |      425 |     0.5 |
| structlog             | likely             |    115 |      98 |     17 |        |      0 |    0 |    224 |      425 |     0.7 |
| structlog             | unsafe             |    126 |      98 |     17 |     11 |      0 |    0 |    235 |      425 |     2.0 |
| structlog             | infer-basedpyright |    150 |      98 |     17 |     35 |      0 |    0 |    259 |      425 |     1.9 |
| structlog             | infer-ty           |    137 |      98 |     17 |     22 |      0 |    0 |    246 |      425 |     1.4 |
| structlog             | infer-pyrefly      |    147 |      98 |     17 |     32 |      0 |    0 |    256 |      425 |     1.3 |
| structlog             | infer-trace        |    126 |      98 |     17 |     11 |      0 |    0 |    235 |      425 |     1.9 |
| attrs                 | certain            |     93 |      93 |        |        |      0 |    0 |     96 |      396 |     0.9 |
| attrs                 | likely             |    104 |      93 |     11 |        |      0 |    0 |    107 |      396 |     1.1 |
| attrs                 | unsafe             |    107 |      93 |     11 |      3 |      0 |    0 |    110 |      396 |     1.6 |
| attrs                 | infer-basedpyright |    126 |      93 |     11 |     22 |      0 |    0 |    129 |      396 |     2.1 |
| attrs                 | infer-ty           |    118 |      93 |     11 |     14 |      0 |    0 |    121 |      396 |     2.6 |
| attrs                 | infer-pyrefly      |    123 |      93 |     11 |     19 |      0 |    0 |    126 |      396 |     3.0 |
| attrs                 | infer-trace        |    110 |      93 |     12 |      5 |      0 |    0 |    113 |      396 |     2.2 |
| click                 | certain            |    311 |     311 |        |        |      0 |    0 |    590 |      887 |     0.5 |
| click                 | likely             |    348 |     311 |     37 |        |      0 |    0 |    627 |      887 |     1.1 |
| click                 | unsafe             |    376 |     311 |     37 |     28 |      0 |    0 |    655 |      887 |     1.3 |
| click                 | infer-basedpyright |    433 |     311 |     33 |     89 |      0 |    0 |    712 |      887 |     8.6 |
| click                 | infer-ty           |    453 |     311 |     31 |    111 |      0 |    0 |    732 |      887 |     2.2 |
| click                 | infer-pyrefly      |    461 |     311 |     34 |    116 |      0 |    0 |    740 |      887 |     1.9 |
| click                 | infer-trace        |    376 |     311 |     37 |     28 |      0 |    0 |    655 |      887 |     2.8 |
| hypercorn             | certain            |    137 |     137 |        |        |      0 |    0 |    307 |      525 |     0.9 |
| hypercorn             | likely             |    162 |     137 |     25 |        |      0 |    0 |    332 |      525 |     1.8 |
| hypercorn             | unsafe             |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     1.0 |
| hypercorn             | infer-basedpyright |    223 |     137 |     20 |     66 |      0 |    0 |    393 |      525 |     1.8 |
| hypercorn             | infer-ty           |    232 |     137 |     20 |     75 |      0 |    0 |    402 |      525 |     2.7 |
| hypercorn             | infer-pyrefly      |    248 |     138 |     25 |     85 |      0 |    0 |    418 |      525 |     2.1 |
| hypercorn             | infer-trace        |    196 |     137 |     25 |     34 |      0 |    0 |    366 |      525 |     1.7 |
| starlette             | certain            |    322 |     322 |        |        |      0 |    0 |    407 |      829 |     0.7 |
| starlette             | likely             |    400 |     324 |     76 |        |      0 |    0 |    485 |      829 |     0.8 |
| starlette             | unsafe             |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     1.8 |
| starlette             | infer-basedpyright |    522 |     322 |     75 |    125 |      0 |    0 |    607 |      829 |     2.8 |
| starlette             | infer-ty           |    507 |     322 |     74 |    111 |      0 |    0 |    592 |      829 |     3.1 |
| starlette             | infer-pyrefly      |    514 |     322 |     75 |    117 |      0 |    0 |    599 |      829 |     2.3 |
| starlette             | infer-trace        |    439 |     322 |     76 |     41 |      0 |    0 |    524 |      829 |     2.2 |
| werkzeug              | certain            |    545 |     545 |        |        |      0 |    0 |    761 |    1,509 |     1.1 |
| werkzeug              | likely             |    629 |     546 |     83 |        |      0 |    0 |    845 |    1,509 |     1.4 |
| werkzeug              | unsafe             |    684 |     545 |     83 |     56 |      0 |    0 |    900 |    1,509 |     2.2 |
| werkzeug              | infer-basedpyright |    797 |     545 |     81 |    171 |      0 |    0 |  1,013 |    1,509 |     7.9 |
| werkzeug              | infer-ty           |    824 |     545 |     83 |    196 |      0 |    0 |  1,040 |    1,509 |     3.6 |
| werkzeug              | infer-pyrefly      |    880 |     546 |     82 |    252 |      0 |    0 |  1,096 |    1,509 |     2.3 |
| werkzeug              | infer-trace        |    684 |     545 |     83 |     56 |      0 |    0 |    900 |    1,509 |     3.6 |
| mkdocs                | certain            |    828 |     828 |        |        |      0 |    0 |    939 |    2,443 |     1.4 |
| mkdocs                | likely             |  1,295 |     862 |    433 |        |      0 |    0 |  1,406 |    2,443 |     2.7 |
| mkdocs                | unsafe             |  1,411 |     828 |    433 |    150 |      0 |    0 |  1,522 |    2,443 |     3.6 |
| mkdocs                | infer-basedpyright |  1,499 |     828 |    431 |    240 |      0 |    0 |  1,610 |    2,443 |    15.1 |
| mkdocs                | infer-ty           |  1,500 |     828 |    434 |    238 |      0 |    0 |  1,611 |    2,443 |     5.1 |
| mkdocs                | infer-pyrefly      |  1,561 |     828 |    434 |    299 |      0 |    0 |  1,672 |    2,443 |     4.7 |
| mkdocs                | infer-trace        |  1,423 |     829 |    433 |    161 |      0 |    0 |  1,534 |    2,443 |     4.0 |
| httpx                 | certain            |    240 |     240 |        |        |      0 |    0 |    278 |      607 |     0.8 |
| httpx                 | likely             |    310 |     250 |     60 |        |      0 |    0 |    348 |      607 |     2.0 |
| httpx                 | unsafe             |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     2.1 |
| httpx                 | infer-basedpyright |    411 |     240 |     59 |    112 |      0 |    0 |    449 |      607 |     3.6 |
| httpx                 | infer-ty           |    394 |     241 |     59 |     94 |      0 |    0 |    432 |      607 |     2.1 |
| httpx                 | infer-pyrefly      |    408 |     241 |     60 |    107 |      0 |    0 |    446 |      607 |     1.7 |
| httpx                 | infer-trace        |    324 |     240 |     60 |     24 |      0 |    0 |    362 |      607 |     1.5 |
| black                 | certain            |    714 |     714 |        |        |      0 |    0 |    954 |    1,513 |     0.9 |
| black                 | likely             |    848 |     723 |    125 |        |      0 |    0 |  1,088 |    1,513 |     3.0 |
| black                 | unsafe             |    884 |     714 |    125 |     45 |      0 |    0 |  1,124 |    1,513 |     2.1 |
| black                 | infer-basedpyright |  1,043 |     714 |    124 |    205 |      0 |    0 |  1,283 |    1,513 |     3.5 |
| black                 | infer-ty           |  1,073 |     714 |    123 |    236 |      0 |    0 |  1,313 |    1,513 |     1.9 |
| black                 | infer-pyrefly      |  1,085 |     714 |    122 |    249 |      0 |    0 |  1,325 |    1,513 |     1.4 |
| black                 | infer-trace        |    884 |     714 |    125 |     45 |      0 |    0 |  1,124 |    1,513 |     1.7 |
| fastapi               | certain            |    265 |     265 |        |        |      0 |    0 |    802 |    1,279 |     1.5 |
| fastapi               | likely             |    310 |     271 |     39 |        |      0 |    0 |    847 |    1,279 |     4.6 |
| fastapi               | unsafe             |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     4.4 |
| fastapi               | infer-basedpyright |    378 |     265 |     36 |     77 |      0 |    0 |    915 |    1,279 |    16.0 |
| fastapi               | infer-ty           |    377 |     265 |     35 |     77 |      0 |    0 |    914 |    1,279 |     3.8 |
| fastapi               | infer-pyrefly      |    399 |     265 |     36 |     98 |      0 |    0 |    936 |    1,279 |     4.7 |
| fastapi               | infer-trace        |    336 |     265 |     39 |     32 |      0 |    0 |    873 |    1,279 |     3.4 |
| cattrs                | certain            |    114 |     114 |        |        |      0 |    0 |    153 |      559 |     0.8 |
| cattrs                | likely             |    154 |     120 |     34 |        |      0 |    0 |    193 |      559 |     1.1 |
| cattrs                | unsafe             |    167 |     117 |     33 |     17 |      0 |    0 |    206 |      559 |     3.3 |
| cattrs                | infer-basedpyright |    200 |     116 |     32 |     52 |      0 |    0 |    239 |      559 |     3.0 |
| cattrs                | infer-ty           |    203 |     114 |     32 |     57 |      0 |    0 |    242 |      559 |     2.8 |
| cattrs                | infer-pyrefly      |    211 |     114 |     32 |     65 |      0 |    0 |    250 |      559 |     2.2 |
| cattrs                | infer-trace        |    167 |     117 |     33 |     17 |      0 |    0 |    206 |      559 |     0.8 |
| pytest                | certain            |  1,385 |   1,385 |        |        |      0 |    0 |  1,800 |    3,418 |     2.2 |
| pytest                | likely             |  1,552 |   1,388 |    164 |        |      0 |    0 |  1,967 |    3,418 |     5.0 |
| pytest                | unsafe             |  1,699 |   1,385 |    164 |    150 |      0 |    0 |  2,114 |    3,418 |     6.7 |
| pytest                | infer-basedpyright |  2,017 |   1,385 |    177 |    455 |      0 |    0 |  2,432 |    3,418 |    13.3 |
| pytest                | infer-ty           |  2,025 |   1,385 |    177 |    463 |      0 |    0 |  2,440 |    3,418 |     8.1 |
| pytest                | infer-pyrefly      |  2,097 |   1,385 |    180 |    532 |      0 |    0 |  2,512 |    3,418 |     7.0 |
| pytest                | infer-trace        |  1,711 |   1,385 |    164 |    162 |      0 |    0 |  2,126 |    3,418 |     3.5 |
| botocore              | certain            |    548 |     548 |        |        |      0 |    0 |    566 |    3,806 |     3.1 |
| botocore              | likely             |    753 |     551 |    202 |        |      0 |    0 |    771 |    3,806 |     4.3 |
| botocore              | unsafe             |  1,199 |     546 |    202 |    451 |      0 |    0 |  1,217 |    3,806 |     5.9 |
| botocore              | infer-basedpyright |  1,329 |     541 |    198 |    590 |      0 |    0 |  1,347 |    3,806 |    21.8 |
| botocore              | infer-ty           |  1,256 |     546 |    202 |    508 |      0 |    0 |  1,274 |    3,806 |    10.7 |
| botocore              | infer-pyrefly      |  1,318 |     541 |    198 |    579 |      0 |    0 |  1,336 |    3,806 |    11.6 |
| botocore              | infer-trace        |  1,531 |     546 |    217 |    768 |      0 |    0 |  1,549 |    3,806 |     7.8 |
| uvicorn               | certain            |    236 |     236 |        |        |      0 |    0 |    387 |      640 |     1.0 |
| uvicorn               | likely             |    269 |     236 |     33 |        |      0 |    0 |    420 |      640 |     0.8 |
| uvicorn               | unsafe             |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     2.3 |
| uvicorn               | infer-basedpyright |    378 |     236 |     33 |    109 |      0 |    0 |    529 |      640 |     3.8 |
| uvicorn               | infer-ty           |    362 |     237 |     33 |     92 |      0 |    0 |    513 |      640 |     2.0 |
| uvicorn               | infer-pyrefly      |    383 |     237 |     34 |    112 |      0 |    0 |    534 |      640 |     2.7 |
| uvicorn               | infer-trace        |    293 |     236 |     33 |     24 |      0 |    0 |    444 |      640 |     2.4 |
| mcp                   | certain            |    720 |     720 |        |        |      0 |    0 |  1,483 |    2,483 |     2.0 |
| mcp                   | likely             |    887 |     725 |    162 |        |      0 |    0 |  1,650 |    2,483 |     2.9 |
| mcp                   | unsafe             |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     4.5 |
| mcp                   | infer-basedpyright |  1,170 |     721 |    165 |    284 |      0 |    0 |  1,933 |    2,483 |     9.5 |
| mcp                   | infer-ty           |  1,165 |     721 |    163 |    281 |      0 |    0 |  1,928 |    2,483 |     6.4 |
| mcp                   | infer-pyrefly      |  1,208 |     721 |    157 |    330 |      0 |    0 |  1,971 |    2,483 |     7.7 |
| mcp                   | infer-trace        |    968 |     720 |    162 |     86 |      0 |    0 |  1,731 |    2,483 |     3.1 |
| requests              | certain            |     96 |      96 |        |        |      0 |    0 |    256 |      559 |     0.9 |
| requests              | likely             |    107 |      96 |     11 |        |      0 |    0 |    267 |      559 |     0.9 |
| requests              | unsafe             |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     1.9 |
| requests              | infer-basedpyright |    220 |      96 |      9 |    115 |      0 |    0 |    380 |      559 |     2.8 |
| requests              | infer-ty           |    222 |      96 |      8 |    118 |      0 |    0 |    382 |      559 |     3.0 |
| requests              | infer-pyrefly      |    240 |      96 |      9 |    135 |      0 |    0 |    400 |      559 |     3.4 |
| requests              | infer-trace        |    112 |      96 |     11 |      5 |      0 |    0 |    272 |      559 |     2.3 |
| rich                  | certain            |  1,022 |   1,022 |        |        |      0 |    0 |  1,360 |    2,516 |     1.4 |
| rich                  | likely             |  1,330 |   1,032 |    298 |        |      0 |    0 |  1,668 |    2,516 |     2.2 |
| rich                  | unsafe             |  1,455 |   1,022 |    296 |    137 |      0 |    0 |  1,793 |    2,516 |     1.9 |
| rich                  | infer-basedpyright |  1,769 |   1,022 |    291 |    456 |      0 |    0 |  2,107 |    2,516 |    12.7 |
| rich                  | infer-ty           |  1,733 |   1,022 |    298 |    413 |      0 |    0 |  2,071 |    2,516 |     7.1 |
| rich                  | infer-pyrefly      |  1,819 |   1,022 |    305 |    492 |      0 |    0 |  2,157 |    2,516 |     3.5 |
| rich                  | infer-trace        |  1,455 |   1,022 |    296 |    137 |      0 |    0 |  1,793 |    2,516 |     3.6 |
| urllib3               | certain            |    260 |     260 |        |        |      0 |    0 |    481 |      855 |     2.1 |
| urllib3               | likely             |    303 |     264 |     39 |        |      0 |    0 |    524 |      855 |     1.9 |
| urllib3               | unsafe             |    339 |     260 |     39 |     40 |      0 |    0 |    560 |      855 |     2.0 |
| urllib3               | infer-basedpyright |    410 |     260 |     37 |    113 |      0 |    0 |    631 |      855 |    10.0 |
| urllib3               | infer-ty           |    416 |     260 |     37 |    119 |      0 |    0 |    637 |      855 |     3.1 |
| urllib3               | infer-pyrefly      |    433 |     260 |     37 |    136 |      0 |    0 |    654 |      855 |     3.6 |
| urllib3               | infer-trace        |    339 |     260 |     39 |     40 |      0 |    0 |    560 |      855 |     3.2 |
| sqlmodel              | certain            |     11 |      11 |        |        |      0 |    0 |     50 |      164 |     0.7 |
| sqlmodel              | likely             |     16 |      11 |      5 |        |      0 |    0 |     55 |      164 |     1.6 |
| sqlmodel              | unsafe             |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     3.7 |
| sqlmodel              | infer-basedpyright |     23 |      11 |      5 |      7 |      0 |    0 |     62 |      164 |     6.0 |
| sqlmodel              | infer-ty           |     22 |      11 |      5 |      6 |      0 |    0 |     61 |      164 |     6.2 |
| sqlmodel              | infer-pyrefly      |     30 |      11 |      5 |     14 |      0 |    0 |     69 |      164 |     4.7 |
| sqlmodel              | infer-trace        |     21 |      11 |      5 |      5 |      0 |    0 |     60 |      164 |     1.2 |
| marshmallow           | certain            |     51 |      51 |        |        |      0 |    0 |    127 |      378 |     0.9 |
| marshmallow           | likely             |     56 |      51 |      5 |        |      0 |    0 |    132 |      378 |     1.2 |
| marshmallow           | unsafe             |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     1.5 |
| marshmallow           | infer-basedpyright |    119 |      51 |      5 |     63 |      0 |    0 |    195 |      378 |     3.5 |
| marshmallow           | infer-ty           |    119 |      51 |      5 |     63 |      0 |    0 |    195 |      378 |     4.0 |
| marshmallow           | infer-pyrefly      |    126 |      51 |      5 |     70 |      0 |    0 |    202 |      378 |     3.5 |
| marshmallow           | infer-trace        |    103 |      51 |      5 |     47 |      0 |    0 |    179 |      378 |     2.5 |
| textual               | certain            |  2,836 |   2,836 |        |        |      0 |    1 |  4,030 |    7,677 |     3.7 |
| textual               | likely             |  3,370 |   2,866 |    504 |        |      0 |    0 |  4,564 |    7,677 |     5.2 |
| textual               | unsafe             |  3,618 |   2,837 |    501 |    280 |      0 |    0 |  4,812 |    7,677 |     5.6 |
| textual               | infer-basedpyright |  4,693 |   2,836 |    544 |  1,313 |      0 |    0 |  5,887 |    7,677 |    42.2 |
| textual               | infer-ty           |  4,828 |   2,836 |    554 |  1,438 |      0 |    0 |  6,022 |    7,677 |    22.8 |
| textual               | infer-pyrefly      |  4,936 |   2,836 |    555 |  1,545 |      0 |    0 |  6,130 |    7,677 |    15.4 |
| pdm                   | certain            |  1,247 |   1,247 |        |        |      0 |    0 |  1,608 |    3,079 |     4.0 |
| pdm                   | likely             |  1,478 |   1,265 |    213 |        |      0 |    0 |  1,839 |    3,079 |     8.8 |
| pdm                   | unsafe             |  1,615 |   1,247 |    211 |    157 |      0 |    0 |  1,976 |    3,079 |     7.1 |
| pdm                   | infer-basedpyright |  1,937 |   1,252 |    215 |    470 |      0 |    0 |  2,298 |    3,079 |    22.5 |
| pdm                   | infer-ty           |  1,981 |   1,252 |    215 |    514 |      0 |    0 |  2,342 |    3,079 |    24.1 |
| pdm                   | infer-pyrefly      |  2,041 |   1,252 |    217 |    572 |      0 |    0 |  2,402 |    3,079 |    14.9 |
| pdm                   | infer-trace        |  1,615 |   1,247 |    211 |    157 |      0 |    0 |  1,976 |    3,079 |     6.9 |
| strawberry-graphql    | certain            |    662 |     662 |        |        |      0 |    0 |  1,438 |    2,582 |     5.3 |
| strawberry-graphql    | likely             |    853 |     664 |    189 |        |      0 |    0 |  1,629 |    2,582 |     9.7 |
| strawberry-graphql    | unsafe             |    903 |     662 |    189 |     52 |      0 |    0 |  1,679 |    2,582 |    19.0 |
| strawberry-graphql    | infer-basedpyright |  1,039 |     664 |    184 |    191 |      0 |    0 |  1,815 |    2,582 |    26.9 |
| strawberry-graphql    | infer-ty           |  1,042 |     664 |    183 |    195 |      0 |    0 |  1,818 |    2,582 |    15.0 |
| strawberry-graphql    | infer-pyrefly      |  1,043 |     663 |    183 |    197 |      0 |    0 |  1,819 |    2,582 |    10.7 |
| strawberry-graphql    | infer-trace        |    903 |     662 |    189 |     52 |      0 |    0 |  1,679 |    2,582 |     4.3 |
| pygments              | certain            |    736 |     736 |        |        |      0 |    0 |    736 |    7,666 |     4.8 |
| pygments              | likely             |    858 |     739 |    119 |        |      0 |    0 |    858 |    7,666 |     9.3 |
| pygments              | unsafe             |  5,353 |     736 |    119 |  4,498 |      0 |    0 |  5,353 |    7,666 |    12.3 |
| pygments              | infer-basedpyright |  5,445 |     736 |    121 |  4,588 |      0 |    0 |  5,445 |    7,666 |    37.9 |
| pygments              | infer-ty           |  5,448 |     736 |    120 |  4,592 |      0 |    0 |  5,448 |    7,666 |    14.7 |
| pygments              | infer-pyrefly      |  5,518 |     736 |    122 |  4,660 |      0 |    0 |  5,518 |    7,666 |    15.3 |
| pygments              | infer-trace        |  5,473 |     731 |    132 |  4,610 |      0 |    0 |  5,473 |    7,666 |    15.7 |
| streamlink            | certain            |    894 |     894 |        |        |      0 |    0 |  3,156 |    5,291 |     3.8 |
| streamlink            | likely             |  1,043 |     900 |    143 |        |      0 |    0 |  3,305 |    5,291 |    11.2 |
| streamlink            | unsafe             |  1,496 |     894 |    143 |    459 |      0 |    0 |  3,758 |    5,291 |     5.5 |
| streamlink            | infer-basedpyright |  1,787 |     897 |    152 |    738 |      0 |    0 |  4,049 |    5,291 |    41.7 |
| streamlink            | infer-ty           |  1,713 |     895 |    149 |    669 |      0 |    0 |  3,975 |    5,291 |    23.4 |
| streamlink            | infer-pyrefly      |  1,757 |     896 |    149 |    712 |      0 |    0 |  4,019 |    5,291 |    19.0 |
| streamlink            | infer-trace        |  1,504 |     894 |    143 |    467 |      0 |    0 |  3,766 |    5,291 |    16.7 |
| sphinx                | certain            |  3,441 |   3,441 |        |        |      0 |    0 |  4,369 |    8,901 |     4.5 |
| sphinx                | likely             |  4,021 |   3,454 |    567 |        |      0 |    0 |  4,949 |    8,901 |    13.9 |
| sphinx                | unsafe             |  4,387 |   3,441 |    565 |    381 |      0 |    0 |  5,315 |    8,901 |    10.6 |
| sphinx                | infer-basedpyright |  5,095 |   3,442 |    569 |  1,084 |      0 |    0 |  6,023 |    8,901 |    40.4 |
| sphinx                | infer-ty           |  5,210 |   3,441 |    558 |  1,211 |      0 |    0 |  6,138 |    8,901 |    31.1 |
| sphinx                | infer-pyrefly      |  5,325 |   3,442 |    563 |  1,320 |      0 |    0 |  6,253 |    8,901 |    29.2 |
| sphinx                | infer-trace        |  4,387 |   3,441 |    565 |    381 |      0 |    0 |  5,315 |    8,901 |     9.6 |
| tox                   | certain            |    998 |     998 |        |        |      0 |    0 |  1,334 |    2,098 |     3.9 |
| tox                   | likely             |  1,110 |   1,001 |    109 |        |      0 |    0 |  1,446 |    2,098 |     5.3 |
| tox                   | unsafe             |  1,160 |     998 |    109 |     53 |      0 |    0 |  1,496 |    2,098 |     4.4 |
| tox                   | infer-basedpyright |  1,365 |   1,000 |    117 |    248 |      0 |    0 |  1,701 |    2,098 |    10.3 |
| tox                   | infer-ty           |  1,393 |   1,000 |    114 |    279 |      0 |    0 |  1,729 |    2,098 |     4.8 |
| tox                   | infer-pyrefly      |  1,432 |   1,000 |    114 |    318 |      0 |    0 |  1,768 |    2,098 |     7.1 |
| tox                   | infer-trace        |  1,160 |     998 |    109 |     53 |      0 |    0 |  1,496 |    2,098 |     2.3 |
| trio                  | certain            |  1,117 |   1,117 |        |        |      0 |    0 |  1,648 |    3,531 |     7.1 |
| trio                  | likely             |  1,453 |   1,123 |    330 |        |      0 |    0 |  1,984 |    3,531 |    11.1 |
| trio                  | unsafe             |  1,510 |   1,117 |    330 |     63 |      0 |    0 |  2,041 |    3,531 |     5.2 |
| trio                  | infer-basedpyright |  1,765 |   1,118 |    337 |    310 |      0 |    0 |  2,296 |    3,531 |    13.1 |
| trio                  | infer-ty           |  1,892 |   1,118 |    337 |    437 |      0 |    0 |  2,423 |    3,531 |    18.7 |
| trio                  | infer-pyrefly      |  1,997 |   1,118 |    337 |    542 |      0 |    0 |  2,528 |    3,531 |     7.9 |
| trio                  | infer-trace        |  1,510 |   1,117 |    330 |     63 |      0 |    0 |  2,041 |    3,531 |    10.5 |
| langchain-core        | certain            |  1,705 |   1,705 |        |        |      0 |    0 |  2,671 |    4,696 |     5.1 |
| langchain-core        | likely             |  1,901 |   1,712 |    189 |        |      0 |    0 |  2,867 |    4,696 |    11.7 |
| langchain-core        | unsafe             |  2,016 |   1,705 |    189 |    122 |      0 |    0 |  2,982 |    4,696 |    10.1 |
| langchain-core        | infer-basedpyright |  2,245 |   1,705 |    188 |    352 |      0 |    0 |  3,211 |    4,696 |    51.3 |
| langchain-core        | infer-ty           |  2,261 |   1,705 |    193 |    363 |      0 |    0 |  3,227 |    4,696 |    13.8 |
| langchain-core        | infer-pyrefly      |  2,353 |   1,705 |    196 |    452 |      0 |    0 |  3,319 |    4,696 |    15.9 |
| langchain-core        | infer-trace        |  2,016 |   1,705 |    189 |    122 |      0 |    0 |  2,982 |    4,696 |     7.0 |
| matplotlib            | certain            |  7,664 |   7,664 |        |        |      0 |    0 |  7,842 |   24,261 |    53.2 |
| matplotlib            | likely             |  9,830 |   7,738 |  2,092 |        |      0 |    0 | 10,008 |   24,261 |    79.3 |
| matplotlib            | unsafe             | 11,210 |   7,672 |  2,086 |  1,452 |      0 |    0 | 11,388 |   24,261 |    70.5 |
| matplotlib            | infer-basedpyright | 12,662 |   7,682 |  2,162 |  2,818 |      0 |    0 | 12,840 |   24,261 |   209.3 |
| matplotlib            | infer-ty           | 12,662 |   7,672 |  2,156 |  2,834 |      0 |    0 | 12,840 |   24,261 |   139.7 |
| matplotlib            | infer-pyrefly      | 13,385 |   7,669 |  2,163 |  3,553 |      0 |    0 | 13,563 |   24,261 |   117.1 |
| healthchecks          | certain            |  1,597 |   1,597 |        |        |      0 |    0 |  1,817 |    5,870 |     5.5 |
| healthchecks          | likely             |  2,131 |   1,601 |    530 |        |      0 |    0 |  2,351 |    5,870 |    16.0 |
| healthchecks          | unsafe             |  3,762 |   1,597 |    530 |  1,635 |      0 |    0 |  3,982 |    5,870 |     9.7 |
| healthchecks          | infer-basedpyright |  4,004 |   1,607 |    537 |  1,860 |      0 |    0 |  4,224 |    5,870 |    41.3 |
| healthchecks          | infer-ty           |  4,040 |   1,606 |    532 |  1,902 |      0 |    0 |  4,260 |    5,870 |    32.3 |
| healthchecks          | infer-pyrefly      |  4,056 |   1,598 |    536 |  1,922 |      0 |    0 |  4,276 |    5,870 |    29.9 |
| healthchecks          | infer-trace        |  3,762 |   1,597 |    530 |  1,635 |      0 |    0 |  3,982 |    5,870 |    17.7 |
| mealie                | certain            |  1,731 |   1,731 |        |        |      0 |    0 |  4,082 |    6,379 |    33.2 |
| mealie                | likely             |  2,261 |   1,759 |    502 |        |      0 |    0 |  4,612 |    6,379 |    36.2 |
| mealie                | unsafe             |  2,438 |   1,735 |    502 |    201 |      0 |    0 |  4,789 |    6,379 |    31.3 |
| mealie                | infer-basedpyright |  2,937 |   1,733 |    506 |    698 |      0 |    0 |  5,288 |    6,379 |    95.5 |
| mealie                | infer-ty           |  2,915 |   1,732 |    510 |    673 |      0 |    0 |  5,266 |    6,379 |    48.0 |
| mealie                | infer-pyrefly      |  3,045 |   1,732 |    508 |    805 |      0 |    0 |  5,396 |    6,379 |    42.0 |
| mealie                | infer-trace        |  2,442 |   1,735 |    502 |    205 |      0 |    0 |  4,793 |    6,379 |    34.8 |
| llms-from-scratch     | certain            |  1,992 |   1,992 |        |        |      0 |    0 |  2,001 |    9,918 |     8.6 |
| llms-from-scratch     | likely             |  2,719 |   2,004 |    715 |        |      0 |    0 |  2,728 |    9,918 |    11.7 |
| llms-from-scratch     | unsafe             |  2,833 |   1,992 |    715 |    126 |      0 |    0 |  2,842 |    9,918 |    10.2 |
| llms-from-scratch     | infer-basedpyright |  2,870 |   1,992 |    715 |    163 |      0 |    0 |  2,879 |    9,918 |    21.1 |
| llms-from-scratch     | infer-ty           |  2,871 |   1,992 |    716 |    163 |      0 |    0 |  2,880 |    9,918 |    25.8 |
| llms-from-scratch     | infer-pyrefly      |  2,975 |   1,992 |    717 |    266 |      0 |    0 |  2,984 |    9,918 |    23.9 |
| readthedocs           | certain            |  1,606 |   1,606 |        |        |      0 |    0 |  1,730 |   14,273 |    23.8 |
| readthedocs           | likely             |  2,331 |   1,620 |    711 |        |      0 |    0 |  2,455 |   14,273 |    33.6 |
| readthedocs           | unsafe             |  4,606 |   1,606 |    709 |  2,291 |      0 |    0 |  4,730 |   14,273 |    37.6 |
| readthedocs           | infer-basedpyright |  5,144 |   1,607 |    712 |  2,825 |      0 |    0 |  5,268 |   14,273 |   108.3 |
| readthedocs           | infer-ty           |  4,790 |   1,606 |    708 |  2,476 |      0 |    0 |  4,914 |   14,273 |    71.3 |
| readthedocs           | infer-pyrefly      |  5,221 |   1,606 |    712 |  2,903 |      0 |    0 |  5,345 |   14,273 |    79.5 |
| polar                 | certain            |  5,511 |   5,511 |        |        |      0 |    0 | 14,323 |   25,351 |    13.5 |
| polar                 | likely             |  6,320 |   5,589 |    731 |        |      0 |    0 | 15,132 |   25,351 |    28.0 |
| polar                 | unsafe             |  6,824 |   5,511 |    731 |    582 |      0 |    0 | 15,636 |   25,351 |    17.8 |
| polar                 | infer-basedpyright | 10,189 |   5,519 |    774 |  3,896 |      0 |    0 | 19,001 |   25,351 |   156.9 |
| polar                 | infer-ty           | 10,500 |   5,515 |    765 |  4,220 |      0 |    0 | 19,312 |   25,351 |    47.5 |
| polar                 | infer-pyrefly      | 10,656 |   5,514 |    777 |  4,365 |      0 |    0 | 19,468 |   25,351 |    52.3 |
| beets                 | certain            |    806 |     806 |        |        |      0 |    0 |  1,172 |    2,060 |     2.6 |
| beets                 | likely             |    954 |     806 |    148 |        |      0 |    0 |  1,320 |    2,060 |     3.4 |
| beets                 | unsafe             |  1,056 |     806 |    146 |    104 |      0 |    0 |  1,422 |    2,060 |     8.1 |
| beets                 | infer-basedpyright |  1,263 |     810 |    153 |    300 |      0 |    0 |  1,629 |    2,060 |    14.9 |
| beets                 | infer-ty           |  1,286 |     810 |    157 |    319 |      0 |    0 |  1,652 |    2,060 |     6.0 |
| beets                 | infer-pyrefly      |  1,320 |     810 |    155 |    355 |      0 |    0 |  1,686 |    2,060 |     6.2 |
| beets                 | infer-trace        |  1,057 |     807 |    146 |    104 |      0 |    0 |  1,423 |    2,060 |     5.1 |
| ctfd                  | certain            |    305 |     305 |        |        |      0 |    0 |    410 |    2,958 |     3.8 |
| ctfd                  | likely             |    567 |     315 |    252 |        |      0 |    0 |    672 |    2,958 |     5.6 |
| ctfd                  | unsafe             |    866 |     305 |    251 |    310 |      0 |    0 |    971 |    2,958 |     5.9 |
| ctfd                  | infer-basedpyright |    923 |     306 |    250 |    367 |      0 |    0 |  1,028 |    2,958 |    18.0 |
| ctfd                  | infer-ty           |    894 |     305 |    249 |    340 |      0 |    0 |    999 |    2,958 |    12.7 |
| ctfd                  | infer-pyrefly      |    916 |     306 |    247 |    363 |      0 |    0 |  1,021 |    2,958 |     7.7 |
| babybuddy             | certain            |    251 |     251 |        |        |      0 |    0 |    261 |    3,030 |     6.5 |
| babybuddy             | likely             |    415 |     256 |    159 |        |      0 |    0 |    425 |    3,030 |    11.2 |
| babybuddy             | unsafe             |    697 |     251 |    159 |    287 |      0 |    0 |    707 |    3,030 |     8.9 |
| babybuddy             | infer-basedpyright |    767 |     251 |    160 |    356 |      0 |    0 |    777 |    3,030 |     9.1 |
| babybuddy             | infer-ty           |    764 |     251 |    159 |    354 |      0 |    0 |    774 |    3,030 |    10.7 |
| babybuddy             | infer-pyrefly      |    799 |     251 |    159 |    389 |      0 |    0 |    809 |    3,030 |    12.2 |
| inventree             | certain            |  2,648 |   2,648 |        |        |      0 |    0 |  2,972 |   17,614 |    24.2 |
| inventree             | likely             |  3,254 |   2,672 |    582 |        |      0 |    0 |  3,578 |   17,614 |    54.8 |
| inventree             | unsafe             |  5,567 |   2,649 |    582 |  2,336 |      0 |    0 |  5,891 |   17,614 |    61.2 |
| inventree             | infer-basedpyright |  6,171 |   2,652 |    589 |  2,930 |      0 |    0 |  6,495 |   17,614 |   131.8 |
| inventree             | infer-ty           |  6,063 |   2,650 |    592 |  2,821 |      0 |    0 |  6,387 |   17,614 |    77.3 |
| inventree             | infer-pyrefly      |  6,102 |   2,651 |    585 |  2,866 |      0 |    0 |  6,426 |   17,614 |    67.9 |
| yt-dlp                | certain            |  2,176 |   2,176 |        |        |      0 |    0 |  2,279 |   28,841 |    14.1 |
| yt-dlp                | likely             |  2,646 |   2,193 |    453 |        |      0 |    0 |  2,749 |   28,841 |    19.8 |
| yt-dlp                | unsafe             |  6,807 |   2,176 |    451 |  4,180 |      0 |    0 |  6,910 |   28,841 |    24.5 |
| yt-dlp                | infer-basedpyright |  7,520 |   2,177 |    448 |  4,895 |      0 |    0 |  7,623 |   28,841 |  2182.6 |
| yt-dlp                | infer-ty           |  6,993 |   2,176 |    447 |  4,370 |      0 |    0 |  7,096 |   28,841 |    46.9 |
| yt-dlp                | infer-pyrefly      |  7,450 |   2,177 |    449 |  4,824 |      0 |    0 |  7,553 |   28,841 |    55.0 |
| yt-dlp                | infer-trace        |  6,845 |   2,178 |    450 |  4,217 |      0 |    0 |  6,948 |   28,841 |    19.0 |
| pint                  | certain            |    650 |     650 |        |        |      0 |    0 |    815 |    3,243 |     3.2 |
| pint                  | likely             |    930 |     650 |    280 |        |      0 |    0 |  1,095 |    3,243 |     4.7 |
| pint                  | unsafe             |    978 |     650 |    280 |     48 |      0 |    0 |  1,143 |    3,243 |    10.8 |
| pint                  | infer-basedpyright |  1,223 |     651 |    284 |    288 |      0 |    0 |  1,388 |    3,243 |    52.9 |
| pint                  | infer-ty           |  1,132 |     651 |    280 |    201 |      0 |    0 |  1,297 |    3,243 |    19.6 |
| pint                  | infer-pyrefly      |  1,367 |     651 |    287 |    429 |      0 |    0 |  1,532 |    3,243 |    15.0 |
| pint                  | infer-trace        |    985 |     650 |    280 |     55 |      0 |    0 |  1,150 |    3,243 |    11.4 |
| altair                | certain            |    389 |     389 |        |        |      0 |    0 |  2,071 |    3,383 |     7.2 |
| altair                | likely             |    441 |     389 |     52 |        |      0 |    0 |  2,123 |    3,383 |    10.0 |
| altair                | unsafe             |    454 |     389 |     52 |     13 |      0 |    0 |  2,136 |    3,383 |    19.7 |
| altair                | infer-basedpyright |    531 |     389 |     54 |     88 |      0 |    0 |  2,213 |    3,383 |    28.4 |
| altair                | infer-ty           |    517 |     389 |     52 |     76 |      0 |    0 |  2,199 |    3,383 |    27.6 |
| altair                | infer-pyrefly      |    554 |     389 |     53 |    112 |      0 |    0 |  2,236 |    3,383 |    43.8 |
| altair                | infer-trace        |    461 |     389 |     53 |     19 |      0 |    0 |  2,143 |    3,383 |    10.7 |
| seaborn               | certain            |    658 |     658 |        |        |      0 |    0 |    873 |    3,110 |     8.7 |
| seaborn               | likely             |    823 |     665 |    158 |        |      0 |    0 |  1,038 |    3,110 |     9.8 |
| seaborn               | unsafe             |    968 |     658 |    158 |    152 |      0 |    0 |  1,183 |    3,110 |    15.4 |
| seaborn               | infer-basedpyright |  1,113 |     658 |    154 |    301 |      0 |    0 |  1,328 |    3,110 |    65.2 |
| seaborn               | infer-ty           |  1,049 |     657 |    155 |    237 |      0 |    0 |  1,264 |    3,110 |    20.5 |
| seaborn               | infer-pyrefly      |  1,140 |     658 |    144 |    338 |      0 |    0 |  1,355 |    3,110 |    16.9 |
| seaborn               | infer-trace        |  1,020 |     662 |    159 |    199 |      0 |    0 |  1,235 |    3,110 |    14.8 |
| aiohttp               | certain            |    722 |     722 |        |        |      0 |    0 |  1,298 |    2,433 |     1.7 |
| aiohttp               | likely             |    882 |     730 |    152 |        |      0 |    0 |  1,458 |    2,433 |     3.1 |
| aiohttp               | unsafe             |    996 |     722 |    152 |    122 |      0 |    0 |  1,572 |    2,433 |     3.0 |
| aiohttp               | infer-basedpyright |  1,253 |     724 |    149 |    380 |      0 |    0 |  1,829 |    2,433 |     6.7 |
| aiohttp               | infer-ty           |  1,275 |     724 |    148 |    403 |      0 |    0 |  1,851 |    2,433 |    10.6 |
| aiohttp               | infer-pyrefly      |  1,300 |     724 |    146 |    430 |      0 |    0 |  1,876 |    2,433 |     7.0 |
| aiohttp               | infer-trace        |    996 |     722 |    152 |    122 |      0 |    0 |  1,572 |    2,433 |     3.9 |
| websockets            | certain            |    364 |     364 |        |        |      0 |    0 |    491 |      918 |     0.9 |
| websockets            | likely             |    451 |     367 |     84 |        |      0 |    0 |    578 |      918 |     1.5 |
| websockets            | unsafe             |    494 |     364 |     84 |     46 |      0 |    0 |    621 |      918 |     2.5 |
| websockets            | infer-basedpyright |    605 |     366 |     81 |    158 |      0 |    0 |    732 |      918 |    11.5 |
| websockets            | infer-ty           |    611 |     366 |     83 |    162 |      0 |    0 |    738 |      918 |     6.6 |
| websockets            | infer-pyrefly      |    602 |     366 |     83 |    153 |      0 |    0 |    729 |      918 |     6.1 |
| websockets            | infer-trace        |    494 |     364 |     84 |     46 |      0 |    0 |    621 |      918 |     5.2 |
| anyio                 | certain            |    230 |     230 |        |        |      0 |    0 |    505 |      990 |     1.6 |
| anyio                 | likely             |    271 |     230 |     41 |        |      0 |    0 |    546 |      990 |     1.8 |
| anyio                 | unsafe             |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     3.6 |
| anyio                 | infer-basedpyright |    385 |     230 |     44 |    111 |      0 |    0 |    660 |      990 |     7.9 |
| anyio                 | infer-ty           |    412 |     230 |     44 |    138 |      0 |    0 |    687 |      990 |     5.4 |
| anyio                 | infer-pyrefly      |    449 |     230 |     44 |    175 |      0 |    0 |    724 |      990 |     4.0 |
| anyio                 | infer-trace        |    299 |     230 |     41 |     28 |      0 |    0 |    574 |      990 |     4.4 |
| zarr                  | certain            |  1,169 |   1,169 |        |        |      0 |    0 |  1,837 |    3,079 |     2.7 |
| zarr                  | likely             |  1,248 |   1,169 |     79 |        |      0 |    0 |  1,916 |    3,079 |     4.5 |
| zarr                  | unsafe             |  1,306 |   1,169 |     79 |     58 |      0 |    0 |  1,974 |    3,079 |     3.9 |
| zarr                  | infer-basedpyright |  1,680 |   1,169 |     89 |    422 |      0 |    0 |  2,348 |    3,079 |    24.8 |
| zarr                  | infer-ty           |  1,658 |   1,169 |     88 |    401 |      0 |    0 |  2,326 |    3,079 |     9.4 |
| zarr                  | infer-pyrefly      |  1,759 |   1,169 |     90 |    500 |      0 |    0 |  2,427 |    3,079 |     8.3 |
| zarr                  | infer-trace        |  1,306 |   1,169 |     79 |     58 |      0 |    0 |  1,974 |    3,079 |     6.9 |
| joblib                | certain            |    525 |     525 |        |        |      0 |    0 |    526 |    2,241 |     3.2 |
| joblib                | likely             |    725 |     530 |    195 |        |      0 |    0 |    726 |    2,241 |     5.0 |
| joblib                | unsafe             |    833 |     524 |    195 |    114 |      0 |    0 |    834 |    2,241 |     6.0 |
| joblib                | infer-basedpyright |    944 |     524 |    194 |    226 |      0 |    0 |    945 |    2,241 |     7.0 |
| joblib                | infer-ty           |    889 |     524 |    196 |    169 |      0 |    0 |    890 |    2,241 |    10.2 |
| joblib                | infer-pyrefly      |    943 |     522 |    195 |    226 |      0 |    0 |    944 |    2,241 |     6.4 |
| joblib                | infer-trace        |    845 |     524 |    197 |    124 |      0 |    0 |    846 |    2,241 |     5.2 |
| networkx              | certain            |  3,977 |   3,977 |        |        |      0 |    0 |  4,039 |   22,518 |    21.5 |
| networkx              | likely             |  6,251 |   3,997 |  2,254 |        |      0 |    0 |  6,313 |   22,518 |    39.8 |
| networkx              | unsafe             |  6,651 |   3,980 |  2,251 |    420 |      0 |    0 |  6,713 |   22,518 |    56.2 |
| networkx              | infer-basedpyright |  7,640 |   3,980 |  2,266 |  1,394 |      0 |    0 |  7,702 |   22,518 |   154.2 |
| networkx              | infer-ty           |  7,070 |   3,980 |  2,234 |    856 |      0 |    0 |  7,132 |   22,518 |    62.7 |
| networkx              | infer-pyrefly      |  7,348 |   3,979 |  2,245 |  1,124 |      0 |    0 |  7,410 |   22,518 |   103.7 |
| networkx              | infer-trace        |  7,072 |   3,980 |  2,272 |    820 |      0 |    0 |  7,134 |   22,518 |    34.3 |
| nibabel               | certain            |  1,877 |   1,877 |        |        |      0 |    0 |  1,959 |    8,550 |     4.3 |
| nibabel               | likely             |  2,764 |   1,900 |    864 |        |      0 |    0 |  2,846 |    8,550 |     9.4 |
| nibabel               | unsafe             |  3,395 |   1,877 |    860 |    658 |      0 |    0 |  3,477 |    8,550 |    17.4 |
| nibabel               | infer-basedpyright |  3,928 |   1,877 |    878 |  1,173 |      0 |    0 |  4,010 |    8,550 |    73.1 |
| nibabel               | infer-ty           |  3,917 |   1,877 |    901 |  1,139 |      0 |    0 |  3,999 |    8,550 |   103.0 |
| nibabel               | infer-pyrefly      |  4,460 |   1,876 |    905 |  1,679 |      0 |    0 |  4,542 |    8,550 |    26.2 |
| nibabel               | infer-trace        |  3,473 |   1,878 |    863 |    732 |      0 |    0 |  3,555 |    8,550 |    11.6 |
| narwhals              | certain            |  1,100 |   1,100 |        |        |      0 |    0 |  1,965 |    3,985 |     3.6 |
| narwhals              | likely             |  1,181 |   1,102 |     79 |        |      0 |    0 |  2,046 |    3,985 |    15.1 |
| narwhals              | unsafe             |  1,232 |   1,101 |     79 |     52 |      0 |    0 |  2,097 |    3,985 |    24.0 |
| narwhals              | infer-basedpyright |  1,738 |   1,101 |     87 |    550 |      0 |    0 |  2,603 |    3,985 |    54.9 |
| narwhals              | infer-ty           |  1,671 |   1,101 |     97 |    473 |      0 |    0 |  2,536 |    3,985 |    43.8 |
| narwhals              | infer-pyrefly      |  1,718 |   1,100 |     90 |    528 |      0 |    0 |  2,583 |    3,985 |    34.1 |
| narwhals              | infer-trace        |  1,232 |   1,101 |     79 |     52 |      0 |    0 |  2,097 |    3,985 |    12.4 |
| xarray                | certain            |  4,829 |   4,829 |        |        |      0 |    0 |  5,858 |   22,373 |    35.4 |
| xarray                | likely             | 10,617 |   4,905 |  5,712 |        |      0 |    0 | 11,646 |   22,373 |    49.0 |
| xarray                | unsafe             | 11,556 |   4,829 |  5,694 |  1,033 |      0 |    0 | 12,585 |   22,373 |    65.3 |
| xarray                | infer-basedpyright | 13,320 |   4,829 |  5,714 |  2,777 |      0 |    0 | 14,349 |   22,373 |   165.5 |
| xarray                | infer-ty           | 13,383 |   4,829 |  5,702 |  2,852 |      0 |    0 | 14,412 |   22,373 |   123.5 |
| xarray                | infer-pyrefly      | 13,781 |   4,830 |  5,721 |  3,230 |      0 |    0 | 14,810 |   22,373 |    92.5 |
| xarray                | infer-trace        | 11,575 |   4,829 |  5,693 |  1,053 |      0 |    0 | 12,604 |   22,373 |    74.5 |
| litestar              | certain            |    655 |     655 |        |        |      0 |    0 |  2,209 |    3,459 |     5.7 |
| litestar              | likely             |    782 |     659 |    123 |        |      0 |    0 |  2,336 |    3,459 |    14.4 |
| litestar              | unsafe             |    856 |     655 |    123 |     78 |      0 |    0 |  2,410 |    3,459 |    13.0 |
| litestar              | infer-basedpyright |  1,060 |     656 |    127 |    277 |      0 |    0 |  2,614 |    3,459 |    28.4 |
| litestar              | infer-ty           |  1,071 |     655 |    129 |    287 |      0 |    0 |  2,625 |    3,459 |    21.2 |
| litestar              | infer-pyrefly      |  1,125 |     656 |    130 |    339 |      0 |    0 |  2,679 |    3,459 |    20.4 |
| litestar              | infer-trace        |    856 |     655 |    123 |     78 |      0 |    0 |  2,410 |    3,459 |     6.3 |
| stripe                | certain            |    781 |     781 |        |        |      0 |    0 | 29,531 |   32,107 |    11.4 |
| stripe                | likely             |    948 |     781 |    167 |        |      0 |    0 | 29,698 |   32,107 |    14.0 |
| stripe                | unsafe             |  1,452 |     781 |    167 |    504 |      0 |    0 | 30,202 |   32,107 |    20.0 |
| stripe                | infer-basedpyright |  2,156 |     781 |    160 |  1,215 |      0 |    0 | 30,906 |   32,107 |  1124.0 |
| stripe                | infer-ty           |  1,497 |     781 |    160 |    556 |      0 |    0 | 30,247 |   32,107 |    36.7 |
| stripe                | infer-pyrefly      |  2,189 |     781 |    160 |  1,248 |      0 |    0 | 30,939 |   32,107 |    34.3 |
| celery                | certain            |    508 |     508 |        |        |      0 |    0 |    524 |    3,764 |     8.2 |
| celery                | likely             |    661 |     514 |    147 |        |      0 |    0 |    677 |    3,764 |    16.3 |
| celery                | unsafe             |    880 |     508 |    147 |    225 |      0 |    0 |    896 |    3,764 |    14.6 |
| celery                | infer-basedpyright |  1,124 |     508 |    149 |    467 |      0 |    0 |  1,140 |    3,764 |    27.6 |
| celery                | infer-ty           |    953 |     508 |    145 |    300 |      0 |    0 |    969 |    3,764 |    17.9 |
| celery                | infer-pyrefly      |  1,106 |     508 |    143 |    455 |      0 |    0 |  1,122 |    3,764 |    41.4 |
| celery                | infer-trace        |    946 |     508 |    146 |    292 |      0 |    0 |    962 |    3,764 |    19.2 |
| optuna                | certain            |  1,584 |   1,584 |        |        |      0 |    0 |  1,875 |    3,889 |     8.1 |
| optuna                | likely             |  1,819 |   1,594 |    225 |        |      0 |    0 |  2,110 |    3,889 |    20.3 |
| optuna                | unsafe             |  2,035 |   1,584 |    225 |    226 |      0 |    0 |  2,326 |    3,889 |    50.0 |
| optuna                | infer-basedpyright |  2,355 |   1,592 |    225 |    538 |      0 |    0 |  2,646 |    3,889 |    49.4 |
| optuna                | infer-ty           |  2,389 |   1,585 |    229 |    575 |      0 |    0 |  2,680 |    3,889 |    27.2 |
| optuna                | infer-pyrefly      |  2,528 |   1,586 |    231 |    711 |      0 |    0 |  2,819 |    3,889 |    27.2 |
| optuna                | infer-trace        |  2,035 |   1,584 |    225 |    226 |      0 |    0 |  2,326 |    3,889 |    10.0 |
| dask                  | certain            |  3,278 |   3,278 |        |        |      0 |    0 |  3,536 |   24,430 |    53.7 |
| dask                  | likely             |  5,384 |   3,359 |  2,025 |        |      0 |    0 |  5,642 |   24,430 |    63.0 |
| dask                  | unsafe             |  6,676 |   3,286 |  2,011 |  1,379 |      0 |    0 |  6,934 |   24,430 |    81.9 |
| dask                  | infer-basedpyright |  7,398 |   3,285 |  2,000 |  2,113 |      0 |    0 |  7,656 |   24,430 |   162.5 |
| dask                  | infer-ty           |  7,035 |   3,286 |  2,005 |  1,744 |      0 |    0 |  7,293 |   24,430 |   124.6 |
| dask                  | infer-pyrefly      |  7,867 |   3,290 |  1,982 |  2,595 |      0 |    0 |  8,125 |   24,430 |   100.8 |
| dask                  | infer-trace        |  6,836 |   3,283 |  2,012 |  1,541 |      0 |    0 |  7,094 |   24,430 |    32.4 |
| mypy                  | certain            |  5,790 |   5,790 |        |        |      0 |    0 |  8,090 |   13,701 |     8.6 |
| mypy                  | likely             |  7,120 |   5,827 |  1,293 |        |      0 |    0 |  9,420 |   13,701 |    12.5 |
| mypy                  | unsafe             |  7,521 |   5,791 |  1,292 |    438 |      0 |    0 |  9,820 |   13,701 |    21.5 |
| mypy                  | infer-basedpyright |  9,134 |   5,793 |  1,320 |  2,021 |      0 |    0 | 11,432 |   13,701 |    53.1 |
| mypy                  | infer-ty           |  9,436 |   5,792 |  1,317 |  2,327 |      0 |    0 | 11,734 |   13,701 |    30.2 |
| mypy                  | infer-pyrefly      |  9,663 |   5,789 |  1,323 |  2,551 |      0 |    0 | 11,961 |   13,701 |    27.9 |
| mypy                  | infer-trace        |  7,521 |   5,791 |  1,292 |    438 |      0 |    0 |  9,820 |   13,701 |    12.7 |

Each fix's 12 sets of mechanisms that made the most fixes, the corpora together, by tier (a guess is
likely by its whole set: every set is in `tables/mechanisms.csv`):

| fix                | mechanisms               |  fixed | certain | likely |  guess |
| ------------------ | ------------------------ | -----: | ------: | -----: | -----: |
| certain            | literal                  | 29,440 |  29,440 |        |        |
| certain            | stdlib                   | 18,598 |  18,598 |        |        |
| certain            | call                     | 14,956 |  14,956 |        |        |
| certain            | container+literal        |  9,007 |   9,007 |        |        |
| certain            | method                   |  6,604 |   6,604 |        |        |
| certain            | builtin                  |  5,485 |   5,485 |        |        |
| certain            | loop                     |  5,177 |   5,177 |        |        |
| certain            | copy+loop                |  4,993 |   4,993 |        |        |
| certain            | call+unpack              |  4,172 |   4,172 |        |        |
| certain            | container+literal+loop   |  2,783 |   2,783 |        |        |
| certain            | literal+method           |  1,961 |   1,961 |        |        |
| certain            | method+unpack            |  1,711 |   1,711 |        |        |
| likely             | constructor              | 43,631 |     288 | 43,343 |        |
| likely             | literal                  | 29,451 |  29,451 |        |        |
| likely             | stdlib                   | 18,699 |  18,699 |        |        |
| likely             | call                     | 15,684 |  15,012 |    672 |        |
| likely             | method                   | 11,429 |   6,665 |  4,764 |        |
| likely             | container+literal        |  9,008 |   9,008 |        |        |
| likely             | builtin                  |  5,486 |   5,486 |        |        |
| likely             | copy+loop                |  5,251 |   5,251 |        |        |
| likely             | loop                     |  5,181 |   5,181 |        |        |
| likely             | call+unpack              |  4,172 |   4,172 |        |        |
| likely             | container+literal+loop   |  2,783 |   2,783 |        |        |
| likely             | attribute                |  2,205 |   1,646 |    559 |        |
| unsafe             | constructor              | 43,608 |     288 | 43,320 |        |
| unsafe             | literal                  | 29,445 |  29,438 |        |      7 |
| unsafe             | stdlib                   | 19,288 |  18,600 |        |    688 |
| unsafe             | call                     | 15,630 |  14,960 |    670 |        |
| unsafe             | literal+member           | 12,027 |         |        | 12,027 |
| unsafe             | method                   | 11,372 |   6,608 |  4,764 |        |
| unsafe             | container+literal        |  9,007 |   9,007 |        |        |
| unsafe             | copy+loop                |  5,776 |   4,993 |        |    783 |
| unsafe             | builtin                  |  5,488 |   5,485 |        |      3 |
| unsafe             | loop                     |  5,177 |   5,177 |        |        |
| unsafe             | container+literal+member |  4,509 |         |        |  4,509 |
| unsafe             | returned                 |  4,405 |   1,368 |        |  3,037 |
| infer-basedpyright | constructor              | 43,555 |     287 | 43,268 |        |
| infer-basedpyright | literal                  | 29,447 |  29,440 |        |      7 |
| infer-basedpyright | checker                  | 28,084 |         |        | 28,084 |
| infer-basedpyright | stdlib                   | 19,403 |  18,540 |        |    863 |
| infer-basedpyright | call                     | 15,757 |  14,953 |    804 |        |
| infer-basedpyright | literal+member           | 12,026 |         |        | 12,026 |
| infer-basedpyright | method                   | 11,755 |   6,621 |  5,134 |        |
| infer-basedpyright | container+literal        |  9,009 |   9,009 |        |        |
| infer-basedpyright | copy+loop                |  6,470 |   4,994 |        |  1,476 |
| infer-basedpyright | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-basedpyright | loop                     |  5,177 |   5,177 |        |        |
| infer-basedpyright | returned                 |  4,608 |   1,348 |        |  3,260 |
| infer-ty           | constructor              | 43,560 |     288 | 43,272 |        |
| infer-ty           | literal                  | 29,446 |  29,439 |        |      7 |
| infer-ty           | checker                  | 24,400 |         |        | 24,400 |
| infer-ty           | stdlib                   | 19,406 |  18,555 |        |    851 |
| infer-ty           | call                     | 15,698 |  14,954 |    744 |        |
| infer-ty           | literal+member           | 12,027 |         |        | 12,027 |
| infer-ty           | method                   | 11,702 |   6,615 |  5,087 |        |
| infer-ty           | container+literal        |  9,009 |   9,009 |        |        |
| infer-ty           | copy+loop                |  6,447 |   4,994 |        |  1,453 |
| infer-ty           | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-ty           | loop                     |  5,177 |   5,177 |        |        |
| infer-ty           | returned                 |  4,575 |   1,367 |        |  3,208 |
| infer-pyrefly      | constructor              | 43,524 |     287 | 43,237 |        |
| infer-pyrefly      | checker                  | 34,953 |         |        | 34,953 |
| infer-pyrefly      | literal                  | 29,446 |  29,439 |        |      7 |
| infer-pyrefly      | stdlib                   | 19,408 |  18,541 |        |    867 |
| infer-pyrefly      | call                     | 15,700 |  14,954 |    746 |        |
| infer-pyrefly      | literal+member           | 12,026 |         |        | 12,026 |
| infer-pyrefly      | method                   | 11,769 |   6,609 |  5,160 |        |
| infer-pyrefly      | container+literal        |  9,016 |   9,016 |        |        |
| infer-pyrefly      | copy+loop                |  6,567 |   4,993 |        |  1,574 |
| infer-pyrefly      | builtin                  |  5,488 |   5,485 |        |      3 |
| infer-pyrefly      | loop                     |  5,177 |   5,177 |        |        |
| infer-pyrefly      | returned                 |  4,619 |   1,350 |        |  3,269 |
| infer-trace        | constructor              | 32,025 |      29 | 31,996 |        |
| infer-trace        | literal                  | 15,954 |  15,952 |        |      2 |
| infer-trace        | call                     | 12,455 |  11,846 |    609 |        |
| infer-trace        | method                   |  9,473 |   4,970 |  4,503 |        |
| infer-trace        | literal+member           |  8,840 |         |        |  8,840 |
| infer-trace        | stdlib                   |  5,178 |   4,879 |        |    299 |
| infer-trace        | container+literal        |  4,877 |   4,877 |        |        |
| infer-trace        | copy+loop                |  3,412 |   2,955 |        |    457 |
| infer-trace        | container+literal+member |  3,319 |         |        |  3,319 |
| infer-trace        | traced                   |  3,055 |         |        |  3,055 |
| infer-trace        | builtin                  |  2,978 |   2,975 |        |      3 |
| infer-trace        | loop                     |  2,362 |   2,362 |        |        |
| infer-union        | constructor              | 32,327 |      29 | 32,298 |        |
| infer-union        | literal                  | 16,464 |  16,462 |        |      2 |
| infer-union        | agreed+checker           | 15,043 |         |        | 15,043 |
| infer-union        | call                     | 13,181 |  12,483 |    698 |        |
| infer-union        | method                   |  9,893 |   5,048 |  4,845 |        |
| infer-union        | literal+member           |  9,246 |         |        |  9,246 |
| infer-union        | checker                  |  8,581 |         |        |  8,581 |
| infer-union        | stdlib                   |  5,489 |   5,173 |        |    316 |
| infer-union        | container+literal        |  5,099 |   5,099 |        |        |
| infer-union        | copy+loop                |  4,112 |   3,104 |        |  1,008 |
| infer-union        | container+literal+member |  3,629 |         |        |  3,629 |
| infer-union        | builtin                  |  3,108 |   3,105 |        |      3 |

The untyped bindings: with only a guess, with no fix, and in files that don't parse:

| corpus                | untyped | guessed | unfixed | unparsed |
| --------------------- | ------: | ------: | ------: | -------: |
| standard library      | 113,671 |  14,285 |  61,936 |        0 |
| django                |  17,216 |   2,896 |  11,692 |        0 |
| sqlalchemy            |  12,932 |   1,153 |   9,586 |        0 |
| pydantic              |   3,117 |     414 |   1,499 |        0 |
| pandas                |  77,793 |  30,325 |  29,095 |        0 |
| twisted               |  17,874 |   4,827 |  10,612 |        0 |
| pip                   |   8,923 |   1,344 |   5,336 |        0 |
| handson-ml3           |   1,952 |     294 |   1,374 |        0 |
| machine-learning-book |   3,316 |     620 |   2,088 |        0 |
| structlog             |     316 |      28 |     190 |        0 |
| attrs                 |     393 |      14 |     286 |        0 |
| click                 |     607 |      65 |     231 |        0 |
| hypercorn             |     355 |      59 |     159 |        0 |
| starlette             |     744 |     117 |     305 |        0 |
| werkzeug              |   1,293 |     139 |     609 |        0 |
| mkdocs                |   2,331 |     583 |     920 |        0 |
| httpx                 |     569 |      84 |     245 |        0 |
| black                 |   1,273 |     170 |     389 |        0 |
| fastapi               |     742 |      71 |     406 |        0 |
| cattrs                |     520 |      44 |     364 |        0 |
| pytest                |   3,000 |     314 |   1,301 |        0 |
| botocore              |   3,786 |     651 |   2,587 |        0 |
| uvicorn               |     489 |      57 |     196 |        0 |
| mcp                   |   1,720 |     248 |     752 |        0 |
| requests              |     399 |      16 |     287 |        0 |
| rich                  |   2,178 |     433 |     723 |        0 |
| urllib3               |     634 |      79 |     295 |        0 |
| sqlmodel              |     125 |      10 |     104 |        0 |
| marshmallow           |     302 |      52 |     199 |        0 |
| textual               |   6,483 |     781 |   2,866 |        0 |
| pdm                   |   2,713 |     368 |   1,098 |        0 |
| strawberry-graphql    |   1,806 |     241 |     903 |        0 |
| pygments              |   7,666 |   4,617 |   2,313 |        0 |
| streamlink            |   3,029 |     602 |   1,533 |        0 |
| sphinx                |   7,972 |     946 |   3,586 |        0 |
| tox                   |   1,762 |     162 |     602 |        0 |
| trio                  |   2,984 |     393 |   1,474 |        0 |
| langchain-core        |   3,730 |     311 |   1,714 |        0 |
| matplotlib            |  24,080 |   3,538 |  12,881 |        0 |
| healthchecks          |   5,650 |   2,165 |   1,888 |        0 |
| mealie                |   4,027 |     703 |   1,594 |        0 |
| llms-from-scratch     |   9,909 |     841 |   7,076 |        0 |
| readthedocs           |  14,136 |   2,999 |   9,531 |        0 |
| polar                 |  16,539 |   1,313 |   9,715 |        0 |
| beets                 |   1,694 |     250 |     638 |        0 |
| ctfd                  |   2,850 |     560 |   1,985 |        0 |
| babybuddy             |   3,020 |     446 |   2,323 |        0 |
| inventree             |  17,290 |   2,917 |  11,725 |        0 |
| yt-dlp                |  28,738 |   4,631 |  21,931 |        0 |
| pint                  |   3,078 |     323 |   2,105 |        0 |
| altair                |   1,700 |      65 |   1,246 |        0 |
| seaborn               |   2,895 |     310 |   1,927 |        0 |
| aiohttp               |   1,857 |     274 |     861 |        0 |
| websockets            |     791 |     130 |     297 |        0 |
| anyio                 |     715 |      69 |     416 |        0 |
| zarr                  |   2,411 |     137 |   1,105 |        0 |
| joblib                |   2,239 |     308 |   1,406 |        0 |
| networkx              |  22,456 |   2,617 |  15,862 |        0 |
| nibabel               |   8,466 |   1,518 |   5,071 |        0 |
| narwhals              |   3,112 |     130 |   1,882 |        0 |
| xarray                |  21,344 |   6,725 |   9,790 |        0 |
| litestar              |   1,905 |     201 |   1,049 |        0 |
| stripe                |   3,357 |     671 |   1,905 |        0 |
| celery                |   3,747 |     372 |   2,867 |        0 |
| optuna                |   3,595 |     451 |   1,560 |        0 |
| dask                  |  24,171 |   3,262 |  17,631 |        0 |
| mypy                  |  11,401 |   1,729 |   3,882 |        0 |

A check at `suffocate`: the median seconds of its runs, in one process and with `jobs`, and the
billions of instructions they took, where `hyperfine` counted them:

| corpus                | jobs | one process | with jobs | runs | G instructions, one process | with jobs |  timed by | beside other steps |
| --------------------- | ---: | ----------: | --------: | ---: | --------------------------: | --------: | --------: | -----------------: |
| standard library      |    4 |      212.53 |     90.11 |    1 |                      1264.3 |    1325.8 | hyperfine |                yes |
| django                |    4 |       48.84 |      20.3 |    1 |                       271.9 |     289.2 | hyperfine |                yes |
| sqlalchemy            |    4 |       39.56 |     15.47 |    1 |                       302.4 |     318.6 | hyperfine |                yes |
| pydantic              |    4 |        4.86 |       1.5 |    1 |                        40.7 |      44.1 | hyperfine |                yes |
| pandas                |    4 |      296.96 |    110.36 |    1 |                      1744.4 |    1827.1 | hyperfine |                yes |
| twisted               |    4 |       17.66 |      6.78 |    1 |                       181.4 |     194.3 | hyperfine |                yes |
| pip                   |    4 |       10.99 |      4.35 |    1 |                       118.3 |     125.5 | hyperfine |                yes |
| handson-ml3           |    4 |         4.3 |      2.65 |    1 |                        46.9 |      48.2 | hyperfine |                yes |
| machine-learning-book |    4 |       33.77 |     15.51 |    1 |                       188.6 |     197.7 | hyperfine |                yes |
| structlog             |    4 |        0.89 |      1.41 |    1 |                         6.0 |       7.3 | hyperfine |                yes |
| attrs                 |    4 |        1.11 |      1.77 |    1 |                         4.8 |       6.0 | hyperfine |                yes |
| click                 |    4 |        0.94 |      0.74 |    1 |                         9.1 |      10.5 | hyperfine |                yes |
| hypercorn             |    4 |        0.83 |      0.62 |    1 |                         6.9 |       8.6 | hyperfine |                yes |
| starlette             |    4 |        1.02 |      0.75 |    1 |                         9.2 |      10.9 | hyperfine |                yes |
| werkzeug              |    4 |        1.89 |      1.05 |    1 |                        17.8 |      19.7 | hyperfine |                yes |
| mkdocs                |    4 |        2.77 |       1.6 |    1 |                        22.0 |      24.9 | hyperfine |                yes |
| httpx                 |    4 |        1.88 |      1.63 |    1 |                         8.9 |      10.3 | hyperfine |                yes |
| black                 |    4 |        1.05 |      0.79 |    1 |                        13.4 |      14.9 | hyperfine |                yes |
| fastapi               |    4 |        1.29 |      1.28 |    1 |                        16.2 |      18.5 | hyperfine |                yes |
| cattrs                |    4 |        1.39 |      1.45 |    1 |                         8.6 |      10.3 | hyperfine |                yes |
| pytest                |    4 |        4.99 |      1.59 |    1 |                        35.4 |      38.2 | hyperfine |                yes |
| botocore              |    4 |        4.04 |      2.74 |    1 |                        47.1 |      50.7 | hyperfine |                yes |
| uvicorn               |    4 |        0.87 |      0.63 |    1 |                        10.0 |      11.6 | hyperfine |                yes |
| mcp                   |    4 |        2.63 |      1.69 |    1 |                        26.5 |      29.6 | hyperfine |                yes |
| requests              |    4 |        0.66 |      0.43 |    1 |                         5.7 |       7.0 | hyperfine |                yes |
| rich                  |    4 |        2.23 |      1.34 |    1 |                        29.8 |      31.7 | hyperfine |                yes |
| urllib3               |    4 |        1.28 |      0.63 |    1 |                        10.0 |      11.5 | hyperfine |                yes |
| sqlmodel              |    4 |        0.64 |      0.72 |    1 |                         7.3 |      10.3 | hyperfine |                yes |
| marshmallow           |    4 |        0.95 |      1.47 |    1 |                         4.7 |       5.8 | hyperfine |                yes |
| textual               |    4 |        6.63 |      2.81 |    1 |                        64.8 |      69.6 | hyperfine |                yes |
| pdm                   |    4 |        4.11 |      3.18 |    1 |                        40.9 |      46.7 | hyperfine |                yes |
| strawberry-graphql    |    4 |        4.97 |      3.77 |    1 |                        40.1 |      45.7 | hyperfine |                yes |
| pygments              |    4 |        9.36 |      3.51 |    1 |                        85.8 |      90.7 | hyperfine |                yes |
| streamlink            |    4 |        5.67 |      3.17 |    1 |                        52.9 |      56.6 | hyperfine |                yes |
| sphinx                |    4 |       10.46 |       4.1 |    1 |                       111.6 |     117.7 | hyperfine |                yes |
| tox                   |    4 |        2.68 |      1.91 |    1 |                        23.9 |      26.7 | hyperfine |                yes |
| trio                  |    4 |        4.65 |      1.77 |    1 |                        40.3 |      44.1 | hyperfine |                yes |
| langchain-core        |    4 |        5.13 |      3.23 |    1 |                        50.0 |      54.6 | hyperfine |                yes |
| matplotlib            |    4 |       94.53 |      44.5 |    1 |                       781.5 |     822.1 | hyperfine |                yes |
| healthchecks          |    4 |        9.22 |      4.72 |    1 |                        73.5 |      81.0 | hyperfine |                yes |
| mealie                |    4 |       22.52 |     21.55 |    1 |                       156.5 |     182.4 | hyperfine |                yes |
| llms-from-scratch     |    4 |        16.7 |     10.28 |    1 |                       128.2 |     134.6 | hyperfine |                yes |
| readthedocs           |    4 |       37.22 |     18.79 |    1 |                       283.4 |     310.6 | hyperfine |                yes |
| polar                 |    4 |       27.17 |     11.37 |    1 |                       233.2 |     249.2 | hyperfine |                yes |
| beets                 |    4 |        2.37 |      1.65 |    1 |                        26.7 |      29.5 | hyperfine |                yes |
| ctfd                  |    4 |        4.03 |      3.67 |    1 |                        36.6 |      44.2 | hyperfine |                yes |
| babybuddy             |    4 |       23.57 |     10.14 |    1 |                        78.0 |      56.6 | hyperfine |                yes |
| inventree             |    4 |       48.06 |     33.44 |    1 |                       346.1 |     384.7 | hyperfine |                yes |
| yt-dlp                |    4 |       21.77 |      12.1 |    1 |                       221.6 |     240.4 | hyperfine |                yes |
| pint                  |    4 |        3.95 |      3.55 |    1 |                        44.6 |      51.2 | hyperfine |                yes |
| altair                |    4 |        8.42 |      5.94 |    1 |                        83.5 |      94.3 | hyperfine |                yes |
| seaborn               |    4 |        7.64 |      5.96 |    1 |                        72.6 |      89.1 | hyperfine |                yes |
| aiohttp               |    4 |        3.56 |       1.1 |    1 |                        29.0 |      31.6 | hyperfine |                yes |
| websockets            |    4 |         1.7 |      0.81 |    1 |                        13.2 |      15.3 | hyperfine |                yes |
| anyio                 |    4 |        2.06 |       1.1 |    1 |                        15.3 |      17.3 | hyperfine |                yes |
| zarr                  |    4 |         3.1 |      1.77 |    1 |                        37.7 |      43.1 | hyperfine |                yes |
| joblib                |    4 |        2.92 |       2.5 |    1 |                        31.8 |      36.7 | hyperfine |                yes |
| networkx              |    4 |       52.33 |     20.72 |    1 |                       333.3 |     405.1 | hyperfine |                yes |
| nibabel               |    4 |        9.36 |      4.61 |    1 |                       102.6 |     119.6 | hyperfine |                yes |
| narwhals              |    4 |        8.99 |      4.02 |    1 |                        80.8 |      96.3 | hyperfine |                yes |
| xarray                |    4 |       72.42 |     26.86 |    1 |                       421.9 |     454.9 | hyperfine |                yes |
| litestar              |    4 |        6.84 |      3.11 |    1 |                        49.5 |      55.7 | hyperfine |                yes |
| stripe                |    4 |       22.62 |     10.04 |    1 |                       239.7 |     251.6 | hyperfine |                yes |
| celery                |    4 |        9.66 |      8.07 |    1 |                        90.9 |     105.0 | hyperfine |                yes |
| optuna                |    4 |        9.95 |       6.3 |    1 |                        90.1 |     107.2 | hyperfine |                yes |
| dask                  |    4 |       70.33 |     38.35 |    1 |                       586.4 |     630.3 | hyperfine |                yes |
| mypy                  |    4 |       16.51 |      6.13 |    1 |                       158.7 |     163.7 | hyperfine |                yes |

The fixes a traced test could tell of, those whose every value fit, and those one didn't; and the
traced tests' seconds, beside the released tests' untraced:

| corpus             | tier                |   told |   held | differed | resting on the trace |                                                                            tests | seconds | untraced |
| ------------------ | ------------------- | -----: | -----: | -------: | -------------------: | -------------------------------------------------------------------------------: | ------: | -------: |
| django             |                     |        |        |          |                  485 |          Ran 17595 tests: FAILED (failures=5, skipped=1149, expected failures=5) |    77.0 |     52.3 |
| django             | certain             |    977 |    976 |        1 |                      |                                                                                  |         |          |
| django             | likely              |    397 |    396 |        1 |                      |                                                                                  |         |          |
| django             | guess               |    343 |    326 |       17 |                      |                                                                                  |         |          |
| django             | infer-union certain |    961 |    960 |        1 |                      |                                                                                  |         |          |
| django             | infer-union likely  |    384 |    384 |        0 |                      |                                                                                  |         |          |
| django             | infer-union guess   |    913 |    877 |       36 |                      |                                                                                  |         |          |
| sqlalchemy         |                     |        |        |          |                  149 |                                             29521 passed, 975 skipped, 1 warning |   137.0 |    117.3 |
| sqlalchemy         | certain             |  1,209 |  1,182 |       27 |                      |                                                                                  |         |          |
| sqlalchemy         | likely              |    208 |    204 |        4 |                      |                                                                                  |         |          |
| sqlalchemy         | guess               |    115 |    112 |        3 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union certain |  1,210 |  1,183 |       27 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union likely  |    221 |    217 |        4 |                      |                                                                                  |         |          |
| sqlalchemy         | infer-union guess   |    734 |    709 |       25 |                      |                                                                                  |         |          |
| pydantic           |                     |        |        |          |                    1 |                                  65 failed, 6900 passed, 350 skipped, 29 xfailed |    66.6 |     93.0 |
| pydantic           | certain             |    536 |    531 |        5 |                      |                                                                                  |         |          |
| pydantic           | likely              |     54 |     54 |        0 |                      |                                                                                  |         |          |
| pydantic           | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union certain |    536 |    531 |        5 |                      |                                                                                  |         |          |
| pydantic           | infer-union likely  |     53 |     53 |        0 |                      |                                                                                  |         |          |
| pydantic           | infer-union guess   |    147 |    147 |        0 |                      |                                                                                  |         |          |
| pandas             |                     |        |        |          |                1,404 |                            165411 passed, 24659 skipped, 753 xfailed, 84 xpassed |   145.4 |    118.3 |
| pandas             | certain             | 13,970 | 13,848 |      122 |                      |                                                                                  |         |          |
| pandas             | likely              | 23,588 | 23,445 |      143 |                      |                                                                                  |         |          |
| pandas             | guess               |  2,602 |  2,556 |       46 |                      |                                                                                  |         |          |
| pandas             | infer-union certain | 13,964 | 13,842 |      122 |                      |                                                                                  |         |          |
| pandas             | infer-union likely  | 23,303 | 23,156 |      147 |                      |                                                                                  |         |          |
| pandas             | infer-union guess   |  5,322 |  5,180 |      142 |                      |                                                                                  |         |          |
| structlog          |                     |        |        |          |                    0 |                                    24 failed, 860 passed, 37 skipped, 2 warnings |     3.7 |      2.0 |
| structlog          | certain             |     63 |     63 |        0 |                      |                                                                                  |         |          |
| structlog          | likely              |      7 |      7 |        0 |                      |                                                                                  |         |          |
| structlog          | guess               |      5 |      5 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union certain |     63 |     63 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union likely  |      7 |      7 |        0 |                      |                                                                                  |         |          |
| structlog          | infer-union guess   |     27 |     27 |        0 |                      |                                                                                  |         |          |
| attrs              |                     |        |        |          |                    2 |                                      1 failed, 1382 passed, 2 skipped, 2 xfailed |     7.1 |      2.7 |
| attrs              | certain             |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | likely              |     11 |     11 |        0 |                      |                                                                                  |         |          |
| attrs              | guess               |      1 |      1 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union certain |     73 |     73 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union likely  |     11 |     11 |        0 |                      |                                                                                  |         |          |
| attrs              | infer-union guess   |     18 |     16 |        2 |                      |                                                                                  |         |          |
| click              |                     |        |        |          |                    0 |                             1991 passed, 24 skipped, 31000 deselected, 1 xfailed |     7.6 |      5.6 |
| click              | certain             |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | likely              |     29 |     28 |        1 |                      |                                                                                  |         |          |
| click              | guess               |     16 |     16 |        0 |                      |                                                                                  |         |          |
| click              | infer-union certain |    229 |    229 |        0 |                      |                                                                                  |         |          |
| click              | infer-union likely  |     25 |     24 |        1 |                      |                                                                                  |         |          |
| click              | infer-union guess   |     88 |     88 |        0 |                      |                                                                                  |         |          |
| hypercorn          |                     |        |        |          |                    0 |                                                             2 failed, 194 passed |     7.6 |     10.7 |
| hypercorn          | certain             |     63 |     63 |        0 |                      |                                                                                  |         |          |
| hypercorn          | likely              |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | guess               |      7 |      7 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union certain |     64 |     64 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union likely  |     17 |     17 |        0 |                      |                                                                                  |         |          |
| hypercorn          | infer-union guess   |     41 |     41 |        0 |                      |                                                                                  |         |          |
| starlette          |                     |        |        |          |                    0 |                                                1271 passed, 2 skipped, 2 xfailed |    14.3 |     13.6 |
| starlette          | certain             |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | likely              |     65 |     65 |        0 |                      |                                                                                  |         |          |
| starlette          | guess               |     30 |     30 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union certain |    201 |    200 |        1 |                      |                                                                                  |         |          |
| starlette          | infer-union likely  |     64 |     64 |        0 |                      |                                                                                  |         |          |
| starlette          | infer-union guess   |    124 |    124 |        0 |                      |                                                                                  |         |          |
| werkzeug           |                     |        |        |          |                    0 |                                       1 failed, 979 passed, 1 skipped, 1 warning |    10.0 |     16.9 |
| werkzeug           | certain             |    366 |    362 |        4 |                      |                                                                                  |         |          |
| werkzeug           | likely              |     57 |     57 |        0 |                      |                                                                                  |         |          |
| werkzeug           | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union certain |    367 |    363 |        4 |                      |                                                                                  |         |          |
| werkzeug           | infer-union likely  |     53 |     53 |        0 |                      |                                                                                  |         |          |
| werkzeug           | infer-union guess   |    168 |    168 |        0 |                      |                                                                                  |         |          |
| mkdocs             |                     |        |        |          |                   12 |                          Ran 724 tests: FAILED (failures=2, errors=2, skipped=4) |    11.3 |     13.2 |
| mkdocs             | certain             |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | likely              |    412 |    412 |        0 |                      |                                                                                  |         |          |
| mkdocs             | guess               |    125 |    125 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union certain |    645 |    644 |        1 |                      |                                                                                  |         |          |
| mkdocs             | infer-union likely  |    413 |    413 |        0 |                      |                                                                                  |         |          |
| mkdocs             | infer-union guess   |    257 |    256 |        1 |                      |                                                                                  |         |          |
| httpx              |                     |        |        |          |                    0 |                                                 1 failed, 1416 passed, 1 skipped |     5.5 |      9.2 |
| httpx              | certain             |    187 |    187 |        0 |                      |                                                                                  |         |          |
| httpx              | likely              |     51 |     51 |        0 |                      |                                                                                  |         |          |
| httpx              | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union certain |    188 |    188 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union likely  |     52 |     52 |        0 |                      |                                                                                  |         |          |
| httpx              | infer-union guess   |    106 |    105 |        1 |                      |                                                                                  |         |          |
| black              |                     |        |        |          |                    0 |                                         519 passed, 1 skipped, 9 subtests passed |     9.1 |      7.1 |
| black              | certain             |    612 |    612 |        0 |                      |                                                                                  |         |          |
| black              | likely              |    110 |    110 |        0 |                      |                                                                                  |         |          |
| black              | guess               |     37 |     37 |        0 |                      |                                                                                  |         |          |
| black              | infer-union certain |    612 |    612 |        0 |                      |                                                                                  |         |          |
| black              | infer-union likely  |    107 |    107 |        0 |                      |                                                                                  |         |          |
| black              | infer-union guess   |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            |                     |        |        |          |                    0 |                                               3551 passed, 17 skipped, 4 xfailed |    23.4 |     14.3 |
| fastapi            | certain             |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| fastapi            | guess               |     22 |     22 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union certain |    226 |    226 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union likely  |     30 |     30 |        0 |                      |                                                                                  |         |          |
| fastapi            | infer-union guess   |     87 |     86 |        1 |                      |                                                                                  |         |          |
| cattrs             |                     |        |        |          |                    0 |                                                           994 passed, 15 xfailed |    18.8 |     23.5 |
| cattrs             | certain             |    105 |    103 |        2 |                      |                                                                                  |         |          |
| cattrs             | likely              |     30 |     30 |        0 |                      |                                                                                  |         |          |
| cattrs             | guess               |     13 |     13 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union certain |    102 |    100 |        2 |                      |                                                                                  |         |          |
| cattrs             | infer-union likely  |     29 |     29 |        0 |                      |                                                                                  |         |          |
| cattrs             | infer-union guess   |     70 |     66 |        4 |                      |                                                                                  |         |          |
| pytest             |                     |        |        |          |                    9 |              46 failed, 4059 passed, 110 skipped, 14 xfailed, 1 xpassed, 1 error |    40.7 |     18.8 |
| pytest             | certain             |  1,123 |  1,112 |       11 |                      |                                                                                  |         |          |
| pytest             | likely              |    132 |    132 |        0 |                      |                                                                                  |         |          |
| pytest             | guess               |    113 |    113 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union certain |  1,123 |  1,112 |       11 |                      |                                                                                  |         |          |
| pytest             | infer-union likely  |    145 |    145 |        0 |                      |                                                                                  |         |          |
| pytest             | infer-union guess   |    423 |    421 |        2 |                      |                                                                                  |         |          |
| botocore           |                     |        |        |          |                  289 |                                                          4600 passed, 96 skipped |    57.9 |     58.7 |
| botocore           | certain             |    330 |    330 |        0 |                      |                                                                                  |         |          |
| botocore           | likely              |    161 |    161 |        0 |                      |                                                                                  |         |          |
| botocore           | guess               |    117 |    110 |        7 |                      |                                                                                  |         |          |
| botocore           | infer-union certain |    327 |    327 |        0 |                      |                                                                                  |         |          |
| botocore           | infer-union likely  |    159 |    158 |        1 |                      |                                                                                  |         |          |
| botocore           | infer-union guess   |    281 |    273 |        8 |                      |                                                                                  |         |          |
| uvicorn            |                     |        |        |          |                    0 |                                                          1350 passed, 12 skipped |    42.7 |     29.6 |
| uvicorn            | certain             |    170 |    166 |        4 |                      |                                                                                  |         |          |
| uvicorn            | likely              |     28 |     28 |        0 |                      |                                                                                  |         |          |
| uvicorn            | guess               |     15 |     15 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union certain |    171 |    167 |        4 |                      |                                                                                  |         |          |
| uvicorn            | infer-union likely  |     29 |     29 |        0 |                      |                                                                                  |         |          |
| uvicorn            | infer-union guess   |     97 |     93 |        4 |                      |                                                                                  |         |          |
| mcp                |                     |        |        |          |                    0 |                                      3 failed, 6092 passed, 8 skipped, 1 xfailed |    14.9 |     16.3 |
| mcp                | certain             |    531 |    531 |        0 |                      |                                                                                  |         |          |
| mcp                | likely              |    142 |    141 |        1 |                      |                                                                                  |         |          |
| mcp                | guess               |     53 |     53 |        0 |                      |                                                                                  |         |          |
| mcp                | infer-union certain |    531 |    531 |        0 |                      |                                                                                  |         |          |
| mcp                | infer-union likely  |    143 |    142 |        1 |                      |                                                                                  |         |          |
| mcp                | infer-union guess   |    277 |    273 |        4 |                      |                                                                                  |         |          |
| requests           |                     |        |        |          |                    0 |                                   617 passed, 15 skipped, 1 xpassed, 18 warnings |    23.9 |     22.3 |
| requests           | certain             |     63 |     62 |        1 |                      |                                                                                  |         |          |
| requests           | likely              |     10 |     10 |        0 |                      |                                                                                  |         |          |
| requests           | guess               |      2 |      2 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union certain |     63 |     62 |        1 |                      |                                                                                  |         |          |
| requests           | infer-union likely  |      8 |      8 |        0 |                      |                                                                                  |         |          |
| requests           | infer-union guess   |    117 |    117 |        0 |                      |                                                                                  |         |          |
| rich               |                     |        |        |          |                    0 |                                                           956 passed, 25 skipped |     8.0 |      5.8 |
| rich               | certain             |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | likely              |    149 |    149 |        0 |                      |                                                                                  |         |          |
| rich               | guess               |     70 |     69 |        1 |                      |                                                                                  |         |          |
| rich               | infer-union certain |    810 |    810 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union likely  |    157 |    157 |        0 |                      |                                                                                  |         |          |
| rich               | infer-union guess   |    424 |    423 |        1 |                      |                                                                                  |         |          |
| urllib3            |                     |        |        |          |                    0 |                                 2418 passed, 288 skipped, 4 xfailed, 71 warnings |    66.6 |     66.7 |
| urllib3            | certain             |    152 |    151 |        1 |                      |                                                                                  |         |          |
| urllib3            | likely              |     32 |     32 |        0 |                      |                                                                                  |         |          |
| urllib3            | guess               |     13 |     12 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union certain |    152 |    151 |        1 |                      |                                                                                  |         |          |
| urllib3            | infer-union likely  |     31 |     31 |        0 |                      |                                                                                  |         |          |
| urllib3            | infer-union guess   |     88 |     86 |        2 |                      |                                                                                  |         |          |
| sqlmodel           |                     |        |        |          |                    0 |                                                          268 passed, 41 warnings |     7.7 |      8.9 |
| sqlmodel           | certain             |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | likely              |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | guess               |      1 |      1 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union certain |      6 |      6 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union likely  |      4 |      4 |        0 |                      |                                                                                  |         |          |
| sqlmodel           | infer-union guess   |      7 |      7 |        0 |                      |                                                                                  |         |          |
| marshmallow        |                     |        |        |          |                    0 |                                                                      1188 passed |     2.8 |      1.4 |
| marshmallow        | certain             |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | likely              |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union certain |     35 |     34 |        1 |                      |                                                                                  |         |          |
| marshmallow        | infer-union likely  |      3 |      3 |        0 |                      |                                                                                  |         |          |
| marshmallow        | infer-union guess   |     22 |     21 |        1 |                      |                                                                                  |         |          |
| pdm                |                     |        |        |          |                    0 |                                    1 failed, 1471 passed, 1 skipped, 60 warnings |    27.0 |     11.3 |
| pdm                | certain             |    935 |    932 |        3 |                      |                                                                                  |         |          |
| pdm                | likely              |    140 |    140 |        0 |                      |                                                                                  |         |          |
| pdm                | guess               |    100 |     99 |        1 |                      |                                                                                  |         |          |
| pdm                | infer-union certain |    937 |    934 |        3 |                      |                                                                                  |         |          |
| pdm                | infer-union likely  |    147 |    147 |        0 |                      |                                                                                  |         |          |
| pdm                | infer-union guess   |    423 |    419 |        4 |                      |                                                                                  |         |          |
| strawberry-graphql |                     |        |        |          |                    0 |          51 failed, 2521 passed, 3293 skipped, 7 xfailed, 35 warnings, 25 errors |    19.2 |     11.0 |
| strawberry-graphql | certain             |    423 |    417 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | likely              |    115 |    114 |        1 |                      |                                                                                  |         |          |
| strawberry-graphql | guess               |     26 |     26 |        0 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union certain |    425 |    419 |        6 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union likely  |    111 |    111 |        0 |                      |                                                                                  |         |          |
| strawberry-graphql | infer-union guess   |    129 |    125 |        4 |                      |                                                                                  |         |          |
| pygments           |                     |        |        |          |                   97 |                                                          5330 passed, 16 skipped |    43.0 |     13.7 |
| pygments           | certain             |    290 |    290 |        0 |                      |                                                                                  |         |          |
| pygments           | likely              |     88 |     88 |        0 |                      |                                                                                  |         |          |
| pygments           | guess               |     62 |     62 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union certain |    285 |    285 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union likely  |     89 |     89 |        0 |                      |                                                                                  |         |          |
| pygments           | infer-union guess   |    178 |    178 |        0 |                      |                                                                                  |         |          |
| streamlink         |                     |        |        |          |                    8 |                                     15 failed, 7233 passed, 36 skipped, 9 errors |    27.0 |     30.0 |
| streamlink         | certain             |    297 |    295 |        2 |                      |                                                                                  |         |          |
| streamlink         | likely              |     48 |     48 |        0 |                      |                                                                                  |         |          |
| streamlink         | guess               |     45 |     45 |        0 |                      |                                                                                  |         |          |
| streamlink         | infer-union certain |    299 |    297 |        2 |                      |                                                                                  |         |          |
| streamlink         | infer-union likely  |     59 |     54 |        5 |                      |                                                                                  |         |          |
| streamlink         | infer-union guess   |    202 |    201 |        1 |                      |                                                                                  |         |          |
| sphinx             |                     |        |        |          |                    0 |                                   7 failed, 2394 passed, 23 skipped, 35 warnings |    20.9 |     13.0 |
| sphinx             | certain             |  2,166 |  2,135 |       31 |                      |                                                                                  |         |          |
| sphinx             | likely              |    451 |    451 |        0 |                      |                                                                                  |         |          |
| sphinx             | guess               |    192 |    187 |        5 |                      |                                                                                  |         |          |
| sphinx             | infer-union certain |  2,167 |  2,136 |       31 |                      |                                                                                  |         |          |
| sphinx             | infer-union likely  |    446 |    444 |        2 |                      |                                                                                  |         |          |
| sphinx             | infer-union guess   |    886 |    849 |       37 |                      |                                                                                  |         |          |
| tox                |                     |        |        |          |                    0 |                                     17 failed, 8525 passed, 31 skipped, 6 errors |    21.4 |     16.5 |
| tox                | certain             |    758 |    755 |        3 |                      |                                                                                  |         |          |
| tox                | likely              |     83 |     83 |        0 |                      |                                                                                  |         |          |
| tox                | guess               |     26 |     25 |        1 |                      |                                                                                  |         |          |
| tox                | infer-union certain |    760 |    757 |        3 |                      |                                                                                  |         |          |
| tox                | infer-union likely  |     87 |     87 |        0 |                      |                                                                                  |         |          |
| tox                | infer-union guess   |    250 |    247 |        3 |                      |                                                                                  |         |          |
| trio               |                     |        |        |          |                    0 |                                                871 passed, 23 skipped, 3 xfailed |    72.6 |     91.5 |
| trio               | certain             |    889 |    887 |        2 |                      |                                                                                  |         |          |
| trio               | likely              |    288 |    288 |        0 |                      |                                                                                  |         |          |
| trio               | guess               |     36 |     36 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union certain |    890 |    888 |        2 |                      |                                                                                  |         |          |
| trio               | infer-union likely  |    294 |    294 |        0 |                      |                                                                                  |         |          |
| trio               | infer-union guess   |    468 |    462 |        6 |                      |                                                                                  |         |          |
| langchain-core     |                     |        |        |          |                    0 |              1 failed, 2409 passed, 20 skipped, 9 xfailed, 1 xpassed, 9 warnings |    13.7 |     13.6 |
| langchain-core     | certain             |  1,017 |  1,012 |        5 |                      |                                                                                  |         |          |
| langchain-core     | likely              |    136 |    136 |        0 |                      |                                                                                  |         |          |
| langchain-core     | guess               |     73 |     70 |        3 |                      |                                                                                  |         |          |
| langchain-core     | infer-union certain |  1,017 |  1,012 |        5 |                      |                                                                                  |         |          |
| langchain-core     | infer-union likely  |    144 |    144 |        0 |                      |                                                                                  |         |          |
| langchain-core     | infer-union guess   |    327 |    320 |        7 |                      |                                                                                  |         |          |
| healthchecks       |                     |        |        |          |                    0 |                                                               Ran 1796 tests: OK |    25.1 |     21.5 |
| healthchecks       | certain             |  1,299 |  1,296 |        3 |                      |                                                                                  |         |          |
| healthchecks       | likely              |    509 |    509 |        0 |                      |                                                                                  |         |          |
| healthchecks       | guess               |  1,361 |  1,361 |        0 |                      |                                                                                  |         |          |
| healthchecks       | infer-union certain |  1,300 |  1,297 |        3 |                      |                                                                                  |         |          |
| healthchecks       | infer-union likely  |    515 |    515 |        0 |                      |                                                                                  |         |          |
| healthchecks       | infer-union guess   |  1,647 |  1,647 |        0 |                      |                                                                                  |         |          |
| mealie             |                     |        |        |          |                    4 |                                                          3974 passed, 18 skipped |    78.3 |     77.5 |
| mealie             | certain             |  1,135 |  1,126 |        9 |                      |                                                                                  |         |          |
| mealie             | likely              |    338 |    334 |        4 |                      |                                                                                  |         |          |
| mealie             | guess               |    113 |    113 |        0 |                      |                                                                                  |         |          |
| mealie             | infer-union certain |  1,133 |  1,124 |        9 |                      |                                                                                  |         |          |
| mealie             | infer-union likely  |    340 |    336 |        4 |                      |                                                                                  |         |          |
| mealie             | infer-union guess   |    657 |    610 |       47 |                      |                                                                                  |         |          |
| beets              |                     |        |        |          |                    0 |              3006 passed, 131 skipped, 11 xfailed, 9 warnings, 8 subtests passed |    14.0 |     20.5 |
| beets              | certain             |    602 |    599 |        3 |                      |                                                                                  |         |          |
| beets              | likely              |    107 |    106 |        1 |                      |                                                                                  |         |          |
| beets              | guess               |     68 |     64 |        4 |                      |                                                                                  |         |          |
| beets              | infer-union certain |    605 |    602 |        3 |                      |                                                                                  |         |          |
| beets              | infer-union likely  |    117 |    116 |        1 |                      |                                                                                  |         |          |
| beets              | infer-union guess   |    282 |    276 |        6 |                      |                                                                                  |         |          |
| yt-dlp             |                     |        |        |          |                   38 |                     913 passed, 402 skipped, 5861 deselected, 67 subtests passed |   110.8 |    144.6 |
| yt-dlp             | certain             |    363 |    362 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | likely              |     65 |     65 |        0 |                      |                                                                                  |         |          |
| yt-dlp             | guess               |     80 |     79 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union certain |    366 |    365 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union likely  |     64 |     63 |        1 |                      |                                                                                  |         |          |
| yt-dlp             | infer-union guess   |    229 |    224 |        5 |                      |                                                                                  |         |          |
| pint               |                     |        |        |          |                    5 | 1 failed, 2289 passed, 590 skipped, 11 xfailed, 14 warnings, 298 subtests passed |    46.4 |     42.7 |
| pint               | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| pint               | likely              |     14 |     12 |        2 |                      |                                                                                  |         |          |
| pint               | guess               |     22 |     22 |        0 |                      |                                                                                  |         |          |
| pint               | infer-union certain |    219 |    216 |        3 |                      |                                                                                  |         |          |
| pint               | infer-union likely  |     15 |     13 |        2 |                      |                                                                                  |         |          |
| pint               | infer-union guess   |    125 |    124 |        1 |                      |                                                                                  |         |          |
| altair             |                     |        |        |          |                    6 |            28 failed, 1866 passed, 12 skipped, 6 xfailed, 4 xpassed, 88 warnings |    25.8 |     18.8 |
| altair             | certain             |    203 |    202 |        1 |                      |                                                                                  |         |          |
| altair             | likely              |     35 |     35 |        0 |                      |                                                                                  |         |          |
| altair             | guess               |      6 |      5 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union certain |    203 |    202 |        1 |                      |                                                                                  |         |          |
| altair             | infer-union likely  |     37 |     37 |        0 |                      |                                                                                  |         |          |
| altair             | infer-union guess   |     77 |     75 |        2 |                      |                                                                                  |         |          |
| seaborn            |                     |        |        |          |                   51 |            20 failed, 2178 passed, 11 skipped, 6 xfailed, 958 warnings, 8 errors |    54.7 |     41.3 |
| seaborn            | certain             |    501 |    499 |        2 |                      |                                                                                  |         |          |
| seaborn            | likely              |    134 |    133 |        1 |                      |                                                                                  |         |          |
| seaborn            | guess               |    106 |    102 |        4 |                      |                                                                                  |         |          |
| seaborn            | infer-union certain |    500 |    498 |        2 |                      |                                                                                  |         |          |
| seaborn            | infer-union likely  |    124 |    123 |        1 |                      |                                                                                  |         |          |
| seaborn            | infer-union guess   |    330 |    317 |       13 |                      |                                                                                  |         |          |
| aiohttp            |                     |        |        |          |                    0 |                 3 failed, 4840 passed, 535 skipped, 2 xfailed, 4 subtests passed |    92.3 |     87.7 |
| aiohttp            | certain             |    536 |    518 |       18 |                      |                                                                                  |         |          |
| aiohttp            | likely              |    119 |    118 |        1 |                      |                                                                                  |         |          |
| aiohttp            | guess               |     79 |     73 |        6 |                      |                                                                                  |         |          |
| aiohttp            | infer-union certain |    538 |    520 |       18 |                      |                                                                                  |         |          |
| aiohttp            | infer-union likely  |    113 |    112 |        1 |                      |                                                                                  |         |          |
| aiohttp            | infer-union guess   |    366 |    357 |        9 |                      |                                                                                  |         |          |
| websockets         |                     |        |        |          |                    0 |                                                   Ran 2589 tests: OK (skipped=8) |    41.5 |     27.6 |
| websockets         | certain             |    260 |    259 |        1 |                      |                                                                                  |         |          |
| websockets         | likely              |     76 |     76 |        0 |                      |                                                                                  |         |          |
| websockets         | guess               |     28 |     28 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union certain |    262 |    261 |        1 |                      |                                                                                  |         |          |
| websockets         | infer-union likely  |     71 |     71 |        0 |                      |                                                                                  |         |          |
| websockets         | infer-union guess   |    123 |    123 |        0 |                      |                                                                                  |         |          |
| anyio              |                     |        |        |          |                    0 |                               3824 passed, 19 skipped, 388 deselected, 5 xfailed |   125.4 |    123.6 |
| anyio              | certain             |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | likely              |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | guess               |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union certain |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union likely  |      0 |      0 |        0 |                      |                                                                                  |         |          |
| anyio              | infer-union guess   |      0 |      0 |        0 |                      |                                                                                  |         |          |
| zarr               |                     |        |        |          |                    0 |                                   1 failed, 8421 passed, 1205 skipped, 4 xfailed |   150.5 |    158.7 |
| zarr               | certain             |    776 |    763 |       13 |                      |                                                                                  |         |          |
| zarr               | likely              |     58 |     58 |        0 |                      |                                                                                  |         |          |
| zarr               | guess               |     32 |     30 |        2 |                      |                                                                                  |         |          |
| zarr               | infer-union certain |    776 |    763 |       13 |                      |                                                                                  |         |          |
| zarr               | infer-union likely  |     68 |     68 |        0 |                      |                                                                                  |         |          |
| zarr               | infer-union guess   |    360 |    352 |        8 |                      |                                                                                  |         |          |
| joblib             |                     |        |        |          |                   10 |                       10 failed, 1482 passed, 45 skipped, 4 xpassed, 84 warnings |   201.3 |    168.7 |
| joblib             | certain             |    127 |    127 |        0 |                      |                                                                                  |         |          |
| joblib             | likely              |     24 |     24 |        0 |                      |                                                                                  |         |          |
| joblib             | guess               |     21 |     21 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union certain |    125 |    125 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union likely  |     25 |     25 |        0 |                      |                                                                                  |         |          |
| joblib             | infer-union guess   |     77 |     74 |        3 |                      |                                                                                  |         |          |
| networkx           |                     |        |        |          |                  362 |                                            10083 passed, 62 skipped, 741 xfailed |    31.8 |     20.8 |
| networkx           | certain             |    933 |    932 |        1 |                      |                                                                                  |         |          |
| networkx           | likely              |    225 |    225 |        0 |                      |                                                                                  |         |          |
| networkx           | guess               |    120 |    116 |        4 |                      |                                                                                  |         |          |
| networkx           | infer-union certain |    930 |    929 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union likely  |    230 |    229 |        1 |                      |                                                                                  |         |          |
| networkx           | infer-union guess   |    710 |    664 |       46 |                      |                                                                                  |         |          |
| nibabel            |                     |        |        |          |                   79 |                  5279 passed, 303 skipped, 40 xfailed, 6 xpassed, 27001 warnings |    22.2 |     17.3 |
| nibabel            | certain             |    418 |    415 |        3 |                      |                                                                                  |         |          |
| nibabel            | likely              |    200 |    200 |        0 |                      |                                                                                  |         |          |
| nibabel            | guess               |    154 |    152 |        2 |                      |                                                                                  |         |          |
| nibabel            | infer-union certain |    418 |    415 |        3 |                      |                                                                                  |         |          |
| nibabel            | infer-union likely  |    204 |    202 |        2 |                      |                                                                                  |         |          |
| nibabel            | infer-union guess   |    416 |    393 |       23 |                      |                                                                                  |         |          |
| narwhals           |                     |        |        |          |                    0 |                               972 failed, 11116 passed, 235 skipped, 699 xfailed |    54.4 |     37.2 |
| narwhals           | certain             |    571 |    569 |        2 |                      |                                                                                  |         |          |
| narwhals           | likely              |     43 |     43 |        0 |                      |                                                                                  |         |          |
| narwhals           | guess               |     24 |     24 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union certain |    571 |    569 |        2 |                      |                                                                                  |         |          |
| narwhals           | infer-union likely  |     59 |     59 |        0 |                      |                                                                                  |         |          |
| narwhals           | infer-union guess   |    304 |    294 |       10 |                      |                                                                                  |         |          |
| xarray             |                     |        |        |          |                   20 |  3 failed, 6333 passed, 9626 skipped, 11 xfailed, 4 xpassed, 1 warning, 3 errors |    27.0 |     22.4 |
| xarray             | certain             |    974 |    963 |       11 |                      |                                                                                  |         |          |
| xarray             | likely              |    149 |    148 |        1 |                      |                                                                                  |         |          |
| xarray             | guess               |    129 |    128 |        1 |                      |                                                                                  |         |          |
| xarray             | infer-union certain |    975 |    964 |       11 |                      |                                                                                  |         |          |
| xarray             | infer-union likely  |    164 |    162 |        2 |                      |                                                                                  |         |          |
| xarray             | infer-union guess   |    707 |    699 |        8 |                      |                                                                                  |         |          |
| litestar           |                     |        |        |          |                    0 |  7 failed, 5644 passed, 256 skipped, 13 xfailed, 30 xpassed, 2 warnings, 1 rerun |    28.9 |     44.7 |
| litestar           | certain             |    503 |    502 |        1 |                      |                                                                                  |         |          |
| litestar           | likely              |     97 |     97 |        0 |                      |                                                                                  |         |          |
| litestar           | guess               |     51 |     51 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union certain |    504 |    503 |        1 |                      |                                                                                  |         |          |
| litestar           | infer-union likely  |    101 |    101 |        0 |                      |                                                                                  |         |          |
| litestar           | infer-union guess   |    272 |    271 |        1 |                      |                                                                                  |         |          |
| celery             |                     |        |        |          |                   66 |                                     3 failed, 3521 passed, 36 skipped, 3 xfailed |    57.0 |     50.2 |
| celery             | certain             |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | likely              |     53 |     52 |        1 |                      |                                                                                  |         |          |
| celery             | guess               |     22 |     18 |        4 |                      |                                                                                  |         |          |
| celery             | infer-union certain |    218 |    215 |        3 |                      |                                                                                  |         |          |
| celery             | infer-union likely  |     52 |     51 |        1 |                      |                                                                                  |         |          |
| celery             | infer-union guess   |    162 |    142 |       20 |                      |                                                                                  |         |          |
| optuna             |                     |        |        |          |                    0 |                     263 failed, 4207 passed, 43 skipped, 327 warnings, 12 errors |   214.3 |    145.5 |
| optuna             | certain             |    702 |    702 |        0 |                      |                                                                                  |         |          |
| optuna             | likely              |    130 |    130 |        0 |                      |                                                                                  |         |          |
| optuna             | guess               |    151 |    151 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union certain |    704 |    704 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union likely  |    131 |    131 |        0 |                      |                                                                                  |         |          |
| optuna             | infer-union guess   |    514 |    511 |        3 |                      |                                                                                  |         |          |
| dask               |                     |        |        |          |                  153 |         5 failed, 16196 passed, 1089 skipped, 513 xfailed, 2 xpassed, 6 warnings |   152.9 |    138.8 |
| dask               | certain             |  1,081 |  1,074 |        7 |                      |                                                                                  |         |          |
| dask               | likely              |    201 |    199 |        2 |                      |                                                                                  |         |          |
| dask               | guess               |    177 |    173 |        4 |                      |                                                                                  |         |          |
| dask               | infer-union certain |  1,079 |  1,072 |        7 |                      |                                                                                  |         |          |
| dask               | infer-union likely  |    198 |    195 |        3 |                      |                                                                                  |         |          |
| dask               | infer-union guess   |    705 |    676 |       29 |                      |                                                                                  |         |          |
| mypy               |                     |        |        |          |                    0 |                        14464 passed, 366 skipped, 12 xfailed, 46 subtests passed |   293.4 |    261.6 |
| mypy               | certain             |  3,820 |  3,820 |        0 |                      |                                                                                  |         |          |
| mypy               | likely              |    814 |    814 |        0 |                      |                                                                                  |         |          |
| mypy               | guess               |    266 |    266 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union certain |  3,820 |  3,820 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union likely  |    835 |    835 |        0 |                      |                                                                                  |         |          |
| mypy               | infer-union guess   |  1,796 |  1,796 |        0 |                      |                                                                                  |         |          |

The bindings with neither a fix nor a guess, by shape: those a traced test reached, and those it saw
hold one type, the most any inference could type (each shape's commonest source is in
`tables/one-type.csv`):

| corpus             | shape                                        | no fix | traced | one type |
| ------------------ | -------------------------------------------- | -----: | -----: | -------: |
| django             | `call: chained .method()`                    |  1,352 |    951 |      599 |
| django             | `call: self.method()`                        |    978 |    657 |      417 |
| django             | `call: imported function`                    |    658 |    274 |      198 |
| django             | `call: param.method()`                       |    656 |    473 |      371 |
| django             | `call: local.method()`                       |    551 |    384 |      260 |
| django             | `empty list`                                 |    451 |      0 |        0 |
| django             | `copy: local`                                |    436 |    324 |      228 |
| django             | `attr: chained`                              |    406 |    280 |      183 |
| django             | `copy: param (unannotated)`                  |    350 |    238 |      143 |
| django             | `attr: self.x`                               |    342 |    270 |      141 |
| django             | `other constant`                             |    330 |     22 |       22 |
| django             | `None literal`                               |    318 |    103 |      103 |
| django             | `call: imported.attr()`                      |    301 |    147 |       98 |
| django             | `subscript: other`                           |    265 |    197 |      160 |
| django             | `dict (mixed/unknown elements)`              |    237 |    104 |       73 |
| django             | `empty dict`                                 |    202 |      0 |        0 |
| django             | `call: module function (unannotated)`        |    185 |    132 |       93 |
| django             | `tuple (mixed/unknown elements)`             |    176 |     95 |       72 |
| django             | `copy: imported`                             |    175 |      8 |        7 |
| django             | `call: builtin getattr()`                    |    174 |    154 |       72 |
| django             | `subscript: local[...]`                      |    173 |    108 |       89 |
| django             | `attr: local.x`                              |    170 |    131 |       95 |
| django             | `ListComp (unknown elements)`                |    165 |    119 |       82 |
| django             | `list (mixed/unknown elements)`              |    160 |     56 |       44 |
| django             | `conditional`                                |    157 |    128 |       67 |
| django             | `subscript: param[...]`                      |    136 |    112 |       95 |
| django             | `binop (unknown operands)`                   |    131 |     86 |       78 |
| django             | `attr: param.x`                              |    124 |    101 |       73 |
| django             | `boolop (or)`                                |    112 |     94 |       71 |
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
| django             | `call: local name`                           |     51 |     36 |       17 |
| django             | `call: builtin property()`                   |     49 |      0 |        0 |
| django             | `boolop (and)`                               |     42 |     29 |       22 |
| django             | `call: global.method()`                      |     42 |     28 |       17 |
| django             | `SetComp (unknown elements)`                 |     40 |     21 |       17 |
| django             | `copy: other`                                |     40 |      8 |        6 |
| django             | `empty tuple`                                |     39 |      0 |        0 |
| django             | `compare`                                    |     35 |     20 |       20 |
| django             | `call: builtin next()`                       |     34 |     31 |       27 |
| django             | `call: module class`                         |     31 |      7 |        7 |
| django             | `GeneratorExp (unknown elements)`            |     29 |     27 |       26 |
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
| django             | `binop: literal % formatting`                |     13 |      7 |        7 |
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
| django             | `call: builtin sum()`                        |      4 |      3 |        3 |
| django             | `call: builtin filter()`                     |      4 |      4 |        2 |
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
| django             | `call: bytes-literal.method()`               |      2 |      2 |        2 |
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
| sqlalchemy         | `call: chained .method()`                    |    932 |    449 |      303 |
| sqlalchemy         | `other constant`                             |    602 |      8 |        8 |
| sqlalchemy         | `attr: chained`                              |    569 |    282 |      213 |
| sqlalchemy         | `call: self.method()`                        |    537 |    293 |      158 |
| sqlalchemy         | `call: local.method()`                       |    520 |    283 |      175 |
| sqlalchemy         | `call: param.method()`                       |    446 |    270 |      160 |
| sqlalchemy         | `subscript: other`                           |    354 |    215 |      138 |
| sqlalchemy         | `copy: local`                                |    351 |    218 |      134 |
| sqlalchemy         | `attr: self.x`                               |    348 |    273 |      152 |
| sqlalchemy         | `call: imported function`                    |    334 |    159 |       90 |
| sqlalchemy         | `call: imported.attr()`                      |    317 |    167 |      113 |
| sqlalchemy         | `attr: param.x`                              |    312 |    249 |      150 |
| sqlalchemy         | `attr: local.x`                              |    258 |    204 |      130 |
| sqlalchemy         | `tuple (mixed/unknown elements)`             |    202 |    135 |       91 |
| sqlalchemy         | `copy: param (unannotated)`                  |    183 |    135 |       93 |
| sqlalchemy         | `subscript: local[...]`                      |    173 |     93 |       54 |
| sqlalchemy         | `None literal`                               |    172 |     73 |       73 |
| sqlalchemy         | `ListComp (unknown elements)`                |    156 |    119 |       71 |
| sqlalchemy         | `copy: modclass`                             |    147 |      1 |        1 |
| sqlalchemy         | `attr: imported.x`                           |    145 |     17 |       17 |
| sqlalchemy         | `copy: imported`                             |    118 |      1 |        1 |
| sqlalchemy         | `call: builtin list()`                       |    117 |     75 |       45 |
| sqlalchemy         | `empty list`                                 |    115 |      0 |        0 |
| sqlalchemy         | `call: module.func()`                        |    107 |     51 |       42 |
| sqlalchemy         | `copy: param (annotated)`                    |    106 |     87 |       49 |
| sqlalchemy         | `dict (mixed/unknown elements)`              |    103 |     16 |       14 |
| sqlalchemy         | `call: builtin getattr()`                    |    100 |     82 |       37 |
| sqlalchemy         | `call: param name`                           |     90 |     36 |       14 |
| sqlalchemy         | `empty dict`                                 |     82 |      0 |        0 |
| sqlalchemy         | `call: builtin set()`                        |     82 |     33 |       22 |
| sqlalchemy         | `binop (unknown operands)`                   |     81 |     43 |       32 |
| sqlalchemy         | `call: other name`                           |     76 |     57 |       32 |
| sqlalchemy         | `subscript: param[...]`                      |     74 |     59 |       36 |
| sqlalchemy         | `boolop (or)`                                |     73 |     59 |       47 |
| sqlalchemy         | `conditional`                                |     71 |     40 |       21 |
| sqlalchemy         | `call: local name`                           |     63 |     51 |       23 |
| sqlalchemy         | `copy: other`                                |     63 |     20 |       15 |
| sqlalchemy         | `list (mixed/unknown elements)`              |     62 |     18 |       10 |
| sqlalchemy         | `DictComp (unknown elements)`                |     60 |     34 |       14 |
| sqlalchemy         | `call: module function (unannotated)`        |     59 |     49 |       37 |
| sqlalchemy         | `call: builtin zip()`                        |     57 |     39 |       19 |
| sqlalchemy         | `copy: global`                               |     50 |      6 |        6 |
| sqlalchemy         | `call: builtin dict()`                       |     49 |     24 |       13 |
| sqlalchemy         | `call: builtin enumerate()`                  |     39 |     29 |        7 |
| sqlalchemy         | `call: builtin tuple()`                      |     38 |     15 |        5 |
| sqlalchemy         | `call: other.method()`                       |     36 |     21 |       11 |
| sqlalchemy         | `SetComp (unknown elements)`                 |     35 |     22 |       16 |
| sqlalchemy         | `call: imported class`                       |     33 |      7 |        7 |
| sqlalchemy         | `call: module function (annotated)`          |     32 |     29 |       14 |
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
| sqlalchemy         | `call: global.method()`                      |     13 |     11 |       10 |
| sqlalchemy         | `copy: moddef`                               |     13 |      0 |        0 |
| sqlalchemy         | `call: builtin sorted()`                     |     12 |      8 |        7 |
| sqlalchemy         | `subscript: global[...]`                     |     12 |     11 |        9 |
| sqlalchemy         | `call: global name`                          |     12 |     12 |        4 |
| sqlalchemy         | `attr: module.x`                             |     11 |      9 |        9 |
| sqlalchemy         | `copy: builtin`                              |     11 |      0 |        0 |
| sqlalchemy         | `attr: other.x`                              |     10 |      7 |        7 |
| sqlalchemy         | `call: builtin object()`                     |     10 |      6 |        6 |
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
| pydantic           | `call: local.method()`                       |    111 |     55 |       30 |
| pydantic           | `call: imported function`                    |    110 |     60 |       42 |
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
| pandas             | `call: chained .method()`                    |  3,735 |  2,763 |    2,447 |
| pandas             | `call: local.method()`                       |  3,402 |  2,583 |    2,285 |
| pandas             | `copy: param (unannotated)`                  |  1,952 |  1,734 |      790 |
| pandas             | `call: module.func()`                        |  1,606 |    792 |      688 |
| pandas             | `subscript: other`                           |  1,507 |  1,219 |    1,090 |
| pandas             | `call: imported function`                    |  1,420 |  1,020 |      866 |
| pandas             | `call: param.method()`                       |  1,197 |    794 |      588 |
| pandas             | `binop (unknown operands)`                   |  1,098 |    948 |      801 |
| pandas             | `subscript: local[...]`                      |    949 |    756 |      708 |
| pandas             | `call: param name`                           |    769 |    726 |      269 |
| pandas             | `list (mixed/unknown elements)`              |    753 |    508 |      376 |
| pandas             | `attr: chained`                              |    708 |    459 |      363 |
| pandas             | `call: imported class`                       |    640 |    550 |      545 |
| pandas             | `call: self.method()`                        |    579 |    388 |      236 |
| pandas             | `call: other callee`                         |    502 |    417 |      339 |
| pandas             | `conditional`                                |    465 |    376 |      199 |
| pandas             | `copy: local`                                |    395 |    259 |      180 |
| pandas             | `attr: local.x`                              |    389 |    279 |      219 |
| pandas             | `subscript: param[...]`                      |    384 |    276 |      163 |
| pandas             | `tuple (mixed/unknown elements)`             |    356 |    210 |      162 |
| pandas             | `ListComp (unknown elements)`                |    352 |    179 |      127 |
| pandas             | `compare`                                    |    347 |    271 |      250 |
| pandas             | `dict (mixed/unknown elements)`              |    313 |    197 |      172 |
| pandas             | `call: builtin getattr()`                    |    307 |    224 |      154 |
| pandas             | `call: builtin zip()`                        |    300 |    203 |      146 |
| pandas             | `call: local name`                           |    293 |    252 |      146 |
| pandas             | `call: imported.attr()`                      |    289 |    200 |      137 |
| pandas             | `attr: param.x`                              |    279 |    188 |      101 |
| pandas             | `empty list`                                 |    276 |      0 |        0 |
| pandas             | `call: module function (unannotated)`        |    273 |    137 |       81 |
| pandas             | `attr: self.x`                               |    270 |    187 |      102 |
| pandas             | `binop (one side literal)`                   |    253 |    200 |      179 |
| pandas             | `call: builtin enumerate()`                  |    232 |    154 |      108 |
| pandas             | `other constant`                             |    179 |     48 |       48 |
| pandas             | `call: builtin list()`                       |    170 |    124 |       84 |
| pandas             | `None literal`                               |    156 |    111 |      111 |
| pandas             | `Lambda`                                     |    120 |     76 |       76 |
| pandas             | `call: global.method()`                      |    118 |      4 |        2 |
| pandas             | `attr: module.x`                             |    116 |     79 |       77 |
| pandas             | `call: other name`                           |    113 |     75 |       52 |
| pandas             | `attr: imported.x`                           |     93 |     22 |       22 |
| pandas             | `empty dict`                                 |     90 |      0 |        0 |
| pandas             | `copy: imported`                             |     89 |     50 |       50 |
| pandas             | `call: module function (annotated)`          |     84 |     47 |       23 |
| pandas             | `copy: other`                                |     78 |      7 |        4 |
| pandas             | `GeneratorExp (unknown elements)`            |     70 |     60 |       60 |
| pandas             | `copy: param (annotated)`                    |     69 |     46 |       32 |
| pandas             | `call: capitalised`                          |     60 |     59 |       58 |
| pandas             | `copy: builtin`                              |     59 |     42 |       42 |
| pandas             | `DictComp (unknown elements)`                |     58 |     43 |       33 |
| pandas             | `call: builtin set()`                        |     49 |     18 |       13 |
| pandas             | `unaryop Invert`                             |     40 |     30 |       28 |
| pandas             | `call: other.method()`                       |     39 |     20 |       15 |
| pandas             | `boolop (and)`                               |     35 |     21 |       19 |
| pandas             | `call: builtin next()`                       |     35 |     28 |       20 |
| pandas             | `call: builtin divmod()`                     |     35 |     24 |       24 |
| pandas             | `boolop (or)`                                |     32 |     20 |       20 |
| pandas             | `call: builtin dict()`                       |     31 |     11 |        6 |
| pandas             | `call: builtin sorted()`                     |     26 |     20 |       19 |
| pandas             | `call: builtin type()`                       |     26 |     25 |        6 |
| pandas             | `call: builtin tuple()`                      |     25 |     16 |        8 |
| pandas             | `call: builtin slice()`                      |     25 |     23 |       23 |
| pandas             | `call: cls name`                             |     22 |     15 |        1 |
| pandas             | `call: builtin open()`                       |     20 |     13 |        6 |
| pandas             | `unaryop USub`                               |     19 |     14 |       14 |
| pandas             | `call: builtin max()`                        |     19 |     15 |       13 |
| pandas             | `copy: self`                                 |     18 |     15 |        9 |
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
| structlog          | `copy: local`                                |      5 |      5 |        5 |
| structlog          | `call: self.method()`                        |      4 |      4 |        1 |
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
| attrs              | `ListComp (unknown elements)`                |      8 |      5 |        4 |
| attrs              | `attr: local.x`                              |      8 |      7 |        5 |
| attrs              | `conditional`                                |      7 |      4 |        4 |
| attrs              | `call: self.method()`                        |      6 |      6 |        0 |
| attrs              | `compare`                                    |      5 |      0 |        0 |
| attrs              | `call: param.method()`                       |      5 |      3 |        2 |
| attrs              | `tuple (mixed/unknown elements)`             |      5 |      4 |        4 |
| attrs              | `copy: imported`                             |      4 |      0 |        0 |
| attrs              | `dict (mixed/unknown elements)`              |      4 |      3 |        2 |
| attrs              | `call: builtin type()`                       |      4 |      4 |        0 |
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
| click              | `call: local.method()`                       |     12 |      9 |        7 |
| click              | `call: self.method()`                        |     11 |     10 |        3 |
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
| mkdocs             | `attr: chained`                              |     25 |     21 |       21 |
| mkdocs             | `call: module.func()`                        |     24 |     10 |        9 |
| mkdocs             | `copy: local`                                |     24 |     19 |       15 |
| mkdocs             | `call: other name`                           |     15 |      0 |        0 |
| mkdocs             | `call: other callee`                         |     15 |      0 |        0 |
| mkdocs             | `list (mixed/unknown elements)`              |     13 |     10 |        8 |
| mkdocs             | `attr: self.x`                               |     12 |     12 |        7 |
| mkdocs             | `call: module class`                         |     12 |      1 |        1 |
| mkdocs             | `copy: param (unannotated)`                  |     10 |     10 |        7 |
| mkdocs             | `subscript: other`                           |      9 |      7 |        7 |
| mkdocs             | `attr: local.x`                              |      8 |      5 |        5 |
| mkdocs             | `subscript: param[...]`                      |      7 |      6 |        5 |
| mkdocs             | `call: module function (annotated)`          |      6 |      3 |        1 |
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
| black              | `attr: local.x`                              |     34 |     31 |       22 |
| black              | `call: local.method()`                       |     31 |     29 |       20 |
| black              | `attr: chained`                              |     19 |     15 |       12 |
| black              | `copy: local`                                |     18 |     15 |       12 |
| black              | `call: chained .method()`                    |     17 |     14 |       12 |
| black              | `copy: builtin`                              |     16 |      0 |        0 |
| black              | `call: imported function`                    |     13 |      5 |        4 |
| black              | `subscript: local[...]`                      |     12 |     11 |       11 |
| black              | `boolop (and)`                               |     11 |      8 |        6 |
| black              | `conditional`                                |     10 |     10 |        6 |
| black              | `empty list`                                 |     10 |      0 |        0 |
| black              | `call: builtin enumerate()`                  |      8 |      8 |        5 |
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
| black              | `call: other.method()`                       |      1 |      1 |        1 |
| black              | `call: param name`                           |      1 |      1 |        1 |
| black              | `unaryop USub`                               |      1 |      1 |        1 |
| black              | `empty dict`                                 |      1 |      0 |        0 |
| black              | `call: global.method()`                      |      1 |      1 |        1 |
| black              | `other constant`                             |      1 |      0 |        0 |
| black              | `subscript: global[...]`                     |      1 |      0 |        0 |
| black              | `attr: other.x`                              |      1 |      1 |        1 |
| fastapi            | `call: module function (annotated)`          |     41 |     26 |       12 |
| fastapi            | `call: chained .method()`                    |     41 |     39 |       19 |
| fastapi            | `call: imported function`                    |     38 |     31 |        8 |
| fastapi            | `call: local.method()`                       |     27 |     19 |       15 |
| fastapi            | `call: param.method()`                       |     27 |     23 |        9 |
| fastapi            | `call: builtin getattr()`                    |     25 |     22 |       18 |
| fastapi            | `copy: local`                                |     18 |     17 |       11 |
| fastapi            | `attr: local.x`                              |     13 |     13 |        7 |
| fastapi            | `attr: self.x`                               |     12 |     11 |        6 |
| fastapi            | `dict (mixed/unknown elements)`              |     11 |      5 |        2 |
| fastapi            | `conditional`                                |     11 |     10 |        5 |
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
| fastapi            | `tuple (mixed/unknown elements)`             |      3 |      3 |        2 |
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
| cattrs             | `attr: local.x`                              |     20 |     18 |       12 |
| cattrs             | `empty dict`                                 |     20 |      0 |        0 |
| cattrs             | `copy: local`                                |     19 |     19 |       10 |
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
| cattrs             | `ListComp (unknown elements)`                |      4 |      3 |        2 |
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
| cattrs             | `call: imported class`                       |      1 |      1 |        1 |
| cattrs             | `call: builtin sorted()`                     |      1 |      1 |        1 |
| cattrs             | `copy: moddef`                               |      1 |      0 |        0 |
| cattrs             | `call: builtin dict()`                       |      1 |      1 |        0 |
| cattrs             | `call: param name`                           |      1 |      1 |        0 |
| cattrs             | `call: other callee`                         |      1 |      1 |        0 |
| pytest             | `call: chained .method()`                    |    155 |    128 |      101 |
| pytest             | `call: self.method()`                        |     85 |     71 |       60 |
| pytest             | `attr: chained`                              |     66 |     53 |       47 |
| pytest             | `copy: local`                                |     61 |     45 |       36 |
| pytest             | `call: local.method()`                       |     55 |     41 |       35 |
| pytest             | `attr: param.x`                              |     53 |     44 |       34 |
| pytest             | `call: builtin getattr()`                    |     51 |     46 |       30 |
| pytest             | `call: param.method()`                       |     51 |     38 |       35 |
| pytest             | `empty list`                                 |     49 |      0 |        0 |
| pytest             | `call: module.func()`                        |     45 |     29 |       22 |
| pytest             | `attr: local.x`                              |     45 |     34 |       23 |
| pytest             | `subscript: other`                           |     42 |     31 |       20 |
| pytest             | `attr: self.x`                               |     28 |     26 |       16 |
| pytest             | `None literal`                               |     27 |     22 |       22 |
| pytest             | `conditional`                                |     27 |     22 |       15 |
| pytest             | `tuple (mixed/unknown elements)`             |     23 |     19 |       17 |
| pytest             | `copy: param (annotated)`                    |     23 |     17 |        9 |
| pytest             | `call: module function (annotated)`          |     21 |     20 |        6 |
| pytest             | `binop (unknown operands)`                   |     20 |     16 |       13 |
| pytest             | `call: imported class`                       |     19 |      5 |        5 |
| pytest             | `other constant`                             |     17 |      5 |        5 |
| pytest             | `boolop (or)`                                |     17 |     11 |       10 |
| pytest             | `call: other callee`                         |     17 |      3 |        3 |
| pytest             | `ListComp (unknown elements)`                |     15 |     11 |        9 |
| pytest             | `call: imported.attr()`                      |     15 |      9 |        8 |
| pytest             | `call: other name`                           |     14 |      8 |        6 |
| pytest             | `call: builtin list()`                       |     12 |      9 |        8 |
| pytest             | `call: module class`                         |     12 |     10 |       10 |
| pytest             | `call: imported function`                    |     11 |      9 |        7 |
| pytest             | `call: builtin enumerate()`                  |     10 |      7 |        3 |
| pytest             | `Yield`                                      |     10 |      7 |        7 |
| pytest             | `copy: other`                                |     10 |      1 |        1 |
| pytest             | `subscript: local[...]`                      |      9 |      5 |        4 |
| pytest             | `DictComp (unknown elements)`                |      9 |      6 |        3 |
| pytest             | `list (mixed/unknown elements)`              |      9 |      6 |        5 |
| pytest             | `call: builtin reversed()`                   |      9 |      8 |        5 |
| pytest             | `dict (mixed/unknown elements)`              |      8 |      4 |        4 |
| pytest             | `call: module function (unannotated)`        |      8 |      5 |        5 |
| pytest             | `call: builtin sorted()`                     |      8 |      6 |        6 |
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
| pytest             | `call: builtin open()`                       |      1 |      0 |        0 |
| pytest             | `call: global name`                          |      1 |      0 |        0 |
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
| botocore           | `call: self.method()`                        |    367 |    322 |      209 |
| botocore           | `call: chained .method()`                    |    345 |    295 |      186 |
| botocore           | `call: param.method()`                       |    245 |    215 |      142 |
| botocore           | `call: local.method()`                       |    233 |    197 |      123 |
| botocore           | `copy: param (unannotated)`                  |    100 |     92 |       68 |
| botocore           | `subscript: other`                           |     97 |     77 |       62 |
| botocore           | `call: imported function`                    |     84 |     66 |       55 |
| botocore           | `attr: param.x`                              |     79 |     74 |       37 |
| botocore           | `empty dict`                                 |     76 |      0 |        0 |
| botocore           | `subscript: local[...]`                      |     75 |     69 |       47 |
| botocore           | `copy: local`                                |     71 |     66 |       49 |
| botocore           | `dict (mixed/unknown elements)`              |     70 |     36 |       27 |
| botocore           | `subscript: param[...]`                      |     65 |     53 |       32 |
| botocore           | `attr: self.x`                               |     60 |     57 |       32 |
| botocore           | `attr: chained`                              |     55 |     38 |       32 |
| botocore           | `empty list`                                 |     48 |      0 |        0 |
| botocore           | `call: module.func()`                        |     37 |     26 |       13 |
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
| uvicorn            | `call: builtin hasattr()`                    |      1 |      0 |        0 |
| uvicorn            | `await: call: other name`                    |      1 |      1 |        0 |
| uvicorn            | `other constant`                             |      1 |      1 |        1 |
| uvicorn            | `subscript: local[...]`                      |      1 |      1 |        1 |
| uvicorn            | `call: local name`                           |      1 |      1 |        0 |
| uvicorn            | `call: builtin bytearray()`                  |      1 |      1 |        1 |
| uvicorn            | `copy: self`                                 |      1 |      1 |        0 |
| uvicorn            | `call: builtin list()`                       |      1 |      1 |        1 |
| mcp                | `call: chained .method()`                    |     73 |     66 |       41 |
| mcp                | `call: other callee`                         |     50 |     44 |       44 |
| mcp                | `call: imported function`                    |     46 |     39 |       21 |
| mcp                | `call: param.method()`                       |     42 |     41 |       15 |
| mcp                | `conditional`                                |     41 |     39 |       17 |
| mcp                | `call: module.func()`                        |     39 |     34 |       22 |
| mcp                | `copy: local`                                |     36 |     30 |       21 |
| mcp                | `call: local.method()`                       |     35 |     31 |       10 |
| mcp                | `call: module function (annotated)`          |     20 |     19 |        8 |
| mcp                | `attr: param.x`                              |     19 |     19 |        9 |
| mcp                | `call: imported class`                       |     18 |      6 |        6 |
| mcp                | `call: imported.attr()`                      |     17 |     17 |       13 |
| mcp                | `await: call: param.method()`                |     16 |     13 |       10 |
| mcp                | `await: call: self.method()`                 |     16 |     16 |        7 |
| mcp                | `await: call: local.method()`                |     15 |     12 |        9 |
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
| mcp                | `ListComp (unknown elements)`                |     10 |     10 |        9 |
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
| urllib3            | `call: param.method()`                       |     19 |     10 |        6 |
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
| pdm                | `call: chained .method()`                    |    142 |    119 |       96 |
| pdm                | `call: local.method()`                       |    107 |     85 |       75 |
| pdm                | `attr: chained`                              |     66 |     53 |       38 |
| pdm                | `call: module.func()`                        |     60 |     40 |       36 |
| pdm                | `call: imported function`                    |     56 |     49 |       47 |
| pdm                | `call: param.method()`                       |     53 |     47 |       36 |
| pdm                | `conditional`                                |     50 |     44 |       25 |
| pdm                | `tuple (mixed/unknown elements)`             |     40 |     12 |        8 |
| pdm                | `call: imported.attr()`                      |     35 |     32 |       27 |
| pdm                | `copy: local`                                |     33 |     27 |       21 |
| pdm                | `attr: local.x`                              |     30 |     25 |       10 |
| pdm                | `boolop (or)`                                |     30 |     27 |       22 |
| pdm                | `subscript: other`                           |     28 |     22 |       19 |
| pdm                | `attr: param.x`                              |     25 |     19 |       14 |
| pdm                | `dict (mixed/unknown elements)`              |     19 |     11 |       10 |
| pdm                | `attr: self.x`                               |     19 |     16 |        7 |
| pdm                | `ListComp (unknown elements)`                |     18 |     11 |       10 |
| pdm                | `other constant`                             |     17 |      3 |        3 |
| pdm                | `binop (unknown operands)`                   |     16 |      9 |        8 |
| pdm                | `copy: param (annotated)`                    |     16 |     13 |        4 |
| pdm                | `call: builtin list()`                       |     16 |     10 |        7 |
| pdm                | `call: builtin sorted()`                     |     15 |     10 |        9 |
| pdm                | `call: module function (annotated)`          |     14 |     11 |        9 |
| pdm                | `list (mixed/unknown elements)`              |     13 |     10 |       10 |
| pdm                | `call: builtin next()`                       |     13 |      9 |        7 |
| pdm                | `empty dict`                                 |     13 |      0 |        0 |
| pdm                | `empty list`                                 |     13 |      0 |        0 |
| pdm                | `call: cls.method()`                         |     12 |     12 |        0 |
| pdm                | `call: self.method()`                        |     11 |     11 |        9 |
| pdm                | `call: other name`                           |      9 |      6 |        5 |
| pdm                | `DictComp (unknown elements)`                |      8 |      4 |        3 |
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
| pdm                | `call: builtin min()`                        |      1 |      1 |        0 |
| strawberry-graphql | `call: chained .method()`                    |     65 |     43 |       22 |
| strawberry-graphql | `call: imported function`                    |     64 |     49 |       13 |
| strawberry-graphql | `attr: chained`                              |     55 |     42 |       30 |
| strawberry-graphql | `call: builtin getattr()`                    |     43 |     32 |       14 |
| strawberry-graphql | `attr: param.x`                              |     42 |     36 |       22 |
| strawberry-graphql | `conditional`                                |     41 |     33 |       10 |
| strawberry-graphql | `call: self.method()`                        |     39 |     20 |       15 |
| strawberry-graphql | `call: local.method()`                       |     39 |     23 |       11 |
| strawberry-graphql | `attr: local.x`                              |     39 |     33 |       19 |
| strawberry-graphql | `subscript: other`                           |     34 |     21 |       17 |
| strawberry-graphql | `copy: local`                                |     28 |     19 |       13 |
| strawberry-graphql | `call: module function (annotated)`          |     23 |     17 |        3 |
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
| pygments           | `copy: param (unannotated)`                  |     97 |     89 |       89 |
| pygments           | `call: imported function`                    |     91 |     24 |       19 |
| pygments           | `call: local.method()`                       |     90 |     66 |       61 |
| pygments           | `call: param.method()`                       |     78 |     75 |       71 |
| pygments           | `attr: module.x`                             |     64 |      0 |        0 |
| pygments           | `call: chained .method()`                    |     63 |     48 |       38 |
| pygments           | `copy: local`                                |     60 |     46 |       42 |
| pygments           | `call: self.method()`                        |     52 |     41 |       36 |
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
| pygments           | `call: module function (unannotated)`        |     22 |     14 |       10 |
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
| pygments           | `boolop (and)`                               |      2 |      2 |        1 |
| pygments           | `call: imported class`                       |      2 |      0 |        0 |
| pygments           | `call: builtin dict()`                       |      2 |      1 |        1 |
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
| streamlink         | `call: local.method()`                       |    115 |     30 |       26 |
| streamlink         | `call: imported function`                    |     68 |     37 |       34 |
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
| streamlink         | `list (mixed/unknown elements)`              |      8 |      3 |        3 |
| streamlink         | `call: builtin sorted()`                     |      8 |      2 |        1 |
| streamlink         | `call: builtin getattr()`                    |      8 |      8 |        5 |
| streamlink         | `attr: local.x`                              |      7 |      6 |        6 |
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
| sphinx             | `call: chained .method()`                    |    404 |    300 |      233 |
| sphinx             | `other constant`                             |    356 |      4 |        4 |
| sphinx             | `call: imported function`                    |    242 |    112 |       92 |
| sphinx             | `call: local.method()`                       |    219 |    154 |      127 |
| sphinx             | `attr: chained`                              |    168 |    128 |      113 |
| sphinx             | `copy: local`                                |    159 |    123 |      106 |
| sphinx             | `call: imported.attr()`                      |    113 |     77 |       66 |
| sphinx             | `call: param.method()`                       |    112 |     93 |       60 |
| sphinx             | `subscript: other`                           |    105 |     84 |       72 |
| sphinx             | `empty list`                                 |    104 |      0 |        0 |
| sphinx             | `binop (unknown operands)`                   |     98 |     64 |       63 |
| sphinx             | `list (mixed/unknown elements)`              |     89 |     50 |       50 |
| sphinx             | `attr: self.x`                               |     82 |     64 |       62 |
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
| sphinx             | `None literal`                               |     42 |     32 |       32 |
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
| tox                | `call: chained .method()`                    |    112 |     95 |       79 |
| tox                | `call: local.method()`                       |     36 |     29 |       21 |
| tox                | `tuple (mixed/unknown elements)`             |     29 |     20 |       16 |
| tox                | `call: param.method()`                       |     29 |     27 |       13 |
| tox                | `conditional`                                |     29 |     26 |       21 |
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
| tox                | `dict (mixed/unknown elements)`              |      7 |      5 |        5 |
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
| tox                | `call: builtin vars()`                       |      1 |      1 |        1 |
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
| langchain-core     | `call: local.method()`                       |    185 |    157 |      104 |
| langchain-core     | `call: param.method()`                       |    125 |    109 |       66 |
| langchain-core     | `call: imported function`                    |    115 |     94 |       46 |
| langchain-core     | `call: chained .method()`                    |    112 |     74 |       45 |
| langchain-core     | `copy: local`                                |     87 |     71 |       38 |
| langchain-core     | `call: self.method()`                        |     69 |     39 |       19 |
| langchain-core     | `boolop (or)`                                |     56 |     46 |       29 |
| langchain-core     | `dict (mixed/unknown elements)`              |     54 |     37 |       19 |
| langchain-core     | `conditional`                                |     52 |     42 |       21 |
| langchain-core     | `copy: param (annotated)`                    |     50 |     34 |       18 |
| langchain-core     | `call: module function (annotated)`          |     46 |     33 |       12 |
| langchain-core     | `DictComp (unknown elements)`                |     43 |     32 |       19 |
| langchain-core     | `subscript: other`                           |     41 |     36 |       28 |
| langchain-core     | `empty list`                                 |     36 |      0 |        0 |
| langchain-core     | `ListComp (unknown elements)`                |     36 |     27 |       24 |
| langchain-core     | `attr: self.x`                               |     32 |     29 |       13 |
| langchain-core     | `call: module.func()`                        |     31 |     24 |       22 |
| langchain-core     | `call: imported class`                       |     31 |      6 |        6 |
| langchain-core     | `None literal`                               |     29 |     26 |       26 |
| langchain-core     | `list (mixed/unknown elements)`              |     28 |     20 |       16 |
| langchain-core     | `subscript: param[...]`                      |     28 |     23 |       13 |
| langchain-core     | `attr: local.x`                              |     26 |     18 |       13 |
| langchain-core     | `call: builtin enumerate()`                  |     24 |     17 |        4 |
| langchain-core     | `JoinedStr`                                  |     23 |      1 |        1 |
| langchain-core     | `binop (unknown operands)`                   |     22 |      9 |        7 |
| langchain-core     | `attr: chained`                              |     20 |     16 |       14 |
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
| langchain-core     | `boolop (and)`                               |      3 |      3 |        3 |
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
| healthchecks       | `subscript: other`                           |    327 |    319 |      315 |
| healthchecks       | `call: chained .method()`                    |    269 |    239 |      230 |
| healthchecks       | `call: imported.attr()`                      |    249 |      8 |        8 |
| healthchecks       | `list (mixed/unknown elements)`              |    248 |      6 |        5 |
| healthchecks       | `dict (mixed/unknown elements)`              |    159 |    127 |      121 |
| healthchecks       | `call: local.method()`                       |     96 |     81 |       74 |
| healthchecks       | `tuple (mixed/unknown elements)`             |     86 |     23 |       20 |
| healthchecks       | `attr: chained`                              |     62 |     57 |       57 |
| healthchecks       | `call: param.method()`                       |     41 |     40 |       36 |
| healthchecks       | `attr: param.x`                              |     34 |     30 |       30 |
| healthchecks       | `call: module.func()`                        |     32 |     23 |       22 |
| healthchecks       | `call: module class`                         |     30 |     15 |       15 |
| healthchecks       | `DictComp (unknown elements)`                |     27 |     27 |       27 |
| healthchecks       | `copy: local`                                |     24 |     20 |       18 |
| healthchecks       | `subscript: local[...]`                      |     20 |     18 |       14 |
| healthchecks       | `binop (unknown operands)`                   |     18 |     16 |       15 |
| healthchecks       | `call: builtin list()`                       |     18 |     17 |       17 |
| healthchecks       | `other constant`                             |     17 |      2 |        2 |
| healthchecks       | `empty dict`                                 |     13 |      0 |        0 |
| healthchecks       | `call: imported function`                    |     13 |      8 |        7 |
| healthchecks       | `empty list`                                 |     13 |      0 |        0 |
| healthchecks       | `call: builtin set()`                        |     10 |      3 |        3 |
| healthchecks       | `ListComp (unknown elements)`                |     10 |     10 |        9 |
| healthchecks       | `copy: param (annotated)`                    |      7 |      1 |        1 |
| healthchecks       | `attr: imported.x`                           |      7 |      6 |        5 |
| healthchecks       | `boolop (or)`                                |      7 |      3 |        3 |
| healthchecks       | `call: imported class`                       |      7 |      1 |        1 |
| healthchecks       | `attr: local.x`                              |      5 |      4 |        4 |
| healthchecks       | `conditional`                                |      5 |      3 |        3 |
| healthchecks       | `None literal`                               |      5 |      3 |        3 |
| healthchecks       | `compare`                                    |      4 |      4 |        4 |
| healthchecks       | `subscript: param[...]`                      |      3 |      3 |        1 |
| healthchecks       | `call: builtin min()`                        |      3 |      3 |        3 |
| healthchecks       | `call: self.method()`                        |      2 |      2 |        2 |
| healthchecks       | `attr: self.x`                               |      2 |      2 |        1 |
| healthchecks       | `copy: global`                               |      2 |      1 |        1 |
| healthchecks       | `binop (one side literal)`                   |      2 |      0 |        0 |
| healthchecks       | `call: builtin sorted()`                     |      2 |      2 |        2 |
| healthchecks       | `call: builtin enumerate()`                  |      2 |      2 |        2 |
| healthchecks       | `call: capitalised`                          |      1 |      0 |        0 |
| healthchecks       | `copy: modclass`                             |      1 |      0 |        0 |
| healthchecks       | `boolop (and)`                               |      1 |      1 |        1 |
| healthchecks       | `set (mixed/unknown elements)`               |      1 |      1 |        1 |
| healthchecks       | `attr: module.x`                             |      1 |      1 |        1 |
| healthchecks       | `call: global.method()`                      |      1 |      1 |        1 |
| healthchecks       | `call: local name`                           |      1 |      1 |        0 |
| mealie             | `call: chained .method()`                    |    387 |    344 |      297 |
| mealie             | `call: imported class`                       |    116 |      5 |        4 |
| mealie             | `call: local.method()`                       |    100 |     72 |       54 |
| mealie             | `call: imported.attr()`                      |     92 |     60 |       57 |
| mealie             | `copy: local`                                |     92 |     82 |       78 |
| mealie             | `call: param.method()`                       |     88 |     81 |       61 |
| mealie             | `call: self.method()`                        |     61 |     48 |       37 |
| mealie             | `call: imported function`                    |     53 |     43 |       37 |
| mealie             | `call: module.func()`                        |     40 |     30 |       25 |
| mealie             | `ListComp (unknown elements)`                |     34 |     27 |       23 |
| mealie             | `conditional`                                |     33 |     30 |       17 |
| mealie             | `attr: chained`                              |     31 |     29 |       19 |
| mealie             | `boolop (or)`                                |     28 |     23 |       15 |
| mealie             | `copy: param (annotated)`                    |     25 |     19 |       11 |
| mealie             | `binop (unknown operands)`                   |     23 |     18 |       15 |
| mealie             | `attr: local.x`                              |     23 |     17 |       15 |
| mealie             | `dict (mixed/unknown elements)`              |     22 |     15 |       12 |
| mealie             | `subscript: other`                           |     22 |     17 |       15 |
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
| mealie             | `tuple (mixed/unknown elements)`             |      2 |      2 |        2 |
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
| beets              | `call: local.method()`                       |     32 |     31 |       21 |
| beets              | `call: imported.attr()`                      |     27 |     21 |       15 |
| beets              | `call: module.func()`                        |     25 |     13 |       10 |
| beets              | `copy: local`                                |     24 |     19 |       15 |
| beets              | `binop (unknown operands)`                   |     20 |     12 |       11 |
| beets              | `conditional`                                |     20 |     19 |       13 |
| beets              | `call: param.method()`                       |     18 |     17 |        9 |
| beets              | `attr: param.x`                              |     17 |     15 |       14 |
| beets              | `tuple (mixed/unknown elements)`             |     16 |      6 |        5 |
| beets              | `attr: chained`                              |     16 |     13 |       12 |
| beets              | `attr: local.x`                              |     16 |     15 |       13 |
| beets              | `attr: self.x`                               |     15 |     15 |       12 |
| beets              | `call: builtin list()`                       |     15 |     13 |       13 |
| beets              | `ListComp (unknown elements)`                |     14 |      9 |        7 |
| beets              | `copy: param (annotated)`                    |     13 |     13 |       12 |
| beets              | `call: builtin set()`                        |     13 |      6 |        6 |
| beets              | `call: imported function`                    |     13 |     10 |        9 |
| beets              | `call: module function (annotated)`          |     12 |     11 |       10 |
| beets              | `call: self.method()`                        |     12 |     11 |        6 |
| beets              | `None literal`                               |     12 |     10 |       10 |
| beets              | `copy: builtin`                              |     10 |      0 |        0 |
| beets              | `attr: imported.x`                           |     10 |      2 |        1 |
| beets              | `subscript: other`                           |      9 |      9 |        9 |
| beets              | `DictComp (unknown elements)`                |      8 |      5 |        2 |
| beets              | `empty dict`                                 |      7 |      0 |        0 |
| beets              | `call: other name`                           |      6 |      6 |        2 |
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
| beets              | `copy: self`                                 |      3 |      3 |        3 |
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
| altair             | `call: module function (annotated)`          |     23 |     19 |       13 |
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
| seaborn            | `call: self.method()`                        |    142 |    131 |       93 |
| seaborn            | `call: local.method()`                       |    126 |    110 |       91 |
| seaborn            | `call: chained .method()`                    |    124 |    112 |       93 |
| seaborn            | `call: param.method()`                       |    124 |    116 |       61 |
| seaborn            | `call: module.func()`                        |     87 |     70 |       64 |
| seaborn            | `call: imported function`                    |     86 |     71 |       56 |
| seaborn            | `tuple (mixed/unknown elements)`             |     80 |     56 |       44 |
| seaborn            | `binop (unknown operands)`                   |     79 |     70 |       56 |
| seaborn            | `subscript: other`                           |     70 |     62 |       51 |
| seaborn            | `copy: param (unannotated)`                  |     68 |     49 |       27 |
| seaborn            | `copy: local`                                |     59 |     49 |       30 |
| seaborn            | `empty list`                                 |     55 |      0 |        0 |
| seaborn            | `attr: self.x`                               |     49 |     47 |       28 |
| seaborn            | `conditional`                                |     48 |     42 |       22 |
| seaborn            | `ListComp (unknown elements)`                |     45 |     43 |       40 |
| seaborn            | `subscript: local[...]`                      |     42 |     39 |       28 |
| seaborn            | `attr: chained`                              |     39 |     31 |       28 |
| seaborn            | `call: local name`                           |     39 |     39 |       35 |
| seaborn            | `subscript: imported[...]`                   |     33 |      1 |        0 |
| seaborn            | `dict (mixed/unknown elements)`              |     32 |     30 |       12 |
| seaborn            | `empty dict`                                 |     30 |      0 |        0 |
| seaborn            | `binop (one side literal)`                   |     30 |     20 |       18 |
| seaborn            | `call: builtin getattr()`                    |     29 |     23 |        9 |
| seaborn            | `call: builtin enumerate()`                  |     29 |     25 |       22 |
| seaborn            | `call: builtin zip()`                        |     29 |     28 |       22 |
| seaborn            | `subscript: param[...]`                      |     26 |     25 |       21 |
| seaborn            | `None literal`                               |     25 |     12 |       12 |
| seaborn            | `call: param name`                           |     25 |     25 |       18 |
| seaborn            | `list (mixed/unknown elements)`              |     25 |     21 |       17 |
| seaborn            | `DictComp (unknown elements)`                |     25 |     22 |       18 |
| seaborn            | `call: builtin dict()`                       |     24 |     22 |       10 |
| seaborn            | `other constant`                             |     20 |      9 |        9 |
| seaborn            | `call: module function (unannotated)`        |     16 |     15 |        5 |
| seaborn            | `call: imported.attr()`                      |     15 |     11 |       10 |
| seaborn            | `compare`                                    |     14 |     12 |       10 |
| seaborn            | `attr: local.x`                              |     13 |     13 |       13 |
| seaborn            | `call: other name`                           |     12 |      7 |        6 |
| seaborn            | `attr: param.x`                              |     10 |      8 |        7 |
| seaborn            | `boolop (or)`                                |      9 |      9 |        7 |
| seaborn            | `call: builtin min()`                        |      8 |      8 |        3 |
| seaborn            | `boolop (and)`                               |      7 |      6 |        5 |
| seaborn            | `call: builtin tuple()`                      |      7 |      7 |        1 |
| seaborn            | `subscript: self[...]`                       |      7 |      3 |        3 |
| seaborn            | `call: builtin list()`                       |      6 |      6 |        5 |
| seaborn            | `attr: module.x`                             |      6 |      6 |        6 |
| seaborn            | `copy: param (annotated)`                    |      5 |      5 |        3 |
| seaborn            | `call: builtin max()`                        |      5 |      5 |        3 |
| seaborn            | `call: other.method()`                       |      4 |      3 |        2 |
| seaborn            | `SetComp (unknown elements)`                 |      3 |      2 |        2 |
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
| aiohttp            | `attr: self.x`                               |     80 |     76 |       39 |
| aiohttp            | `other constant`                             |     74 |      2 |        2 |
| aiohttp            | `call: local.method()`                       |     66 |     59 |       43 |
| aiohttp            | `call: module.func()`                        |     43 |     28 |       28 |
| aiohttp            | `attr: local.x`                              |     34 |     32 |       21 |
| aiohttp            | `copy: local`                                |     27 |     27 |       22 |
| aiohttp            | `attr: chained`                              |     25 |     14 |       12 |
| aiohttp            | `conditional`                                |     25 |     23 |       13 |
| aiohttp            | `attr: param.x`                              |     25 |     23 |        9 |
| aiohttp            | `tuple (mixed/unknown elements)`             |     19 |     12 |       10 |
| aiohttp            | `subscript: other`                           |     18 |     17 |       17 |
| aiohttp            | `call: self.method()`                        |     16 |     14 |       11 |
| aiohttp            | `call: param.method()`                       |     16 |     16 |       10 |
| aiohttp            | `copy: param (annotated)`                    |     15 |     14 |        9 |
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
| aiohttp            | `DictComp (unknown elements)`                |      4 |      0 |        0 |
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
| zarr               | `call: imported function`                    |     92 |     81 |       50 |
| zarr               | `call: chained .method()`                    |     90 |     71 |       56 |
| zarr               | `call: param.method()`                       |     64 |     39 |       27 |
| zarr               | `binop (unknown operands)`                   |     57 |     33 |       28 |
| zarr               | `call: param name`                           |     53 |     52 |       38 |
| zarr               | `call: local.method()`                       |     52 |     44 |       27 |
| zarr               | `copy: local`                                |     50 |     37 |       28 |
| zarr               | `call: self.method()`                        |     42 |     28 |       14 |
| zarr               | `attr: chained`                              |     41 |     18 |       17 |
| zarr               | `call: module.func()`                        |     40 |     31 |       31 |
| zarr               | `subscript: param[...]`                      |     31 |     30 |       27 |
| zarr               | `call: builtin tuple()`                      |     31 |     25 |       23 |
| zarr               | `subscript: other`                           |     29 |     22 |       20 |
| zarr               | `subscript: local[...]`                      |     25 |     20 |       12 |
| zarr               | `call: module function (annotated)`          |     23 |     18 |        5 |
| zarr               | `other constant`                             |     22 |      8 |        8 |
| zarr               | `await: call: chained .method()`             |     22 |     14 |        3 |
| zarr               | `ListComp (unknown elements)`                |     20 |      9 |        8 |
| zarr               | `copy: param (annotated)`                    |     20 |     14 |        8 |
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
| zarr               | `JoinedStr`                                  |      6 |      3 |        3 |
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
| networkx           | `call: module.func()`                        |  4,471 |    580 |      500 |
| networkx           | `call: local.method()`                       |    780 |    401 |      305 |
| networkx           | `call: imported function`                    |    725 |    200 |      141 |
| networkx           | `copy: local`                                |    667 |    468 |      337 |
| networkx           | `call: param.method()`                       |    603 |    482 |      371 |
| networkx           | `copy: param (unannotated)`                  |    503 |    371 |      210 |
| networkx           | `call: module function (unannotated)`        |    480 |    352 |      258 |
| networkx           | `call: chained .method()`                    |    450 |    215 |      159 |
| networkx           | `binop (unknown operands)`                   |    383 |    317 |      277 |
| networkx           | `call: builtin list()`                       |    373 |    150 |      104 |
| networkx           | `call: self.method()`                        |    333 |    113 |       57 |
| networkx           | `subscript: other`                           |    326 |    213 |      148 |
| networkx           | `subscript: local[...]`                      |    307 |    263 |      190 |
| networkx           | `attr: self.x`                               |    296 |     75 |       33 |
| networkx           | `list (mixed/unknown elements)`              |    276 |     97 |       58 |
| networkx           | `call: builtin set()`                        |    274 |    121 |       82 |
| networkx           | `ListComp (unknown elements)`                |    267 |    157 |      110 |
| networkx           | `call: builtin sorted()`                     |    256 |     42 |       35 |
| networkx           | `DictComp (unknown elements)`                |    219 |    118 |       55 |
| networkx           | `empty dict`                                 |    219 |      0 |        0 |
| networkx           | `tuple (mixed/unknown elements)`             |    218 |    126 |       84 |
| networkx           | `empty list`                                 |    198 |      0 |        0 |
| networkx           | `call: local name`                           |    168 |     73 |       63 |
| networkx           | `dict (mixed/unknown elements)`              |    168 |     74 |       46 |
| networkx           | `call: imported.attr()`                      |    157 |      4 |        4 |
| networkx           | `call: param name`                           |    157 |     21 |       15 |
| networkx           | `call: builtin zip()`                        |    144 |     72 |       51 |
| networkx           | `subscript: param[...]`                      |    142 |    113 |       85 |
| networkx           | `attr: local.x`                              |    139 |     56 |       51 |
| networkx           | `call: builtin dict()`                       |    137 |     71 |       38 |
| networkx           | `call: builtin sum()`                        |    126 |     80 |       73 |
| networkx           | `conditional`                                |    126 |     85 |       48 |
| networkx           | `call: other name`                           |    123 |     93 |       57 |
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
| networkx           | `set (mixed/unknown elements)`               |     45 |     29 |       13 |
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
| networkx           | `call: builtin type()`                       |      1 |      1 |        0 |
| networkx           | `call: builtin compile()`                    |      1 |      1 |        1 |
| networkx           | `call: builtin getattr()`                    |      1 |      0 |        0 |
| networkx           | `call: cls name`                             |      1 |      0 |        0 |
| nibabel            | `call: chained .method()`                    |    408 |    124 |      112 |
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
| nibabel            | `call: param.method()`                       |    102 |     73 |       62 |
| nibabel            | `subscript: local[...]`                      |     95 |     52 |       45 |
| nibabel            | `attr: chained`                              |     82 |     14 |       10 |
| nibabel            | `list (mixed/unknown elements)`              |     78 |      4 |        4 |
| nibabel            | `attr: param.x`                              |     76 |     47 |       39 |
| nibabel            | `copy: global`                               |     76 |      2 |        2 |
| nibabel            | `call: builtin zip()`                        |     67 |     19 |       19 |
| nibabel            | `subscript: param[...]`                      |     57 |     42 |       30 |
| nibabel            | `copy: param (unannotated)`                  |     57 |     47 |       28 |
| nibabel            | `binop (one side literal)`                   |     56 |     27 |       24 |
| nibabel            | `other constant`                             |     56 |     10 |       10 |
| nibabel            | `ListComp (unknown elements)`                |     55 |     16 |       14 |
| nibabel            | `call: param name`                           |     55 |      4 |        0 |
| nibabel            | `empty list`                                 |     52 |      0 |        0 |
| nibabel            | `empty dict`                                 |     52 |      0 |        0 |
| nibabel            | `call: builtin enumerate()`                  |     46 |     30 |       20 |
| nibabel            | `conditional`                                |     42 |     25 |       19 |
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
| nibabel            | `copy: moddef`                               |      2 |      0 |        0 |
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
| narwhals           | `call: chained .method()`                    |    212 |    168 |      149 |
| narwhals           | `call: imported function`                    |    204 |    128 |       91 |
| narwhals           | `conditional`                                |    133 |    119 |       72 |
| narwhals           | `attr: chained`                              |    131 |    109 |       88 |
| narwhals           | `call: module.func()`                        |    129 |    114 |      108 |
| narwhals           | `call: local.method()`                       |     98 |     88 |       70 |
| narwhals           | `attr: self.x`                               |     89 |     81 |       73 |
| narwhals           | `call: self.method()`                        |     82 |     69 |       59 |
| narwhals           | `call: param.method()`                       |     75 |     47 |       26 |
| narwhals           | `ListComp (unknown elements)`                |     65 |     49 |       37 |
| narwhals           | `tuple (mixed/unknown elements)`             |     59 |     50 |       32 |
| narwhals           | `call: module function (annotated)`          |     55 |     34 |       32 |
| narwhals           | `attr: param.x`                              |     45 |     40 |       28 |
| narwhals           | `binop (unknown operands)`                   |     38 |     31 |       31 |
| narwhals           | `call: imported class`                       |     38 |      7 |        7 |
| narwhals           | `GeneratorExp (unknown elements)`            |     28 |     22 |       22 |
| narwhals           | `attr: local.x`                              |     27 |     23 |       22 |
| narwhals           | `attr: imported.x`                           |     24 |      1 |        1 |
| narwhals           | `call: builtin list()`                       |     19 |     15 |       15 |
| narwhals           | `call: other.method()`                       |     19 |     17 |       10 |
| narwhals           | `copy: param (annotated)`                    |     18 |     18 |       10 |
| narwhals           | `copy: local`                                |     18 |     16 |       12 |
| narwhals           | `subscript: other`                           |     17 |     15 |       13 |
| narwhals           | `call: builtin tuple()`                      |     16 |     16 |       12 |
| narwhals           | `DictComp (unknown elements)`                |     15 |     13 |        4 |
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
| xarray             | `call: chained .method()`                    |  1,016 |    168 |      108 |
| xarray             | `call: module.func()`                        |    902 |     70 |       66 |
| xarray             | `call: imported function`                    |    838 |    174 |      118 |
| xarray             | `binop (unknown operands)`                   |    737 |     93 |       77 |
| xarray             | `call: local.method()`                       |    690 |    101 |       67 |
| xarray             | `call: module function (unannotated)`        |    393 |     67 |       46 |
| xarray             | `call: param.method()`                       |    325 |    153 |      103 |
| xarray             | `call: self.method()`                        |    309 |    105 |       93 |
| xarray             | `subscript: local[...]`                      |    298 |     33 |       25 |
| xarray             | `subscript: other`                           |    250 |     41 |       34 |
| xarray             | `attr: chained`                              |    226 |     41 |       34 |
| xarray             | `ListComp (unknown elements)`                |    203 |     72 |       58 |
| xarray             | `dict (mixed/unknown elements)`              |    202 |     10 |        8 |
| xarray             | `call: imported.attr()`                      |    178 |     51 |       31 |
| xarray             | `call: param name`                           |    170 |      6 |        4 |
| xarray             | `list (mixed/unknown elements)`              |    154 |     20 |       18 |
| xarray             | `conditional`                                |    149 |     56 |       38 |
| xarray             | `copy: local`                                |    147 |     55 |       42 |
| xarray             | `DictComp (unknown elements)`                |    146 |     55 |       41 |
| xarray             | `call: builtin zip()`                        |    144 |     49 |       36 |
| xarray             | `attr: local.x`                              |    131 |     43 |       33 |
| xarray             | `empty dict`                                 |    120 |      0 |        0 |
| xarray             | `copy: param (unannotated)`                  |    116 |     40 |       28 |
| xarray             | `call: local name`                           |    114 |      6 |        3 |
| xarray             | `binop (one side literal)`                   |    108 |      9 |        9 |
| xarray             | `call: imported class`                       |     97 |      5 |        4 |
| xarray             | `attr: self.x`                               |     83 |     40 |       31 |
| xarray             | `call: builtin tuple()`                      |     83 |     44 |       36 |
| xarray             | `attr: param.x`                              |     81 |     33 |       25 |
| xarray             | `call: builtin getattr()`                    |     80 |     31 |       18 |
| xarray             | `empty list`                                 |     80 |      0 |        0 |
| xarray             | `call: other name`                           |     80 |     10 |       10 |
| xarray             | `subscript: param[...]`                      |     76 |     28 |       12 |
| xarray             | `call: builtin dict()`                       |     72 |     13 |        5 |
| xarray             | `call: module function (annotated)`          |     71 |     27 |       17 |
| xarray             | `call: other callee`                         |     65 |      9 |        3 |
| xarray             | `tuple (mixed/unknown elements)`             |     61 |      9 |        7 |
| xarray             | `call: builtin set()`                        |     55 |     20 |       15 |
| xarray             | `compare`                                    |     53 |     19 |       17 |
| xarray             | `other constant`                             |     52 |      1 |        1 |
| xarray             | `copy: param (annotated)`                    |     43 |     26 |       18 |
| xarray             | `call: global.method()`                      |     41 |      1 |        1 |
| xarray             | `call: builtin list()`                       |     40 |     18 |       15 |
| xarray             | `call: builtin enumerate()`                  |     40 |     17 |        9 |
| xarray             | `copy: imported`                             |     39 |      0 |        0 |
| xarray             | `attr: global.x`                             |     36 |      0 |        0 |
| xarray             | `Lambda`                                     |     32 |     20 |       20 |
| xarray             | `None literal`                               |     30 |     15 |       15 |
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
| xarray             | `subscript: other[...]`                      |      8 |      5 |        5 |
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
| litestar           | `call: chained .method()`                    |     78 |     63 |       43 |
| litestar           | `conditional`                                |     62 |     58 |       33 |
| litestar           | `subscript: other`                           |     56 |     50 |       32 |
| litestar           | `call: local.method()`                       |     55 |     42 |       28 |
| litestar           | `call: param.method()`                       |     54 |     36 |       22 |
| litestar           | `call: builtin getattr()`                    |     47 |     43 |       15 |
| litestar           | `attr: self.x`                               |     34 |     32 |       13 |
| litestar           | `attr: chained`                              |     34 |     32 |       20 |
| litestar           | `await: call: self.method()`                 |     33 |     31 |       25 |
| litestar           | `call: self.method()`                        |     33 |     29 |       19 |
| litestar           | `attr: local.x`                              |     28 |     20 |       13 |
| litestar           | `attr: param.x`                              |     27 |     18 |        5 |
| litestar           | `copy: local`                                |     25 |     18 |       14 |
| litestar           | `boolop (or)`                                |     24 |     22 |       17 |
| litestar           | `call: module function (annotated)`          |     23 |     20 |        4 |
| litestar           | `copy: param (annotated)`                    |     21 |     17 |       11 |
| litestar           | `ListComp (unknown elements)`                |     21 |     17 |       13 |
| litestar           | `subscript: imported[...]`                   |     19 |      0 |        0 |
| litestar           | `dict (mixed/unknown elements)`              |     18 |     10 |        8 |
| litestar           | `DictComp (unknown elements)`                |     16 |     14 |       12 |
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
| litestar           | `call: cls.method()`                         |     10 |      9 |        4 |
| litestar           | `await: call: param.method()`                |      9 |      9 |        3 |
| litestar           | `call: builtin set()`                        |      9 |      4 |        4 |
| litestar           | `call: imported class`                       |      9 |      8 |        8 |
| litestar           | `copy: modclass`                             |      7 |      0 |        0 |
| litestar           | `SetComp (unknown elements)`                 |      6 |      2 |        2 |
| litestar           | `binop (unknown operands)`                   |      6 |      5 |        5 |
| litestar           | `call: builtin tuple()`                      |      6 |      6 |        0 |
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
| optuna             | `call: chained .method()`                    |    209 |    156 |      119 |
| optuna             | `call: module.func()`                        |    160 |    132 |      122 |
| optuna             | `call: imported.attr()`                      |    108 |     41 |       41 |
| optuna             | `binop (unknown operands)`                   |     87 |     76 |       74 |
| optuna             | `call: imported function`                    |     79 |      5 |        2 |
| optuna             | `empty list`                                 |     71 |      0 |        0 |
| optuna             | `attr: param.x`                              |     65 |     59 |       51 |
| optuna             | `call: local.method()`                       |     62 |     36 |       29 |
| optuna             | `subscript: other`                           |     54 |     43 |       36 |
| optuna             | `call: module function (annotated)`          |     36 |     31 |       29 |
| optuna             | `subscript: param[...]`                      |     35 |     35 |       33 |
| optuna             | `call: builtin zip()`                        |     35 |     24 |       18 |
| optuna             | `call: imported class`                       |     35 |      0 |        0 |
| optuna             | `call: param.method()`                       |     33 |     16 |       12 |
| optuna             | `subscript: local[...]`                      |     32 |     28 |       25 |
| optuna             | `ListComp (unknown elements)`                |     31 |     23 |       21 |
| optuna             | `attr: chained`                              |     29 |     17 |       12 |
| optuna             | `binop (one side literal)`                   |     28 |     26 |       26 |
| optuna             | `conditional`                                |     28 |     21 |       13 |
| optuna             | `None literal`                               |     28 |      5 |        5 |
| optuna             | `attr: local.x`                              |     28 |     16 |       13 |
| optuna             | `tuple (mixed/unknown elements)`             |     24 |     15 |       12 |
| optuna             | `compare`                                    |     23 |     22 |       22 |
| optuna             | `empty dict`                                 |     21 |      0 |        0 |
| optuna             | `call: global.method()`                      |     20 |      0 |        0 |
| optuna             | `copy: local`                                |     18 |      5 |        5 |
| optuna             | `call: builtin enumerate()`                  |     15 |      8 |        7 |
| optuna             | `call: other name`                           |     13 |      8 |        8 |
| optuna             | `other constant`                             |     12 |      4 |        4 |
| optuna             | `DictComp (unknown elements)`                |     11 |      7 |        0 |
| optuna             | `list (mixed/unknown elements)`              |     10 |      5 |        5 |
| optuna             | `copy: param (annotated)`                    |     10 |      5 |        3 |
| optuna             | `unaryop USub`                               |      9 |      9 |        8 |
| optuna             | `call: self.method()`                        |      9 |      7 |        4 |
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
| optuna             | `subscript: other[...]`                      |      2 |      1 |        1 |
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
| dask               | `call: module.func()`                        |  3,787 |    126 |      116 |
| dask               | `call: imported function`                    |  1,736 |    332 |      246 |
| dask               | `call: chained .method()`                    |  1,372 |    177 |      146 |
| dask               | `call: local.method()`                       |  1,363 |    161 |      101 |
| dask               | `call: global.method()`                      |    692 |     11 |        9 |
| dask               | `call: module function (unannotated)`        |    489 |    213 |      149 |
| dask               | `call: param.method()`                       |    470 |    210 |      140 |
| dask               | `dict (mixed/unknown elements)`              |    445 |     55 |       44 |
| dask               | `binop (unknown operands)`                   |    407 |    215 |      171 |
| dask               | `copy: param (unannotated)`                  |    390 |    156 |      101 |
| dask               | `list (mixed/unknown elements)`              |    359 |     58 |       32 |
| dask               | `ListComp (unknown elements)`                |    346 |    190 |      137 |
| dask               | `subscript: other`                           |    331 |     87 |       66 |
| dask               | `empty list`                                 |    296 |      0 |        0 |
| dask               | `tuple (mixed/unknown elements)`             |    266 |     83 |       73 |
| dask               | `subscript: local[...]`                      |    247 |     98 |       71 |
| dask               | `call: builtin zip()`                        |    234 |    119 |       92 |
| dask               | `copy: local`                                |    232 |    106 |       77 |
| dask               | `call: builtin list()`                       |    211 |    108 |       82 |
| dask               | `binop (one side literal)`                   |    195 |     27 |       27 |
| dask               | `empty dict`                                 |    192 |      0 |        0 |
| dask               | `subscript: param[...]`                      |    180 |    112 |       90 |
| dask               | `attr: chained`                              |    177 |     75 |       54 |
| dask               | `DictComp (unknown elements)`                |    168 |     88 |       66 |
| dask               | `call: module class`                         |    168 |      6 |        5 |
| dask               | `attr: self.x`                               |    164 |    128 |       60 |
| dask               | `call: other callee`                         |    152 |     22 |       14 |
| dask               | `conditional`                                |    148 |     80 |       45 |
| dask               | `call: builtin getattr()`                    |    146 |     33 |       19 |
| dask               | `call: local name`                           |    143 |     34 |       18 |
| dask               | `attr: local.x`                              |    141 |     67 |       52 |
| dask               | `call: builtin enumerate()`                  |    135 |     91 |       67 |
| dask               | `call: param name`                           |    131 |     25 |       10 |
| dask               | `call: self.method()`                        |    129 |    111 |       61 |
| dask               | `attr: imported.x`                           |    112 |      1 |        1 |
| dask               | `other constant`                             |    100 |     26 |       26 |
| dask               | `attr: param.x`                              |     97 |     66 |       47 |
| dask               | `call: builtin tuple()`                      |     95 |     57 |       43 |
| dask               | `call: builtin set()`                        |     82 |     21 |       15 |
| dask               | `call: builtin staticmethod()`               |     79 |      0 |        0 |
| dask               | `call: builtin dict()`                       |     72 |     19 |        9 |
| dask               | `call: imported.attr()`                      |     70 |     33 |       22 |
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
| dask               | `call: builtin type()`                       |     19 |     12 |        2 |
| dask               | `call: builtin divmod()`                     |     18 |     14 |       14 |
| dask               | `await: call: param.method()`                |     17 |      0 |        0 |
| dask               | `call: builtin sum()`                        |     16 |      5 |        5 |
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
| mypy               | `call: imported function`                    |    391 |    279 |       98 |
| mypy               | `call: chained .method()`                    |    302 |    201 |      134 |
| mypy               | `attr: chained`                              |    249 |    167 |      131 |
| mypy               | `copy: local`                                |    232 |    151 |       97 |
| mypy               | `empty list`                                 |    223 |      0 |        0 |
| mypy               | `attr: local.x`                              |    222 |    133 |       94 |
| mypy               | `attr: param.x`                              |    207 |    176 |       96 |
| mypy               | `subscript: other`                           |    194 |    121 |       75 |
| mypy               | `call: local.method()`                       |    167 |    110 |       78 |
| mypy               | `call: self.method()`                        |    134 |     96 |       56 |
| mypy               | `call: param.method()`                       |     96 |     78 |       46 |
| mypy               | `None literal`                               |     91 |     66 |       66 |
| mypy               | `conditional`                                |     89 |     60 |       35 |
| mypy               | `ListComp (unknown elements)`                |     84 |     51 |       35 |
| mypy               | `binop (unknown operands)`                   |     75 |     31 |       24 |
| mypy               | `call: module.func()`                        |     73 |     28 |       18 |
| mypy               | `call: builtin zip()`                        |     70 |     50 |       22 |
| mypy               | `call: module function (annotated)`          |     69 |     44 |       19 |
| mypy               | `attr: self.x`                               |     62 |     53 |       37 |
| mypy               | `copy: param (annotated)`                    |     61 |     52 |       37 |
| mypy               | `subscript: local[...]`                      |     59 |     42 |       27 |
| mypy               | `subscript: param[...]`                      |     56 |     34 |       27 |
| mypy               | `call: builtin enumerate()`                  |     49 |     45 |       21 |
| mypy               | `tuple (mixed/unknown elements)`             |     48 |     31 |       24 |
| mypy               | `boolop (or)`                                |     47 |     33 |       28 |
| mypy               | `other constant`                             |     42 |     11 |       11 |
| mypy               | `call: builtin set()`                        |     40 |      8 |        7 |
| mypy               | `boolop (and)`                               |     33 |     28 |       26 |
| mypy               | `call: builtin sorted()`                     |     32 |     11 |       11 |
| mypy               | `list (mixed/unknown elements)`              |     32 |     12 |        8 |
| mypy               | `call: imported.attr()`                      |     27 |     19 |       13 |
| mypy               | `empty dict`                                 |     27 |      0 |        0 |
| mypy               | `SetComp (unknown elements)`                 |     26 |     15 |       14 |
| mypy               | `DictComp (unknown elements)`                |     22 |     13 |        9 |
| mypy               | `call: builtin getattr()`                    |     21 |     15 |        8 |
| mypy               | `call: builtin list()`                       |     20 |      9 |        7 |
| mypy               | `binop (one side literal)`                   |     17 |      5 |        5 |
| mypy               | `call: global.method()`                      |     17 |      1 |        1 |
| mypy               | `attr: imported.x`                           |     15 |      7 |        7 |
| mypy               | `copy: imported`                             |     15 |      5 |        5 |
| mypy               | `call: other name`                           |     13 |      9 |        8 |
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
| django             | fix-certain                                       | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | fix-likely                                        | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | fix-unsafe                                        | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | infer-basedpyright                                | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | infer-pyrefly                                     | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | infer-trace                                       | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | infer-ty                                          | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
| django             | infer-union                                       | True             | 5 expected failures, 1 failures, 17,595 ran, 1,149 skipped            |            0 |    0 |     0 |              |                 |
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
| urllib3            | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| urllib3            | infer-union                                       | True             | 2,418 passed, 288 skipped, 4 xfailed                                  |            0 |    0 |     0 |            0 |               0 |
| sqlmodel           | released (from mega-12-19-2026-1958)              |                  | 268 passed                                                            |              |      |       |              |                 |
| sqlmodel           | fix-certain                                       | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-likely                                        | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-basedpyright                                | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-pyrefly                                     | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-trace                                       | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
| sqlmodel           | infer-ty                                          | True             | 1 failed, 267 passed                                                  |            0 |    0 |     1 |            0 |               0 |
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
| healthchecks       | released (from mega-12-21-2026-1347)              |                  | 1,796 ran                                                             |              |      |       |              |                 |
| healthchecks       | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
| healthchecks       | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |              |                 |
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
| altair             | fix-certain                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-likely                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | fix-unsafe                                        | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-basedpyright                                | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-pyrefly                                     | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-trace                                       | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-ty                                          | True             | as infer-union's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| altair             | infer-union                                       | True             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             |            0 |    0 |     0 |            0 |               0 |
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
| zarr               | released                                          |                  | 8,422 passed, 1,205 skipped, 4 xfailed                                |              |      |       |              |                 |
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
| litestar           | released                                          |                  | 6 failed, 5,645 passed, 256 skipped, 13 xfailed, 30 xpassed           |              |      |       |              |                 |
| litestar           | fix-certain                                       | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-likely                                        | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | fix-unsafe                                        | True             | as infer-trace's (implied)                                            |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-basedpyright                                | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-pyrefly                                     | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-trace                                       | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-ty                                          | True             | 5 failed, 5,646 passed, 256 skipped, 13 xfailed, 30 xpassed           |            0 |    0 |     0 |            0 |               0 |
| litestar           | infer-union                                       | False            | 6 failed, 5,645 passed, 256 skipped, 13 xfailed, 30 xpassed           |            1 |    0 |     0 |            0 |               0 |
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
| sqlalchemy         | infer-basedpyright |      4 |   4 |    0 |    209 files changed, 4085 insertions(+), 3399 deletions(-) |
| sqlalchemy         | infer-pyrefly      |      4 |   4 |    0 |    211 files changed, 4440 insertions(+), 3531 deletions(-) |
| sqlalchemy         | infer-trace        |      7 |   7 |    0 |    208 files changed, 3706 insertions(+), 3003 deletions(-) |
| sqlalchemy         | infer-ty           |      3 |   3 |    0 |    208 files changed, 4188 insertions(+), 3396 deletions(-) |
| sqlalchemy         | infer-union        |     11 |  11 |    0 |    213 files changed, 4817 insertions(+), 3821 deletions(-) |
| pydantic           | released           |      0 |     |      |                                                             |
| pydantic           | fix-certain        |      0 |   0 |    0 |     79 files changed, 1700 insertions(+), 1286 deletions(-) |
| pydantic           | fix-likely         |      0 |   0 |    0 |     79 files changed, 1700 insertions(+), 1286 deletions(-) |
| pydantic           | fix-unsafe         |      0 |   0 |    0 |     79 files changed, 1700 insertions(+), 1286 deletions(-) |
| pydantic           | infer-basedpyright |      0 |   0 |    0 |     79 files changed, 1928 insertions(+), 1496 deletions(-) |
| pydantic           | infer-pyrefly      |      0 |   0 |    0 |     79 files changed, 2018 insertions(+), 1458 deletions(-) |
| pydantic           | infer-trace        |      0 |   0 |    0 |     79 files changed, 1700 insertions(+), 1286 deletions(-) |
| pydantic           | infer-ty           |      0 |   0 |    0 |     79 files changed, 1868 insertions(+), 1437 deletions(-) |
| pydantic           | infer-union        |      0 |   0 |    0 |     79 files changed, 2025 insertions(+), 1521 deletions(-) |
| pandas             | released           |    259 |     |      |                                                             |
| pandas             | fix-certain        |    261 |   3 |    1 | 1082 files changed, 19951 insertions(+), 16452 deletions(-) |
| pandas             | fix-likely         |    263 |   5 |    1 | 1204 files changed, 48310 insertions(+), 43840 deletions(-) |
| pandas             | fix-unsafe         |    268 |  10 |    1 | 1214 files changed, 51241 insertions(+), 46552 deletions(-) |
| pandas             | infer-basedpyright |    288 |  30 |    1 | 1220 files changed, 53298 insertions(+), 48388 deletions(-) |
| pandas             | infer-pyrefly      |    289 |  31 |    1 | 1223 files changed, 54279 insertions(+), 49010 deletions(-) |
| pandas             | infer-trace        |    268 |  10 |    1 | 1218 files changed, 52537 insertions(+), 47764 deletions(-) |
| pandas             | infer-ty           |    272 |  14 |    1 | 1222 files changed, 53276 insertions(+), 48298 deletions(-) |
| pandas             | infer-union        |    305 |  47 |    1 | 1228 files changed, 56021 insertions(+), 50594 deletions(-) |
| structlog          | released           |      8 |     |      |                                                             |
| structlog          | fix-certain        |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | fix-likely         |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | fix-unsafe         |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-basedpyright |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-pyrefly      |      8 |   0 |    0 |       16 files changed, 161 insertions(+), 118 deletions(-) |
| structlog          | infer-trace        |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-ty           |      8 |   0 |    0 |       16 files changed, 165 insertions(+), 129 deletions(-) |
| structlog          | infer-union        |      8 |   0 |    0 |       16 files changed, 174 insertions(+), 130 deletions(-) |
| click              | released           |      0 |     |      |                                                             |
| click              | fix-certain        |      0 |   0 |    0 |       15 files changed, 469 insertions(+), 366 deletions(-) |
| click              | fix-likely         |      0 |   0 |    0 |       15 files changed, 469 insertions(+), 366 deletions(-) |
| click              | fix-unsafe         |      0 |   0 |    0 |       15 files changed, 469 insertions(+), 366 deletions(-) |
| click              | infer-basedpyright |      0 |   0 |    0 |       15 files changed, 441 insertions(+), 347 deletions(-) |
| click              | infer-pyrefly      |      0 |   0 |    0 |       15 files changed, 469 insertions(+), 366 deletions(-) |
| click              | infer-trace        |      0 |   0 |    0 |       15 files changed, 469 insertions(+), 366 deletions(-) |
| click              | infer-ty           |      0 |   0 |    0 |       15 files changed, 461 insertions(+), 360 deletions(-) |
| click              | infer-union        |      0 |   0 |    0 |       15 files changed, 471 insertions(+), 367 deletions(-) |
| hypercorn          | released           |     12 |     |      |                                                             |
| hypercorn          | fix-certain        |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | fix-likely         |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | fix-unsafe         |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-basedpyright |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-pyrefly      |     12 |   0 |    0 |       26 files changed, 269 insertions(+), 174 deletions(-) |
| hypercorn          | infer-trace        |     12 |   0 |    0 |       25 files changed, 245 insertions(+), 172 deletions(-) |
| hypercorn          | infer-ty           |     12 |   0 |    0 |       26 files changed, 269 insertions(+), 174 deletions(-) |
| hypercorn          | infer-union        |     12 |   0 |    0 |       26 files changed, 274 insertions(+), 178 deletions(-) |
| starlette          | released           |      0 |     |      |                                                             |
| starlette          | fix-certain        |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | fix-likely         |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | fix-unsafe         |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-basedpyright |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-pyrefly      |      0 |   0 |    0 |       33 files changed, 540 insertions(+), 417 deletions(-) |
| starlette          | infer-trace        |      0 |   0 |    0 |       33 files changed, 557 insertions(+), 437 deletions(-) |
| starlette          | infer-ty           |      0 |   0 |    0 |       33 files changed, 533 insertions(+), 414 deletions(-) |
| starlette          | infer-union        |      0 |   0 |    0 |       33 files changed, 574 insertions(+), 442 deletions(-) |
| werkzeug           | released           |      0 |     |      |                                                             |
| werkzeug           | fix-certain        |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | fix-likely         |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | fix-unsafe         |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | infer-basedpyright |      0 |   0 |    0 |       45 files changed, 823 insertions(+), 574 deletions(-) |
| werkzeug           | infer-pyrefly      |      0 |   0 |    0 |       45 files changed, 907 insertions(+), 594 deletions(-) |
| werkzeug           | infer-trace        |      0 |   0 |    0 |       43 files changed, 703 insertions(+), 477 deletions(-) |
| werkzeug           | infer-ty           |      0 |   0 |    0 |       45 files changed, 850 insertions(+), 581 deletions(-) |
| werkzeug           | infer-union        |      0 |   0 |    0 |       45 files changed, 915 insertions(+), 603 deletions(-) |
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
| mcp                | fix-certain        |      0 |   0 |    0 |       80 files changed, 808 insertions(+), 540 deletions(-) |
| mcp                | fix-likely         |      0 |   0 |    0 |       80 files changed, 979 insertions(+), 697 deletions(-) |
| mcp                | fix-unsafe         |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-basedpyright |      1 |   1 |    0 |      84 files changed, 1290 insertions(+), 965 deletions(-) |
| mcp                | infer-pyrefly      |      1 |   1 |    0 |      84 files changed, 1347 insertions(+), 964 deletions(-) |
| mcp                | infer-trace        |      1 |   1 |    0 |      81 files changed, 1071 insertions(+), 768 deletions(-) |
| mcp                | infer-ty           |      1 |   1 |    0 |      84 files changed, 1308 insertions(+), 936 deletions(-) |
| mcp                | infer-union        |      1 |   1 |    0 |      85 files changed, 1366 insertions(+), 979 deletions(-) |
| requests           | released           |      0 |     |      |                                                             |
| requests           | fix-certain        |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | fix-likely         |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | fix-unsafe         |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | infer-basedpyright |     17 |  17 |    0 |       13 files changed, 232 insertions(+), 176 deletions(-) |
| requests           | infer-pyrefly      |     10 |  10 |    0 |       13 files changed, 252 insertions(+), 173 deletions(-) |
| requests           | infer-trace        |      0 |   0 |    0 |        13 files changed, 118 insertions(+), 76 deletions(-) |
| requests           | infer-ty           |     10 |  10 |    0 |       13 files changed, 234 insertions(+), 161 deletions(-) |
| requests           | infer-union        |     17 |  17 |    0 |       13 files changed, 257 insertions(+), 178 deletions(-) |
| rich               | released           |      0 |     |      |                                                             |
| rich               | fix-certain        |      2 |   2 |    0 |      62 files changed, 1077 insertions(+), 680 deletions(-) |
| rich               | fix-likely         |      4 |   4 |    0 |      92 files changed, 1390 insertions(+), 980 deletions(-) |
| rich               | fix-unsafe         |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-basedpyright |      6 |   6 |    0 |     93 files changed, 1869 insertions(+), 1386 deletions(-) |
| rich               | infer-pyrefly      |      7 |   7 |    0 |     93 files changed, 1916 insertions(+), 1307 deletions(-) |
| rich               | infer-trace        |      5 |   5 |    0 |     93 files changed, 1540 insertions(+), 1090 deletions(-) |
| rich               | infer-ty           |      7 |   7 |    0 |     93 files changed, 1826 insertions(+), 1280 deletions(-) |
| rich               | infer-union        |     10 |  10 |    0 |     93 files changed, 2016 insertions(+), 1398 deletions(-) |
| urllib3            | released           |      6 |     |      |                                                             |
| urllib3            | fix-certain        |      6 |   0 |    0 |       28 files changed, 266 insertions(+), 226 deletions(-) |
| urllib3            | fix-likely         |      6 |   0 |    0 |       28 files changed, 312 insertions(+), 254 deletions(-) |
| urllib3            | fix-unsafe         |      7 |   1 |    0 |       28 files changed, 349 insertions(+), 283 deletions(-) |
| urllib3            | infer-basedpyright |      8 |   2 |    0 |       29 files changed, 426 insertions(+), 347 deletions(-) |
| urllib3            | infer-pyrefly      |     15 |   9 |    0 |       29 files changed, 449 insertions(+), 350 deletions(-) |
| urllib3            | infer-trace        |      7 |   1 |    0 |       28 files changed, 349 insertions(+), 283 deletions(-) |
| urllib3            | infer-ty           |      8 |   2 |    0 |       29 files changed, 432 insertions(+), 345 deletions(-) |
| urllib3            | infer-union        |      9 |   3 |    0 |       29 files changed, 458 insertions(+), 358 deletions(-) |
| marshmallow        | released           |      0 |     |      |                                                             |
| marshmallow        | fix-certain        |      0 |   0 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | fix-likely         |      0 |   0 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | fix-unsafe         |      0 |   0 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | infer-basedpyright |      2 |   2 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | infer-pyrefly      |      0 |   0 |    0 |        9 files changed, 126 insertions(+), 105 deletions(-) |
| marshmallow        | infer-trace        |      0 |   0 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | infer-ty           |      0 |   0 |    0 |         9 files changed, 119 insertions(+), 99 deletions(-) |
| marshmallow        | infer-union        |      2 |   2 |    0 |        9 files changed, 127 insertions(+), 106 deletions(-) |
| strawberry-graphql | released           |     10 |     |      |                                                             |
| strawberry-graphql | fix-certain        |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | fix-likely         |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | fix-unsafe         |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | infer-basedpyright |     12 |   2 |    0 |     156 files changed, 1167 insertions(+), 880 deletions(-) |
| strawberry-graphql | infer-pyrefly      |     12 |   2 |    0 |     155 files changed, 1169 insertions(+), 875 deletions(-) |
| strawberry-graphql | infer-trace        |     10 |   0 |    0 |     153 files changed, 1009 insertions(+), 748 deletions(-) |
| strawberry-graphql | infer-ty           |     10 |   0 |    0 |     156 files changed, 1170 insertions(+), 878 deletions(-) |
| strawberry-graphql | infer-union        |     13 |   3 |    0 |     156 files changed, 1212 insertions(+), 905 deletions(-) |
| streamlink         | released           |      0 |     |      |                                                             |
| streamlink         | fix-certain        |     12 |  12 |    0 |     180 files changed, 1399 insertions(+), 742 deletions(-) |
| streamlink         | fix-likely         |     15 |  15 |    0 |     183 files changed, 1553 insertions(+), 870 deletions(-) |
| streamlink         | fix-unsafe         |     24 |  24 |    0 |    185 files changed, 2021 insertions(+), 1307 deletions(-) |
| streamlink         | infer-basedpyright |     25 |  25 |    0 |    197 files changed, 2327 insertions(+), 1585 deletions(-) |
| streamlink         | infer-pyrefly      |     24 |  24 |    0 |    187 files changed, 2294 insertions(+), 1460 deletions(-) |
| streamlink         | infer-trace        |     24 |  24 |    0 |    185 files changed, 2030 insertions(+), 1313 deletions(-) |
| streamlink         | infer-ty           |     24 |  24 |    0 |    186 files changed, 2246 insertions(+), 1436 deletions(-) |
| streamlink         | infer-union        |     25 |  25 |    0 |    197 files changed, 2474 insertions(+), 1611 deletions(-) |
| sphinx             | released           |      3 |     |      |                                                             |
| sphinx             | fix-certain        |      4 |   1 |    0 |    196 files changed, 3530 insertions(+), 2395 deletions(-) |
| sphinx             | fix-likely         |      4 |   1 |    0 |    198 files changed, 4117 insertions(+), 2880 deletions(-) |
| sphinx             | fix-unsafe         |      4 |   1 |    0 |    213 files changed, 4499 insertions(+), 3182 deletions(-) |
| sphinx             | infer-basedpyright |      4 |   1 |    0 |    216 files changed, 5236 insertions(+), 3846 deletions(-) |
| sphinx             | infer-pyrefly      |      5 |   2 |    0 |    217 files changed, 5467 insertions(+), 3902 deletions(-) |
| sphinx             | infer-trace        |      4 |   1 |    0 |    213 files changed, 4499 insertions(+), 3182 deletions(-) |
| sphinx             | infer-ty           |      4 |   1 |    0 |    217 files changed, 5347 insertions(+), 3866 deletions(-) |
| sphinx             | infer-union        |      4 |   1 |    0 |    217 files changed, 5516 insertions(+), 3946 deletions(-) |
| trio               | released           |      1 |     |      |                                                             |
| trio               | fix-certain        |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | fix-likely         |      1 |   0 |    0 |    108 files changed, 1518 insertions(+), 1001 deletions(-) |
| trio               | fix-unsafe         |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | infer-basedpyright |      1 |   0 |    0 |    115 files changed, 1877 insertions(+), 1300 deletions(-) |
| trio               | infer-pyrefly      |      1 |   0 |    0 |    115 files changed, 2114 insertions(+), 1345 deletions(-) |
| trio               | infer-trace        |      1 |   0 |    0 |    108 files changed, 1586 insertions(+), 1051 deletions(-) |
| trio               | infer-ty           |      1 |   0 |    0 |    115 files changed, 2003 insertions(+), 1281 deletions(-) |
| trio               | infer-union        |      1 |   0 |    0 |    116 files changed, 2147 insertions(+), 1373 deletions(-) |
| langchain-core     | released           |      0 |     |      |                                                             |
| langchain-core     | fix-certain        |      1 |   1 |    0 |    147 files changed, 1790 insertions(+), 1338 deletions(-) |
| langchain-core     | fix-likely         |      1 |   1 |    0 |    150 files changed, 1992 insertions(+), 1512 deletions(-) |
| langchain-core     | fix-unsafe         |      1 |   1 |    0 |    150 files changed, 2115 insertions(+), 1601 deletions(-) |
| langchain-core     | infer-basedpyright |      2 |   2 |    0 |    152 files changed, 2371 insertions(+), 1824 deletions(-) |
| langchain-core     | infer-pyrefly      |      7 |   7 |    0 |    152 files changed, 2474 insertions(+), 1846 deletions(-) |
| langchain-core     | infer-trace        |      1 |   1 |    0 |    150 files changed, 2115 insertions(+), 1601 deletions(-) |
| langchain-core     | infer-ty           |      1 |   1 |    0 |    151 files changed, 2383 insertions(+), 1806 deletions(-) |
| langchain-core     | infer-union        |      7 |   7 |    0 |    152 files changed, 2515 insertions(+), 1874 deletions(-) |
| healthchecks       | released           |      1 |     |      |                                                             |
| healthchecks       | fix-certain        |      2 |   1 |    0 |    251 files changed, 1865 insertions(+), 1370 deletions(-) |
| healthchecks       | fix-likely         |      4 |   3 |    0 |    274 files changed, 2406 insertions(+), 1883 deletions(-) |
| healthchecks       | fix-unsafe         |      7 |   6 |    0 |    512 files changed, 4437 insertions(+), 3507 deletions(-) |
| healthchecks       | infer-basedpyright |     10 |   9 |    0 |    514 files changed, 4739 insertions(+), 3725 deletions(-) |
| healthchecks       | infer-pyrefly      |     10 |   9 |    0 |    515 files changed, 4797 insertions(+), 3754 deletions(-) |
| healthchecks       | infer-trace        |      7 |   6 |    0 |    512 files changed, 4437 insertions(+), 3507 deletions(-) |
| healthchecks       | infer-ty           |      8 |   7 |    0 |    514 files changed, 4797 insertions(+), 3745 deletions(-) |
| healthchecks       | infer-union        |     10 |   9 |    0 |    515 files changed, 4860 insertions(+), 3787 deletions(-) |
| mealie             | released           |      0 |     |      |                                                             |
| mealie             | fix-certain        |      0 |   0 |    0 |    277 files changed, 2208 insertions(+), 1288 deletions(-) |
| mealie             | fix-likely         |      8 |   8 |    0 |    313 files changed, 2816 insertions(+), 1793 deletions(-) |
| mealie             | fix-unsafe         |      9 |   9 |    0 |    317 files changed, 3040 insertions(+), 1945 deletions(-) |
| mealie             | infer-basedpyright |     16 |  16 |    0 |    326 files changed, 3731 insertions(+), 2417 deletions(-) |
| mealie             | infer-pyrefly      |     17 |  17 |    0 |    325 files changed, 3856 insertions(+), 2452 deletions(-) |
| mealie             | infer-trace        |      9 |   9 |    0 |    319 files changed, 3048 insertions(+), 1948 deletions(-) |
| mealie             | infer-ty           |     10 |  10 |    0 |    325 files changed, 3646 insertions(+), 2343 deletions(-) |
| mealie             | infer-union        |     17 |  17 |    0 |    327 files changed, 3905 insertions(+), 2485 deletions(-) |
| beets              | released           |      0 |     |      |                                                             |
| beets              | fix-certain        |      0 |   0 |    0 |       59 files changed, 843 insertions(+), 534 deletions(-) |
| beets              | fix-likely         |      7 |   7 |    0 |       60 files changed, 992 insertions(+), 654 deletions(-) |
| beets              | fix-unsafe         |     14 |  14 |    0 |      60 files changed, 1100 insertions(+), 735 deletions(-) |
| beets              | infer-basedpyright |      8 |   8 |    0 |      60 files changed, 1318 insertions(+), 920 deletions(-) |
| beets              | infer-pyrefly      |      4 |   4 |    0 |      61 files changed, 1374 insertions(+), 930 deletions(-) |
| beets              | infer-trace        |     14 |  14 |    0 |      60 files changed, 1101 insertions(+), 736 deletions(-) |
| beets              | infer-ty           |      8 |   8 |    0 |      60 files changed, 1341 insertions(+), 925 deletions(-) |
| beets              | infer-union        |      4 |   4 |    0 |      61 files changed, 1408 insertions(+), 959 deletions(-) |
| pint               | released           |    659 |     |      |                                                             |
| pint               | fix-certain        |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-likely         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | fix-unsafe         |    659 |   0 |    0 |      78 files changed, 1025 insertions(+), 759 deletions(-) |
| pint               | infer-basedpyright |    661 |   2 |    0 |      81 files changed, 1323 insertions(+), 982 deletions(-) |
| pint               | infer-pyrefly      |    660 |   1 |    0 |     81 files changed, 1467 insertions(+), 1041 deletions(-) |
| pint               | infer-trace        |    662 |   3 |    0 |      78 files changed, 1038 insertions(+), 764 deletions(-) |
| pint               | infer-ty           |    660 |   2 |    1 |      79 files changed, 1202 insertions(+), 897 deletions(-) |
| pint               | infer-union        |    664 |   6 |    1 |     81 files changed, 1532 insertions(+), 1075 deletions(-) |
| altair             | released           |      1 |     |      |                                                             |
| altair             | fix-certain        |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | fix-likely         |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | fix-unsafe         |      1 |   0 |    0 |       40 files changed, 479 insertions(+), 381 deletions(-) |
| altair             | infer-basedpyright |      5 |   4 |    0 |       40 files changed, 578 insertions(+), 454 deletions(-) |
| altair             | infer-pyrefly      |      4 |   3 |    0 |       40 files changed, 598 insertions(+), 458 deletions(-) |
| altair             | infer-trace        |      2 |   1 |    0 |       40 files changed, 489 insertions(+), 388 deletions(-) |
| altair             | infer-ty           |      4 |   3 |    0 |       40 files changed, 561 insertions(+), 440 deletions(-) |
| altair             | infer-union        |      6 |   5 |    0 |       40 files changed, 619 insertions(+), 474 deletions(-) |
| seaborn            | released           |     39 |     |      |                                                             |
| seaborn            | fix-certain        |     39 |   0 |    0 |       46 files changed, 869 insertions(+), 658 deletions(-) |
| seaborn            | fix-likely         |     39 |   0 |    0 |       46 files changed, 869 insertions(+), 658 deletions(-) |
| seaborn            | fix-unsafe         |     39 |   0 |    0 |      47 files changed, 1086 insertions(+), 836 deletions(-) |
| seaborn            | infer-basedpyright |     39 |   0 |    0 |      48 files changed, 1190 insertions(+), 935 deletions(-) |
| seaborn            | infer-pyrefly      |     39 |   0 |    0 |      48 files changed, 1207 insertions(+), 928 deletions(-) |
| seaborn            | infer-trace        |     39 |   0 |    0 |      47 files changed, 1086 insertions(+), 836 deletions(-) |
| seaborn            | infer-ty           |     39 |   0 |    0 |      47 files changed, 1106 insertions(+), 867 deletions(-) |
| seaborn            | infer-union        |     39 |   0 |    0 |     48 files changed, 1360 insertions(+), 1047 deletions(-) |
| websockets         | released           |      0 |     |      |                                                             |
| websockets         | fix-certain        |      0 |   0 |    0 |       39 files changed, 380 insertions(+), 250 deletions(-) |
| websockets         | fix-likely         |      1 |   1 |    0 |       39 files changed, 482 insertions(+), 325 deletions(-) |
| websockets         | fix-unsafe         |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-basedpyright |      4 |   4 |    0 |       40 files changed, 639 insertions(+), 466 deletions(-) |
| websockets         | infer-pyrefly      |      1 |   1 |    0 |       40 files changed, 639 insertions(+), 458 deletions(-) |
| websockets         | infer-trace        |      1 |   1 |    0 |       39 files changed, 528 insertions(+), 360 deletions(-) |
| websockets         | infer-ty           |      1 |   1 |    0 |       40 files changed, 649 insertions(+), 463 deletions(-) |
| websockets         | infer-union        |      2 |   2 |    0 |       40 files changed, 668 insertions(+), 481 deletions(-) |
| networkx           | released           |      0 |     |      |                                                             |
| networkx           | fix-certain        |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | fix-likely         |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | fix-unsafe         |      0 |   0 |    0 |    460 files changed, 6761 insertions(+), 5736 deletions(-) |
| networkx           | infer-basedpyright |      0 |   0 |    0 |    476 files changed, 8076 insertions(+), 6689 deletions(-) |
| networkx           | infer-pyrefly      |      0 |   0 |    0 |    472 files changed, 7583 insertions(+), 6286 deletions(-) |
| networkx           | infer-trace        |      0 |   0 |    0 |    476 files changed, 7295 insertions(+), 6024 deletions(-) |
| networkx           | infer-ty           |      0 |   0 |    0 |    466 files changed, 7281 insertions(+), 6110 deletions(-) |
| networkx           | infer-union        |      0 |   0 |    0 |    488 files changed, 9044 insertions(+), 7201 deletions(-) |
| nibabel            | released           |     12 |     |      |                                                             |
| nibabel            | fix-certain        |     12 |   0 |    0 |    184 files changed, 2097 insertions(+), 1396 deletions(-) |
| nibabel            | fix-likely         |     13 |   1 |    0 |    196 files changed, 3000 insertions(+), 2205 deletions(-) |
| nibabel            | fix-unsafe         |     13 |   1 |    0 |    200 files changed, 3664 insertions(+), 2802 deletions(-) |
| nibabel            | infer-basedpyright |     14 |   2 |    0 |    203 files changed, 4298 insertions(+), 3313 deletions(-) |
| nibabel            | infer-pyrefly      |     16 |   4 |    0 |    204 files changed, 4831 insertions(+), 3638 deletions(-) |
| nibabel            | infer-trace        |     13 |   1 |    0 |    200 files changed, 3760 insertions(+), 2868 deletions(-) |
| nibabel            | infer-ty           |     14 |   2 |    0 |    201 files changed, 4258 insertions(+), 3268 deletions(-) |
| nibabel            | infer-union        |     16 |   4 |    0 |    205 files changed, 5084 insertions(+), 3834 deletions(-) |
| narwhals           | released           |     19 |     |      |                                                             |
| narwhals           | fix-certain        |     20 |   1 |    0 |     100 files changed, 1159 insertions(+), 946 deletions(-) |
| narwhals           | fix-likely         |     20 |   1 |    0 |    100 files changed, 1244 insertions(+), 1022 deletions(-) |
| narwhals           | fix-unsafe         |     21 |   2 |    0 |    101 files changed, 1305 insertions(+), 1063 deletions(-) |
| narwhals           | infer-basedpyright |     22 |   3 |    0 |    101 files changed, 1894 insertions(+), 1555 deletions(-) |
| narwhals           | infer-pyrefly      |     34 |  15 |    0 |    102 files changed, 1864 insertions(+), 1484 deletions(-) |
| narwhals           | infer-trace        |     21 |   2 |    0 |    101 files changed, 1305 insertions(+), 1063 deletions(-) |
| narwhals           | infer-ty           |     26 |   7 |    0 |    102 files changed, 1810 insertions(+), 1456 deletions(-) |
| narwhals           | infer-union        |     31 |  12 |    0 |    102 files changed, 2007 insertions(+), 1608 deletions(-) |
| litestar           | released           |     86 |     |      |                                                             |
| litestar           | fix-certain        |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | fix-likely         |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | fix-unsafe         |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | infer-basedpyright |     88 |   2 |    0 |     178 files changed, 1149 insertions(+), 830 deletions(-) |
| litestar           | infer-pyrefly      |     93 |   7 |    0 |     178 files changed, 1226 insertions(+), 846 deletions(-) |
| litestar           | infer-trace        |     86 |   0 |    0 |      172 files changed, 910 insertions(+), 634 deletions(-) |
| litestar           | infer-ty           |     91 |   5 |    0 |     179 files changed, 1159 insertions(+), 828 deletions(-) |
| litestar           | infer-union        |     90 |   4 |    0 |     178 files changed, 1238 insertions(+), 859 deletions(-) |
| optuna             | released           |     52 |     |      |                                                             |
| optuna             | fix-certain        |     52 |   0 |    0 |    144 files changed, 1931 insertions(+), 1365 deletions(-) |
| optuna             | fix-likely         |     52 |   0 |    0 |    144 files changed, 1931 insertions(+), 1365 deletions(-) |
| optuna             | fix-unsafe         |     53 |   1 |    0 |    145 files changed, 2167 insertions(+), 1571 deletions(-) |
| optuna             | infer-basedpyright |     53 |   1 |    0 |    164 files changed, 2547 insertions(+), 1881 deletions(-) |
| optuna             | infer-pyrefly      |     57 |   5 |    0 |    164 files changed, 2714 insertions(+), 1985 deletions(-) |
| optuna             | infer-trace        |     53 |   1 |    0 |    145 files changed, 2167 insertions(+), 1571 deletions(-) |
| optuna             | infer-ty           |     55 |   3 |    0 |    162 files changed, 2553 insertions(+), 1878 deletions(-) |
| optuna             | infer-union        |     57 |   5 |    0 |    164 files changed, 2775 insertions(+), 2022 deletions(-) |
| mypy               | released           |      0 |     |      |                                                             |
| mypy               | fix-certain        |      0 |   0 |    0 |    161 files changed, 6055 insertions(+), 3696 deletions(-) |
| mypy               | fix-likely         |     14 |  14 |    0 |    167 files changed, 7417 insertions(+), 4905 deletions(-) |
| mypy               | fix-unsafe         |     14 |  14 |    0 |    168 files changed, 7829 insertions(+), 5203 deletions(-) |
| mypy               | infer-basedpyright |     16 |  16 |    0 |    170 files changed, 9539 insertions(+), 6734 deletions(-) |
| mypy               | infer-pyrefly      |     15 |  15 |    0 |   170 files changed, 10085 insertions(+), 6893 deletions(-) |
| mypy               | infer-trace        |     14 |  14 |    0 |    168 files changed, 7829 insertions(+), 5203 deletions(-) |
| mypy               | infer-ty           |     17 |  17 |    0 |    170 files changed, 9844 insertions(+), 6906 deletions(-) |
| mypy               | infer-union        |     18 |  18 |    0 |   170 files changed, 10169 insertions(+), 6952 deletions(-) |

Each step's process tree: its seconds, its CPU seconds and the CPUs they kept busy, the most memory
it held at once, and what it was given (`sizing`):

| corpus                | step                     | seconds | CPU seconds | CPUs | GB held | CPUs given | GB given | alone |
| --------------------- | ------------------------ | ------: | ----------: | ---: | ------: | ---------: | -------: | ----: |
| standard library      | check                    |    99.4 |       195.0 |  2.0 |    3.82 |          3 |     3.45 | False |
| standard library      | fix-certain              |   207.8 |       488.4 |  2.4 |    4.33 |          3 |      4.1 | False |
| standard library      | fix-likely               |   244.9 |       611.6 |  2.5 |    5.25 |          3 |     5.26 | False |
| standard library      | fix-unsafe               |   240.5 |       594.4 |  2.5 |    5.21 |          3 |     5.24 | False |
| standard library      | infer-basedpyright       |   469.0 |      1372.5 |  2.9 |   13.54 |          3 |     5.27 | False |
| standard library      | infer-ty                 |   324.6 |       853.9 |  2.6 |   10.41 |          1 |     3.93 | False |
| standard library      | infer-pyrefly            |   394.0 |      1019.3 |  2.6 |   10.13 |          3 |      5.6 | False |
| standard library      | census                   |    54.6 |        39.1 |  0.7 |    0.53 |          3 |     3.45 | False |
| standard library      | coverage                 |    12.6 |        47.0 |  3.7 |    1.52 |          4 |     1.85 | False |
| standard library      | timing                   |   303.4 |       362.9 |  1.2 |    3.75 |          2 |     3.37 | False |
| django                | check                    |    13.4 |        38.4 |  2.9 |    1.24 |          3 |     1.29 | False |
| django                | fix-certain              |    39.0 |        91.3 |  2.3 |    1.41 |          3 |     1.49 | False |
| django                | fix-likely               |    41.1 |       116.9 |  2.8 |    1.58 |          3 |     1.71 | False |
| django                | fix-unsafe               |    44.5 |       110.1 |  2.5 |    1.59 |          2 |     1.71 | False |
| django                | infer-basedpyright       |   129.7 |       265.0 |  2.0 |    5.74 |          2 |     1.75 | False |
| django                | infer-ty                 |    85.0 |       169.2 |  2.0 |    2.84 |          2 |     1.75 | False |
| django                | infer-pyrefly            |    98.9 |       178.4 |  1.8 |    3.05 |          1 |     0.92 | False |
| django                | census                   |    14.0 |         2.4 |  0.2 |     0.1 |          3 |     1.29 | False |
| django                | coverage                 |     2.0 |         6.4 |  3.2 |    0.36 |          3 |     0.45 | False |
| django                | timing                   |    69.7 |        76.4 |  1.1 |    1.24 |          1 |     1.29 | False |
| django                | traced                   |   109.8 |       625.1 |  5.7 |    7.23 |          8 |     9.15 | False |
| django                | tests-released           |    52.7 |       431.2 |  8.2 |    5.49 |          9 |     7.85 | False |
| django                | tests-fix-certain        |    40.6 |       403.9 |  9.9 |    5.42 |         11 |     7.26 | False |
| django                | tests-fix-likely         |    56.6 |       397.8 |  7.0 |    4.64 |          8 |     5.28 | False |
| django                | tests-fix-unsafe         |    72.7 |       442.4 |  6.1 |    4.55 |          8 |     5.28 | False |
| django                | tests-infer-basedpyright |    42.0 |       418.2 | 10.0 |    5.89 |         11 |     7.26 | False |
| django                | tests-infer-ty           |    40.8 |       413.2 | 10.1 |    5.85 |         11 |     7.26 | False |
| django                | tests-infer-pyrefly      |    49.2 |       360.9 |  7.3 |    4.52 |          8 |     5.28 | False |
| django                | tests-infer-trace        |    63.9 |       449.8 |  7.0 |    4.68 |          8 |     5.28 | False |
| django                | infer-union              |   176.2 |       446.0 |  2.5 |     5.2 |          2 |     3.22 | False |
| django                | tests-infer-union        |    56.4 |       442.4 |  7.8 |    5.07 |          9 |     5.94 | False |
| django                | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          1 |     0.12 | False |
| sqlalchemy            | check                    |    12.2 |        34.5 |  2.8 |    1.03 |          3 |      1.1 | False |
| sqlalchemy            | fix-certain              |    45.8 |        93.6 |  2.0 |    1.18 |          2 |     1.22 | False |
| sqlalchemy            | fix-likely               |    46.9 |       127.1 |  2.7 |     1.4 |          2 |     1.51 | False |
| sqlalchemy            | fix-unsafe               |    58.3 |       121.9 |  2.1 |    1.37 |          2 |      1.5 | False |
| sqlalchemy            | infer-basedpyright       |   144.4 |       257.3 |  1.8 |    5.01 |          1 |     0.78 | False |
| sqlalchemy            | infer-ty                 |    81.3 |       181.0 |  2.2 |    3.28 |          1 |     0.78 | False |
| sqlalchemy            | infer-pyrefly            |    81.1 |       164.3 |  2.0 |    3.09 |          1 |     0.54 | False |
| sqlalchemy            | census                   |     3.4 |         3.3 |  1.0 |     0.1 |          3 |      1.1 | False |
| sqlalchemy            | coverage                 |     2.2 |         6.9 |  3.1 |     0.4 |          3 |     0.51 | False |
| sqlalchemy            | timing                   |    55.6 |        71.7 |  1.3 |    1.04 |          2 |     1.11 | False |
| sqlalchemy            | traced                   |   174.0 |      1288.6 |  7.4 |    6.45 |          8 |     8.57 | False |
| sqlalchemy            | tests-released           |   117.7 |       860.8 |  7.3 |    4.55 |          8 |     5.98 | False |
| sqlalchemy            | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     4.83 | False |
| sqlalchemy            | infer-union              |   157.3 |       350.6 |  2.2 |     5.4 |          1 |     2.16 | False |
| sqlalchemy            | tests-infer-union        |   122.1 |       731.6 |  6.0 |    3.87 |          8 |     4.83 | False |
| sqlalchemy            | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| sqlalchemy            | types-released           |    10.4 |         6.6 |  0.6 |    0.34 |          1 |     0.42 | False |
| sqlalchemy            | types-fix-certain        |     8.6 |         5.7 |  0.7 |    0.31 |          1 |     0.41 | False |
| sqlalchemy            | types-fix-likely         |     8.4 |         6.1 |  0.7 |    0.32 |          1 |     0.39 | False |
| sqlalchemy            | types-fix-unsafe         |     5.3 |         5.0 |  0.9 |    0.31 |          1 |     0.39 | False |
| sqlalchemy            | types-infer-basedpyright |     6.6 |         6.6 |  1.0 |    0.33 |          1 |     0.41 | False |
| sqlalchemy            | types-infer-ty           |     8.9 |         7.0 |  0.8 |     0.3 |          1 |     0.39 | False |
| sqlalchemy            | types-infer-pyrefly      |     7.2 |         6.9 |  1.0 |    0.32 |          1 |     0.37 | False |
| sqlalchemy            | types-infer-trace        |     7.0 |         6.9 |  1.0 |    0.33 |          1 |     0.41 | False |
| sqlalchemy            | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| pydantic              | check                    |     2.2 |         5.4 |  2.5 |    0.33 |          2 |      0.4 | False |
| pydantic              | fix-certain              |     6.0 |        16.5 |  2.8 |    0.44 |          3 |     0.55 | False |
| pydantic              | fix-likely               |     7.8 |        19.4 |  2.5 |    0.51 |          3 |     0.61 | False |
| pydantic              | fix-unsafe               |    11.2 |        21.5 |  1.9 |    0.47 |          3 |     0.57 | False |
| pydantic              | infer-basedpyright       |    45.6 |        83.7 |  1.8 |    2.61 |          2 |     0.65 | False |
| pydantic              | infer-ty                 |    16.5 |        34.1 |  2.1 |    1.29 |          2 |     0.57 | False |
| pydantic              | infer-pyrefly            |    17.0 |        40.7 |  2.4 |    1.36 |          1 |     0.26 | False |
| pydantic              | census                   |     2.0 |         0.8 |  0.4 |    0.05 |          2 |      0.4 | False |
| pydantic              | coverage                 |     1.0 |         2.4 |  2.4 |    0.23 |          2 |     0.29 | False |
| pydantic              | timing                   |     6.6 |         9.1 |  1.4 |    0.33 |          2 |      0.4 | False |
| pydantic              | traced                   |    87.4 |        69.8 |  0.8 |    0.53 |          1 |     0.71 | False |
| pydantic              | tests-released           |    93.4 |        45.8 |  0.5 |    0.36 |          1 |     0.45 | False |
| pydantic              | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-basedpyright |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-pyrefly      |     0.9 |         0.2 |  0.2 |    0.03 |          1 |     0.45 | False |
| pydantic              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.45 | False |
| pydantic              | infer-union              |    47.9 |        92.0 |  1.9 |    2.31 |          1 |     0.29 | False |
| pydantic              | tests-infer-union        |    70.7 |        45.7 |  0.6 |    0.36 |          1 |     0.41 | False |
| pydantic              | tests                    |     1.0 |         0.7 |  0.7 |    0.11 |          1 |     0.12 | False |
| pydantic              | types-released           |    20.6 |        20.1 |  1.0 |    0.53 |          2 |     0.69 | False |
| pydantic              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.7 | False |
| pydantic              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.7 | False |
| pydantic              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.7 | False |
| pydantic              | types-infer-basedpyright |    15.2 |        20.1 |  1.3 |    0.55 |          2 |      0.7 | False |
| pydantic              | types-infer-ty           |    14.0 |        18.1 |  1.3 |    0.54 |          2 |     0.69 | False |
| pydantic              | types-infer-pyrefly      |    10.2 |        15.0 |  1.5 |    0.53 |          2 |      0.7 | False |
| pydantic              | types-infer-trace        |    10.8 |        16.4 |  1.5 |    0.55 |          2 |     0.66 | False |
| pydantic              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| pandas                | check                    |    75.5 |       235.2 |  3.1 |    4.47 |          4 |     3.82 | False |
| pandas                | fix-certain              |   218.5 |       575.8 |  2.6 |     4.7 |          4 |     4.04 | False |
| pandas                | fix-likely               |   403.1 |      1051.7 |  2.6 |    5.65 |          3 |     5.29 | False |
| pandas                | fix-unsafe               |   399.4 |      1025.7 |  2.6 |    5.65 |          3 |      5.3 | False |
| pandas                | infer-basedpyright       |   776.8 |      1727.6 |  2.2 |   11.49 |          3 |    13.41 | False |
| pandas                | infer-ty                 |   471.5 |      1424.2 |  3.0 |    9.55 |          4 |    10.26 | False |
| pandas                | infer-pyrefly            |   407.6 |      1202.5 |  3.0 |   10.83 |          4 |    11.76 | False |
| pandas                | census                   |    50.9 |        22.1 |  0.4 |    0.39 |          4 |     3.82 | False |
| pandas                | coverage                 |     9.8 |        27.1 |  2.8 |    0.92 |          4 |     1.07 | False |
| pandas                | timing                   |   407.7 |       507.3 |  1.2 |    4.47 |          2 |     3.84 | False |
| pandas                | traced                   |   415.3 |      1788.0 |  4.3 |   14.51 |          6 |    17.79 | False |
| pandas                | tests-released           |   118.7 |       826.9 |  7.0 |   14.62 |          9 |     18.4 | False |
| pandas                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.08 | False |
| pandas                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.08 | False |
| pandas                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.04 |          8 |    14.08 | False |
| pandas                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.04 |          8 |    14.08 | False |
| pandas                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.08 | False |
| pandas                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.08 | False |
| pandas                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |    14.08 | False |
| pandas                | infer-union              |   754.0 |      2192.7 |  2.9 |   11.54 |          4 |    12.55 | False |
| pandas                | tests-infer-union        |   123.9 |       704.8 |  5.7 |   13.02 |          7 |    16.53 | False |
| pandas                | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| pandas                | types-released           |    81.7 |       109.5 |  1.3 |    2.04 |          2 |      2.7 | False |
| pandas                | types-fix-certain        |    75.7 |       111.7 |  1.5 |    2.22 |          2 |     2.91 | False |
| pandas                | types-fix-likely         |    63.6 |        83.4 |  1.3 |    2.34 |          2 |     2.82 | False |
| pandas                | types-fix-unsafe         |    57.1 |        93.3 |  1.6 |    2.23 |          2 |      2.8 | False |
| pandas                | types-infer-basedpyright |    80.3 |       107.7 |  1.3 |    2.25 |          2 |      2.8 | False |
| pandas                | types-infer-ty           |    94.9 |       113.8 |  1.2 |    2.23 |          2 |     2.84 | False |
| pandas                | types-infer-pyrefly      |    78.7 |       107.5 |  1.4 |    2.25 |          2 |     2.86 | False |
| pandas                | types-infer-trace        |    64.3 |       101.2 |  1.6 |    2.26 |          2 |     2.89 | False |
| pandas                | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| twisted               | check                    |    23.9 |        31.6 |  1.3 |     0.8 |          3 |     0.97 | False |
| twisted               | fix-certain              |    18.2 |        58.4 |  3.2 |    0.89 |          3 |     1.12 | False |
| twisted               | fix-likely               |    27.3 |        87.2 |  3.2 |    1.11 |          3 |     1.35 | False |
| twisted               | fix-unsafe               |    27.0 |        87.2 |  3.2 |     1.1 |          3 |     1.32 | False |
| twisted               | infer-basedpyright       |   120.6 |       252.5 |  2.1 |    3.93 |          1 |     0.47 | False |
| twisted               | infer-ty                 |    66.4 |       132.0 |  2.0 |    2.65 |          1 |     0.71 | False |
| twisted               | infer-pyrefly            |    67.7 |       139.3 |  2.1 |    2.59 |          1 |     0.47 | False |
| twisted               | census                   |     3.4 |         3.2 |  0.9 |    0.12 |          3 |     0.97 | False |
| twisted               | coverage                 |     2.2 |         6.4 |  2.9 |    0.39 |          3 |     0.49 | False |
| twisted               | timing                   |    24.8 |        40.3 |  1.6 |    0.78 |          2 |     0.96 | False |
| pip                   | check                    |     2.6 |         0.2 |  0.1 |    0.05 |          3 |     0.81 | False |
| pip                   | fix-certain              |    12.0 |        37.0 |  3.1 |    0.77 |          3 |     0.94 | False |
| pip                   | fix-likely               |    17.6 |        49.4 |  2.8 |    0.89 |          3 |     1.09 | False |
| pip                   | fix-unsafe               |    16.0 |        46.9 |  2.9 |    0.89 |          3 |     1.09 | False |
| pip                   | infer-basedpyright       |    77.9 |       200.4 |  2.6 |     3.8 |          1 |     0.57 | False |
| pip                   | infer-ty                 |    47.8 |        93.0 |  1.9 |    2.12 |          1 |     0.37 | False |
| pip                   | infer-pyrefly            |    42.3 |        79.5 |  1.9 |    1.88 |          1 |     0.37 | False |
| pip                   | census                   |     6.2 |        13.4 |  2.2 |    0.64 |          3 |     0.81 | False |
| pip                   | coverage                 |     1.4 |         4.2 |  3.0 |    0.35 |          3 |     0.44 | False |
| pip                   | timing                   |    15.8 |        24.3 |  1.5 |    0.65 |          2 |      0.8 | False |
| handson-ml3           | check                    |     1.0 |         0.2 |  0.2 |    0.04 |          3 |     0.61 | False |
| handson-ml3           | fix-certain              |     4.6 |        18.9 |  4.1 |    0.91 |          4 |     1.16 | False |
| handson-ml3           | fix-likely               |     5.6 |        22.7 |  4.1 |    0.95 |          4 |     1.17 | False |
| handson-ml3           | fix-unsafe               |     5.4 |        21.4 |  4.0 |    0.91 |          2 |     1.05 | False |
| handson-ml3           | infer-basedpyright       |     6.8 |        23.8 |  3.5 |    0.83 |          2 |     0.53 | False |
| handson-ml3           | infer-ty                 |     9.0 |        25.9 |  2.9 |    0.89 |          1 |     0.27 | False |
| handson-ml3           | infer-pyrefly            |     6.8 |        25.0 |  3.7 |    0.92 |          2 |     0.54 | False |
| handson-ml3           | census                   |     1.8 |         4.5 |  2.5 |    0.49 |          3 |     0.61 | False |
| handson-ml3           | coverage                 |     1.4 |         3.4 |  2.4 |    0.49 |          3 |     0.62 | False |
| handson-ml3           | timing                   |     7.4 |        12.6 |  1.7 |    0.48 |          2 |     0.59 | False |
| machine-learning-book | check                    |     2.8 |         0.2 |  0.1 |    0.04 |          3 |     1.82 | False |
| machine-learning-book | fix-certain              |    31.0 |       100.3 |  3.2 |    1.98 |          4 |     2.27 | False |
| machine-learning-book | fix-likely               |    41.3 |       129.7 |  3.1 |    2.14 |          3 |     2.57 | False |
| machine-learning-book | fix-unsafe               |    32.6 |       105.4 |  3.2 |    2.22 |          4 |      2.2 | False |
| machine-learning-book | infer-basedpyright       |    48.5 |       160.5 |  3.3 |    2.18 |          4 |     2.26 | False |
| machine-learning-book | infer-ty                 |    41.5 |       132.6 |  3.2 |    2.01 |          2 |     1.58 | False |
| machine-learning-book | infer-pyrefly            |    47.4 |       156.9 |  3.3 |    1.96 |          4 |     2.39 | False |
| machine-learning-book | census                   |    12.0 |        33.3 |  2.8 |    1.37 |          3 |     1.82 | False |
| machine-learning-book | coverage                 |     3.6 |        12.4 |  3.4 |    1.15 |          2 |     1.41 | False |
| machine-learning-book | timing                   |    50.1 |        55.4 |  1.1 |    1.25 |          1 |     1.88 | False |
| structlog             | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.22 | False |
| structlog             | fix-certain              |     1.4 |         2.6 |  1.9 |    0.28 |          2 |     0.34 | False |
| structlog             | fix-likely               |     1.6 |         3.3 |  2.1 |    0.28 |          2 |     0.34 | False |
| structlog             | fix-unsafe               |     4.2 |         4.1 |  1.0 |    0.28 |          2 |     0.34 | False |
| structlog             | infer-basedpyright       |     3.8 |         4.5 |  1.2 |    0.23 |          1 |     0.15 | False |
| structlog             | infer-ty                 |     3.2 |         4.2 |  1.3 |    0.28 |          1 |     0.14 | False |
| structlog             | infer-pyrefly            |     2.6 |         4.2 |  1.6 |    0.28 |          1 |     0.17 | False |
| structlog             | census                   |     1.0 |         1.3 |  1.3 |    0.18 |          2 |     0.22 | False |
| structlog             | coverage                 |     1.6 |         0.9 |  0.6 |    0.16 |          1 |      0.2 | False |
| structlog             | timing                   |     2.8 |         2.2 |  0.8 |    0.18 |          1 |     0.22 | False |
| structlog             | traced                   |     8.1 |         7.3 |  0.9 |    0.28 |          1 |     0.34 | False |
| structlog             | tests-released           |     2.4 |         2.0 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-fix-unsafe         |     0.7 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-basedpyright |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-ty           |     0.7 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | tests-infer-trace        |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | infer-union              |     6.3 |         5.6 |  0.9 |    0.25 |          1 |     0.27 | False |
| structlog             | tests-infer-union        |     4.2 |         2.4 |  0.6 |    0.08 |          1 |      0.1 | False |
| structlog             | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| structlog             | types-released           |     0.6 |         0.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog             | types-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |      0.1 | False |
| structlog             | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | types-infer-basedpyright |     0.6 |         0.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| structlog             | types-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| structlog             | types-infer-pyrefly      |     0.6 |         0.4 |  0.7 |    0.08 |          1 |      0.1 | False |
| structlog             | types-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| structlog             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| attrs                 | check                    |     1.1 |         0.2 |  0.2 |    0.03 |          1 |     0.21 | False |
| attrs                 | fix-certain              |     2.0 |         2.9 |  1.4 |    0.29 |          2 |     0.37 | False |
| attrs                 | fix-likely               |     2.4 |         3.2 |  1.3 |     0.3 |          2 |     0.36 | False |
| attrs                 | fix-unsafe               |     3.6 |         3.6 |  1.0 |     0.3 |          1 |     0.37 | False |
| attrs                 | infer-basedpyright       |     4.4 |         4.7 |  1.1 |    0.26 |          1 |     0.27 | False |
| attrs                 | infer-ty                 |     5.0 |         4.5 |  0.9 |    0.25 |          1 |     0.35 | False |
| attrs                 | infer-pyrefly            |     6.3 |         4.5 |  0.7 |     0.3 |          1 |     0.36 | False |
| attrs                 | census                   |     1.9 |         1.4 |  0.7 |    0.18 |          1 |     0.21 | False |
| attrs                 | coverage                 |     2.4 |         0.9 |  0.4 |    0.16 |          1 |      0.2 | False |
| attrs                 | timing                   |     3.6 |         2.0 |  0.6 |    0.18 |          1 |     0.21 | False |
| attrs                 | traced                   |    11.0 |        28.8 |  2.6 |    0.76 |          4 |     0.95 | False |
| attrs                 | tests-released           |     3.0 |        14.7 |  4.9 |     0.6 |          6 |     0.75 | False |
| attrs                 | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     0.75 | False |
| attrs                 | infer-union              |     4.9 |         7.0 |  1.4 |    0.24 |          1 |     0.14 | False |
| attrs                 | tests-infer-union        |     2.8 |        13.4 |  4.8 |     0.6 |          4 |     0.75 | False |
| attrs                 | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          2 |     0.12 | False |
| click                 | check                    |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     0.25 | False |
| click                 | fix-certain              |     1.4 |         3.2 |  2.3 |    0.33 |          3 |      0.4 | False |
| click                 | fix-likely               |     2.2 |         4.9 |  2.2 |    0.34 |          2 |     0.39 | False |
| click                 | fix-unsafe               |     2.8 |         5.7 |  2.0 |    0.31 |          2 |     0.39 | False |
| click                 | infer-basedpyright       |    10.2 |        13.8 |  1.4 |    0.65 |          1 |     0.16 | False |
| click                 | infer-ty                 |     4.3 |         6.2 |  1.4 |    0.35 |          1 |     0.21 | False |
| click                 | infer-pyrefly            |     3.1 |         5.7 |  1.8 |    0.35 |          1 |     0.37 | False |
| click                 | census                   |     1.4 |         1.8 |  1.3 |    0.19 |          2 |     0.25 | False |
| click                 | coverage                 |     0.8 |         0.9 |  1.1 |    0.18 |          2 |     0.22 | False |
| click                 | timing                   |     2.0 |         2.5 |  1.2 |    0.19 |          2 |     0.25 | False |
| click                 | traced                   |    12.7 |        13.0 |  1.0 |    0.34 |          1 |     0.39 | False |
| click                 | tests-released           |     6.0 |         5.7 |  1.0 |    0.17 |          1 |     0.21 | False |
| click                 | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.21 | False |
| click                 | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-basedpyright |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-pyrefly      |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.21 | False |
| click                 | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| click                 | infer-union              |    15.9 |        15.0 |  0.9 |    0.59 |          1 |     0.15 | False |
| click                 | tests-infer-union        |     9.7 |         6.9 |  0.7 |    0.17 |          1 |     0.21 | False |
| click                 | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| click                 | types-released           |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.16 | False |
| click                 | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| click                 | types-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.16 | False |
| click                 | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.16 | False |
| click                 | types-infer-basedpyright |     1.0 |         0.7 |  0.7 |    0.12 |          1 |     0.12 | False |
| click                 | types-infer-ty           |     0.8 |         0.7 |  0.9 |     0.1 |          1 |     0.12 | False |
| click                 | types-infer-pyrefly      |     1.7 |         0.7 |  0.4 |     0.1 |          1 |     0.12 | False |
| click                 | types-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.12 | False |
| click                 | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| hypercorn             | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.24 | False |
| hypercorn             | fix-certain              |     2.0 |         3.7 |  1.9 |    0.28 |          2 |     0.35 | False |
| hypercorn             | fix-likely               |     3.2 |         5.4 |  1.7 |    0.28 |          2 |     0.35 | False |
| hypercorn             | fix-unsafe               |     1.9 |         4.2 |  2.2 |    0.28 |          1 |     0.35 | False |
| hypercorn             | infer-basedpyright       |     3.2 |         5.3 |  1.7 |    0.26 |          1 |     0.32 | False |
| hypercorn             | infer-ty                 |     4.2 |         6.5 |  1.5 |    0.38 |          1 |     0.17 | False |
| hypercorn             | infer-pyrefly            |     3.8 |         6.1 |  1.6 |    0.44 |          1 |     0.17 | False |
| hypercorn             | census                   |     1.2 |         1.6 |  1.3 |    0.19 |          2 |     0.24 | False |
| hypercorn             | coverage                 |     2.3 |         1.0 |  0.4 |    0.17 |          1 |      0.2 | False |
| hypercorn             | timing                   |     1.8 |         2.2 |  1.2 |    0.19 |          2 |     0.24 | False |
| hypercorn             | traced                   |    11.2 |         6.7 |  0.6 |    0.29 |          1 |     0.36 | False |
| hypercorn             | tests-released           |    11.7 |         1.8 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn             | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-ty           |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| hypercorn             | infer-union              |     7.9 |        14.9 |  1.9 |    0.98 |          1 |     0.29 | False |
| hypercorn             | tests-infer-union        |     7.6 |         1.5 |  0.2 |     0.1 |          1 |     0.12 | False |
| hypercorn             | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| hypercorn             | types-released           |     1.2 |         1.0 |  0.8 |    0.12 |          1 |     0.15 | False |
| hypercorn             | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn             | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn             | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| hypercorn             | types-infer-basedpyright |     1.2 |         1.0 |  0.8 |    0.11 |          1 |     0.15 | False |
| hypercorn             | types-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.11 | False |
| hypercorn             | types-infer-pyrefly      |     2.0 |         1.0 |  0.5 |    0.12 |          1 |     0.14 | False |
| hypercorn             | types-infer-trace        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.14 | False |
| hypercorn             | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| starlette             | check                    |     1.6 |         1.9 |  1.2 |     0.2 |          2 |     0.25 | False |
| starlette             | fix-certain              |     1.8 |         4.0 |  2.2 |    0.29 |          3 |     0.36 | False |
| starlette             | fix-likely               |     1.8 |         4.2 |  2.3 |    0.29 |          3 |     0.36 | False |
| starlette             | fix-unsafe               |     3.8 |         5.5 |  1.4 |    0.32 |          2 |     0.36 | False |
| starlette             | infer-basedpyright       |     5.2 |         7.4 |  1.4 |    0.28 |          1 |     0.17 | False |
| starlette             | infer-ty                 |     5.0 |         7.5 |  1.5 |     0.4 |          1 |     0.18 | False |
| starlette             | infer-pyrefly            |     4.4 |         7.0 |  1.6 |    0.45 |          1 |     0.18 | False |
| starlette             | census                   |     0.4 |         0.3 |  0.7 |    0.04 |          2 |     0.25 | False |
| starlette             | coverage                 |     0.6 |         0.8 |  1.3 |    0.17 |          2 |     0.21 | False |
| starlette             | timing                   |     2.0 |         2.7 |  1.4 |    0.21 |          2 |     0.25 | False |
| starlette             | traced                   |    18.0 |        14.1 |  0.8 |    0.31 |          1 |     0.39 | False |
| starlette             | tests-released           |    14.3 |         7.3 |  0.5 |    0.23 |          1 |     0.29 | False |
| starlette             | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| starlette             | infer-union              |    10.8 |        18.1 |  1.7 |    0.92 |          1 |     0.16 | False |
| starlette             | tests-infer-union        |     8.8 |         5.9 |  0.7 |    0.23 |          1 |     0.29 | False |
| starlette             | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| starlette             | types-released           |     1.6 |         1.4 |  0.9 |    0.14 |          1 |     0.19 | False |
| starlette             | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| starlette             | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| starlette             | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.17 | False |
| starlette             | types-infer-basedpyright |     3.1 |         1.8 |  0.6 |    0.14 |          1 |     0.17 | False |
| starlette             | types-infer-ty           |     0.8 |         0.6 |  0.7 |     0.1 |          1 |     0.12 | False |
| starlette             | types-infer-pyrefly      |     1.6 |         1.4 |  0.9 |    0.13 |          1 |     0.16 | False |
| starlette             | types-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.16 | False |
| starlette             | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| werkzeug              | check                    |     1.6 |         2.9 |  1.8 |    0.22 |          2 |     0.27 | False |
| werkzeug              | fix-certain              |     2.6 |         6.8 |  2.6 |    0.33 |          3 |      0.4 | False |
| werkzeug              | fix-likely               |     3.0 |         7.6 |  2.5 |    0.33 |          3 |     0.41 | False |
| werkzeug              | fix-unsafe               |     4.0 |         8.7 |  2.2 |    0.33 |          2 |      0.4 | False |
| werkzeug              | infer-basedpyright       |    11.3 |        23.2 |  2.1 |    1.18 |          1 |      0.2 | False |
| werkzeug              | infer-ty                 |     6.1 |        11.9 |  2.0 |    0.47 |          1 |     0.14 | False |
| werkzeug              | infer-pyrefly            |     4.0 |        10.3 |  2.6 |    0.54 |          1 |     0.14 | False |
| werkzeug              | census                   |     0.4 |         0.3 |  0.7 |    0.04 |          2 |     0.27 | False |
| werkzeug              | coverage                 |     0.8 |         1.3 |  1.6 |    0.18 |          2 |     0.22 | False |
| werkzeug              | timing                   |     3.4 |         4.6 |  1.4 |    0.22 |          2 |     0.27 | False |
| werkzeug              | traced                   |    16.7 |        18.8 |  1.1 |    0.34 |          1 |     0.44 | False |
| werkzeug              | tests-released           |    17.8 |         8.1 |  0.5 |    0.17 |          1 |     0.22 | False |
| werkzeug              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-fix-unsafe         |     0.9 |         0.2 |  0.2 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| werkzeug              | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.21 | False |
| werkzeug              | infer-union              |    19.0 |        29.5 |  1.6 |    1.18 |          1 |     0.17 | False |
| werkzeug              | tests-infer-union        |    14.0 |         8.1 |  0.6 |    0.17 |          1 |     0.21 | False |
| werkzeug              | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| werkzeug              | types-released           |     1.2 |         1.0 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.14 | False |
| werkzeug              | types-infer-basedpyright |     1.6 |         1.1 |  0.7 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-ty           |     1.2 |         1.0 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-pyrefly      |     1.2 |         1.0 |  0.8 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types-infer-trace        |     2.1 |         1.1 |  0.5 |    0.11 |          1 |     0.14 | False |
| werkzeug              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mkdocs                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.36 | False |
| mkdocs                | fix-certain              |     3.4 |         7.9 |  2.3 |    0.36 |          3 |     0.45 | False |
| mkdocs                | fix-likely               |     5.0 |        12.0 |  2.4 |    0.36 |          3 |     0.47 | False |
| mkdocs                | fix-unsafe               |     7.5 |        12.2 |  1.6 |    0.35 |          2 |     0.49 | False |
| mkdocs                | infer-basedpyright       |    18.2 |        27.0 |  1.5 |    1.27 |          1 |     0.77 | False |
| mkdocs                | infer-ty                 |     8.4 |        13.0 |  1.5 |    0.41 |          1 |     0.41 | False |
| mkdocs                | infer-pyrefly            |     8.4 |        13.2 |  1.6 |    0.36 |          1 |      0.4 | False |
| mkdocs                | census                   |     2.6 |         4.0 |  1.5 |    0.29 |          2 |     0.36 | False |
| mkdocs                | coverage                 |     0.8 |         1.5 |  1.9 |     0.2 |          2 |     0.25 | False |
| mkdocs                | timing                   |     4.8 |         6.1 |  1.3 |    0.29 |          2 |     0.36 | False |
| mkdocs                | traced                   |    18.7 |        16.1 |  0.9 |    0.36 |          1 |     0.46 | False |
| mkdocs                | tests-released           |    13.8 |         2.8 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-fix-unsafe         |     0.8 |         0.2 |  0.2 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| mkdocs                | infer-union              |    21.1 |        36.1 |  1.7 |    1.23 |          1 |     0.52 | False |
| mkdocs                | tests-infer-union        |    10.7 |         2.5 |  0.2 |    0.08 |          1 |      0.1 | False |
| mkdocs                | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| httpx                 | check                    |     1.0 |         1.4 |  1.4 |    0.21 |          2 |     0.25 | False |
| httpx                 | fix-certain              |     2.0 |         3.9 |  1.9 |    0.29 |          2 |     0.35 | False |
| httpx                 | fix-likely               |     4.4 |         6.3 |  1.4 |    0.29 |          2 |     0.35 | False |
| httpx                 | fix-unsafe               |     4.4 |         5.3 |  1.2 |    0.29 |          2 |     0.35 | False |
| httpx                 | infer-basedpyright       |     6.2 |         6.9 |  1.1 |    0.32 |          1 |     0.31 | False |
| httpx                 | infer-ty                 |     4.4 |         5.9 |  1.3 |    0.29 |          1 |     0.36 | False |
| httpx                 | infer-pyrefly            |     3.6 |         5.4 |  1.5 |    0.29 |          1 |     0.39 | False |
| httpx                 | census                   |     0.4 |         0.3 |  0.7 |    0.04 |          2 |     0.25 | False |
| httpx                 | coverage                 |     0.6 |         0.7 |  1.2 |    0.16 |          2 |      0.2 | False |
| httpx                 | timing                   |     4.1 |         3.0 |  0.7 |    0.21 |          1 |     0.25 | False |
| httpx                 | traced                   |     8.2 |         9.4 |  1.1 |     0.3 |          1 |     0.39 | False |
| httpx                 | tests-released           |     9.6 |         5.7 |  0.6 |    0.23 |          1 |     0.29 | False |
| httpx                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-fix-likely         |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-basedpyright |     0.9 |         0.2 |  0.2 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.29 | False |
| httpx                 | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.29 | False |
| httpx                 | infer-union              |     5.0 |         7.0 |  1.4 |    0.27 |          1 |     0.17 | False |
| httpx                 | tests-infer-union        |     7.4 |         5.3 |  0.7 |    0.22 |          1 |     0.27 | False |
| httpx                 | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| httpx                 | types-released           |    14.7 |         6.6 |  0.4 |    0.23 |          1 |     0.31 | False |
| httpx                 | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.31 | False |
| httpx                 | types-fix-likely         |     0.6 |         0.3 |  0.5 |    0.03 |          1 |     0.31 | False |
| httpx                 | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.31 | False |
| httpx                 | types-infer-basedpyright |     8.9 |         6.4 |  0.7 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-ty           |     9.0 |         6.3 |  0.7 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-pyrefly      |     9.2 |         6.4 |  0.7 |     0.2 |          1 |     0.25 | False |
| httpx                 | types-infer-trace        |     7.7 |         6.1 |  0.8 |     0.2 |          1 |     0.25 | False |
| httpx                 | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| black                 | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.26 | False |
| black                 | fix-certain              |     2.0 |         4.4 |  2.2 |    0.32 |          3 |     0.41 | False |
| black                 | fix-likely               |     5.8 |         9.9 |  1.7 |    0.33 |          2 |      0.4 | False |
| black                 | fix-unsafe               |     4.9 |         7.6 |  1.6 |    0.32 |          2 |      0.4 | False |
| black                 | infer-basedpyright       |     6.9 |         8.5 |  1.2 |    0.33 |          1 |     0.19 | False |
| black                 | infer-ty                 |     4.0 |         7.8 |  1.9 |    0.32 |          1 |     0.21 | False |
| black                 | infer-pyrefly            |     3.0 |         7.0 |  2.3 |    0.33 |          1 |     0.21 | False |
| black                 | census                   |     1.8 |         2.5 |  1.4 |    0.22 |          2 |     0.26 | False |
| black                 | coverage                 |     0.8 |         1.1 |  1.4 |    0.18 |          2 |     0.22 | False |
| black                 | timing                   |     2.4 |         3.0 |  1.2 |    0.22 |          2 |     0.26 | False |
| black                 | traced                   |    12.2 |        66.1 |  5.4 |     0.9 |          8 |     1.17 | False |
| black                 | tests-released           |     7.4 |        44.3 |  6.0 |     0.8 |          8 |     0.99 | False |
| black                 | tests-fix-certain        |     4.8 |        32.5 |  6.8 |    0.75 |          8 |     0.97 | False |
| black                 | tests-fix-likely         |     4.8 |        33.5 |  7.0 |    0.76 |          8 |     0.96 | False |
| black                 | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      1.0 | False |
| black                 | tests-infer-basedpyright |     5.6 |        38.9 |  6.9 |    0.78 |          8 |     0.95 | False |
| black                 | tests-infer-ty           |     5.0 |        33.2 |  6.6 |    0.75 |          8 |     0.94 | False |
| black                 | tests-infer-pyrefly      |     8.4 |        47.9 |  5.7 |    0.77 |          8 |     0.97 | False |
| black                 | tests-infer-trace        |     7.0 |        47.1 |  6.7 |    0.76 |          8 |     0.94 | False |
| black                 | infer-union              |     2.4 |         5.4 |  2.3 |    0.28 |          2 |     0.34 | False |
| black                 | tests-infer-union        |     7.4 |        46.4 |  6.3 |    0.77 |          8 |      1.0 | False |
| black                 | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| fastapi               | check                    |     1.8 |         2.7 |  1.5 |    0.26 |          2 |     0.32 | False |
| fastapi               | fix-certain              |     3.2 |         6.6 |  2.1 |    0.35 |          2 |     0.42 | False |
| fastapi               | fix-likely               |     6.4 |        10.3 |  1.6 |    0.55 |          2 |     0.66 | False |
| fastapi               | fix-unsafe               |     7.1 |         9.2 |  1.3 |    0.38 |          2 |     0.46 | False |
| fastapi               | infer-basedpyright       |    19.2 |        25.4 |  1.3 |    1.32 |          1 |     0.57 | False |
| fastapi               | infer-ty                 |     5.8 |        10.6 |  1.8 |     0.6 |          1 |     0.28 | False |
| fastapi               | infer-pyrefly            |     8.0 |        11.1 |  1.4 |    0.69 |          1 |     0.24 | False |
| fastapi               | census                   |     0.6 |         0.4 |  0.7 |    0.05 |          2 |     0.32 | False |
| fastapi               | coverage                 |     0.8 |         1.0 |  1.2 |    0.19 |          2 |     0.22 | False |
| fastapi               | timing                   |     3.0 |         3.9 |  1.3 |    0.26 |          2 |     0.32 | False |
| fastapi               | traced                   |    29.5 |       134.3 |  4.6 |    2.37 |          5 |     2.95 | False |
| fastapi               | tests-released           |    14.6 |        92.9 |  6.4 |     2.1 |          8 |     2.65 | False |
| fastapi               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |      2.6 | False |
| fastapi               | infer-union              |    17.7 |        39.4 |  2.2 |    1.22 |          1 |     0.24 | False |
| fastapi               | tests-infer-union        |    14.4 |        94.7 |  6.6 |     2.1 |          8 |      2.6 | False |
| fastapi               | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| cattrs                | check                    |     1.4 |         1.7 |  1.2 |    0.21 |          2 |     0.26 | False |
| cattrs                | fix-certain              |     2.0 |         3.7 |  1.9 |    0.28 |          2 |     0.35 | False |
| cattrs                | fix-likely               |     2.4 |         4.6 |  1.9 |    0.28 |          2 |     0.34 | False |
| cattrs                | fix-unsafe               |     5.0 |         5.2 |  1.0 |    0.28 |          1 |     0.34 | False |
| cattrs                | infer-basedpyright       |     5.2 |         6.8 |  1.3 |    0.26 |          1 |     0.15 | False |
| cattrs                | infer-ty                 |     5.2 |         5.7 |  1.1 |    0.28 |          1 |     0.17 | False |
| cattrs                | infer-pyrefly            |     4.3 |         5.6 |  1.3 |    0.28 |          1 |     0.17 | False |
| cattrs                | census                   |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     0.26 | False |
| cattrs                | coverage                 |     1.5 |         1.1 |  0.7 |    0.16 |          1 |      0.2 | False |
| cattrs                | timing                   |     3.6 |         3.0 |  0.8 |    0.21 |          1 |     0.26 | False |
| cattrs                | traced                   |    20.4 |       138.7 |  6.8 |    1.36 |          8 |      1.7 | False |
| cattrs                | tests-released           |    23.8 |       123.5 |  5.2 |    1.01 |          7 |     1.27 | False |
| cattrs                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| cattrs                | infer-union              |     2.2 |         3.9 |  1.8 |    0.25 |          1 |     0.31 | False |
| cattrs                | tests-infer-union        |    18.5 |       117.2 |  6.3 |    1.01 |          8 |     1.25 | False |
| cattrs                | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| pytest                | check                    |     2.0 |         0.2 |  0.1 |    0.04 |          2 |     0.39 | False |
| pytest                | fix-certain              |     4.4 |        12.0 |  2.7 |    0.41 |          3 |     0.51 | False |
| pytest                | fix-likely               |     8.8 |        22.3 |  2.5 |    0.44 |          3 |     0.54 | False |
| pytest                | fix-unsafe               |    11.4 |        18.9 |  1.7 |    0.41 |          2 |     0.51 | False |
| pytest                | infer-basedpyright       |    18.0 |        40.4 |  2.2 |    1.82 |          1 |     1.11 | False |
| pytest                | infer-ty                 |    12.2 |        23.1 |  1.9 |    0.75 |          1 |     0.47 | False |
| pytest                | infer-pyrefly            |    12.5 |        23.4 |  1.9 |    0.88 |          2 |     1.11 | False |
| pytest                | census                   |     3.2 |         6.1 |  1.9 |     0.3 |          2 |     0.39 | False |
| pytest                | coverage                 |     1.2 |         2.3 |  1.9 |    0.22 |          2 |     0.29 | False |
| pytest                | timing                   |     7.0 |         9.5 |  1.4 |     0.3 |          2 |     0.39 | False |
| pytest                | traced                   |    46.2 |       328.5 |  7.1 |    1.81 |          8 |     2.32 | False |
| pytest                | tests-released           |    19.0 |       137.7 |  7.2 |    1.35 |          8 |     1.72 | False |
| pytest                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     1.69 | False |
| pytest                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.69 | False |
| pytest                | infer-union              |    16.3 |        46.6 |  2.9 |    1.78 |          2 |     1.49 | False |
| pytest                | tests-infer-union        |    25.4 |       156.7 |  6.2 |    1.33 |          8 |     1.71 | False |
| pytest                | tests                    |     0.8 |         0.5 |  0.6 |    0.12 |          2 |     0.12 | False |
| botocore              | check                    |     4.4 |         8.5 |  1.9 |    0.35 |          2 |     0.42 | False |
| botocore              | fix-certain              |     6.4 |        15.2 |  2.4 |     0.4 |          3 |     0.55 | False |
| botocore              | fix-likely               |     7.6 |        18.5 |  2.4 |    0.45 |          3 |     0.54 | False |
| botocore              | fix-unsafe               |    10.9 |        19.8 |  1.8 |    0.45 |          1 |     0.54 | False |
| botocore              | infer-basedpyright       |    32.3 |        55.0 |  1.7 |    1.91 |          1 |     0.29 | False |
| botocore              | infer-ty                 |    17.9 |        25.1 |  1.4 |    0.47 |          1 |     0.55 | False |
| botocore              | infer-pyrefly            |    19.1 |        26.8 |  1.4 |    0.87 |          1 |     0.27 | False |
| botocore              | census                   |     3.4 |         0.8 |  0.2 |    0.05 |          2 |     0.42 | False |
| botocore              | coverage                 |     1.0 |         1.8 |  1.8 |    0.22 |          2 |     0.27 | False |
| botocore              | timing                   |     7.0 |        10.1 |  1.4 |    0.35 |          2 |     0.42 | False |
| botocore              | traced                   |    70.0 |       128.7 |  1.8 |    5.16 |          3 |      6.5 | False |
| botocore              | tests-released           |    59.3 |        98.5 |  1.7 |    4.92 |          3 |     6.26 | False |
| botocore              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.02 | False |
| botocore              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.02 | False |
| botocore              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          4 |     6.04 | False |
| botocore              | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     6.06 | False |
| botocore              | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.04 |          4 |     6.04 | False |
| botocore              | tests-infer-pyrefly      |     0.4 |         0.1 |  0.2 |    0.04 |          4 |     6.02 | False |
| botocore              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.04 |          5 |     6.05 | False |
| botocore              | infer-union              |    54.7 |        96.8 |  1.8 |    1.87 |          1 |     1.14 | False |
| botocore              | tests-infer-union        |    56.1 |        92.0 |  1.6 |     4.9 |          3 |      6.2 | False |
| botocore              | tests                    |     0.6 |         0.4 |  0.7 |    0.12 |          1 |     0.12 | False |
| uvicorn               | check                    |     0.4 |         0.1 |  0.2 |    0.03 |          2 |     0.25 | False |
| uvicorn               | fix-certain              |     2.2 |         4.5 |  2.0 |    0.29 |          2 |     0.36 | False |
| uvicorn               | fix-likely               |     1.8 |         4.1 |  2.3 |    0.29 |          3 |     0.36 | False |
| uvicorn               | fix-unsafe               |     5.3 |         6.0 |  1.1 |    0.29 |          2 |     0.36 | False |
| uvicorn               | infer-basedpyright       |     7.7 |         7.7 |  1.0 |    0.28 |          1 |     0.17 | False |
| uvicorn               | infer-ty                 |     4.2 |         6.7 |  1.6 |    0.29 |          1 |     0.18 | False |
| uvicorn               | infer-pyrefly            |     4.9 |         6.2 |  1.3 |     0.3 |          1 |     0.18 | False |
| uvicorn               | census                   |     1.6 |         2.0 |  1.2 |    0.21 |          2 |     0.25 | False |
| uvicorn               | coverage                 |     0.8 |         0.9 |  1.1 |    0.17 |          2 |     0.21 | False |
| uvicorn               | timing                   |     1.8 |         2.4 |  1.3 |    0.21 |          2 |     0.25 | False |
| uvicorn               | traced                   |    48.3 |        32.5 |  0.7 |    1.01 |          1 |     1.22 | False |
| uvicorn               | tests-released           |    30.2 |        21.1 |  0.7 |    0.82 |          1 |     1.04 | False |
| uvicorn               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.02 | False |
| uvicorn               | infer-union              |     3.6 |         7.1 |  2.0 |    0.26 |          1 |     0.16 | False |
| uvicorn               | tests-infer-union        |    30.1 |        21.4 |  0.7 |    0.79 |          1 |     0.97 | False |
| uvicorn               | tests                    |     0.6 |         0.5 |  0.8 |    0.11 |          1 |     0.12 | False |
| uvicorn               | types-released           |     1.6 |         1.3 |  0.8 |    0.13 |          1 |     0.17 | False |
| uvicorn               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.15 | False |
| uvicorn               | types-infer-basedpyright |     1.4 |         1.2 |  0.9 |    0.12 |          1 |     0.16 | False |
| uvicorn               | types-infer-ty           |     1.8 |         1.5 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn               | types-infer-pyrefly      |     2.0 |         1.6 |  0.8 |    0.12 |          1 |     0.15 | False |
| uvicorn               | types-infer-trace        |     3.0 |         1.7 |  0.6 |    0.15 |          1 |     0.15 | False |
| uvicorn               | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| mcp                   | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.36 | False |
| mcp                   | fix-certain              |     4.4 |        10.4 |  2.4 |    0.36 |          3 |     0.45 | False |
| mcp                   | fix-likely               |     5.6 |        14.1 |  2.5 |    0.46 |          3 |     0.56 | False |
| mcp                   | fix-unsafe               |     9.4 |        14.9 |  1.6 |    0.41 |          3 |     0.49 | False |
| mcp                   | infer-basedpyright       |    13.4 |        19.3 |  1.4 |    0.54 |          1 |     0.33 | False |
| mcp                   | infer-ty                 |     9.9 |        16.1 |  1.6 |    0.46 |          1 |     0.19 | False |
| mcp                   | infer-pyrefly            |    11.5 |        22.5 |  2.0 |    1.11 |          1 |     0.19 | False |
| mcp                   | census                   |     2.6 |         4.6 |  1.8 |    0.29 |          2 |     0.36 | False |
| mcp                   | coverage                 |     0.8 |         1.5 |  1.9 |     0.2 |          2 |     0.25 | False |
| mcp                   | timing                   |     4.6 |         6.7 |  1.5 |    0.29 |          2 |     0.36 | False |
| mcp                   | traced                   |    19.8 |        89.6 |  4.5 |    2.08 |          6 |      2.6 | False |
| mcp                   | tests-released           |    16.6 |        71.0 |  4.3 |    1.84 |          6 |      2.3 | False |
| mcp                   | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |      2.3 | False |
| mcp                   | infer-union              |     6.4 |        15.4 |  2.4 |    0.47 |          1 |     0.29 | False |
| mcp                   | tests-infer-union        |    14.2 |        55.5 |  3.9 |    1.79 |          5 |     2.24 | False |
| mcp                   | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| mcp                   | types-released           |    45.1 |        31.1 |  0.7 |    1.21 |          1 |     1.56 | False |
| mcp                   | types-fix-certain        |    12.8 |        21.1 |  1.6 |    1.27 |          2 |      1.6 | False |
| mcp                   | types-fix-likely         |    14.8 |        22.3 |  1.5 |    1.24 |          2 |      1.6 | False |
| mcp                   | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      1.6 | False |
| mcp                   | types-infer-basedpyright |    13.4 |        21.6 |  1.6 |    1.28 |          2 |      1.6 | False |
| mcp                   | types-infer-ty           |    14.6 |        22.8 |  1.6 |    1.27 |          2 |     1.57 | False |
| mcp                   | types-infer-pyrefly      |    15.6 |        23.8 |  1.5 |    1.25 |          2 |     1.57 | False |
| mcp                   | types-infer-trace        |    14.0 |        22.4 |  1.6 |    1.24 |          2 |      1.6 | False |
| mcp                   | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| requests              | check                    |     0.8 |         1.1 |  1.4 |    0.18 |          2 |     0.22 | False |
| requests              | fix-certain              |     2.0 |         3.4 |  1.7 |    0.27 |          2 |     0.34 | False |
| requests              | fix-likely               |     2.2 |         3.8 |  1.7 |    0.27 |          2 |     0.34 | False |
| requests              | fix-unsafe               |     4.2 |         4.2 |  1.0 |    0.27 |          2 |     0.34 | False |
| requests              | infer-basedpyright       |     5.0 |         5.0 |  1.0 |    0.23 |          1 |     0.15 | False |
| requests              | infer-ty                 |     4.8 |         5.3 |  1.1 |     0.3 |          1 |     0.35 | False |
| requests              | infer-pyrefly            |     5.0 |         5.4 |  1.1 |    0.35 |          1 |     0.34 | False |
| requests              | census                   |     0.6 |         0.2 |  0.3 |    0.04 |          2 |     0.22 | False |
| requests              | coverage                 |     2.0 |         1.1 |  0.6 |    0.16 |          1 |      0.2 | False |
| requests              | timing                   |     1.4 |         1.7 |  1.2 |    0.18 |          2 |     0.22 | False |
| requests              | traced                   |    27.9 |        15.5 |  0.6 |    0.64 |          1 |      0.8 | False |
| requests              | tests-released           |    22.8 |         8.4 |  0.4 |     0.5 |          1 |     0.62 | False |
| requests              | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.62 | False |
| requests              | infer-union              |     6.9 |        10.1 |  1.5 |    0.55 |          1 |     0.16 | False |
| requests              | tests-infer-union        |    23.3 |         7.6 |  0.3 |     0.5 |          1 |     0.62 | False |
| requests              | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          2 |     0.12 | False |
| requests              | types-released           |     2.0 |         3.0 |  1.5 |    0.37 |          2 |     0.45 | False |
| requests              | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.45 | False |
| requests              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.45 | False |
| requests              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.45 | False |
| requests              | types-infer-basedpyright |     2.2 |         3.3 |  1.5 |    0.36 |          2 |     0.45 | False |
| requests              | types-infer-ty           |     3.2 |         3.9 |  1.2 |    0.36 |          2 |     0.46 | False |
| requests              | types-infer-pyrefly      |     2.6 |         3.6 |  1.4 |    0.36 |          2 |     0.45 | False |
| requests              | types-infer-trace        |     2.8 |         3.7 |  1.3 |    0.35 |          2 |     0.44 | False |
| requests              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| rich                  | check                    |     1.8 |         4.1 |  2.3 |    0.25 |          2 |     0.31 | False |
| rich                  | fix-certain              |     3.2 |         9.5 |  3.0 |    0.41 |          3 |     0.46 | False |
| rich                  | fix-likely               |     4.0 |        12.0 |  3.0 |    0.37 |          3 |     0.49 | False |
| rich                  | fix-unsafe               |     4.4 |        11.9 |  2.7 |    0.41 |          3 |      0.5 | False |
| rich                  | infer-basedpyright       |    16.0 |        42.7 |  2.7 |    1.93 |          1 |     0.22 | False |
| rich                  | infer-ty                 |    10.7 |        19.9 |  1.9 |    0.71 |          1 |     0.24 | False |
| rich                  | infer-pyrefly            |     6.4 |        16.8 |  2.6 |    0.75 |          1 |     0.15 | False |
| rich                  | census                   |     0.8 |         0.7 |  0.9 |    0.05 |          2 |     0.31 | False |
| rich                  | coverage                 |     1.9 |         2.2 |  1.2 |    0.21 |          2 |     0.26 | False |
| rich                  | timing                   |     3.8 |         6.2 |  1.6 |    0.25 |          2 |     0.31 | False |
| rich                  | traced                   |    13.8 |        17.9 |  1.3 |    0.42 |          1 |     0.52 | False |
| rich                  | tests-released           |     6.4 |         2.6 |  0.4 |    0.11 |          1 |     0.14 | False |
| rich                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| rich                  | infer-union              |     9.8 |        35.8 |  3.7 |    1.52 |          1 |     0.16 | False |
| rich                  | tests-infer-union        |     5.6 |         2.5 |  0.4 |    0.11 |          1 |     0.14 | False |
| rich                  | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| rich                  | types-released           |     6.1 |         2.5 |  0.4 |    0.15 |          1 |     0.19 | False |
| rich                  | types-fix-certain        |     1.6 |         1.4 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-fix-likely         |     1.6 |         1.5 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-fix-unsafe         |     2.6 |         2.3 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-basedpyright |     2.4 |         2.1 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-ty           |     2.8 |         2.4 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types-infer-pyrefly      |     6.3 |         2.8 |  0.4 |    0.16 |          1 |     0.19 | False |
| rich                  | types-infer-trace        |     1.8 |         1.6 |  0.9 |    0.15 |          1 |     0.19 | False |
| rich                  | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| urllib3               | check                    |     1.2 |         1.8 |  1.5 |     0.2 |          2 |     0.25 | False |
| urllib3               | fix-certain              |     4.5 |         5.4 |  1.2 |     0.3 |          3 |     0.37 | False |
| urllib3               | fix-likely               |     3.4 |         6.4 |  1.9 |     0.3 |          2 |      0.3 | False |
| urllib3               | fix-unsafe               |     4.6 |         6.4 |  1.4 |    0.32 |          2 |     0.37 | False |
| urllib3               | infer-basedpyright       |    12.9 |        18.2 |  1.4 |     1.0 |          1 |     0.15 | False |
| urllib3               | infer-ty                 |     6.0 |         8.1 |  1.3 |     0.4 |          2 |     0.37 | False |
| urllib3               | infer-pyrefly            |     6.0 |         7.6 |  1.3 |    0.45 |          1 |     0.19 | False |
| urllib3               | census                   |     0.6 |         0.4 |  0.7 |    0.04 |          2 |     0.25 | False |
| urllib3               | coverage                 |     0.6 |         0.9 |  1.5 |    0.17 |          2 |     0.21 | False |
| urllib3               | timing                   |     2.2 |         2.9 |  1.3 |     0.2 |          2 |     0.25 | False |
| urllib3               | traced                   |    72.5 |        19.1 |  0.3 |     0.3 |          1 |     0.41 | False |
| urllib3               | tests-released           |    67.5 |        12.3 |  0.2 |    0.19 |          1 |     0.26 | False |
| urllib3               | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.24 | False |
| urllib3               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.24 | False |
| urllib3               | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.21 | False |
| urllib3               | infer-union              |     6.2 |        15.4 |  2.5 |    0.91 |          1 |     0.16 | False |
| urllib3               | tests-infer-union        |    67.5 |        11.7 |  0.2 |    0.17 |          1 |     0.24 | False |
| urllib3               | tests                    |     0.6 |         0.5 |  0.8 |    0.11 |          1 |     0.29 | False |
| urllib3               | types-released           |     5.9 |         2.3 |  0.4 |    0.21 |          1 |     0.31 | False |
| urllib3               | types-fix-certain        |     2.2 |         1.9 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3               | types-fix-likely         |     3.2 |         2.0 |  0.6 |    0.23 |          1 |     0.26 | False |
| urllib3               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.26 | False |
| urllib3               | types-infer-basedpyright |     3.0 |         1.9 |  0.6 |    0.21 |          1 |     0.25 | False |
| urllib3               | types-infer-ty           |     3.0 |         2.0 |  0.7 |    0.21 |          1 |     0.25 | False |
| urllib3               | types-infer-pyrefly      |     5.0 |         2.3 |  0.5 |    0.21 |          1 |     0.26 | False |
| urllib3               | types-infer-trace        |     1.8 |         1.6 |  0.9 |    0.21 |          1 |     0.26 | False |
| urllib3               | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| sqlmodel              | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |      0.3 | False |
| sqlmodel              | fix-certain              |     2.0 |         3.3 |  1.6 |    0.26 |          2 |     0.31 | False |
| sqlmodel              | fix-likely               |     3.0 |         4.5 |  1.5 |     0.3 |          2 |     0.36 | False |
| sqlmodel              | fix-unsafe               |     7.1 |         5.2 |  0.7 |     0.3 |          1 |     0.36 | False |
| sqlmodel              | infer-basedpyright       |     8.2 |         7.7 |  0.9 |     0.4 |          1 |      0.5 | False |
| sqlmodel              | infer-ty                 |     9.6 |         6.3 |  0.7 |    0.43 |          1 |     0.37 | False |
| sqlmodel              | infer-pyrefly            |     8.3 |         6.3 |  0.8 |    0.36 |          1 |     0.45 | False |
| sqlmodel              | census                   |     1.2 |         1.6 |  1.3 |    0.24 |          2 |      0.3 | False |
| sqlmodel              | coverage                 |     1.6 |         0.8 |  0.5 |    0.15 |          1 |     0.19 | False |
| sqlmodel              | timing                   |     1.6 |         2.0 |  1.2 |    0.24 |          2 |      0.3 | False |
| sqlmodel              | traced                   |    10.0 |        11.1 |  1.1 |    0.33 |          1 |     0.42 | False |
| sqlmodel              | tests-released           |     9.4 |         6.4 |  0.7 |    0.24 |          1 |     0.34 | False |
| sqlmodel              | tests-fix-certain        |     7.4 |         6.7 |  0.9 |    0.21 |          1 |     0.26 | False |
| sqlmodel              | tests-fix-likely         |     9.6 |         8.2 |  0.9 |    0.21 |          1 |     0.27 | False |
| sqlmodel              | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.3 | False |
| sqlmodel              | tests-infer-basedpyright |    10.4 |         7.3 |  0.7 |    0.22 |          1 |     0.26 | False |
| sqlmodel              | tests-infer-ty           |     8.6 |         7.4 |  0.9 |    0.22 |          1 |      0.3 | False |
| sqlmodel              | tests-infer-pyrefly      |    10.3 |         7.0 |  0.7 |    0.21 |          1 |     0.26 | False |
| sqlmodel              | tests-infer-trace        |    13.1 |         7.6 |  0.6 |    0.22 |          1 |     0.26 | False |
| sqlmodel              | infer-union              |    21.5 |        22.2 |  1.0 |    0.83 |          1 |     0.22 | False |
| sqlmodel              | tests-infer-union        |    10.4 |         7.0 |  0.7 |    0.25 |          1 |      0.3 | False |
| sqlmodel              | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| marshmallow           | check                    |     1.0 |         0.2 |  0.2 |    0.03 |          1 |     0.22 | False |
| marshmallow           | fix-certain              |     2.2 |         3.0 |  1.4 |     0.3 |          2 |     0.35 | False |
| marshmallow           | fix-likely               |     2.4 |         3.2 |  1.3 |     0.3 |          2 |     0.35 | False |
| marshmallow           | fix-unsafe               |     3.4 |         3.8 |  1.1 |    0.31 |          2 |     0.36 | False |
| marshmallow           | infer-basedpyright       |     6.3 |         4.6 |  0.7 |    0.28 |          1 |     0.34 | False |
| marshmallow           | infer-ty                 |     6.5 |         4.8 |  0.7 |    0.31 |          1 |     0.36 | False |
| marshmallow           | infer-pyrefly            |     5.9 |         4.6 |  0.8 |     0.3 |          1 |     0.36 | False |
| marshmallow           | census                   |     2.8 |         1.5 |  0.5 |    0.17 |          1 |     0.22 | False |
| marshmallow           | coverage                 |     2.0 |         1.0 |  0.5 |    0.17 |          1 |      0.2 | False |
| marshmallow           | timing                   |     2.8 |         1.9 |  0.7 |    0.17 |          1 |     0.22 | False |
| marshmallow           | traced                   |     7.6 |         6.2 |  0.8 |    0.31 |          1 |     0.35 | False |
| marshmallow           | tests-released           |     1.8 |         1.5 |  0.8 |    0.08 |          1 |      0.1 | False |
| marshmallow           | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-basedpyright |     0.8 |         0.3 |  0.4 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-pyrefly      |     0.6 |         0.3 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | tests-infer-trace        |     0.6 |         0.3 |  0.5 |    0.03 |          1 |      0.1 | False |
| marshmallow           | infer-union              |     7.6 |         9.4 |  1.2 |     0.5 |          1 |     0.29 | False |
| marshmallow           | tests-infer-union        |     2.2 |         1.6 |  0.7 |    0.08 |          1 |      0.1 | False |
| marshmallow           | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| marshmallow           | types-released           |     1.8 |         1.2 |  0.7 |    0.11 |          1 |     0.14 | False |
| marshmallow           | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow           | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow           | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.12 | False |
| marshmallow           | types-infer-basedpyright |     1.2 |         0.6 |  0.5 |    0.08 |          1 |      0.1 | False |
| marshmallow           | types-infer-ty           |     1.4 |         1.2 |  0.9 |     0.1 |          1 |      0.1 | False |
| marshmallow           | types-infer-pyrefly      |     0.8 |         0.5 |  0.6 |    0.08 |          1 |      0.1 | False |
| marshmallow           | types-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.12 | False |
| marshmallow           | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| textual               | check                    |     5.0 |        11.9 |  2.4 |    0.45 |          2 |     0.54 | False |
| textual               | fix-certain              |     8.4 |        23.2 |  2.8 |    0.57 |          3 |      0.7 | False |
| textual               | fix-likely               |     8.8 |        28.2 |  3.2 |    0.59 |          3 |     0.71 | False |
| textual               | fix-unsafe               |    10.2 |        30.9 |  3.0 |    0.57 |          3 |     0.67 | False |
| textual               | infer-basedpyright       |    51.0 |        83.6 |  1.6 |    2.11 |          1 |     0.25 | False |
| textual               | infer-ty                 |    30.7 |        55.7 |  1.8 |    1.42 |          1 |     0.24 | False |
| textual               | infer-pyrefly            |    22.7 |        49.2 |  2.2 |    1.49 |          1 |     0.24 | False |
| textual               | census                   |     4.8 |         2.6 |  0.5 |    0.07 |          2 |     0.54 | False |
| textual               | coverage                 |     1.2 |         3.1 |  2.6 |    0.26 |          3 |     0.32 | False |
| textual               | timing                   |     9.8 |        15.5 |  1.6 |    0.45 |          2 |     0.54 | False |
| pdm                   | check                    |     2.8 |         5.4 |  1.9 |    0.51 |          2 |     0.61 | False |
| pdm                   | fix-certain              |     8.8 |        16.7 |  1.9 |    0.55 |          2 |     0.66 | False |
| pdm                   | fix-likely               |    14.0 |        23.1 |  1.7 |     0.6 |          2 |     0.74 | False |
| pdm                   | fix-unsafe               |    13.6 |        21.2 |  1.6 |    0.58 |          2 |     0.71 | False |
| pdm                   | infer-basedpyright       |    28.9 |        59.3 |  2.1 |    2.63 |          1 |     0.36 | False |
| pdm                   | infer-ty                 |    30.9 |        35.6 |  1.2 |    1.18 |          1 |     0.37 | False |
| pdm                   | infer-pyrefly            |    21.0 |        31.2 |  1.5 |    1.26 |          1 |     0.41 | False |
| pdm                   | census                   |     1.8 |         0.6 |  0.3 |    0.05 |          2 |     0.61 | False |
| pdm                   | coverage                 |     1.0 |         1.8 |  1.8 |    0.21 |          2 |     0.26 | False |
| pdm                   | timing                   |     7.8 |        10.5 |  1.3 |    0.51 |          2 |     0.62 | False |
| pdm                   | traced                   |    38.3 |       147.8 |  3.9 |    1.62 |          5 |     1.92 | False |
| pdm                   | tests-released           |    11.6 |        70.7 |  6.1 |    1.21 |          7 |     1.51 | False |
| pdm                   | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     1.51 | False |
| pdm                   | infer-union              |    24.6 |        93.6 |  3.8 |    2.58 |          3 |     0.74 | False |
| pdm                   | tests-infer-union        |    14.4 |        84.3 |  5.9 |     1.2 |          7 |     1.51 | False |
| pdm                   | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| strawberry-graphql    | check                    |     2.6 |         5.3 |  2.0 |    0.41 |          3 |      0.5 | False |
| strawberry-graphql    | fix-certain              |    11.2 |        17.9 |  1.6 |    0.54 |          2 |     0.65 | False |
| strawberry-graphql    | fix-likely               |    14.8 |        24.2 |  1.6 |    0.68 |          3 |     0.82 | False |
| strawberry-graphql    | fix-unsafe               |    25.8 |        26.0 |  1.0 |    0.66 |          2 |      0.8 | False |
| strawberry-graphql    | infer-basedpyright       |    32.6 |        70.2 |  2.2 |    2.98 |          1 |     0.42 | False |
| strawberry-graphql    | infer-ty                 |    20.9 |        35.1 |  1.7 |    1.32 |          1 |     0.44 | False |
| strawberry-graphql    | infer-pyrefly            |    16.5 |        28.0 |  1.7 |    1.35 |          1 |     0.24 | False |
| strawberry-graphql    | census                   |     0.6 |         0.5 |  0.8 |    0.04 |          3 |      0.5 | False |
| strawberry-graphql    | coverage                 |     1.0 |         2.0 |  2.0 |     0.2 |          2 |     0.25 | False |
| strawberry-graphql    | timing                   |     9.2 |        11.6 |  1.3 |    0.41 |          2 |      0.5 | False |
| strawberry-graphql    | traced                   |    26.5 |       121.9 |  4.6 |    1.52 |          7 |      1.9 | False |
| strawberry-graphql    | tests-released           |    11.4 |        70.7 |  6.2 |    1.27 |          8 |     1.59 | False |
| strawberry-graphql    | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.55 | False |
| strawberry-graphql    | infer-union              |    30.2 |       122.0 |  4.0 |     2.7 |          1 |     0.43 | False |
| strawberry-graphql    | tests-infer-union        |    13.2 |        77.2 |  5.8 |    1.25 |          8 |     1.55 | False |
| strawberry-graphql    | tests                    |     0.6 |         0.5 |  0.8 |    0.11 |          1 |     0.12 | False |
| strawberry-graphql    | types-released           |     3.8 |         2.2 |  0.6 |    0.22 |          1 |     0.29 | False |
| strawberry-graphql    | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.24 | False |
| strawberry-graphql    | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.24 | False |
| strawberry-graphql    | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.24 | False |
| strawberry-graphql    | types-infer-basedpyright |     4.0 |         2.2 |  0.6 |    0.22 |          1 |     0.24 | False |
| strawberry-graphql    | types-infer-ty           |     2.2 |         1.7 |  0.8 |    0.19 |          1 |     0.27 | False |
| strawberry-graphql    | types-infer-pyrefly      |     2.0 |         1.7 |  0.8 |    0.19 |          1 |     0.24 | False |
| strawberry-graphql    | types-infer-trace        |     1.7 |         1.4 |  0.8 |    0.21 |          1 |     0.26 | False |
| strawberry-graphql    | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| pygments              | check                    |     1.8 |         0.3 |  0.2 |    0.05 |          3 |     0.55 | False |
| pygments              | fix-certain              |    10.0 |        26.4 |  2.6 |    0.57 |          4 |     0.71 | False |
| pygments              | fix-likely               |    18.1 |        35.5 |  2.0 |    0.61 |          3 |     0.74 | False |
| pygments              | fix-unsafe               |    22.9 |        37.3 |  1.6 |    0.63 |          3 |     0.76 | False |
| pygments              | infer-basedpyright       |    46.3 |        90.9 |  2.0 |    2.57 |          3 |     0.81 | False |
| pygments              | infer-ty                 |    23.2 |        49.6 |  2.1 |    1.17 |          1 |     0.41 | False |
| pygments              | infer-pyrefly            |    24.1 |        45.5 |  1.9 |    0.69 |          1 |     0.41 | False |
| pygments              | census                   |     6.2 |        12.5 |  2.0 |    0.45 |          3 |     0.55 | False |
| pygments              | coverage                 |     1.2 |         3.5 |  2.9 |     0.3 |          3 |     0.37 | False |
| pygments              | timing                   |    13.2 |        19.2 |  1.5 |    0.45 |          2 |     0.55 | False |
| pygments              | traced                   |    71.0 |        62.9 |  0.9 |    0.72 |          1 |     0.89 | False |
| pygments              | tests-released           |    14.2 |        12.6 |  0.9 |    0.29 |          1 |     0.37 | False |
| pygments              | tests-fix-certain        |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-fix-likely         |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-basedpyright |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| pygments              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| pygments              | infer-union              |   150.8 |       223.3 |  1.5 |    1.98 |          1 |     0.82 | False |
| pygments              | tests-infer-union        |    20.2 |        16.3 |  0.8 |    0.28 |          1 |     0.36 | False |
| pygments              | tests                    |     2.3 |         1.4 |  0.6 |    0.11 |          1 |     0.12 | False |
| streamlink            | check                    |     1.8 |         5.0 |  2.8 |    0.34 |          3 |     0.42 | False |
| streamlink            | fix-certain              |     9.4 |        20.6 |  2.2 |    0.45 |          3 |     0.56 | False |
| streamlink            | fix-likely               |    19.1 |        28.0 |  1.5 |    0.52 |          3 |     0.62 | False |
| streamlink            | fix-unsafe               |     9.6 |        24.0 |  2.5 |    0.46 |          2 |     0.56 | False |
| streamlink            | infer-basedpyright       |    51.3 |        76.5 |  1.5 |    2.35 |          1 |     1.18 | False |
| streamlink            | infer-ty                 |    33.9 |        39.7 |  1.2 |    1.05 |          1 |     0.62 | False |
| streamlink            | infer-pyrefly            |    28.8 |        37.1 |  1.3 |    1.15 |          1 |     0.71 | False |
| streamlink            | census                   |     1.0 |         0.7 |  0.7 |    0.06 |          3 |     0.42 | False |
| streamlink            | coverage                 |     0.8 |         1.6 |  2.0 |    0.23 |          3 |      0.3 | False |
| streamlink            | timing                   |     9.2 |        14.0 |  1.5 |    0.34 |          2 |     0.42 | False |
| streamlink            | traced                   |    55.2 |        45.4 |  0.8 |    0.55 |          1 |     0.67 | False |
| streamlink            | tests-released           |    30.9 |        14.1 |  0.5 |     0.2 |          1 |     0.26 | False |
| streamlink            | tests-fix-certain        |     1.0 |         0.2 |  0.2 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.25 | False |
| streamlink            | infer-union              |    58.8 |       148.1 |  2.5 |    2.09 |          1 |     1.03 | False |
| streamlink            | tests-infer-union        |    15.4 |        12.5 |  0.8 |    0.21 |          1 |     0.25 | False |
| streamlink            | tests                    |     1.0 |         0.7 |  0.7 |    0.11 |          1 |     0.12 | False |
| streamlink            | types-released           |    15.1 |         7.7 |  0.5 |    0.37 |          1 |      0.5 | False |
| streamlink            | types-fix-certain        |    13.6 |         8.0 |  0.6 |    0.37 |          1 |     0.46 | False |
| streamlink            | types-fix-likely         |     8.4 |         7.3 |  0.9 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-fix-unsafe         |    11.0 |         7.4 |  0.7 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-basedpyright |     8.8 |         7.0 |  0.8 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-ty           |     6.2 |         5.9 |  1.0 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-pyrefly      |     6.0 |         5.7 |  1.0 |    0.36 |          1 |     0.45 | False |
| streamlink            | types-infer-trace        |    14.1 |         8.1 |  0.6 |    0.36 |          1 |     0.45 | False |
| streamlink            | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| sphinx                | check                    |     5.2 |        15.1 |  2.9 |     0.5 |          3 |     0.59 | False |
| sphinx                | fix-certain              |     9.5 |        32.0 |  3.4 |    0.68 |          4 |     0.81 | False |
| sphinx                | fix-likely               |    21.4 |        56.9 |  2.7 |    0.87 |          3 |     1.02 | False |
| sphinx                | fix-unsafe               |    18.2 |        51.5 |  2.8 |    0.79 |          3 |     0.91 | False |
| sphinx                | infer-basedpyright       |    49.7 |       128.0 |  2.6 |    3.81 |          1 |     2.26 | False |
| sphinx                | infer-ty                 |    46.7 |        79.1 |  1.7 |    1.72 |          1 |     0.69 | False |
| sphinx                | infer-pyrefly            |    41.1 |        73.3 |  1.8 |    1.68 |          1 |     0.56 | False |
| sphinx                | census                   |     5.8 |         2.4 |  0.4 |    0.08 |          3 |     0.59 | False |
| sphinx                | coverage                 |     1.4 |         3.6 |  2.6 |    0.29 |          3 |     0.36 | False |
| sphinx                | timing                   |    14.8 |        24.0 |  1.6 |     0.5 |          2 |     0.59 | False |
| sphinx                | traced                   |    35.6 |       195.8 |  5.5 |    1.69 |          8 |     2.12 | False |
| sphinx                | tests-released           |    13.2 |        97.0 |  7.3 |    1.34 |          8 |     1.69 | False |
| sphinx                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.66 | False |
| sphinx                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     1.65 | False |
| sphinx                | infer-union              |    38.1 |       163.4 |  4.3 |    3.45 |          5 |     4.22 | False |
| sphinx                | tests-infer-union        |    14.6 |       103.2 |  7.1 |    1.35 |          8 |     1.69 | False |
| sphinx                | tests                    |     0.8 |         0.5 |  0.6 |    0.12 |          1 |     0.12 | False |
| sphinx                | types-released           |    16.4 |         7.3 |  0.4 |    0.29 |          1 |     0.41 | False |
| sphinx                | types-fix-certain        |     6.6 |         6.2 |  0.9 |    0.27 |          1 |     0.34 | False |
| sphinx                | types-fix-likely         |     7.2 |         6.5 |  0.9 |    0.27 |          1 |     0.34 | False |
| sphinx                | types-fix-unsafe         |     0.8 |         0.4 |  0.5 |    0.04 |          1 |     0.41 | False |
| sphinx                | types-infer-basedpyright |     8.7 |         6.8 |  0.8 |    0.28 |          1 |     0.32 | False |
| sphinx                | types-infer-ty           |     8.7 |         6.1 |  0.7 |    0.25 |          1 |     0.32 | False |
| sphinx                | types-infer-pyrefly      |    12.3 |         7.3 |  0.6 |    0.28 |          1 |     0.36 | False |
| sphinx                | types-infer-trace        |     4.7 |         4.3 |  0.9 |    0.27 |          1 |     0.36 | False |
| sphinx                | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| tox                   | check                    |     2.0 |         3.9 |  1.9 |    0.26 |          2 |     0.32 | False |
| tox                   | fix-certain              |     8.3 |        11.6 |  1.4 |    0.34 |          3 |     0.42 | False |
| tox                   | fix-likely               |     8.3 |        15.1 |  1.8 |    0.42 |          3 |      0.5 | False |
| tox                   | fix-unsafe               |     8.2 |        13.5 |  1.6 |    0.37 |          2 |     0.47 | False |
| tox                   | infer-basedpyright       |    13.6 |        39.1 |  2.9 |    2.18 |          1 |     0.31 | False |
| tox                   | infer-ty                 |     8.4 |        14.5 |  1.7 |    0.37 |          1 |     0.22 | False |
| tox                   | infer-pyrefly            |    13.1 |        16.2 |  1.2 |    0.43 |          1 |     0.26 | False |
| tox                   | census                   |     0.8 |         0.7 |  0.9 |    0.04 |          2 |     0.32 | False |
| tox                   | coverage                 |     0.8 |         1.4 |  1.7 |    0.19 |          2 |     0.24 | False |
| tox                   | timing                   |     5.0 |         7.5 |  1.5 |    0.26 |          2 |     0.32 | False |
| tox                   | traced                   |    25.2 |       141.6 |  5.6 |    1.54 |          7 |     2.02 | False |
| tox                   | tests-released           |    16.8 |        89.6 |  5.3 |    1.39 |          8 |      1.7 | False |
| tox                   | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      1.7 | False |
| tox                   | infer-union              |     7.8 |        15.3 |  2.0 |    0.43 |          1 |     0.17 | False |
| tox                   | tests-infer-union        |    21.0 |       121.1 |  5.8 |     1.4 |          7 |      1.7 | False |
| tox                   | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          1 |     0.12 | False |
| trio                  | check                    |     2.4 |         5.5 |  2.3 |    0.35 |          2 |     0.42 | False |
| trio                  | fix-certain              |    12.4 |        18.0 |  1.5 |     0.5 |          2 |      0.6 | False |
| trio                  | fix-likely               |    16.5 |        26.6 |  1.6 |     0.7 |          3 |     0.84 | False |
| trio                  | fix-unsafe               |     9.1 |        20.5 |  2.3 |    0.57 |          2 |     0.67 | False |
| trio                  | infer-basedpyright       |    16.4 |        52.0 |  3.2 |    2.38 |          1 |     0.34 | False |
| trio                  | infer-ty                 |    25.9 |        38.1 |  1.5 |    1.29 |          1 |     0.48 | False |
| trio                  | infer-pyrefly            |    11.8 |        25.7 |  2.2 |    1.22 |          2 |     0.71 | False |
| trio                  | census                   |     1.6 |         1.1 |  0.7 |    0.05 |          2 |     0.42 | False |
| trio                  | coverage                 |     1.0 |         2.0 |  2.0 |    0.22 |          2 |     0.27 | False |
| trio                  | timing                   |     6.8 |         9.8 |  1.4 |    0.35 |          2 |     0.42 | False |
| trio                  | traced                   |    90.7 |        71.0 |  0.8 |    0.65 |          1 |     0.84 | False |
| trio                  | tests-released           |    92.1 |        44.6 |  0.5 |    0.62 |          1 |     0.81 | False |
| trio                  | tests-fix-certain        |    67.6 |        42.2 |  0.6 |    0.63 |          1 |     0.76 | False |
| trio                  | tests-fix-likely         |    69.8 |        42.7 |  0.6 |    0.64 |          1 |     0.76 | False |
| trio                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.77 | False |
| trio                  | tests-infer-basedpyright |    57.0 |        39.3 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio                  | tests-infer-ty           |    54.0 |        39.2 |  0.7 |    0.61 |          1 |     0.77 | False |
| trio                  | tests-infer-pyrefly      |    60.3 |        39.8 |  0.7 |    0.61 |          1 |     0.76 | False |
| trio                  | tests-infer-trace        |    54.0 |        39.7 |  0.7 |    0.57 |          1 |     0.71 | False |
| trio                  | infer-union              |    43.4 |        67.9 |  1.6 |    2.19 |          1 |     0.34 | False |
| trio                  | tests-infer-union        |    78.4 |        43.9 |  0.6 |    0.61 |          1 |     0.77 | False |
| trio                  | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| trio                  | types-released           |     1.6 |         2.4 |  1.5 |    0.27 |          2 |     0.31 | False |
| trio                  | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          2 |     0.34 | False |
| trio                  | types-fix-likely         |     1.8 |         2.5 |  1.4 |    0.24 |          2 |      0.3 | False |
| trio                  | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.34 | False |
| trio                  | types-infer-basedpyright |     1.4 |         2.4 |  1.7 |    0.25 |          2 |      0.3 | False |
| trio                  | types-infer-ty           |     1.2 |         2.1 |  1.8 |    0.25 |          2 |     0.31 | False |
| trio                  | types-infer-pyrefly      |     1.0 |         1.8 |  1.8 |    0.24 |          2 |     0.34 | False |
| trio                  | types-infer-trace        |     1.2 |         2.0 |  1.7 |    0.24 |          2 |     0.34 | False |
| trio                  | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| langchain-core        | check                    |     0.8 |         0.2 |  0.2 |    0.04 |          2 |     0.51 | False |
| langchain-core        | fix-certain              |    11.0 |        21.3 |  1.9 |     0.6 |          2 |     0.75 | False |
| langchain-core        | fix-likely               |    16.9 |        34.8 |  2.1 |    0.86 |          2 |     1.06 | False |
| langchain-core        | fix-unsafe               |    17.9 |        28.9 |  1.6 |    0.68 |          3 |     0.82 | False |
| langchain-core        | infer-basedpyright       |    57.9 |       101.3 |  1.7 |    3.45 |          1 |     0.59 | False |
| langchain-core        | infer-ty                 |    18.9 |        38.9 |  2.1 |    0.88 |          1 |     0.97 | False |
| langchain-core        | infer-pyrefly            |    21.0 |        45.7 |  2.2 |    1.78 |          1 |     0.53 | False |
| langchain-core        | census                   |     4.8 |         8.4 |  1.8 |    0.41 |          2 |     0.51 | False |
| langchain-core        | coverage                 |     1.0 |         2.4 |  2.4 |    0.24 |          3 |      0.3 | False |
| langchain-core        | timing                   |     8.6 |        13.6 |  1.6 |    0.41 |          2 |     0.51 | False |
| langchain-core        | traced                   |    23.8 |        81.4 |  3.4 |    1.48 |          4 |     1.86 | False |
| langchain-core        | tests-released           |    14.2 |        51.2 |  3.6 |    1.19 |          4 |     1.49 | False |
| langchain-core        | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          4 |     1.49 | False |
| langchain-core        | infer-union              |    19.4 |        42.6 |  2.2 |    0.88 |          3 |     1.09 | False |
| langchain-core        | tests-infer-union        |     8.0 |        35.5 |  4.4 |    1.17 |          6 |     1.44 | False |
| langchain-core        | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| langchain-core        | types-released           |     8.7 |         4.5 |  0.5 |    0.28 |          1 |     0.39 | False |
| langchain-core        | types-fix-certain        |     4.4 |         4.1 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-fix-likely         |     6.0 |         5.3 |  0.9 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-fix-unsafe         |     0.4 |         0.3 |  0.7 |    0.04 |          1 |     0.39 | False |
| langchain-core        | types-infer-basedpyright |     4.0 |         3.5 |  0.9 |    0.29 |          1 |     0.34 | False |
| langchain-core        | types-infer-ty           |     6.2 |         4.0 |  0.6 |    0.27 |          1 |     0.34 | False |
| langchain-core        | types-infer-pyrefly      |     5.9 |         4.5 |  0.8 |    0.27 |          1 |     0.32 | False |
| langchain-core        | types-infer-trace        |     4.6 |         3.8 |  0.8 |    0.27 |          1 |     0.35 | False |
| langchain-core        | types                    |     0.8 |         0.3 |  0.4 |    0.03 |          1 |     0.04 | False |
| matplotlib            | check                    |    26.8 |        78.4 |  2.9 |    1.74 |          3 |     1.88 | False |
| matplotlib            | fix-certain              |    87.3 |       244.0 |  2.8 |    2.08 |          2 |      2.3 | False |
| matplotlib            | fix-likely               |   123.0 |       310.2 |  2.5 |     2.3 |          3 |     2.52 | False |
| matplotlib            | fix-unsafe               |   111.8 |       279.5 |  2.5 |    2.27 |          3 |     2.54 | False |
| matplotlib            | infer-basedpyright       |   263.9 |       587.6 |  2.2 |    7.92 |          1 |     3.28 | False |
| matplotlib            | infer-ty                 |   198.6 |       436.7 |  2.2 |    4.31 |          1 |     1.64 | False |
| matplotlib            | infer-pyrefly            |   159.1 |       404.9 |  2.5 |     4.8 |          1 |     2.82 | False |
| matplotlib            | census                   |    30.2 |         5.2 |  0.2 |    0.17 |          3 |     1.88 | False |
| matplotlib            | coverage                 |     2.4 |         6.9 |  2.9 |    0.48 |          3 |      0.6 | False |
| matplotlib            | timing                   |   139.4 |       189.5 |  1.4 |    1.74 |          2 |     1.86 | False |
| healthchecks          | check                    |     2.2 |         0.2 |  0.1 |    0.05 |          3 |     0.75 | False |
| healthchecks          | fix-certain              |    12.5 |        31.5 |  2.5 |    0.83 |          3 |     0.95 | False |
| healthchecks          | fix-likely               |    22.1 |        58.2 |  2.6 |    1.08 |          3 |     1.24 | False |
| healthchecks          | fix-unsafe               |    16.9 |        43.7 |  2.6 |    0.94 |          3 |     1.06 | False |
| healthchecks          | infer-basedpyright       |    51.2 |       115.1 |  2.2 |    3.42 |          1 |      1.4 | False |
| healthchecks          | infer-ty                 |    42.3 |        74.0 |  1.7 |    1.64 |          1 |     0.65 | False |
| healthchecks          | infer-pyrefly            |    39.1 |        72.3 |  1.8 |    1.85 |          1 |     0.73 | False |
| healthchecks          | census                   |     4.2 |        10.3 |  2.5 |    0.65 |          3 |     0.75 | False |
| healthchecks          | coverage                 |     2.2 |         3.7 |  1.7 |    0.24 |          2 |     0.29 | False |
| healthchecks          | timing                   |    14.2 |        21.7 |  1.5 |    0.65 |          2 |     0.75 | False |
| healthchecks          | traced                   |    51.9 |        70.5 |  1.4 |    0.98 |          2 |     1.11 | False |
| healthchecks          | tests-released           |    22.1 |        17.5 |  0.8 |    0.18 |          1 |     0.17 | False |
| healthchecks          | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.22 | False |
| healthchecks          | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| healthchecks          | infer-union              |    66.6 |       161.9 |  2.4 |    2.68 |          1 |     1.11 | False |
| healthchecks          | tests-infer-union        |    22.6 |        18.5 |  0.8 |    0.17 |          1 |     0.17 | False |
| healthchecks          | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| healthchecks          | types-released           |    12.7 |         5.5 |  0.4 |    0.33 |          1 |     0.44 | False |
| healthchecks          | types-fix-certain        |     4.8 |         4.4 |  0.9 |    0.33 |          1 |     0.36 | False |
| healthchecks          | types-fix-likely         |     6.4 |         4.7 |  0.7 |    0.28 |          1 |     0.41 | False |
| healthchecks          | types-fix-unsafe         |     0.4 |         0.3 |  0.7 |    0.04 |          1 |     0.41 | False |
| healthchecks          | types-infer-basedpyright |     5.7 |         5.0 |  0.9 |    0.33 |          1 |     0.35 | False |
| healthchecks          | types-infer-ty           |     8.3 |         4.8 |  0.6 |    0.29 |          1 |     0.35 | False |
| healthchecks          | types-infer-pyrefly      |     6.7 |         4.9 |  0.7 |    0.28 |          1 |     0.36 | False |
| healthchecks          | types-infer-trace        |     8.4 |         5.3 |  0.6 |    0.34 |          1 |     0.04 | False |
| healthchecks          | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| mealie                | check                    |    13.6 |        24.2 |  1.8 |    1.99 |          2 |     2.27 | False |
| mealie                | fix-certain              |    55.2 |        69.0 |  1.2 |    2.45 |          1 |      2.8 | False |
| mealie                | fix-likely               |    54.1 |        88.4 |  1.6 |    2.55 |          2 |     2.94 | False |
| mealie                | fix-unsafe               |    60.8 |        88.7 |  1.5 |    2.55 |          2 |     2.92 | False |
| mealie                | infer-basedpyright       |   113.0 |       202.6 |  1.8 |    6.25 |          1 |     1.47 | False |
| mealie                | infer-ty                 |    66.1 |       118.0 |  1.8 |    4.49 |          1 |     1.47 | False |
| mealie                | infer-pyrefly            |    59.3 |        93.2 |  1.6 |    2.56 |          1 |     1.47 | False |
| mealie                | census                   |     1.6 |         1.2 |  0.7 |    0.05 |          2 |     2.27 | False |
| mealie                | coverage                 |     1.0 |         2.1 |  2.1 |    0.23 |          3 |      0.3 | False |
| mealie                | timing                   |    44.7 |        46.0 |  1.0 |    1.97 |          1 |     2.29 | False |
| mealie                | traced                   |   129.4 |       423.2 |  3.3 |    4.56 |          5 |      5.7 | False |
| mealie                | tests-released           |    77.7 |       318.4 |  4.1 |    3.97 |          2 |      9.4 | False |
| mealie                | tests-fix-certain        |     0.4 |         0.1 |  0.2 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     4.96 | False |
| mealie                | infer-union              |    81.5 |       256.6 |  3.1 |    6.26 |          2 |     2.95 | False |
| mealie                | tests-infer-union        |    80.3 |       314.0 |  3.9 |    4.11 |          5 |     5.17 | False |
| mealie                | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| mealie                | types-released           |     2.2 |         2.0 |  0.9 |    0.21 |          1 |     0.27 | False |
| mealie                | types-fix-certain        |     2.8 |         2.0 |  0.7 |    0.19 |          1 |     0.24 | False |
| mealie                | types-fix-likely         |     2.8 |         2.0 |  0.7 |    0.18 |          1 |     0.21 | False |
| mealie                | types-fix-unsafe         |     1.2 |         0.9 |  0.8 |    0.14 |          1 |     0.17 | False |
| mealie                | types-infer-basedpyright |     3.8 |         2.5 |  0.7 |     0.2 |          1 |     0.21 | False |
| mealie                | types-infer-ty           |     2.4 |         2.0 |  0.8 |    0.17 |          1 |     0.27 | False |
| mealie                | types-infer-pyrefly      |     3.1 |         2.1 |  0.7 |    0.17 |          1 |     0.21 | False |
| mealie                | types-infer-trace        |     3.0 |         2.2 |  0.7 |     0.2 |          1 |     0.22 | False |
| mealie                | types                    |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.04 | False |
| llms-from-scratch     | check                    |     9.6 |        17.4 |  1.8 |    0.76 |          2 |     0.94 | False |
| llms-from-scratch     | fix-certain              |    17.4 |        34.7 |  2.0 |    0.89 |          2 |      1.1 | False |
| llms-from-scratch     | fix-likely               |    20.1 |        42.9 |  2.1 |    1.01 |          2 |     1.24 | False |
| llms-from-scratch     | fix-unsafe               |    21.4 |        42.1 |  2.0 |    0.95 |          2 |     1.16 | False |
| llms-from-scratch     | infer-basedpyright       |    37.6 |        55.6 |  1.5 |    0.96 |          1 |     0.59 | False |
| llms-from-scratch     | infer-ty                 |    41.3 |        55.7 |  1.3 |    0.97 |          1 |     0.59 | False |
| llms-from-scratch     | infer-pyrefly            |    40.3 |        57.3 |  1.4 |    1.02 |          1 |     0.62 | False |
| llms-from-scratch     | census                   |     2.2 |         2.0 |  0.9 |    0.08 |          2 |     0.94 | False |
| llms-from-scratch     | coverage                 |     1.0 |         2.5 |  2.5 |    0.28 |          3 |     0.35 | False |
| llms-from-scratch     | timing                   |    27.4 |        31.4 |  1.1 |    0.76 |          1 |     0.94 | False |
| readthedocs           | check                    |    54.5 |        62.3 |  1.1 |     2.3 |          3 |     1.64 | False |
| readthedocs           | fix-certain              |    43.5 |        98.1 |  2.3 |    2.53 |          3 |     1.88 | False |
| readthedocs           | fix-likely               |    53.7 |       141.1 |  2.6 |    3.09 |          3 |     2.27 | False |
| readthedocs           | fix-unsafe               |    56.7 |       145.4 |  2.6 |    2.99 |          3 |      2.1 | False |
| readthedocs           | infer-basedpyright       |   142.4 |       313.2 |  2.2 |     6.8 |          1 |     1.15 | False |
| readthedocs           | infer-ty                 |    97.0 |       190.4 |  2.0 |    4.17 |          1 |     0.75 | False |
| readthedocs           | infer-pyrefly            |   109.2 |       201.0 |  1.8 |    4.54 |          1 |     1.12 | False |
| readthedocs           | census                   |     3.4 |         3.2 |  0.9 |     0.1 |          3 |     1.64 | False |
| readthedocs           | coverage                 |     1.8 |         5.0 |  2.8 |    0.35 |          3 |     0.42 | False |
| readthedocs           | timing                   |    56.5 |        75.4 |  1.3 |    2.24 |          2 |     1.65 | False |
| polar                 | check                    |     0.6 |         0.3 |  0.5 |    0.08 |          3 |     1.32 | False |
| polar                 | fix-certain              |    27.2 |        86.1 |  3.2 |    1.41 |          3 |     1.62 | False |
| polar                 | fix-likely               |    45.9 |       137.5 |  3.0 |    1.89 |          4 |     2.22 | False |
| polar                 | fix-unsafe               |    31.8 |       101.2 |  3.2 |    1.68 |          3 |     1.96 | False |
| polar                 | infer-basedpyright       |   174.3 |       303.8 |  1.7 |    4.95 |          1 |     2.36 | False |
| polar                 | infer-ty                 |    68.8 |       175.7 |  2.6 |     3.2 |          1 |     1.28 | False |
| polar                 | infer-pyrefly            |    78.3 |       167.6 |  2.1 |     3.5 |          1 |     1.42 | False |
| polar                 | census                   |    14.4 |        33.9 |  2.4 |    1.13 |          3 |     1.32 | False |
| polar                 | coverage                 |     2.4 |         7.6 |  3.2 |    0.46 |          4 |     0.57 | False |
| polar                 | timing                   |    39.0 |        59.0 |  1.5 |    1.13 |          2 |     1.32 | False |
| beets                 | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     0.36 | False |
| beets                 | fix-certain              |     6.0 |        10.9 |  1.8 |    0.37 |          2 |     0.46 | False |
| beets                 | fix-likely               |     6.6 |        14.8 |  2.2 |    0.45 |          2 |     0.55 | False |
| beets                 | fix-unsafe               |    12.8 |        16.4 |  1.3 |    0.48 |          2 |     0.49 | False |
| beets                 | infer-basedpyright       |    19.8 |        37.7 |  1.9 |    1.71 |          2 |      0.5 | False |
| beets                 | infer-ty                 |     9.8 |        18.3 |  1.9 |    0.72 |          2 |     0.59 | False |
| beets                 | infer-pyrefly            |    11.2 |        17.7 |  1.6 |    0.82 |          1 |     0.24 | False |
| beets                 | census                   |     2.8 |         4.6 |  1.6 |     0.3 |          2 |     0.36 | False |
| beets                 | coverage                 |     0.8 |         1.5 |  1.9 |     0.2 |          2 |     0.25 | False |
| beets                 | timing                   |     4.4 |         6.4 |  1.5 |    0.29 |          2 |     0.36 | False |
| beets                 | traced                   |    21.9 |        93.7 |  4.3 |    1.94 |          6 |     2.56 | False |
| beets                 | tests-released           |    21.1 |        78.1 |  3.7 |     1.8 |          1 |      2.9 | False |
| beets                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          5 |     2.25 | False |
| beets                 | infer-union              |    16.0 |        41.2 |  2.6 |    1.68 |          2 |      0.5 | False |
| beets                 | tests-infer-union        |    13.0 |        78.0 |  6.0 |    1.82 |          8 |     2.24 | False |
| beets                 | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          1 |     0.12 | False |
| beets                 | types-released           |     6.4 |         4.0 |  0.6 |    0.24 |          1 |     0.32 | False |
| beets                 | types-fix-certain        |     3.6 |         3.3 |  0.9 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-likely         |     3.8 |         3.5 |  0.9 |    0.22 |          1 |     0.27 | False |
| beets                 | types-fix-unsafe         |     1.0 |         0.7 |  0.7 |    0.11 |          1 |     0.27 | False |
| beets                 | types-infer-basedpyright |     3.8 |         3.4 |  0.9 |    0.22 |          1 |     0.27 | False |
| beets                 | types-infer-ty           |     7.3 |         4.0 |  0.5 |    0.24 |          1 |     0.27 | False |
| beets                 | types-infer-pyrefly      |     4.4 |         3.3 |  0.7 |    0.21 |          1 |     0.26 | False |
| beets                 | types-infer-trace        |     4.0 |         2.9 |  0.7 |    0.22 |          1 |      0.3 | False |
| beets                 | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| ctfd                  | check                    |     3.0 |         5.2 |  1.7 |     0.5 |          2 |     0.62 | False |
| ctfd                  | fix-certain              |     7.4 |        14.2 |  1.9 |    0.59 |          2 |     0.72 | False |
| ctfd                  | fix-likely               |    10.4 |        18.9 |  1.8 |    0.63 |          2 |     0.77 | False |
| ctfd                  | fix-unsafe               |     9.6 |        19.0 |  2.0 |    0.63 |          2 |     0.77 | False |
| ctfd                  | infer-basedpyright       |    23.6 |        45.6 |  1.9 |     2.2 |          1 |     0.39 | False |
| ctfd                  | infer-ty                 |    19.3 |        24.6 |  1.3 |    0.91 |          1 |     0.39 | False |
| ctfd                  | infer-pyrefly            |    13.8 |        25.1 |  1.8 |    1.01 |          1 |     0.39 | False |
| ctfd                  | census                   |     1.6 |         0.5 |  0.3 |    0.05 |          2 |     0.62 | False |
| ctfd                  | coverage                 |     1.0 |         1.6 |  1.6 |     0.2 |          2 |     0.25 | False |
| ctfd                  | timing                   |     8.0 |        10.7 |  1.3 |     0.5 |          2 |     0.62 | False |
| babybuddy             | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |      0.8 | False |
| babybuddy             | fix-certain              |    11.8 |        19.9 |  1.7 |     0.8 |          2 |     0.96 | False |
| babybuddy             | fix-likely               |    16.3 |        28.7 |  1.8 |     0.9 |          2 |     1.09 | False |
| babybuddy             | fix-unsafe               |    15.2 |        24.9 |  1.6 |    0.84 |          3 |     1.01 | False |
| babybuddy             | infer-basedpyright       |    17.0 |        30.4 |  1.8 |     1.0 |          1 |     0.58 | False |
| babybuddy             | infer-ty                 |    16.0 |        29.4 |  1.8 |    0.91 |          1 |     0.54 | False |
| babybuddy             | infer-pyrefly            |    17.6 |        31.4 |  1.8 |    0.91 |          1 |     0.54 | False |
| babybuddy             | census                   |     4.2 |         7.2 |  1.7 |    0.66 |          2 |      0.8 | False |
| babybuddy             | coverage                 |     1.0 |         1.9 |  1.9 |    0.21 |          2 |     0.26 | False |
| babybuddy             | timing                   |    35.1 |        19.6 |  0.6 |    0.68 |          1 |     0.82 | False |
| babybuddy             | tests-released           |    54.1 |        38.5 |  0.7 |    0.25 |          1 |     0.32 | False |
| babybuddy             | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-infer-pyrefly      |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.32 | False |
| babybuddy             | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| babybuddy             | infer-union              |    24.7 |        37.0 |  1.5 |    1.01 |          1 |     0.59 | False |
| babybuddy             | tests-infer-union        |    44.5 |        36.8 |  0.8 |    0.23 |          1 |     0.29 | False |
| babybuddy             | tests                    |     0.8 |         0.7 |  0.9 |    0.11 |          1 |     0.12 | False |
| inventree             | check                    |    17.8 |        46.2 |  2.6 |    1.96 |          2 |     2.27 | False |
| inventree             | fix-certain              |    50.7 |       115.9 |  2.3 |    2.35 |          3 |     2.72 | False |
| inventree             | fix-likely               |    83.8 |       182.1 |  2.2 |    2.65 |          2 |     3.11 | False |
| inventree             | fix-unsafe               |    86.7 |       188.9 |  2.2 |    2.68 |          2 |     3.11 | False |
| inventree             | infer-basedpyright       |   158.5 |       345.3 |  2.2 |    7.38 |          2 |     8.32 | False |
| inventree             | infer-ty                 |   111.1 |       234.9 |  2.1 |    4.41 |          1 |     2.64 | False |
| inventree             | infer-pyrefly            |   101.6 |       228.1 |  2.2 |     4.1 |          1 |     2.44 | False |
| inventree             | census                   |    12.0 |         3.6 |  0.3 |    0.11 |          2 |     2.27 | False |
| inventree             | coverage                 |     2.0 |         5.8 |  2.9 |    0.39 |          3 |     0.49 | False |
| inventree             | timing                   |    82.2 |        99.7 |  1.2 |    1.96 |          2 |     2.26 | False |
| inventree             | tests-released           |   900.9 |       697.8 |  0.8 |    0.67 |          1 |     0.89 | False |
| inventree             | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.89 | False |
| inventree             | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.04 | False |
| inventree             | infer-union              |   229.0 |       500.1 |  2.2 |    6.27 |          1 |      3.4 | False |
| inventree             | tests-infer-union        |   900.7 |       804.9 |  0.9 |    0.76 |          1 |      0.8 | False |
| inventree             | tests                    |     1.0 |         0.6 |  0.6 |    0.11 |          1 |     0.12 | False |
| yt-dlp                | check                    |     3.8 |         0.5 |  0.1 |    0.09 |          2 |     1.17 | False |
| yt-dlp                | fix-certain              |    32.7 |        77.7 |  2.4 |    1.14 |          3 |     1.37 | False |
| yt-dlp                | fix-likely               |    37.9 |        98.1 |  2.6 |    1.43 |          2 |     1.65 | False |
| yt-dlp                | fix-unsafe               |    38.7 |        95.5 |  2.5 |    1.44 |          3 |     1.72 | False |
| yt-dlp                | infer-basedpyright       |  2215.4 |      1944.0 |  0.9 |    3.24 |          1 |     0.61 | False |
| yt-dlp                | infer-ty                 |    69.0 |       148.2 |  2.1 |    2.75 |          2 |     1.79 | False |
| yt-dlp                | infer-pyrefly            |    80.0 |       172.8 |  2.2 |     3.0 |          1 |     0.91 | False |
| yt-dlp                | census                   |    17.8 |        35.0 |  2.0 |    1.01 |          2 |     1.17 | False |
| yt-dlp                | coverage                 |     2.2 |         7.0 |  3.2 |    0.47 |          4 |     0.59 | False |
| yt-dlp                | timing                   |    34.3 |        50.8 |  1.5 |    1.01 |          2 |     1.17 | False |
| yt-dlp                | traced                   |   145.0 |       170.0 |  1.2 |    1.55 |          1 |     1.85 | False |
| yt-dlp                | tests-released           |   145.6 |        82.5 |  0.6 |    0.29 |          1 |      1.0 | False |
| yt-dlp                | tests-fix-certain        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | tests-infer-trace        |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.36 | False |
| yt-dlp                | infer-union              |   759.9 |      1597.2 |  2.1 |    4.41 |          1 |     0.94 | False |
| yt-dlp                | tests-infer-union        |    90.4 |        59.7 |  0.7 |    0.26 |          1 |     0.32 | False |
| yt-dlp                | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| pint                  | check                    |     3.0 |         6.6 |  2.2 |    0.43 |          2 |     0.52 | False |
| pint                  | fix-certain              |     7.2 |        16.5 |  2.3 |    0.46 |          2 |     0.59 | False |
| pint                  | fix-likely               |     8.0 |        21.5 |  2.7 |    0.52 |          3 |     0.65 | False |
| pint                  | fix-unsafe               |    16.9 |        25.7 |  1.5 |    0.53 |          2 |     0.65 | False |
| pint                  | infer-basedpyright       |    63.1 |        86.5 |  1.4 |     2.7 |          1 |     0.36 | False |
| pint                  | infer-ty                 |    25.9 |        42.1 |  1.6 |     2.0 |          1 |     0.69 | False |
| pint                  | infer-pyrefly            |    21.8 |        33.5 |  1.5 |    1.26 |          1 |     0.66 | False |
| pint                  | census                   |     0.8 |         0.7 |  0.9 |    0.06 |          2 |     0.52 | False |
| pint                  | coverage                 |     1.0 |         1.9 |  1.9 |    0.23 |          2 |     0.29 | False |
| pint                  | timing                   |     8.0 |        11.8 |  1.5 |    0.43 |          2 |     0.52 | False |
| pint                  | traced                   |    65.2 |        62.2 |  1.0 |    0.53 |          1 |     0.66 | False |
| pint                  | tests-released           |    43.2 |        30.9 |  0.7 |    0.15 |          1 |      0.2 | False |
| pint                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-ty           |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-pyrefly      |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.19 | False |
| pint                  | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.19 | False |
| pint                  | infer-union              |    80.6 |       207.3 |  2.6 |     2.6 |          1 |     0.36 | False |
| pint                  | tests-infer-union        |    27.6 |        27.5 |  1.0 |    0.15 |          1 |     0.19 | False |
| pint                  | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| pint                  | types-released           |     7.8 |        10.9 |  1.4 |    0.54 |          2 |     0.67 | False |
| pint                  | types-fix-certain        |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.67 | False |
| pint                  | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.67 | False |
| pint                  | types-fix-unsafe         |     8.0 |        11.0 |  1.4 |    0.54 |          2 |     0.69 | False |
| pint                  | types-infer-basedpyright |     6.6 |        10.2 |  1.5 |    0.53 |          2 |     0.67 | False |
| pint                  | types-infer-ty           |     7.6 |        11.3 |  1.5 |    0.54 |          2 |     0.67 | False |
| pint                  | types-infer-pyrefly      |     7.6 |        10.6 |  1.4 |    0.54 |          2 |     0.67 | False |
| pint                  | types-infer-trace        |     5.2 |         9.2 |  1.8 |    0.54 |          2 |     0.69 | False |
| pint                  | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| altair                | check                    |     6.6 |         9.9 |  1.5 |    0.87 |          2 |     1.07 | False |
| altair                | fix-certain              |    16.9 |        25.1 |  1.5 |    1.02 |          2 |     1.22 | False |
| altair                | fix-likely               |    17.2 |        28.5 |  1.7 |    1.09 |          2 |     1.31 | False |
| altair                | fix-unsafe               |    33.3 |        36.0 |  1.1 |     1.1 |          2 |     1.32 | False |
| altair                | infer-basedpyright       |    44.7 |        42.9 |  1.0 |    1.14 |          1 |     0.72 | False |
| altair                | infer-ty                 |    42.7 |        37.4 |  0.9 |    1.09 |          1 |     0.66 | False |
| altair                | infer-pyrefly            |    63.8 |        55.9 |  0.9 |     1.9 |          1 |     0.73 | False |
| altair                | census                   |     3.6 |         1.1 |  0.3 |    0.11 |          2 |     1.07 | False |
| altair                | coverage                 |     1.8 |         2.6 |  1.4 |    0.29 |          2 |     0.36 | False |
| altair                | timing                   |    14.6 |        17.6 |  1.2 |    0.87 |          2 |     1.07 | False |
| altair                | traced                   |    42.4 |       188.2 |  4.4 |    4.74 |          6 |     5.64 | False |
| altair                | tests-released           |    19.2 |       123.3 |  6.4 |    3.71 |          8 |     5.74 | False |
| altair                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.29 | False |
| altair                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.29 | False |
| altair                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.29 | False |
| altair                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.76 | False |
| altair                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     6.12 | False |
| altair                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.94 | False |
| altair                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     4.81 | False |
| altair                | infer-union              |    69.4 |        97.8 |  1.4 |    2.61 |          1 |     0.73 | False |
| altair                | tests-infer-union        |    22.2 |       143.9 |  6.5 |    4.88 |          8 |     5.29 | False |
| altair                | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| altair                | types-released           |    14.8 |         7.0 |  0.5 |    0.41 |          1 |     0.54 | False |
| altair                | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.47 | False |
| altair                | types-fix-likely         |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.47 | False |
| altair                | types-fix-unsafe         |     4.2 |         4.0 |  1.0 |    0.38 |          1 |     0.47 | False |
| altair                | types-infer-basedpyright |    14.5 |         6.9 |  0.5 |    0.38 |          1 |     0.49 | False |
| altair                | types-infer-ty           |    10.4 |         7.2 |  0.7 |    0.42 |          1 |     0.47 | False |
| altair                | types-infer-pyrefly      |    13.3 |         7.2 |  0.5 |    0.38 |          1 |     0.47 | False |
| altair                | types-infer-trace        |     6.2 |         5.7 |  0.9 |    0.39 |          1 |     0.51 | False |
| altair                | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| seaborn               | check                    |     2.8 |         0.2 |  0.1 |    0.04 |          2 |     0.97 | False |
| seaborn               | fix-certain              |    17.5 |        28.0 |  1.6 |    0.93 |          2 |     1.16 | False |
| seaborn               | fix-likely               |    15.0 |        32.2 |  2.1 |    0.98 |          2 |     1.22 | False |
| seaborn               | fix-unsafe               |    23.0 |        34.4 |  1.5 |    0.97 |          1 |     1.21 | False |
| seaborn               | infer-basedpyright       |    88.4 |       113.2 |  1.3 |    3.49 |          2 |     1.37 | False |
| seaborn               | infer-ty                 |    29.9 |        49.7 |  1.7 |    1.47 |          1 |     0.62 | False |
| seaborn               | infer-pyrefly            |    27.1 |        49.3 |  1.8 |    1.66 |          1 |     0.62 | False |
| seaborn               | census                   |     5.4 |         9.6 |  1.8 |    0.81 |          2 |     0.97 | False |
| seaborn               | coverage                 |     1.2 |         1.8 |  1.5 |    0.21 |          2 |     0.26 | False |
| seaborn               | timing                   |    14.0 |        19.2 |  1.4 |     0.8 |          2 |     0.97 | False |
| seaborn               | traced                   |    76.3 |       478.8 |  6.3 |    3.45 |          8 |     4.21 | False |
| seaborn               | tests-released           |    41.5 |       397.4 |  9.6 |    3.12 |          8 |     3.89 | False |
| seaborn               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     3.89 | False |
| seaborn               | tests-infer-trace        |     0.3 |         0.1 |  0.3 |    0.03 |          8 |     3.89 | False |
| seaborn               | infer-union              |    72.9 |       149.1 |  2.0 |    3.17 |          1 |     1.87 | False |
| seaborn               | tests-infer-union        |    45.8 |       420.6 |  9.2 |     3.1 |          8 |     3.86 | False |
| seaborn               | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| seaborn               | types-released           |     1.6 |         1.2 |  0.7 |    0.15 |          1 |     0.21 | False |
| seaborn               | types-fix-certain        |     0.4 |         0.2 |  0.5 |    0.04 |          1 |      0.2 | False |
| seaborn               | types-fix-likely         |     1.6 |         1.3 |  0.8 |    0.16 |          1 |      0.2 | False |
| seaborn               | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| seaborn               | types-infer-basedpyright |     1.6 |         1.1 |  0.7 |    0.15 |          1 |     0.19 | False |
| seaborn               | types-infer-ty           |     2.1 |         1.4 |  0.7 |    0.15 |          1 |     0.19 | False |
| seaborn               | types-infer-pyrefly      |     3.6 |         1.2 |  0.3 |    0.15 |          1 |     0.21 | False |
| seaborn               | types-infer-trace        |     1.2 |         1.0 |  0.8 |    0.15 |          1 |     0.19 | False |
| seaborn               | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| aiohttp               | check                    |     1.8 |         3.8 |  2.1 |    0.26 |          2 |     0.32 | False |
| aiohttp               | fix-certain              |     4.0 |        10.3 |  2.6 |    0.37 |          3 |     0.46 | False |
| aiohttp               | fix-likely               |     4.8 |        13.8 |  2.9 |    0.45 |          3 |     0.55 | False |
| aiohttp               | fix-unsafe               |     5.7 |        14.6 |  2.6 |    0.39 |          2 |     0.47 | False |
| aiohttp               | infer-basedpyright       |    11.4 |        19.1 |  1.7 |    0.45 |          1 |     0.27 | False |
| aiohttp               | infer-ty                 |    14.2 |        24.8 |  1.7 |     0.9 |          1 |     0.37 | False |
| aiohttp               | infer-pyrefly            |    10.2 |        18.7 |  1.8 |     0.5 |          1 |     0.27 | False |
| aiohttp               | census                   |     1.0 |         0.5 |  0.5 |    0.05 |          2 |     0.32 | False |
| aiohttp               | coverage                 |     0.8 |         1.7 |  2.1 |     0.2 |          2 |     0.26 | False |
| aiohttp               | timing                   |     5.0 |         6.7 |  1.3 |    0.27 |          2 |     0.32 | False |
| aiohttp               | traced                   |    98.5 |       743.5 |  7.5 |    2.96 |          1 |     3.74 | False |
| aiohttp               | tests-released           |    88.1 |       645.8 |  7.3 |    2.61 |          1 |     3.25 | False |
| aiohttp               | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-basedpyright |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-ty           |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-pyrefly      |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     3.26 | False |
| aiohttp               | infer-union              |    59.1 |       101.2 |  1.7 |    1.38 |          1 |     0.31 | False |
| aiohttp               | tests-infer-union        |    92.6 |       625.8 |  6.8 |    2.56 |          1 |     3.22 | False |
| aiohttp               | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| websockets            | check                    |     1.6 |         2.4 |  1.5 |    0.22 |          2 |     0.27 | False |
| websockets            | fix-certain              |     2.2 |         5.4 |  2.5 |    0.31 |          3 |     0.39 | False |
| websockets            | fix-likely               |     3.0 |         7.2 |  2.4 |    0.31 |          3 |     0.39 | False |
| websockets            | fix-unsafe               |     4.7 |         8.1 |  1.7 |    0.33 |          2 |     0.39 | False |
| websockets            | infer-basedpyright       |    13.8 |        21.5 |  1.6 |    1.16 |          1 |     0.21 | False |
| websockets            | infer-ty                 |    10.6 |        11.4 |  1.1 |    0.49 |          1 |     0.39 | False |
| websockets            | infer-pyrefly            |    10.4 |        11.2 |  1.1 |    0.58 |          1 |      0.4 | False |
| websockets            | census                   |     0.4 |         0.3 |  0.7 |    0.04 |          2 |     0.27 | False |
| websockets            | coverage                 |     0.8 |         1.2 |  1.5 |    0.18 |          2 |     0.22 | False |
| websockets            | timing                   |     2.8 |         3.7 |  1.3 |    0.22 |          2 |     0.27 | False |
| websockets            | traced                   |    49.9 |        17.7 |  0.4 |    0.35 |          1 |     0.45 | False |
| websockets            | tests-released           |    28.0 |         5.9 |  0.2 |    0.16 |          1 |     0.19 | False |
| websockets            | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-fix-unsafe         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          1 |      0.2 | False |
| websockets            | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |      0.2 | False |
| websockets            | infer-union              |     6.8 |        19.0 |  2.8 |    1.15 |          2 |     0.24 | False |
| websockets            | tests-infer-union        |    37.1 |         6.8 |  0.2 |    0.15 |          1 |     0.19 | False |
| websockets            | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          1 |     0.12 | False |
| websockets            | types-released           |     1.6 |         0.9 |  0.6 |    0.11 |          1 |     0.15 | False |
| websockets            | types-fix-certain        |     0.6 |         0.5 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types-fix-likely         |     0.8 |         0.7 |  0.9 |    0.11 |          1 |     0.14 | False |
| websockets            | types-fix-unsafe         |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.14 | False |
| websockets            | types-infer-basedpyright |     2.4 |         1.0 |  0.4 |    0.11 |          1 |     0.14 | False |
| websockets            | types-infer-ty           |     1.4 |         0.9 |  0.6 |    0.11 |          1 |     0.15 | False |
| websockets            | types-infer-pyrefly      |     1.7 |         0.9 |  0.5 |    0.11 |          1 |     0.14 | False |
| websockets            | types-infer-trace        |     1.0 |         0.8 |  0.8 |    0.11 |          1 |     0.14 | False |
| websockets            | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| anyio                 | check                    |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     0.29 | False |
| anyio                 | fix-certain              |     3.4 |         7.3 |  2.1 |    0.32 |          2 |      0.4 | False |
| anyio                 | fix-likely               |     3.6 |         8.2 |  2.3 |    0.32 |          2 |      0.4 | False |
| anyio                 | fix-unsafe               |     6.5 |         9.3 |  1.4 |    0.33 |          1 |      0.4 | False |
| anyio                 | infer-basedpyright       |    10.7 |        21.4 |  2.0 |     1.2 |          1 |     0.23 | False |
| anyio                 | infer-ty                 |     8.4 |        12.4 |  1.5 |    0.58 |          1 |     0.22 | False |
| anyio                 | infer-pyrefly            |     6.2 |        11.7 |  1.9 |    0.59 |          1 |      0.2 | False |
| anyio                 | census                   |     3.4 |         3.5 |  1.0 |    0.27 |          2 |     0.29 | False |
| anyio                 | coverage                 |     0.8 |         1.3 |  1.6 |    0.18 |          2 |     0.22 | False |
| anyio                 | timing                   |     3.6 |         4.5 |  1.2 |    0.23 |          2 |     0.29 | False |
| anyio                 | traced                   |   133.2 |        62.4 |  0.5 |    0.36 |          1 |     0.45 | False |
| anyio                 | tests-released           |   124.2 |        50.8 |  0.4 |    0.29 |          1 |     0.34 | False |
| anyio                 | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-fix-unsafe         |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-basedpyright |     1.3 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-ty           |     0.8 |         0.2 |  0.2 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-pyrefly      |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     0.36 | False |
| anyio                 | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          1 |     0.36 | False |
| anyio                 | infer-union              |    29.0 |        40.9 |  1.4 |    1.19 |          2 |      0.4 | False |
| anyio                 | tests-infer-union        |    97.5 |        45.5 |  0.5 |    0.26 |          1 |     0.34 | False |
| anyio                 | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| zarr                  | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          3 |     0.41 | False |
| zarr                  | fix-certain              |     5.4 |        13.8 |  2.6 |    0.43 |          3 |     0.52 | False |
| zarr                  | fix-likely               |     7.4 |        18.9 |  2.6 |     0.5 |          3 |     0.59 | False |
| zarr                  | fix-unsafe               |     6.8 |        18.5 |  2.7 |     0.5 |          2 |     0.59 | False |
| zarr                  | infer-basedpyright       |    30.7 |        67.4 |  2.2 |    2.75 |          1 |     0.42 | False |
| zarr                  | infer-ty                 |    14.0 |        30.9 |  2.2 |    1.24 |          1 |     0.36 | False |
| zarr                  | infer-pyrefly            |    13.4 |        29.9 |  2.2 |    1.33 |          1 |     0.41 | False |
| zarr                  | census                   |     2.2 |         4.9 |  2.2 |    0.33 |          3 |     0.41 | False |
| zarr                  | coverage                 |     0.8 |         1.4 |  1.7 |    0.21 |          3 |     0.26 | False |
| zarr                  | timing                   |     5.2 |         8.2 |  1.6 |    0.33 |          2 |     0.41 | False |
| zarr                  | traced                   |   162.3 |       256.7 |  1.6 |    2.46 |          2 |      3.2 | False |
| zarr                  | tests-released           |   159.3 |       226.3 |  1.4 |     2.2 |          2 |     2.82 | False |
| zarr                  | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     2.82 | False |
| zarr                  | tests-infer-trace        |     0.6 |         0.2 |  0.3 |    0.03 |          2 |     2.82 | False |
| zarr                  | infer-union              |    62.7 |       122.6 |  2.0 |    2.43 |          1 |     0.36 | False |
| zarr                  | tests-infer-union        |   143.4 |       231.0 |  1.6 |    2.24 |          3 |     2.86 | False |
| zarr                  | tests                    |     0.8 |         0.7 |  0.9 |    0.11 |          1 |     0.12 | False |
| joblib                | check                    |     4.0 |         6.6 |  1.6 |    0.37 |          2 |     0.46 | False |
| joblib                | fix-certain              |     6.4 |        12.5 |  2.0 |    0.43 |          2 |     0.52 | False |
| joblib                | fix-likely               |    10.2 |        16.1 |  1.6 |    0.46 |          2 |     0.56 | False |
| joblib                | fix-unsafe               |    11.3 |        14.8 |  1.3 |    0.45 |          2 |     0.56 | False |
| joblib                | infer-basedpyright       |    11.2 |        18.3 |  1.6 |     0.5 |          1 |     0.31 | False |
| joblib                | infer-ty                 |    15.0 |        22.2 |  1.5 |    0.95 |          1 |     0.29 | False |
| joblib                | infer-pyrefly            |    12.7 |        16.7 |  1.3 |    0.46 |          1 |     0.29 | False |
| joblib                | census                   |     1.4 |         1.0 |  0.7 |    0.05 |          2 |     0.46 | False |
| joblib                | coverage                 |     0.8 |         1.3 |  1.6 |    0.21 |          2 |     0.26 | False |
| joblib                | timing                   |     6.0 |         7.8 |  1.3 |    0.37 |          2 |     0.46 | False |
| joblib                | traced                   |   210.6 |       469.4 |  2.2 |    1.07 |          1 |     1.41 | False |
| joblib                | tests-released           |   169.4 |       433.4 |  2.6 |    1.07 |          1 |     1.35 | False |
| joblib                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-fix-likely         |     0.5 |         0.2 |  0.4 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-fix-unsafe         |     0.9 |         0.2 |  0.2 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-infer-ty           |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-infer-pyrefly      |     1.0 |         0.3 |  0.3 |    0.03 |          1 |     1.35 | False |
| joblib                | tests-infer-trace        |     0.7 |         0.2 |  0.3 |    0.03 |          1 |     1.35 | False |
| joblib                | infer-union              |    13.8 |        21.6 |  1.6 |    0.48 |          1 |     0.29 | False |
| joblib                | tests-infer-union        |   186.5 |       448.9 |  2.4 |    1.07 |          1 |     1.35 | False |
| joblib                | tests                    |     0.8 |         0.6 |  0.7 |    0.11 |          1 |     0.12 | False |
| networkx              | check                    |    16.8 |        48.0 |  2.9 |    1.57 |          3 |     1.62 | False |
| networkx              | fix-certain              |    42.6 |       113.7 |  2.7 |     1.8 |          3 |     1.89 | False |
| networkx              | fix-likely               |    63.4 |       183.3 |  2.9 |    2.14 |          3 |     2.29 | False |
| networkx              | fix-unsafe               |    80.8 |       171.3 |  2.1 |     2.1 |          2 |     2.27 | False |
| networkx              | infer-basedpyright       |   194.4 |       385.2 |  2.0 |    5.21 |          1 |     1.24 | False |
| networkx              | infer-ty                 |    87.2 |       208.5 |  2.4 |    3.33 |          1 |     1.16 | False |
| networkx              | infer-pyrefly            |   134.3 |       298.1 |  2.2 |     4.4 |          2 |     2.31 | False |
| networkx              | census                   |    19.0 |         4.5 |  0.2 |    0.13 |          3 |     1.62 | False |
| networkx              | coverage                 |     1.8 |         5.0 |  2.8 |    0.41 |          3 |     0.51 | False |
| networkx              | timing                   |    73.6 |        91.7 |  1.2 |    1.57 |          1 |     1.61 | False |
| networkx              | traced                   |    83.9 |       389.4 |  4.6 |    2.45 |          6 |     3.07 | False |
| networkx              | tests-released           |    21.0 |       203.8 |  9.7 |    2.18 |          8 |     2.92 | False |
| networkx              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.72 | False |
| networkx              | infer-union              |   228.8 |       802.9 |  3.5 |     6.2 |          2 |     3.68 | False |
| networkx              | tests-infer-union        |    25.8 |       221.2 |  8.6 |    2.18 |          8 |     2.72 | False |
| networkx              | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| networkx              | types-released           |     9.8 |         3.5 |  0.4 |    0.34 |          1 |     0.44 | False |
| networkx              | types-fix-certain        |     0.6 |         0.5 |  0.8 |    0.05 |          1 |     0.32 | False |
| networkx              | types-fix-likely         |     0.6 |         0.5 |  0.8 |    0.05 |          1 |     0.32 | False |
| networkx              | types-fix-unsafe         |     2.2 |         2.1 |  1.0 |    0.26 |          1 |     0.32 | False |
| networkx              | types-infer-basedpyright |     4.2 |         3.6 |  0.9 |    0.31 |          1 |     0.42 | False |
| networkx              | types-infer-ty           |     4.7 |         3.7 |  0.8 |    0.31 |          1 |     0.37 | False |
| networkx              | types-infer-pyrefly      |     5.2 |         3.6 |  0.7 |    0.33 |          1 |     0.39 | False |
| networkx              | types-infer-trace        |     3.0 |         2.8 |  0.9 |     0.3 |          1 |     0.39 | False |
| networkx              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| nibabel               | check                    |     6.2 |        15.1 |  2.4 |    0.66 |          3 |     0.79 | False |
| nibabel               | fix-certain              |     9.8 |        29.7 |  3.0 |    0.75 |          3 |     0.89 | False |
| nibabel               | fix-likely               |    14.8 |        45.7 |  3.1 |    0.88 |          3 |     1.05 | False |
| nibabel               | fix-unsafe               |    28.3 |        49.4 |  1.7 |    0.89 |          1 |     1.01 | False |
| nibabel               | infer-basedpyright       |   101.9 |       232.5 |  2.3 |    4.25 |          1 |     0.56 | False |
| nibabel               | infer-ty                 |   126.7 |       194.2 |  1.5 |    2.11 |          1 |     0.53 | False |
| nibabel               | infer-pyrefly            |    40.7 |        92.8 |  2.3 |    2.17 |          2 |     0.71 | False |
| nibabel               | census                   |     2.0 |         1.8 |  0.9 |    0.07 |          3 |     0.79 | False |
| nibabel               | coverage                 |     1.0 |         2.6 |  2.6 |    0.27 |          3 |     0.34 | False |
| nibabel               | timing                   |    14.2 |        22.9 |  1.6 |    0.66 |          2 |     0.79 | False |
| nibabel               | traced                   |    39.7 |       143.6 |  3.6 |    1.12 |          6 |     1.39 | False |
| nibabel               | tests-released           |    17.6 |        92.0 |  5.2 |    0.95 |          8 |     1.25 | False |
| nibabel               | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.25 | False |
| nibabel               | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| nibabel               | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          6 |     1.26 | False |
| nibabel               | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.26 | False |
| nibabel               | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     1.27 | False |
| nibabel               | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.27 | False |
| nibabel               | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     1.26 | False |
| nibabel               | infer-union              |   100.5 |       369.1 |  3.7 |    3.25 |          1 |     0.36 | False |
| nibabel               | tests-infer-union        |    21.4 |        90.7 |  4.2 |    0.95 |          7 |      1.2 | False |
| nibabel               | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| nibabel               | types-released           |     4.0 |         2.4 |  0.6 |    0.18 |          1 |     0.22 | False |
| nibabel               | types-fix-certain        |     2.6 |         2.3 |  0.9 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-fix-likely         |     2.6 |         2.2 |  0.8 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-fix-unsafe         |     1.8 |         1.5 |  0.8 |    0.14 |          1 |     0.17 | False |
| nibabel               | types-infer-basedpyright |     3.4 |         2.3 |  0.7 |    0.17 |          1 |     0.22 | False |
| nibabel               | types-infer-ty           |     4.5 |         2.6 |  0.6 |    0.17 |          1 |      0.2 | False |
| nibabel               | types-infer-pyrefly      |     3.2 |         2.5 |  0.8 |    0.17 |          1 |     0.21 | False |
| nibabel               | types-infer-trace        |     2.4 |         2.3 |  1.0 |    0.17 |          1 |     0.21 | False |
| nibabel               | types                    |     0.4 |         0.1 |  0.2 |    0.03 |          1 |     0.04 | False |
| narwhals              | check                    |     4.4 |        11.5 |  2.6 |    0.54 |          3 |     0.67 | False |
| narwhals              | fix-certain              |     8.6 |        25.2 |  2.9 |    0.55 |          3 |     0.67 | False |
| narwhals              | fix-likely               |    22.2 |        45.3 |  2.0 |    1.09 |          3 |     1.34 | False |
| narwhals              | fix-unsafe               |    34.6 |        54.7 |  1.6 |    1.09 |          2 |     1.32 | False |
| narwhals              | infer-basedpyright       |    65.8 |       122.9 |  1.9 |    4.39 |          1 |     0.67 | False |
| narwhals              | infer-ty                 |    56.2 |        89.7 |  1.6 |    2.63 |          1 |     0.72 | False |
| narwhals              | infer-pyrefly            |    44.0 |        72.1 |  1.6 |    2.74 |          1 |     0.68 | False |
| narwhals              | census                   |     1.2 |         0.9 |  0.8 |    0.05 |          3 |     0.67 | False |
| narwhals              | coverage                 |     1.2 |         2.7 |  2.3 |    0.23 |          2 |     0.29 | False |
| narwhals              | timing                   |    13.4 |        20.2 |  1.5 |    0.54 |          2 |     0.67 | False |
| narwhals              | traced                   |    72.6 |       270.5 |  3.7 |    3.28 |          6 |     4.01 | False |
| narwhals              | tests-released           |    37.4 |       194.9 |  5.2 |    2.91 |          6 |     5.82 | False |
| narwhals              | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-fix-likely         |     0.4 |         0.1 |  0.2 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          7 |     3.64 | False |
| narwhals              | infer-union              |    68.2 |       211.2 |  3.1 |    3.45 |          1 |     0.45 | False |
| narwhals              | tests-infer-union        |    31.6 |       162.8 |  5.2 |     2.9 |          8 |     3.65 | False |
| narwhals              | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          1 |     0.12 | False |
| narwhals              | types-released           |    41.6 |        58.1 |  1.4 |    1.59 |          2 |     2.04 | False |
| narwhals              | types-fix-certain        |    25.6 |        52.0 |  2.0 |    1.61 |          3 |     1.99 | False |
| narwhals              | types-fix-likely         |    24.0 |        46.6 |  1.9 |     1.6 |          2 |      2.0 | False |
| narwhals              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     1.96 | False |
| narwhals              | types-infer-basedpyright |    54.6 |        63.4 |  1.2 |    1.55 |          2 |     1.96 | False |
| narwhals              | types-infer-ty           |    25.5 |        50.0 |  2.0 |    1.58 |          3 |     1.96 | False |
| narwhals              | types-infer-pyrefly      |    27.9 |        54.5 |  2.0 |    1.59 |          3 |     2.11 | False |
| narwhals              | types-infer-trace        |    32.7 |        58.7 |  1.8 |    1.57 |          3 |     1.99 | False |
| narwhals              | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| xarray                | check                    |    19.2 |        50.3 |  2.6 |    1.43 |          3 |      1.7 | False |
| xarray                | fix-certain              |    62.4 |       138.0 |  2.2 |    1.63 |          2 |     1.94 | False |
| xarray                | fix-likely               |    74.8 |       189.1 |  2.5 |    1.88 |          2 |     2.24 | False |
| xarray                | fix-unsafe               |    95.9 |       194.2 |  2.0 |    1.96 |          2 |     2.25 | False |
| xarray                | infer-basedpyright       |   221.3 |       443.1 |  2.0 |    7.21 |          2 |     2.31 | False |
| xarray                | infer-ty                 |   165.0 |       321.6 |  1.9 |    3.97 |          2 |     2.37 | False |
| xarray                | infer-pyrefly            |   142.8 |       255.8 |  1.8 |    4.29 |          1 |     1.15 | False |
| xarray                | census                   |    17.0 |         5.0 |  0.3 |    0.17 |          3 |      1.7 | False |
| xarray                | coverage                 |     2.4 |         7.3 |  3.0 |    0.47 |          3 |      0.6 | False |
| xarray                | timing                   |   100.0 |       116.3 |  1.2 |    1.43 |          2 |     1.69 | False |
| xarray                | traced                   |   128.7 |       297.1 |  2.3 |    2.06 |          4 |      2.6 | False |
| xarray                | tests-released           |    23.0 |       117.1 |  5.1 |     2.0 |          5 |     2.46 | False |
| xarray                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     2.46 | False |
| xarray                | infer-union              |   346.8 |       783.9 |  2.3 |    7.41 |          1 |     2.82 | False |
| xarray                | tests-infer-union        |    18.0 |       116.8 |  6.5 |    1.96 |          8 |     2.46 | False |
| xarray                | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| litestar              | check                    |     2.2 |         0.2 |  0.1 |    0.04 |          2 |     0.57 | False |
| litestar              | fix-certain              |    10.8 |        21.8 |  2.0 |    0.71 |          3 |     0.86 | False |
| litestar              | fix-likely               |    20.8 |        31.1 |  1.5 |    0.96 |          3 |     1.16 | False |
| litestar              | fix-unsafe               |    23.7 |        29.1 |  1.2 |    0.76 |          2 |     0.92 | False |
| litestar              | infer-basedpyright       |    34.1 |        41.3 |  1.2 |    1.04 |          1 |     0.64 | False |
| litestar              | infer-ty                 |    32.0 |        39.2 |  1.2 |    1.37 |          1 |     0.47 | False |
| litestar              | infer-pyrefly            |    28.9 |        33.6 |  1.2 |    0.98 |          1 |     0.59 | False |
| litestar              | census                   |     3.6 |         7.3 |  2.0 |    0.47 |          2 |     0.57 | False |
| litestar              | coverage                 |     1.8 |         2.9 |  1.6 |    0.22 |          2 |     0.27 | False |
| litestar              | timing                   |    10.4 |        13.6 |  1.3 |    0.47 |          2 |     0.57 | False |
| litestar              | traced                   |    38.7 |       185.3 |  4.8 |    4.14 |          6 |      5.3 | False |
| litestar              | tests-released           |    45.2 |       169.7 |  3.8 |    3.89 |          5 |     4.71 | False |
| litestar              | tests-fix-certain        |    28.8 |       131.6 |  4.6 |    3.84 |          6 |     4.72 | False |
| litestar              | tests-fix-likely         |    27.8 |       147.0 |  5.3 |    3.71 |          6 |     4.79 | False |
| litestar              | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          7 |      4.6 | False |
| litestar              | tests-infer-basedpyright |    24.0 |       137.1 |  5.7 |     3.7 |          7 |      4.6 | False |
| litestar              | tests-infer-ty           |    24.2 |       136.4 |  5.6 |    3.79 |          8 |     4.65 | False |
| litestar              | tests-infer-pyrefly      |    28.0 |       143.5 |  5.1 |    3.81 |          7 |      4.6 | False |
| litestar              | tests-infer-trace        |    28.0 |       122.5 |  4.4 |    3.76 |          7 |     4.74 | False |
| litestar              | infer-union              |    54.5 |       177.8 |  3.3 |    3.57 |          2 |      0.8 | False |
| litestar              | tests-infer-union        |    26.0 |       150.9 |  5.8 |     3.8 |          7 |     4.75 | False |
| litestar              | tests                    |     0.6 |         0.4 |  0.7 |    0.11 |          8 |     4.84 | False |
| litestar              | types-released           |    50.9 |        69.4 |  1.4 |    2.05 |          2 |     2.52 | False |
| litestar              | types-fix-certain        |     0.6 |         0.3 |  0.5 |    0.04 |          2 |     2.34 | False |
| litestar              | types-fix-likely         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     2.34 | False |
| litestar              | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     2.34 | False |
| litestar              | types-infer-basedpyright |    39.7 |        63.8 |  1.6 |     1.9 |          2 |     2.37 | False |
| litestar              | types-infer-ty           |    35.5 |        57.4 |  1.6 |     1.9 |          2 |     2.36 | False |
| litestar              | types-infer-pyrefly      |    52.7 |        73.3 |  1.4 |    1.88 |          2 |     2.34 | False |
| litestar              | types-infer-trace        |    51.3 |        73.4 |  1.4 |    1.86 |          2 |     2.34 | False |
| litestar              | types                    |     0.2 |         0.1 |  0.5 |    0.03 |          1 |     0.04 | False |
| stripe                | check                    |     7.0 |        22.4 |  3.2 |    0.84 |          3 |     0.91 | False |
| stripe                | fix-certain              |    22.4 |        71.0 |  3.2 |    1.07 |          3 |     1.17 | False |
| stripe                | fix-likely               |    27.6 |        90.2 |  3.3 |    1.19 |          3 |      1.3 | False |
| stripe                | fix-unsafe               |    31.8 |       102.1 |  3.2 |    1.22 |          3 |     1.32 | False |
| stripe                | infer-basedpyright       |  1138.4 |      1111.8 |  1.0 |    2.97 |          1 |     0.84 | False |
| stripe                | infer-ty                 |    60.5 |       113.4 |  1.9 |    1.87 |          1 |     0.71 | False |
| stripe                | infer-pyrefly            |    53.0 |       116.4 |  2.2 |    2.79 |          1 |     0.81 | False |
| stripe                | census                   |     7.6 |         2.1 |  0.3 |    0.07 |          3 |     0.91 | False |
| stripe                | coverage                 |     3.8 |        10.2 |  2.7 |    0.38 |          3 |     0.47 | False |
| stripe                | timing                   |    33.1 |        51.7 |  1.6 |    0.83 |          2 |     0.91 | False |
| celery                | check                    |     0.4 |         0.2 |  0.5 |    0.04 |          2 |     1.22 | False |
| celery                | fix-certain              |    15.8 |        28.8 |  1.8 |    1.25 |          2 |     1.49 | False |
| celery                | fix-likely               |    25.4 |        42.3 |  1.7 |    1.33 |          2 |     1.59 | False |
| celery                | fix-unsafe               |    24.5 |        39.4 |  1.6 |     1.3 |          2 |     1.56 | False |
| celery                | infer-basedpyright       |    47.7 |       101.7 |  2.1 |    3.83 |          1 |     1.65 | False |
| celery                | infer-ty                 |    30.8 |        41.8 |  1.4 |    1.31 |          1 |     1.65 | False |
| celery                | infer-pyrefly            |    55.0 |        56.0 |  1.0 |    2.08 |          1 |     1.64 | False |
| celery                | census                   |     9.2 |        15.6 |  1.7 |    1.02 |          2 |     1.22 | False |
| celery                | coverage                 |     0.8 |         1.7 |  2.1 |    0.22 |          3 |     0.27 | False |
| celery                | timing                   |    18.0 |        22.6 |  1.3 |    1.02 |          2 |     1.22 | False |
| celery                | traced                   |    95.7 |       113.3 |  1.2 |    3.96 |          2 |     4.87 | False |
| celery                | tests-released           |    50.8 |        61.4 |  1.2 |    3.44 |          2 |     5.17 | False |
| celery                | tests-fix-certain        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-fix-likely         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-basedpyright |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-ty           |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-pyrefly      |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | tests-infer-trace        |     0.4 |         0.2 |  0.5 |    0.03 |          2 |     3.44 | False |
| celery                | infer-union              |    64.7 |       153.7 |  2.4 |    3.53 |          1 |      0.8 | False |
| celery                | tests-infer-union        |    46.9 |        50.9 |  1.1 |    3.29 |          2 |      4.1 | False |
| celery                | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          2 |     0.12 | False |
| optuna                | check                    |     0.2 |         0.1 |  0.5 |    0.04 |          2 |     0.96 | False |
| optuna                | fix-certain              |    14.6 |        32.8 |  2.2 |    1.25 |          2 |     1.51 | False |
| optuna                | fix-likely               |    26.0 |        52.6 |  2.0 |    1.73 |          3 |      2.1 | False |
| optuna                | fix-unsafe               |    60.3 |        72.9 |  1.2 |    1.46 |          1 |     1.77 | False |
| optuna                | infer-basedpyright       |    59.2 |       145.6 |  2.5 |    5.73 |          2 |     2.66 | False |
| optuna                | infer-ty                 |    35.7 |        75.5 |  2.1 |    2.74 |          2 |     2.19 | False |
| optuna                | infer-pyrefly            |    36.5 |        74.6 |  2.0 |    3.06 |          2 |      2.1 | False |
| optuna                | census                   |     7.0 |        14.3 |  2.0 |     0.8 |          2 |     0.96 | False |
| optuna                | coverage                 |     1.4 |         2.3 |  1.6 |    0.21 |          2 |     0.26 | False |
| optuna                | timing                   |    16.6 |        23.6 |  1.4 |    0.78 |          2 |     0.96 | False |
| optuna                | traced                   |   230.3 |      2009.2 |  8.7 |    4.72 |          8 |     5.94 | False |
| optuna                | tests-released           |   146.0 |      1196.0 |  8.2 |    3.96 |          8 |     5.04 | False |
| optuna                | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-fix-unsafe         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.04 | False |
| optuna                | infer-union              |    53.7 |       197.3 |  3.7 |    4.47 |          1 |     1.06 | False |
| optuna                | tests-infer-union        |   178.4 |      1792.3 | 10.0 |     3.8 |          8 |     4.84 | False |
| optuna                | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| optuna                | types-released           |    17.9 |         7.7 |  0.4 |    0.48 |          1 |     0.64 | False |
| optuna                | types-fix-certain        |     0.4 |         0.3 |  0.7 |    0.04 |          1 |     0.46 | False |
| optuna                | types-fix-likely         |     6.0 |         5.7 |  1.0 |     0.4 |          1 |     0.46 | False |
| optuna                | types-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.04 |          1 |     0.64 | False |
| optuna                | types-infer-basedpyright |     5.8 |         5.6 |  1.0 |    0.38 |          1 |     0.47 | False |
| optuna                | types-infer-ty           |     9.2 |         6.4 |  0.7 |     0.4 |          1 |     0.46 | False |
| optuna                | types-infer-pyrefly      |    10.5 |         6.4 |  0.6 |    0.38 |          1 |     0.49 | False |
| optuna                | types-infer-trace        |     5.5 |         4.5 |  0.8 |    0.39 |          1 |     0.57 | False |
| optuna                | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |
| dask                  | check                    |    25.4 |        67.8 |  2.7 |    2.13 |          3 |     2.15 | False |
| dask                  | fix-certain              |    92.5 |       169.9 |  1.8 |    2.37 |          3 |     2.42 | False |
| dask                  | fix-likely               |    96.4 |       244.0 |  2.5 |    2.84 |          3 |     2.95 | False |
| dask                  | fix-unsafe               |   124.0 |       238.7 |  1.9 |    2.74 |          2 |     2.79 | False |
| dask                  | infer-basedpyright       |   222.6 |       588.4 |  2.6 |   10.73 |          1 |     3.54 | False |
| dask                  | infer-ty                 |   166.3 |       378.2 |  2.3 |    5.08 |          2 |      3.8 | False |
| dask                  | infer-pyrefly            |   143.5 |       343.3 |  2.4 |    5.73 |          2 |     4.46 | False |
| dask                  | census                   |     6.4 |         5.9 |  0.9 |    0.14 |          3 |     2.15 | False |
| dask                  | coverage                 |     2.4 |         7.3 |  3.0 |    0.47 |          3 |      0.6 | False |
| dask                  | timing                   |   109.3 |       139.2 |  1.3 |    2.13 |          2 |     2.14 | False |
| dask                  | traced                   |   205.4 |      1307.2 |  6.4 |    4.59 |          8 |      5.6 | False |
| dask                  | tests-released           |   139.1 |      1118.1 |  8.0 |    4.42 |          8 |     5.87 | False |
| dask                  | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-fix-unsafe         |     0.4 |         0.1 |  0.2 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     5.85 | False |
| dask                  | infer-union              |   280.7 |       845.1 |  3.0 |    8.71 |          3 |     7.55 | False |
| dask                  | tests-infer-union        |   177.6 |      1026.7 |  5.8 |    4.18 |          8 |     5.85 | False |
| dask                  | tests                    |     0.8 |         0.5 |  0.6 |    0.11 |          1 |     0.12 | False |
| mypy                  | check                    |     4.0 |        12.8 |  3.2 |    0.56 |          4 |     0.67 | False |
| mypy                  | fix-certain              |    16.4 |        56.3 |  3.4 |    0.93 |          4 |     0.97 | False |
| mypy                  | fix-likely               |    21.6 |        71.2 |  3.3 |    1.03 |          4 |     1.22 | False |
| mypy                  | fix-unsafe               |    34.3 |        79.0 |  2.3 |    0.97 |          3 |     1.14 | False |
| mypy                  | infer-basedpyright       |    66.3 |       151.0 |  2.3 |    3.16 |          1 |     0.41 | False |
| mypy                  | infer-ty                 |    43.2 |       103.1 |  2.4 |    2.19 |          1 |     0.32 | False |
| mypy                  | infer-pyrefly            |    42.0 |        95.7 |  2.3 |     2.2 |          1 |      0.4 | False |
| mypy                  | census                   |     6.4 |         3.1 |  0.5 |     0.1 |          4 |     0.67 | False |
| mypy                  | coverage                 |     2.0 |         6.5 |  3.2 |    0.37 |          3 |     0.46 | False |
| mypy                  | timing                   |    23.0 |        36.6 |  1.6 |    0.56 |          2 |     0.69 | False |
| mypy                  | traced                   |   312.7 |      2217.8 |  7.1 |    6.35 |          8 |     7.79 | False |
| mypy                  | tests-released           |   262.0 |      1931.9 |  7.4 |    5.86 |          8 |     7.55 | False |
| mypy                  | tests-fix-certain        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-fix-likely         |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-fix-unsafe         |     0.4 |         0.2 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-infer-basedpyright |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-infer-ty           |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-infer-pyrefly      |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | tests-infer-trace        |     0.2 |         0.1 |  0.5 |    0.03 |          8 |     7.41 | False |
| mypy                  | infer-union              |   103.5 |       195.1 |  1.9 |    2.14 |          1 |     0.32 | False |
| mypy                  | tests-infer-union        |   324.8 |      2004.8 |  6.2 |    5.86 |          8 |     7.41 | False |
| mypy                  | tests                    |     0.4 |         0.3 |  0.7 |    0.11 |          1 |     0.12 | False |
| mypy                  | types-released           |     9.0 |        23.0 |  2.6 |    0.63 |          3 |     0.77 | False |
| mypy                  | types-fix-certain        |    11.8 |        28.8 |  2.4 |    0.62 |          3 |     0.79 | False |
| mypy                  | types-fix-likely         |     8.4 |        21.0 |  2.5 |     0.5 |          3 |     0.62 | False |
| mypy                  | types-fix-unsafe         |     0.8 |         0.5 |  0.6 |    0.05 |          3 |     0.79 | False |
| mypy                  | types-infer-basedpyright |    10.8 |        27.9 |  2.6 |    0.61 |          3 |     0.76 | False |
| mypy                  | types-infer-ty           |     8.8 |        19.4 |  2.2 |     0.5 |          3 |     0.61 | False |
| mypy                  | types-infer-pyrefly      |     7.8 |        19.0 |  2.4 |     0.5 |          3 |     0.62 | False |
| mypy                  | types-infer-trace        |    13.0 |        29.3 |  2.3 |    0.63 |          3 |     0.77 | False |
| mypy                  | types                    |     0.4 |         0.2 |  0.5 |    0.03 |          1 |     0.04 | False |

The likely fixes the unsafe fixes leave out or write otherwise, where there are any (the fixes
interact, so unsafe isn't likely with more):

| corpus                | likely | absent from unsafe | annotated otherwise |
| --------------------- | -----: | -----------------: | ------------------: |
| machine-learning-book |  1,121 |                  0 |                   1 |
| matplotlib            |  9,830 |                  0 |                   1 |
| xarray                | 10,617 |                  0 |                   1 |

The fixes whose bindings typed after aren't those typed before and those fixed, where they differ (a
fix that didn't make its binding typed):

| corpus | fix                | typed before | fixed | typed after | short |
| ------ | ------------------ | -----------: | ----: | ----------: | ----: |
| sphinx | certain            |          929 | 3,441 |       4,369 |     1 |
| sphinx | likely             |          929 | 4,021 |       4,949 |     1 |
| sphinx | unsafe             |          929 | 4,387 |       5,315 |     1 |
| sphinx | infer-basedpyright |          929 | 5,095 |       6,023 |     1 |
| sphinx | infer-ty           |          929 | 5,210 |       6,138 |     1 |
| sphinx | infer-pyrefly      |          929 | 5,325 |       6,253 |     1 |
| sphinx | infer-trace        |          929 | 4,387 |       5,315 |     1 |
| mypy   | unsafe             |        2,300 | 7,521 |       9,820 |     1 |
| mypy   | infer-basedpyright |        2,300 | 9,134 |      11,432 |     2 |
| mypy   | infer-ty           |        2,300 | 9,436 |      11,734 |     2 |
| mypy   | infer-pyrefly      |        2,300 | 9,663 |      11,961 |     2 |
| mypy   | infer-trace        |        2,300 | 7,521 |       9,820 |     1 |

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
| healthchecks       | 1,796 ran                                                             | 1,796 ran                                                             | True          |
| mealie             | 3,974 passed, 18 skipped                                              | 3,974 passed, 18 skipped                                              | True          |
| beets              | 3,006 passed, 131 skipped, 11 xfailed                                 | 3,006 passed, 131 skipped, 11 xfailed                                 | True          |
| yt-dlp             | 913 passed, 402 skipped                                               | 913 passed, 402 skipped                                               | True          |
| pint               | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | 1 failed, 2,289 passed, 590 skipped, 11 xfailed                       | True          |
| altair             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | 28 failed, 1,866 passed, 12 skipped, 6 xfailed, 4 xpassed             | True          |
| seaborn            | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | 8 error, 20 failed, 2,178 passed, 11 skipped, 6 xfailed               | False         |
| aiohttp            | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | 3 failed, 4,840 passed, 535 skipped, 2 xfailed                        | True          |
| websockets         | 2,589 ran, 8 skipped                                                  | 2,589 ran, 8 skipped                                                  | True          |
| anyio              | 3,824 passed, 19 skipped, 5 xfailed                                   | 3,824 passed, 19 skipped, 5 xfailed                                   | True          |
| zarr               | 8,422 passed, 1,205 skipped, 4 xfailed                                | 1 failed, 8,421 passed, 1,205 skipped, 4 xfailed                      | False         |
| joblib             | 7 failed, 1,485 passed, 45 skipped, 4 xpassed                         | 10 failed, 1,482 passed, 45 skipped, 4 xpassed                        | False         |
| networkx           | 10,083 passed, 62 skipped, 741 xfailed                                | 10,083 passed, 62 skipped, 741 xfailed                                | True          |
| nibabel            | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      | 5,279 passed, 303 skipped, 40 xfailed, 6 xpassed                      | True          |
| narwhals           | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | 972 failed, 11,116 passed, 235 skipped, 699 xfailed                   | True          |
| xarray             | 3 error, 2 failed, 6,334 passed, 9,626 skipped, 11 xfailed, 4 xpassed | 3 error, 3 failed, 6,333 passed, 9,626 skipped, 11 xfailed, 4 xpassed | False         |
| litestar           | 6 failed, 5,645 passed, 256 skipped, 13 xfailed, 30 xpassed           | 7 failed, 5,644 passed, 256 skipped, 13 xfailed, 30 xpassed           | False         |
| celery             | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | 3 failed, 3,521 passed, 36 skipped, 3 xfailed                         | True          |
| optuna             | 12 error, 263 failed, 4,207 passed, 43 skipped                        | 12 error, 263 failed, 4,207 passed, 43 skipped                        | False         |
| dask               | 1 failed, 16,200 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | 5 failed, 16,196 passed, 1,089 skipped, 513 xfailed, 2 xpassed        | False         |
| mypy               | 14,464 passed, 366 skipped, 12 xfailed                                | 14,464 passed, 366 skipped, 12 xfailed                                | True          |

- textual, mega+dev, fix-certain: a second pass would still fix 1
- standard library, mega+dev, infer-basedpyright: held 13.54 GB beside other steps
- standard library, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from
  the store, so its seconds measure less of the checker
- standard library, mega+dev, infer-ty: held 10.41 GB beside other steps
- standard library, mega+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- standard library, mega+dev, infer-pyrefly: held 10.13 GB beside other steps
- standard library, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 6 rounds came from the store,
  so its seconds measure less of the checker
- django, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the store,
  so its seconds measure less of the checker
- django, mega+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- django, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- django, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- sqlalchemy, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- sqlalchemy, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- sqlalchemy, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- pydantic, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- pydantic, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- pydantic, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- pydantic, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, infer-basedpyright: held 11.49 GB beside other steps
- pandas, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 6 rounds came from the store,
  so its seconds measure less of the checker
- pandas, mega+dev, infer-ty: held 9.55 GB beside other steps
- pandas, mega+dev, infer-ty: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, infer-pyrefly: held 10.83 GB beside other steps
- pandas, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, traced: held 14.51 GB beside other steps
- pandas, mega+dev, tests-released: held 14.62 GB beside other steps
- pandas, mega+dev, infer-union: held 11.54 GB beside other steps
- pandas, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pandas, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pandas, mega+dev, tests-infer-union: held 13.02 GB beside other steps
- twisted, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the store,
  so its seconds measure less of the checker
- twisted, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- twisted, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pip, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pip, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pip, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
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
- click, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- click, mega+dev, infer-ty: ty's hints for 2 of 2 rounds came from the store, so its seconds
  measure less of the checker
- click, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- click, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- hypercorn, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- hypercorn, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- hypercorn, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- hypercorn, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- starlette, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- starlette, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- starlette, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- starlette, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 2 rounds came from the
  store, so its seconds measure less of the checker
- werkzeug, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- werkzeug, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- werkzeug, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- werkzeug, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 4 rounds came from the store,
  so its seconds measure less of the checker
- mkdocs, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- mkdocs, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: basedpyright's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: pyrefly's hints for 2 of 4 rounds came from the store, so its
  seconds measure less of the checker
- mkdocs, mega+dev, infer-union: ty's hints for 2 of 4 rounds came from the store, so its seconds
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
- fastapi, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 2 rounds came from the store,
  so its seconds measure less of the checker
- fastapi, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- fastapi, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- fastapi, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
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
- pytest, mega+dev, infer-union: basedpyright's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- pytest, mega+dev, infer-union: ty's hints for 3 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- botocore, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- botocore, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 4 rounds came from the store, so its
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
- mcp, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mcp, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mcp, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its seconds
  measure less of the checker
- requests, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- requests, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- requests, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- requests, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- requests, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- rich, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds measure
  less of the checker
- rich, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- rich, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- rich, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- urllib3, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- urllib3, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- urllib3, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- sqlmodel, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- sqlmodel, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- sqlmodel, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 2 rounds came from the
  store, so its seconds measure less of the checker
- marshmallow, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- marshmallow, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- marshmallow, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- marshmallow, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- textual, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store,
  so its seconds measure less of the checker
- textual, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- textual, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pdm, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pdm, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pdm, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pdm, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- strawberry-graphql, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from
  the store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- strawberry-graphql, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 4 rounds came from the
  store, so its seconds measure less of the checker
- pygments, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- pygments, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pygments, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so
  its seconds measure less of the checker
- pygments, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pygments, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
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
- tox, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store, so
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
- trio, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- trio, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds measure
  less of the checker
- trio, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- trio, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- trio, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- langchain-core, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- langchain-core, mega+dev, infer-ty: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- langchain-core, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: pyrefly's hints for 3 of 3 rounds came from the store, so
  its seconds measure less of the checker
- langchain-core, mega+dev, infer-union: ty's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- matplotlib, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the
  store, so its seconds measure less of the checker
- matplotlib, mega+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- matplotlib, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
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
- mealie, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store,
  so its seconds measure less of the checker
- mealie, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mealie, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- mealie, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- llms-from-scratch, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from
  the store, so its seconds measure less of the checker
- llms-from-scratch, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- llms-from-scratch, mega+dev, infer-pyrefly: pyrefly's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- readthedocs, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the
  store, so its seconds measure less of the checker
- readthedocs, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- readthedocs, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so
  its seconds measure less of the checker
- polar, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store,
  so its seconds measure less of the checker
- polar, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- polar, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 2 rounds came from the store,
  so its seconds measure less of the checker
- beets, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- beets, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- beets, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- ctfd, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- ctfd, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds measure
  less of the checker
- ctfd, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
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
- inventree, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- inventree, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- inventree, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so
  its seconds measure less of the checker
- inventree, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- inventree, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- yt-dlp, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 6 rounds came from the store,
  so its seconds measure less of the checker
- yt-dlp, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- yt-dlp, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- yt-dlp, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pint, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store, so
  its seconds measure less of the checker
- pint, mega+dev, infer-ty: ty's hints for 3 of 5 rounds came from the store, so its seconds measure
  less of the checker
- pint, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: basedpyright's hints for 3 of 6 rounds came from the store, so its
  seconds measure less of the checker
- pint, mega+dev, infer-union: pyrefly's hints for 3 of 6 rounds came from the store, so its seconds
  measure less of the checker
- pint, mega+dev, infer-union: ty's hints for 3 of 6 rounds came from the store, so its seconds
  measure less of the checker
- altair, mega+dev, infer-basedpyright: basedpyright's hints for 5 of 5 rounds came from the store,
  so its seconds measure less of the checker
- altair, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- altair, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- altair, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- seaborn, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 5 rounds came from the store,
  so its seconds measure less of the checker
- seaborn, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- seaborn, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: basedpyright's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- seaborn, mega+dev, infer-union: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- aiohttp, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the store,
  so its seconds measure less of the checker
- aiohttp, mega+dev, infer-ty: ty's hints for 1 of 4 rounds came from the store, so its seconds
  measure less of the checker
- aiohttp, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: basedpyright's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: pyrefly's hints for 1 of 4 rounds came from the store, so its
  seconds measure less of the checker
- aiohttp, mega+dev, infer-union: ty's hints for 1 of 4 rounds came from the store, so its seconds
  measure less of the checker
- websockets, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 2 rounds came from the
  store, so its seconds measure less of the checker
- websockets, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- websockets, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- websockets, mega+dev, infer-union: basedpyright's hints for 1 of 2 rounds came from the store, so
  its seconds measure less of the checker
- websockets, mega+dev, infer-union: pyrefly's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- websockets, mega+dev, infer-union: ty's hints for 1 of 2 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-basedpyright: basedpyright's hints for 2 of 3 rounds came from the store,
  so its seconds measure less of the checker
- anyio, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- anyio, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- anyio, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- zarr, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds measure
  less of the checker
- zarr, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- zarr, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- zarr, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- zarr, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- joblib, mega+dev, infer-basedpyright: basedpyright's hints for 4 of 4 rounds came from the store,
  so its seconds measure less of the checker
- joblib, mega+dev, infer-ty: ty's hints for 3 of 4 rounds came from the store, so its seconds
  measure less of the checker
- joblib, mega+dev, infer-pyrefly: pyrefly's hints for 4 of 4 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: basedpyright's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: pyrefly's hints for 5 of 5 rounds came from the store, so its
  seconds measure less of the checker
- joblib, mega+dev, infer-union: ty's hints for 5 of 5 rounds came from the store, so its seconds
  measure less of the checker
- networkx, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from the
  store, so its seconds measure less of the checker
- networkx, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds
  measure less of the checker
- networkx, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- networkx, mega+dev, infer-union: basedpyright's hints for 1 of 6 rounds came from the store, so
  its seconds measure less of the checker
- networkx, mega+dev, infer-union: pyrefly's hints for 1 of 6 rounds came from the store, so its
  seconds measure less of the checker
- networkx, mega+dev, infer-union: ty's hints for 1 of 6 rounds came from the store, so its seconds
  measure less of the checker
- nibabel, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from the store,
  so its seconds measure less of the checker
- nibabel, mega+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- nibabel, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- nibabel, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- narwhals, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the
  store, so its seconds measure less of the checker
- narwhals, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- narwhals, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- narwhals, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- narwhals, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- narwhals, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- xarray, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from the store,
  so its seconds measure less of the checker
- xarray, mega+dev, infer-ty: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- xarray, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- xarray, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- litestar, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 3 rounds came from the
  store, so its seconds measure less of the checker
- litestar, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- litestar, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 3 rounds came from the store, so its
  seconds measure less of the checker
- litestar, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- litestar, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- litestar, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- stripe, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 4 rounds came from the store,
  so its seconds measure less of the checker
- stripe, mega+dev, infer-ty: ty's hints for 1 of 2 rounds came from the store, so its seconds
  measure less of the checker
- stripe, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-basedpyright: basedpyright's hints for 3 of 5 rounds came from the store,
  so its seconds measure less of the checker
- celery, mega+dev, infer-ty: ty's hints for 4 of 4 rounds came from the store, so its seconds
  measure less of the checker
- celery, mega+dev, infer-pyrefly: pyrefly's hints for 3 of 4 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: basedpyright's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: pyrefly's hints for 3 of 5 rounds came from the store, so its
  seconds measure less of the checker
- celery, mega+dev, infer-union: ty's hints for 3 of 5 rounds came from the store, so its seconds
  measure less of the checker
- optuna, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 4 rounds came from the store,
  so its seconds measure less of the checker
- optuna, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- optuna, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- optuna, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-basedpyright: held 10.73 GB beside other steps
- dask, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 5 rounds came from the store, so
  its seconds measure less of the checker
- dask, mega+dev, infer-ty: ty's hints for 2 of 5 rounds came from the store, so its seconds measure
  less of the checker
- dask, mega+dev, infer-pyrefly: pyrefly's hints for 2 of 5 rounds came from the store, so its
  seconds measure less of the checker
- dask, mega+dev, infer-union: held 8.71 GB beside other steps
- dask, mega+dev, infer-union: basedpyright's hints for 1 of 5 rounds came from the store, so its
  seconds measure less of the checker
- dask, mega+dev, infer-union: pyrefly's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- dask, mega+dev, infer-union: ty's hints for 1 of 5 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-basedpyright: basedpyright's hints for 1 of 3 rounds came from the store, so
  its seconds measure less of the checker
- mypy, mega+dev, infer-ty: ty's hints for 1 of 3 rounds came from the store, so its seconds measure
  less of the checker
- mypy, mega+dev, infer-pyrefly: pyrefly's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mypy, mega+dev, infer-union: basedpyright's hints for 1 of 3 rounds came from the store, so its
  seconds measure less of the checker
- mypy, mega+dev, infer-union: pyrefly's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
- mypy, mega+dev, infer-union: ty's hints for 1 of 3 rounds came from the store, so its seconds
  measure less of the checker
