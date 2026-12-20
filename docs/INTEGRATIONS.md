# Integrations

Running constricter from pre-commit, CI and build tools. The [README](../README.md#use) has the
options and `[tool.constricter]`; editors are in [editors/](editors/README.md).

## pre-commit

pre-commit, after ruff's hooks (or `constricter-fix`, which runs `--fix` first, or
`constricter-fix-likely`, which runs `--fix --likely`, the guesses measured to hold too; a
`fix-guesses` key in `[tool.constricter]` does the same for `constricter-fix`):

```yaml
- repo: https://github.com/ivylikethevine/python-constricter
  rev: vX.Y.Z # the latest release; `pre-commit autoupdate` sets it
  hooks:
    - id: constricter
```

`constricter-fix` and `constricter-fix-likely` run as one process (`require_serial`), so their
cross-module `--fix` sees every file pre-commit passes. The hooks are pure Python, so [pre-commit.ci](https://pre-commit.ci)
runs them as they are; it commits `constricter-fix`'s annotations back to the pull request:

```yaml
ci:
  autofix_prs: true # the default: push the hooks' fixes to the pull request
repos:
  - repo: https://github.com/ivylikethevine/python-constricter
    rev: vX.Y.Z # the latest release; `pre-commit autoupdate` sets it
    hooks:
      - id: constricter-fix
```

## tox and nox

tox and nox, with it in the environment's dependencies:

```ini
# tox.ini
[testenv:types]
deps = python-constricter
commands = constricter --level=constrict src
```

```python
# noxfile.py
@nox.session
def types(session: nox.Session) -> None:
    session.install("python-constricter")
    session.run("constricter", "--level=constrict", "src")
```

## Bazel and Pants

Bazel, through [rules_lint](https://github.com/aspect-build/rules_lint)'s flake8 aspect, with the
plugin in the flake8 binary's dependencies (`tools/lint/BUILD.bazel`, then `linters.bzl` as
rules_lint's own docs have it):

```starlark
load("@rules_python//python/entry_points:py_console_script_binary.bzl", "py_console_script_binary")

py_console_script_binary(
    name = "flake8",
    pkg = "@pip//flake8:pkg",
    deps = ["@pip//python_constricter"],  # the plugin, from your requirements
)
```

Pants, whose flake8 installs from a resolve with the plugin locked in it (`pants.toml`; both
`flake8` and `python-constricter` in that resolve's requirements):

```toml
[python.resolves]
flake8 = "3rdparty/python/flake8.lock"

[flake8]
install_from_resolve = "flake8"
requirements = ["flake8", "python-constricter"]
```

## GitHub Actions

GitHub Actions, as PR annotations, with a table of the offences per code on the run's summary page:

```yaml
- uses: ivylikethevine/python-constricter@vX.Y.Z # the latest release
  with:
    args: --format=github src tests # the default is `--format=github` on `.`
    python-version: "3.13" # 3.11 or later
    version: "" # a release to install from PyPI (with uv); empty: the action's own tag
    summary: "true" # "false": no summary table
```

Its `sarif-file` output is the same check as a SARIF log, for code scanning (the job needs
`security-events: write`):

```yaml
- uses: ivylikethevine/python-constricter@vX.Y.Z # the latest release
  id: constricter
- if: ${{ !cancelled() }} # upload the findings even when the check failed on them
  uses: github/codeql-action/upload-sarif@6f2ac81f5cd81fe351a197ba0b00d91d03cd2aee # v4.39.0
  with:
    sarif_file: ${{ steps.constricter.outputs.sarif-file }}
    category: constricter
```

For SARIF from the command itself (and SonarQube), see the README's
[SARIF](../README.md#sarif-code-scanning) section.
