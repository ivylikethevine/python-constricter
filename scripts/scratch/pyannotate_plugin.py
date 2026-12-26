"""Collect PyAnnotate's run-time types over a pytest session, as its own example's hooks do.

  PYTHONPATH=<this file's folder> PYANNOTATE_OUT=types.json python -m pytest -p pyannotate_plugin ...

`measure_tools.sh` runs it, in an environment holding `pyannotate`. Collection starts once the tests
are collected, brackets each test, and writes what was seen to `PYANNOTATE_OUT` as the session ends.
"""

import os

import pytest


def pytest_collection_finish(session):
    from pyannotate_runtime import collect_types

    collect_types.init_types_collection()


@pytest.fixture(autouse=True)
def _pyannotate_collects():
    from pyannotate_runtime import collect_types

    collect_types.start()
    yield
    collect_types.stop()


def pytest_sessionfinish(session, exitstatus):
    from pyannotate_runtime import collect_types

    collect_types.dump_stats(os.environ["PYANNOTATE_OUT"])
