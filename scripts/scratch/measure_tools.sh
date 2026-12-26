#!/usr/bin/env bash
# Run the typing tools the development environment lacks, each installed for this run, from the
# repository's root, outside the sandbox. It gathers each tool's raw output; the counts are read
# from it afterwards.
#
#   bash scripts/scratch/measure_tools.sh [STEP...]
#
# With no STEP, all of them, in this order. Each is a measurement of its own: one that fails doesn't
# stop the next, its exit and seconds are printed, and the script exits 1 if any failed. A run
# writes to a folder of its own, `local/tools.XXXXXX`, named on its first line: `STEP.log`, and what
# each step says below.
#
#   baseline    pydantic's tests as they are, for the tracers' run time to be held against.
#   righttyper  RightTyper 0.2.0 over pydantic's tests, writing no source file and recording no
#               variables: what it would add (`righttyper/added/`), and what it infers with
#               pydantic's own annotations ignored (`righttyper/all/`).
#   monkeytype  MonkeyType 23.3.0 over `tests/test_main.py`, then over pydantic's tests, a stub for
#               each `pydantic` module it traced after each (`monkeytype/stubs-subset/`,
#               `monkeytype/stubs-whole/`).
#   pyannotate  PyAnnotate 1.2.0's collection over the same two (`pyannotate/subset.json`,
#               `pyannotate/whole.json`), through `pyannotate_plugin.py`.
#   stubgen     pyrefly's `stubgen` over a copy of each untyped package of dask's environment, by
#               1.5.3 and by the development environment's (`stubgen/new/PACKAGE/`,
#               `stubgen/installed/PACKAGE/`), both under an empty `pyrefly.toml`.
#   docstub     docstub 0.7.0 over networkx, pandas, dask and xarray: stubs from their docstrings
#               (`docstub/NAME/`), its errors grouped in the log.
#   compare     `compare_tools.sh`: beartype and typeguard beside the witness, autotyping and
#               infer-types beside the signature fixes, into its own `local/compare.XXXXXX`.
#   django      RightTyper over Django's whole suite in one process, recording no variables
#               (`django/tests/`).
#
# RightTyper runs with `--no-variables`: recording them it reads every attribute of `self`, which
# runs Django's lazy properties. Either way 0.2.0 finishes neither suite: pydantic's crawls past
# its deadline, and Django's stops a few minutes in and ends only at KILL.
#
# The tracers run a copy of the checkout (without its `.venv`, about 100 MB) under the checkout's
# own Python, the tool on `PYTHONPATH` from an environment of its own under `env/`: no checkout and
# neither project venv is written to, and nothing is deleted. One process each, 16CPU/60GB; every
# tool run has a deadline, 30 minutes the longest, and is killed 30 seconds past it.
set -uo pipefail

python=local/.venv/bin/python
suites=local/corpus-suites
[[ -x $python && -d $suites ]] || {
  echo "run from the repository's root: $python or $suites is missing"
  exit 2
}
root=$PWD
out=$root/$(mktemp -d local/tools.XXXXXX)
echo "work: $out"
pydantic=$root/$suites/pydantic-v2.14.0
pydantic_tests=(-q -p no:pretty --ignore=tests/pydantic_core)

timed() { # LABEL COMMAND...: run it, then say how it ended and how long it took
  local label=$1 began=$SECONDS code
  shift
  "$@"
  code=$?
  echo "-- $label: exit $code, $((SECONDS - began))s"
  return "$code"
}

tool_env() { # NAME PACKAGE...: an environment holding the tool, on the corpora's Python
  [[ -d $out/env/$1 ]] && return
  uv venv --quiet --python "$root/$python" "$out/env/$1" || return
  uv pip install --quiet --python "$out/env/$1/bin/python" "${@:2}" || return
  uv pip list --python "$out/env/$1/bin/python"
}

site_of() { # NAME: where that environment's packages are
  "$out/env/$1/bin/python" -c 'import sysconfig; print(sysconfig.get_path("purelib"))'
}

copy_of() { # SUITE DEST: the checkout without its environment and its compiled core's build folder
  mkdir -p "$2" || return
  tar -C "$root/$suites/$1" --exclude=./.venv --exclude=./.git --exclude=./pydantic-core/target -cf - . |
    tar -C "$2" -xf -
}

kept() { # DEST: move what the last run wrote beside the copy's top-level files into DEST
  mkdir -p "$1" || return
  find . -maxdepth 1 -type f -newer "$out/.began" -exec mv {} "$1/" \;
  ls -l "$1"
}

baseline() {
  copy_of pydantic-v2.14.0 "$out/baseline" || return
  cd "$out/baseline" || return
  timed "pydantic's tests" timeout -k 30 10m "$pydantic/.venv/bin/python" -m pytest "${pydantic_tests[@]}"
  timed "tests/test_main.py" timeout -k 30 10m "$pydantic/.venv/bin/python" -m pytest -q -p no:pretty tests/test_main.py
}

righttyper() {
  local site code=0
  tool_env righttyper righttyper==0.2.0 || return
  site=$(site_of righttyper) || return
  copy_of pydantic-v2.14.0 "$out/righttyper/pydantic" || return
  cd "$out/righttyper/pydantic" || return
  touch "$out/.began"
  timed "what it adds" env PYTHONPATH="$site" timeout -k 30 10m "$pydantic/.venv/bin/python" -m righttyper run \
    --root pydantic --no-output-files --json-output --no-variables -m pytest "${pydantic_tests[@]}" || code=$?
  kept "$out/righttyper/added"
  touch "$out/.began"
  timed "annotations ignored" env PYTHONPATH="$site" timeout -k 30 10m "$pydantic/.venv/bin/python" -m righttyper run \
    --root pydantic --no-output-files --json-output --no-variables --ignore-annotations \
    -m pytest "${pydantic_tests[@]}" || code=$?
  kept "$out/righttyper/all"
  return "$code"
}

monkeytype_stubs() { # SITE DEST: a stub for each `pydantic` module traced so far
  local module
  mkdir -p "$2" || return
  env PYTHONPATH="$1" "$pydantic/.venv/bin/python" -m monkeytype list-modules >"$2/modules.txt" || return
  while read -r module; do
    [[ $module == pydantic* ]] || continue
    env PYTHONPATH="$1" "$pydantic/.venv/bin/python" -m monkeytype stub "$module" \
      >"$2/$module.pyi" 2>"$2/$module.err"
  done <"$2/modules.txt"
  echo "-- $(wc -l <"$2/modules.txt") modules traced, stubs in $2"
}

monkeytype() {
  local site code=0
  tool_env monkeytype MonkeyType==23.3.0 || return
  site=$(site_of monkeytype) || return
  copy_of pydantic-v2.14.0 "$out/monkeytype/pydantic" || return
  cd "$out/monkeytype/pydantic" || return
  timed "tests/test_main.py" env PYTHONPATH="$site" timeout -k 30 15m "$pydantic/.venv/bin/python" -m monkeytype run \
    -m pytest -q -p no:pretty tests/test_main.py || code=$?
  monkeytype_stubs "$site" "$out/monkeytype/stubs-subset" || code=$?
  timed "pydantic's tests" env PYTHONPATH="$site" timeout -k 30 30m "$pydantic/.venv/bin/python" -m monkeytype run \
    -m pytest "${pydantic_tests[@]}" || code=$?
  monkeytype_stubs "$site" "$out/monkeytype/stubs-whole" || code=$?
  return "$code"
}

pyannotate() {
  # pydantic's settings make a warning an error, and importing the tool warns of `mypy_extensions`.
  local site code=0 quiet=(-W "ignore:mypy_extensions.TypedDict is deprecated:DeprecationWarning")
  tool_env pyannotate pyannotate==1.2.0 || return
  site=$(site_of pyannotate) || return
  mkdir -p "$out/pyannotate/plugin" || return
  cp "$root/scripts/scratch/pyannotate_plugin.py" "$out/pyannotate/plugin/" || return
  copy_of pydantic-v2.14.0 "$out/pyannotate/pydantic" || return
  cd "$out/pyannotate/pydantic" || return
  timed "tests/test_main.py" env PYTHONPATH="$site:$out/pyannotate/plugin" PYANNOTATE_OUT="$out/pyannotate/subset.json" \
    timeout -k 30 15m "$pydantic/.venv/bin/python" -m pytest -q -p no:pretty "${quiet[@]}" \
    -p pyannotate_plugin tests/test_main.py || code=$?
  timed "pydantic's tests" env PYTHONPATH="$site:$out/pyannotate/plugin" PYANNOTATE_OUT="$out/pyannotate/whole.json" \
    timeout -k 30 30m "$pydantic/.venv/bin/python" -m pytest "${pydantic_tests[@]}" "${quiet[@]}" \
    -p pyannotate_plugin || code=$?
  ls -l "$out/pyannotate"
  return "$code"
}

stubgen() {
  # A copy outside the environment: 1.5.3 matches no file of a package under `site-packages`.
  local package version code=0 dask=$root/$suites/dask-2026.8.0/.venv
  local -a run packages=(toolz yaml fsspec pyarrow pandas)
  tool_env pyrefly pyrefly==1.5.3 || return
  mkdir -p "$out/stubgen/src" || return
  touch "$out/stubgen/src/pyrefly.toml" || return
  for package in "${packages[@]}"; do
    cp -R "$dask/lib/python3.14/site-packages/$package" "$out/stubgen/src/$package" || return
  done
  for version in new installed; do
    run=("$out/env/pyrefly/bin/pyrefly")
    [[ $version == installed ]] && run=("$root/$python" -m pyrefly)
    "${run[@]}" --version
    for package in "${packages[@]}"; do
      timed "$version $package" timeout -k 30 15m "${run[@]}" stubgen --use-ignore-files=false \
        --disable-project-excludes-heuristics=true --python-interpreter-path "$dask/bin/python" \
        -o "$out/stubgen/$version/$package" "$out/stubgen/src/$package" || code=$?
    done
  done
  return "$code"
}

docstub() {
  local name code=0
  tool_env docstub docstub==0.7.0 || return
  for name in networkx-networkx-3.7/networkx dask-2026.8.0/dask xarray-v2026.09.0/xarray pandas-v3.0.6/pandas; do
    timed "${name##*/}" timeout -k 30 30m "$out/env/docstub/bin/docstub" run --no-cache --group-errors \
      --allow-errors 10000000 -o "$out/docstub/${name##*/}" "$root/$suites/$name" || code=$?
  done
  return "$code"
}

compare() {
  timed "compare_tools.sh" timeout -k 30 30m bash scripts/scratch/compare_tools.sh
}

django() {
  local site
  tool_env righttyper righttyper==0.2.0 || return
  site=$(site_of righttyper) || return
  copy_of django-5.2.20 "$out/django" || return
  cd "$out/django/tests" || return
  timed "django's suite" env PYTHONPATH="$site:$out/django" timeout -k 30 30m \
    "$root/$suites/django-5.2.20/.venv/bin/python" -m righttyper run --root "$out/django/django" \
    --no-output-files --json-output --no-variables runtests.py --parallel=1
}

steps=("$@")
((${#steps[@]})) || steps=(baseline righttyper monkeytype pyannotate stubgen docstub compare django)
failed=()
for name in "${steps[@]}"; do
  case $name in
  baseline | righttyper | monkeytype | pyannotate | stubgen | docstub | compare | django) ;;
  *)
    echo "no step named $name"
    exit 2
    ;;
  esac
  began=$SECONDS
  ("$name") >"$out/$name.log" 2>&1
  code=$?
  ((code)) && failed+=("$name")
  echo "== $name: exit $code, $((SECONDS - began))s, $out/$name.log"
  grep -- "^-- " "$out/$name.log"
done
echo "== done: ${#failed[@]} failed ${failed[*]:-}"
((${#failed[@]} == 0))
