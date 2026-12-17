#!/usr/bin/env bash
# The checks a session's sandbox can't run, for a change to what's kept between files' checks: worker
# processes need the forkserver's socket. Stops at the first failure; each step's output goes to
# local/scratch/outside-<step>.log.
#
#   bash scripts/scratch/outside_sandbox.sh
#
# 1. the standard-library tables generated again, their inputs having changed (`stdlib_tables`);
# 2. the check and `--fix` outputs compared with HEAD's, with every CPU (`equivalence.py`);
# 3. the whole suite with coverage, as CI runs it, on every CPU (its `--jobs` tests among it).
set -euo pipefail
py=local/.venv/bin/python
mkdir -p local/scratch
step() {
  local name=$1
  shift
  echo "== $name"
  "$@" >"local/scratch/outside-$name.log" 2>&1 || {
    echo "$name failed: local/scratch/outside-$name.log"
    exit 1
  }
  tail -5 "local/scratch/outside-$name.log"
}
step tables "$py" -m stdlib_tables
out=local/scratch/equivalence-jobs-$(date +%m-%d-%H%M)
step equivalence "$py" -u scripts/scratch/equivalence.py "$out"
step suite "$py" -m pytest -q -n auto --dist loadgroup --cov
echo "== all passed"
