#!/usr/bin/env bash
# Run the comparisons that need packages from PyPI, from the repository's root, outside the sandbox.
#
#   bash scripts/scratch/compare_tools.sh
#
# Each run writes to a folder of its own, `local/compare.XXXXXX`, named on its first line:
# 1. `holds_compare.py`: the witness's verdicts beside beartype's and typeguard's, each installed
#    for this one run (`uv run --with`), into `holds.txt` there.
# 2. Four copies of networkx's package (local/corpus-suites/networkx-networkx-3.7/networkx), mostly
#    unannotated (pydantic declares nearly every signature: 29 returns of 1,891 functions left), there:
#    `orig` as it is, `constricter` after `--fix --unsafe-fixes` of LVA014 and LVA015 alone,
#    `autotyping` after `python -m autotyping --aggressive`, `infer-types` after
#    `python -m infer_types`; then `signature_compare.py` counts what each added.
#
# Stops at the first failure. Neither project venv is touched: the tools run in uv's throwaway
# environments (`--no-project --with`), and nothing is deleted. A minute or two on 16CPU/60GB, most
# of it the installs.
set -euo pipefail

source=local/corpus-suites/networkx-networkx-3.7/networkx
python=local/.venv/bin/python
out=$(mktemp -d local/compare.XXXXXX)
echo "work: $out"

echo "== holds"
uv run --no-project --python "$python" --with beartype --with typeguard \
  python -m scripts.scratch.holds_compare >"$out/holds.txt"
cat "$out/holds.txt"

for side in orig constricter autotyping infer-types; do
  mkdir -p "$out/$side"
  cp -R "$source" "$out/$side/networkx"
done

echo "== constricter"
"$python" -m constricter --select LVA014,LVA015 --fix --unsafe-fixes --quiet --exit-zero \
  --no-gitignore "$out/constricter/networkx" >/dev/null
echo "== autotyping"
uv run --no-project --python "$python" --with autotyping \
  python -m autotyping --aggressive "$out/autotyping/networkx"
echo "== infer-types"
uv run --no-project --python "$python" --with infer-types \
  python -m infer_types "$out/infer-types/networkx"
echo "== counts"
"$python" scripts/scratch/signature_compare.py "$out"
echo "== done"
