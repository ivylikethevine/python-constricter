"""Run the repository's per-file checks on a few files, and print only what fails.

    local/.venv/bin/python -m scripts.scratch.lint_files FILE [FILE ...]

ruff check, ruff format --check, mypy, basedpyright, pylint, flake8 (one job, for the sandbox) and
constricter at the suffocate level, each on the files given, from the repository's root, one after
another on one core. A few minutes at most on a handful of modules, 16CPU/60GB. Exits non-zero
when any fails.
"""

import subprocess
import sys

_PYTHON = sys.executable
_CHECKS = (
    ("ruff", [_PYTHON, "-m", "ruff", "check", "--quiet"]),
    ("format", [_PYTHON, "-m", "ruff", "format", "--check", "--quiet"]),
    ("mypy", [_PYTHON, "-m", "mypy"]),
    ("basedpyright", [_PYTHON, "-m", "basedpyright"]),
    ("pylint", [_PYTHON, "-m", "pylint", "--score=n"]),
    ("flake8", [_PYTHON, "-m", "flake8", "-j1"]),
    ("constricter", [_PYTHON, "-m", "constricter", "--level=suffocate", "--all-scopes"]),
)


def main() -> None:
    files = sys.argv[1:]
    failed = 0
    for name, command in _CHECKS:
        done = subprocess.run([*command, *files], capture_output=True, text=True, check=False)
        print(f"{name:<13} {'ok' if done.returncode == 0 else 'FAILED'}", flush=True)
        if done.returncode:
            failed += 1
            print(done.stdout + done.stderr, flush=True)
    raise SystemExit(failed)


if __name__ == "__main__":
    main()
