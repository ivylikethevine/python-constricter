"""Run CI's checks locally, read from the CI and Security workflows themselves, all at once.

  local/.venv/bin/python tests/ci_local.py                 # every blocking job's checks
  local/.venv/bin/python tests/ci_local.py lint docs       # just these jobs
  local/.venv/bin/python tests/ci_local.py interpreters    # the tests on the Test job's other Pythons
  local/.venv/bin/python tests/ci_local.py --install-hook  # and run it before every `git push`

Each job's `run:` steps are taken from the workflow, so the list can't drift from CI's, and run in
parallel with `local/.venv/bin` first on `PATH`: ci.yml's Lint, Docs and Test jobs, and
security.yml's Dependency audit (`dependencies`), Workflow audit (`workflows`) and Secrets
(`secrets`). A step fails by its exit status, never its output (pylint still rates a run with one
finding 10.00/10), and every failing step's output is printed in full at the end; the command
exits 1 if any failed. A passing step's warnings (the `::warning` commands it prints for the
runner: a module past 800 lines) are listed after. What only makes sense on a runner is adapted:
`npm ci` runs only when `.github/node_modules` is missing, a tool CI installs from
`.config/mise/conf.d/ci-tools.toml` (zizmor, actionlint, gitleaks, lychee, osv-scanner, rg) is
the one on `PATH` (the step is skipped without it), a step's `${{ ... }}` environment takes the
shell's variable of the same name (`GH_TOKEN`; without one zizmor runs `--offline`; `PLAN_SCAN_DIR`,
so the scan of the plans and agent rules reads this machine's own lists), and the Test job's
`COVERAGE` is `--cov`. The Dependency audit's steps pass a file on, so they run as one command, less
any step whose tool is missing.

`interpreters` runs the tests on each Python in the Test job's matrix (PyPy and free-threaded builds
included) but the one `local/.venv` has: each in its own `local/.venv-<python>`, with the dependency
group its matrix entry installs. uv downloads an interpreter it doesn't find, of the PyPy line an
entry's `pypy` names (`v7.3.x`) if it names one. Operating systems aren't covered: only CI runs macOS
and Windows.
"""

import argparse
import json
import os
import re
import shutil
import subprocess  # runs each step's shell command, as the runner does
import sys
import sysconfig
import time
import tomllib
from collections.abc import Mapping, Sequence
from concurrent.futures import Future, ThreadPoolExecutor, as_completed
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias, cast

import yaml

_ANY_PATCH: Final = "\\.x"
_DESCRIPTION: Final = "Run CI's checks locally."
_GROUP: Final = "group"
_HOOK_HELP: Final = "also run this before every git push"
_INSTALL_HOOK_OPTION: Final = "--install-hook"
_JOBS_2: Final = "jobs"
_KEY: Final = "key"
_PATCH_PART: Final = "\\.\\d+"
_PATH: Final = "PATH"
_PYTHON: Final = "python"
_PY_GIL_DISABLED: Final = "Py_GIL_DISABLED"
_STORE_TRUE: Final = "store_true"
_URL: Final = "url"

UTF8: Final = "utf-8"  # this runner imports nothing of the package's, which it checks
_ROOT: Final = Path(__file__).resolve().parent.parent
_WORKFLOWS: Final = tuple(_ROOT / ".github" / "workflows" / name for name in ("ci.yml", "security.yml"))
_VENV_BIN: Final = _ROOT / "local" / ".venv" / "bin"
_JOBS: Final = ("lint", "docs", "test", "dependencies", "workflows", "secrets", "interpreters")
_INTERPRETERS: Final = "interpreters"  # not a workflow job: the Test job's matrix, by Python
# Jobs whose steps build on each other (an export, then the audit of it): run as one command, named
# by its last line, as each interpreter's is.
_CHAINED: Final = frozenset({"dependencies", _INTERPRETERS})
_PYPY: Final = "pypy"  # `sys.implementation.name`, the prefix of its matrix names, and its pin's key
_RUN: Final = "run"  # a step's shell command
_EXPRESSION: Final = "${{"  # the start of a GitHub Actions expression
_NPM_CI: Final = "npm ci --prefix .github"
# The tools CI installs with mise (`./.github/actions/setup-tools`): the `[tools]` keys of this list.
_CI_TOOLS: Final = _ROOT / ".config" / "mise" / "conf.d" / "ci-tools.toml"
_ZIZMOR: Final = "zizmor "
# zizmor without a token: its online audits can't run, and it refuses an empty one
_OFFLINE: Final = "--offline"
_API_ENV: Final = "GH_TOKEN"  # the variable zizmor's online audits read
_PYTEST: Final = "python -m pytest"
# On every CPU here (pytest-xdist, a development dependency), the tests that start workers one at a time.
_PARALLEL: Final = " -n auto --dist loadgroup"
# The values a step's `${{ ... }}` environment takes here, by name (an unlisted one is the shell's, or unset).
_LOCAL_ENV: Final = {"COVERAGE": "--cov"}
# A warning a step prints for the runner to annotate: the file it names, and what it says.
_WARNING: Final = re.compile(r"^::warning file=([^,]+),[^\n]*?::(.*)$", re.MULTILINE)
_HOOK: Final = """\
#!/bin/sh
# Installed by tests/ci_local.py: CI's and Security's blocking checks, on every Python, before every push.
exec local/.venv/bin/python tests/ci_local.py
"""
_Yaml: TypeAlias = "str | int | bool | list[_Yaml] | dict[str, _Yaml] | None"


class Step(NamedTuple):
    """One `run:` step: its job, its shell command, and the environment it adds."""

    job: str
    command: str
    env: Mapping[str, str]


class Outcome(NamedTuple):
    """How one step went: its exit status (`None`: skipped), what it printed, and how long it took."""

    step: Step
    status: int | None
    output: str
    seconds: float


def steps(jobs: Sequence[str]) -> list[Step]:
    """Read each of `jobs`' `run:` steps from the workflow, adapted to run here.

    Returns:
      Them, in the workflow's order.

    """
    defined: dict[str, _Yaml] = _defined()
    found: list[Step] = []
    job: str
    for job in jobs:
        if job == _INTERPRETERS:
            found.extend(_interpreter_steps(defined))
            continue
        commands: list[str] = []
        chained_env: dict[str, str] = {}
        raw: _Yaml
        for raw in cast("list[_Yaml]", cast("dict[str, _Yaml]", defined[job])["steps"]):
            step: dict[str, _Yaml] = cast("dict[str, _Yaml]", raw)
            if _RUN not in step:
                continue
            env: dict[str, str] = {
                name: _LOCAL_ENV.get(name, os.environ.get(name, ""))
                if _EXPRESSION in str(value)
                else str(value)
                for name, value in cast("dict[str, _Yaml]", step.get("env", {})).items()
            }
            if job in _CHAINED:
                # a step this machine can't run (its tool is missing) leaves the chain, not the job
                adapted: str | None
                if (adapted := _adapted(str(step[_RUN]).strip())) is not None:
                    commands.append(adapted)
                chained_env.update(env)
            else:
                found.append(Step(job, str(step[_RUN]).strip(), env))
        if commands:
            found.append(Step(job, "\n".join(commands), chained_env))
    return found


def _defined() -> dict[str, _Yaml]:
    """Read the workflows' jobs.

    Returns:
      Them, by id.

    """
    jobs: dict[str, _Yaml] = {}
    path: Path
    for path in _WORKFLOWS:
        workflow: dict[str, _Yaml] = cast(
            "dict[str, _Yaml]",
            yaml.safe_load(path.read_text(encoding="utf-8")),  # type: ignore[no-untyped-call]
        )
        jobs.update(cast("dict[str, _Yaml]", workflow["jobs"]))
    return jobs


def _this_python() -> str:
    """Name the running interpreter as the workflow's matrix does (`3.14`, `3.14t`, `pypy3.11`).

    Returns:
      Its name.

    """
    version: str = f"{sys.version_info.major}.{sys.version_info.minor}"
    if sys.implementation.name == _PYPY:
        return f"{_PYPY}{version}"
    return f"{version}t" if sysconfig.get_config_var(_PY_GIL_DISABLED) else version


def _interpreter_steps(defined: Mapping[str, _Yaml]) -> list[Step]:
    """List a step per Python in the Test job's matrix but this one: install its group, run the tests.

    Returns:
      Them, in the matrix's order.

    """
    test: dict[str, _Yaml] = cast("dict[str, _Yaml]", defined["test"])
    matrix: dict[str, _Yaml] = cast("dict[str, _Yaml]", cast("dict[str, _Yaml]", test["strategy"])["matrix"])
    group: str = str(cast("list[_Yaml]", matrix["group"])[0])
    groups: dict[str, str] = {str(python): group for python in cast("list[_Yaml]", matrix["python"])}
    pins: dict[str, str] = {}
    raw: _Yaml
    for raw in cast("list[_Yaml]", matrix.get("include", [])):
        entry: dict[str, _Yaml] = cast("dict[str, _Yaml]", raw)
        groups[str(entry[_PYTHON])] = str(entry.get(_GROUP, group))
        if _PYPY in entry:
            pins[str(entry[_PYTHON])] = str(entry[_PYPY])
    found: list[Step] = []
    python: str
    for python, group in groups.items():
        if python == _this_python():
            continue  # the Test job's own steps run the tests on it
        venv: str = f"local/.venv-{python}"
        request: str = _pypy_build(python, pins[python]) if python in pins else python
        command: str = (
            f"uv sync -q --locked --no-install-project --no-build --python {request} --only-group {group}\n"
            f"uv pip install -q --python {venv} --no-deps --no-build-isolation -e .\n"
            f"{venv}/bin/python -m pytest -q -o cache_dir=local/.pytest_cache-{python}"
        )
        found.append(Step(_INTERPRETERS, command, {"UV_PROJECT_ENVIRONMENT": venv}))
    return found


def _pypy_build(python: str, pin: str) -> str:
    """Find the newest PyPy build uv has of an entry's line (`pypy3.11` at `v7.3.x`), as setup-python does.

    uv requests a PyPy by the Python version it implements alone, so the build is picked by its
    download's name (`pypy3.11-v7.3.23-linux64.tar.gz`). Downloads alone are listed: an installed
    build is listed without its URL, in place of its download.

    Returns:
      The build's uv key (`pypy-3.11.15-linux-x86_64-gnu`), or `python` if uv has none of that line.

    """
    request: str = f"{_PYPY}@{python.removeprefix(_PYPY)}"
    listed: subprocess.CompletedProcess[str] = subprocess.run(
        ["uv", "python", "list", request, "--all-versions", "--only-downloads", "--output-format", "json"],
        capture_output=True,
        text=True,
        check=True,
    )
    line: re.Pattern[str] = re.compile(re.escape(f"/{python}-{pin}-").replace(_ANY_PATCH, _PATCH_PART))
    build: dict[str, str | None]
    for build in cast("list[dict[str, str | None]]", json.loads(listed.stdout)):
        if line.search(build[_URL] or ""):
            return str(build[_KEY])
    return python


def _adapted(command: str) -> str | None:
    """Rewrite a runner-only command for this machine.

    Returns:
      The command to run, or `None` to skip it.

    """
    if command == _NPM_CI:
        return None if (_ROOT / ".github" / "node_modules").is_dir() else command
    tool: str = command.split(maxsplit=1)[0]
    if tool in _pinned_tools() and shutil.which(tool) is None:
        return None
    if command.startswith(_ZIZMOR) and not os.environ.get(_API_ENV):
        return command.replace(_ZIZMOR, f"{_ZIZMOR}{_OFFLINE} ", 1)
    if command.startswith(_PYTEST):
        return command.replace(_PYTEST, _PYTEST + _PARALLEL, 1)
    return command


def _pinned_tools() -> frozenset[str]:
    """Name the tools CI installs with mise, which run here only when they're on `PATH`.

    A key with a backend (`aqua:rhysd/actionlint`) names its tool by its last segment, as
    setup-tools resolves it.

    Returns:
      Their names.

    """
    listed: dict[str, _Yaml] = cast(
        "dict[str, _Yaml]",
        tomllib.loads(_CI_TOOLS.read_text(encoding=UTF8)).get("tools", {}),
    )
    return frozenset(re.split(r"[:/]", key)[-1] for key in listed)


def _run(step: Step) -> Outcome:
    """Run one step in the repository's root, with the venv's tools first on `PATH`.

    Returns:
      How it went.

    """
    start: float = time.monotonic()
    command: str | None
    if (command := _adapted(step.command)) is None:
        return Outcome(step, None, "", 0.0)
    # an empty value is unset: zizmor refuses an empty token, and `${VAR:+...}` reads both the same
    env: dict[str, str] = {**os.environ, **step.env, "PATH": f"{_VENV_BIN}{os.pathsep}{os.environ[_PATH]}"}
    env = {name: value for name, value in env.items() if value}
    done: subprocess.CompletedProcess[str] = subprocess.run(
        ["bash", "-e", "-o", "pipefail", "-c", command],  # as the runner runs a `run:` step
        cwd=_ROOT,
        env=env,
        capture_output=True,
        text=True,
        check=False,
    )
    return Outcome(step, done.returncode, done.stdout + done.stderr, time.monotonic() - start)


def run(jobs: Sequence[str]) -> int:
    """Run every step of `jobs` at once, reporting each as it finishes and each failure in full.

    Then each warning a passing step gave.

    Returns:
      The exit status: 1 if any step failed, else 0.

    """
    selected: list[Step] = steps(jobs)
    failed: list[Outcome] = []
    warned: list[str] = []
    pool: ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(selected)) as pool:
        futures: list[Future[Outcome]] = [pool.submit(_run, step) for step in selected]
        future: Future[Outcome]
        for future in as_completed(futures):
            outcome: Outcome = future.result()
            lines: list[str] = outcome.step.command.splitlines()
            label: str = f"{outcome.step.job}: {lines[-1] if outcome.step.job in _CHAINED else lines[0]}"
            if outcome.status is None:
                _say(f"skip          {label}")
            elif outcome.status:
                failed.append(outcome)
                _say(f"FAIL {outcome.seconds:6.1f}s {label} (exit {outcome.status})")
            else:
                _say(f"ok   {outcome.seconds:6.1f}s {label}")
                found: list[tuple[str, str]] = cast("list[tuple[str, str]]", _WARNING.findall(outcome.output))
                warned += [f"warn {where}: {said}" for where, said in found]
    for outcome in failed:
        _say(f"\n===== {outcome.step.job}: {outcome.step.command} (exit {outcome.status})\n{outcome.output}")
    _say("\n".join(["", *sorted(warned)]) if warned else "")
    _say(f"\n{len(failed)} of {len(selected)} steps failed." if failed else f"\nAll {len(selected)} passed.")
    return 1 if failed else 0


def _say(line: str) -> None:
    """Print one line of the report, at once (steps finish while others still run)."""
    _ = sys.stdout.write(f"{line}\n")
    _ = sys.stdout.flush()


def install_hook() -> Path:
    """Install a `pre-push` git hook that runs this, unless another hook is already there.

    Returns:
      The hook's path.

    Raises:
      SystemExit: a different `pre-push` hook is already installed.

    """
    hooks: str = subprocess.run(
        ["git", "rev-parse", "--git-path", "hooks"],
        cwd=_ROOT,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    hook: Path = _ROOT / hooks / "pre-push"
    if hook.exists() and hook.read_text(encoding=UTF8) != _HOOK:
        message: str = f"{hook} already exists: add a line running tests/ci_local.py to it"
        raise SystemExit(message)
    hook.parent.mkdir(parents=True, exist_ok=True)
    _ = hook.write_text(_HOOK, encoding=UTF8)
    hook.chmod(0o755)
    return hook


def main(argv: Sequence[str] | None = None) -> int:
    """Parse the command line and run the jobs (or install the hook first).

    Returns:
      The exit status.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=_DESCRIPTION)
    _ = parser.add_argument(_JOBS_2, nargs="*", help=f"CI jobs to run: {', '.join(_JOBS)} (default: all)")
    _ = parser.add_argument(_INSTALL_HOOK_OPTION, action=_STORE_TRUE, help=_HOOK_HELP)
    options: argparse.Namespace = parser.parse_args(argv)
    jobs: list[str] = cast("list[str]", options.jobs)
    unknown: list[str]
    if unknown := sorted(set(jobs) - set(_JOBS)):
        parser.error(f"unknown job: {', '.join(unknown)}")
    if cast("bool", options.install_hook):
        _say(f"Installed {install_hook()}.")
    return run(jobs or _JOBS)


if __name__ == "__main__":
    sys.exit(main())
