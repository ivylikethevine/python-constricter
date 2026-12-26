"""Run pytest with the `--jobs` workers its tests start forked, which a sandbox allows.

  local/.venv/bin/python scripts/scratch/forked_tests.py PYTEST_ARGS...

Python 3.14 starts workers from a fork server, whose socket a sandbox denies: the tests that start
them (`--jobs` above 1) fail there with a `PermissionError`. Forked from the test process, the
workers need no socket. The arguments are pytest's own; run from the checkout, one process (no
`-n`: a worker of pytest-xdist's is started before this sets the method).
"""

import multiprocessing
import sys

import pytest

if __name__ == "__main__":
    multiprocessing.set_start_method("fork")
    raise SystemExit(pytest.main(sys.argv[1:]))
