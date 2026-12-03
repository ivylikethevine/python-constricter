#!/usr/bin/env bash
# The quick lint: the formatter's check and the fast linters of ci.yml's Lint
# and Docs jobs and security.yml's Workflow audit, by the same commands, each
# only when a file it reads is listed. A check whose tool is not installed is a
# skip, not a failure. The type checkers, pylint, flake8, the package's own
# check, the audits and the tests stay tests/ci_local.py's.
#
#   scripts/check.sh --fast   over the files changed since the last push
#   scripts/check.sh          over every file
#
# Changed: against the branch's upstream (HEAD where it has none), with what is
# uncommitted or untracked. Tools come from local/.venv/bin, then PATH, and the
# Markdown ones from .github/node_modules (`npm ci --prefix .github`); zizmor
# runs offline. Prints a row per check, and a failed check's output; exits 1
# when one failed.
set -uo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$root" || exit 2

fast=0
case "${1:-}" in
--fast) fast=1 ;;
"") ;;
*)
  echo "usage: check.sh [--fast]" >&2
  exit 2
  ;;
esac

if [ -d local/.venv/bin ]; then PATH="$root/local/.venv/bin:$PATH"; fi
node=.github/node_modules/.bin

tmp="$(mktemp -d "${TMPDIR:-/tmp}/check.XXXXXX")" || exit 2
# shellcheck disable=SC2329 # the trap calls it
cleanup() {
  case "$tmp" in
  */check.??????) rm -r -- "$tmp" ;;
  esac
}
trap cleanup EXIT

# listed: the files a check may read, NUL-separated
listed() {
  local base=HEAD
  # every file, as before a first commit too
  if [ "$fast" -eq 0 ] || ! git rev-parse --quiet --verify HEAD >/dev/null 2>&1; then
    git ls-files -z --cached --others --exclude-standard
    return
  fi
  if git rev-parse --quiet --verify '@{upstream}' >/dev/null 2>&1; then
    base="$(git merge-base HEAD '@{upstream}')" || base=HEAD
  fi
  git diff -z --name-only --diff-filter=d "$base" --
  git ls-files -z --others --exclude-standard
}
files=()
while IFS= read -r -d '' f; do
  if [ -f "$f" ]; then files+=("$f"); fi
done < <(listed)

# pick PATTERN...: fill `picked` with the listed files a pattern matches (a *
# crosses /), and `over` with them under --fast, else with the whole tree, for
# a tool that walks it by its own rules
picked=()
over=()
pick() {
  local f pattern
  picked=()
  for f in ${files[@]+"${files[@]}"}; do
    for pattern in "$@"; do
      # shellcheck disable=SC2053 # the pattern is a glob on purpose
      if [[ $f == $pattern ]]; then
        picked+=("$f")
        break
      fi
    done
  done
  over=(.)
  if [ "$fast" -eq 1 ]; then over=(${picked[@]+"${picked[@]}"}); fi
}

failed=0
# run CHECK TOOL COMMAND...: COMMAND as CHECK's row, where a file was picked
# and TOOL is installed
run() {
  local check="$1" tool="$2"
  shift 2
  if [ "${#picked[@]}" -eq 0 ]; then
    printf '%-18s %-5s %s\n' "$check" - "none of its files listed"
  elif ! command -v "$tool" >/dev/null 2>&1; then
    printf '%-18s %-5s %s\n' "$check" skip "$tool is not installed"
  elif "$@" >"$tmp/log" 2>&1; then
    printf '%-18s %-5s %s\n' "$check" ok "${#picked[@]} of its files listed"
  else
    failed=1
    printf '%-18s %-5s %s\n' "$check" FAIL "${#picked[@]} of its files listed"
    cat "$tmp/log"
  fi
}

# --force-exclude: a file handed over still takes pyproject.toml's and
# .typos.toml's excludes
pick '*.py' '*.pyi'
run ruff-check ruff ruff check --force-exclude "${over[@]}"
run ruff-format ruff ruff format --check --force-exclude "${over[@]}"
pick pyproject.toml
run validate-pyproject validate-pyproject validate-pyproject pyproject.toml
pick '*'
run typos typos typos --force-exclude "${over[@]}"

pick '*.md'
run markdownlint "$node/markdownlint-cli2" "$node/markdownlint-cli2" ${picked[@]+"${picked[@]}"}
run prettier "$node/prettier" "$node/prettier" --check ${picked[@]+"${picked[@]}"}
run lychee lychee lychee --offline --include-fragments --no-progress ${picked[@]+"${picked[@]}"}

pick '.github/*'
run zizmor zizmor zizmor --persona pedantic --offline .github/
pick '.github/workflows/*' '.github/actionlint.yaml'
run actionlint actionlint actionlint
pick '.github/workflows/*' '.github/actions/*' '.github/scripts/lint_workflows.sh' '.github/scripts/lib.sh'
run lint-workflows yq .github/scripts/lint_workflows.sh
# its scope is the plans, the agent rules and what .claude/plan-scan.paths
# names, so any listed file may be in it
pick '*'
run plan-scan rg .claude/plan-scan

exit "$failed"
