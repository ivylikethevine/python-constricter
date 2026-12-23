#!/usr/bin/env bash
# Run the comparisons that need packages from PyPI, from the repository's root, outside the sandbox.
#
#   bash scripts/scratch/compare_tools.sh
#
# Each run writes to a folder of its own, `local/compare.XXXXXX`, named on its first line:
# 1. `holds_compare.py`: the witness's verdicts beside beartype's (as it comes, and with every
#    element checked and an `int` taken as a `float`) and typeguard's, each installed for this one
#    run (`uv run --with`), into `holds.txt` there.
# 2. For networkx and seaborn, both mostly unannotated (pydantic declares nearly every signature:
#    29 returns of 1,891 functions left), four copies of the package under a folder of its name
#    there: `orig` as it is, `constricter` after `--fix --unsafe-fixes` of LVA014 and LVA015 alone,
#    `autotyping` after `python -m autotyping --aggressive`, `infer-types` after
#    `python -m infer_types`; then `signature_compare.py` counts what each added, into
#    `signatures.txt` there.
#
# Stops at the first failure. Neither project venv is touched: the tools run in uv's throwaway
# environments (`--no-project --with`), and nothing is deleted. A few minutes on 16CPU/60GB, most
# of it the installs.
set -euo pipefail

python=local/.venv/bin/python
out=$(mktemp -d local/compare.XXXXXX)
echo "work: $out"

echo "== holds"
uv run --no-project --python "$python" --with beartype --with typeguard \
  python -m scripts.scratch.holds_compare >"$out/holds.txt"
cat "$out/holds.txt"

for source in local/corpus-suites/networkx-networkx-3.7/networkx local/corpus-suites/seaborn-v0.13.2/seaborn; do
  name=$(basename "$source")
  echo "== $name"
  for side in orig constricter autotyping infer-types; do
    mkdir -p "$out/$name/$side"
    cp -R "$source" "$out/$name/$side/$name"
  done
  echo "-- constricter"
  "$python" -m constricter --select LVA014,LVA015 --fix --unsafe-fixes --quiet --exit-zero \
    --no-gitignore "$out/$name/constricter/$name" >/dev/null
  echo "-- autotyping"
  uv run --no-project --python "$python" --with autotyping \
    python -m autotyping --aggressive "$out/$name/autotyping/$name"
  echo "-- infer-types"
  uv run --no-project --python "$python" --with infer-types \
    python -m infer_types "$out/$name/infer-types/$name"
  echo "-- counts"
  "$python" scripts/scratch/signature_compare.py "$out/$name" | tee "$out/$name/signatures.txt"
done
echo "== done"
