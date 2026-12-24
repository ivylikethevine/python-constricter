"""Run Python's own arguments under another of the project's environments, as a session's rules allow.

  local/.venv/bin/python scripts/scratch/in_python.py ENVIRONMENT ARGUMENT...

ENVIRONMENT: a virtual environment's folder (`local/.venv-3.11`, which `tests/ci_local.py
interpreters` makes); the ARGUMENTs are its Python's (`-m pytest tests/cli -q`). Runs it in the
working directory and exits with its status: a change is checked on CI's oldest Python without a
run of every interpreter. Writes nothing itself.
"""

import subprocess
import sys
from pathlib import Path


def main(argv: list[str]) -> int:
    """Run the environment's Python with the arguments after it, and give its exit status."""
    python = Path(argv[0]) / "bin" / "python"
    return subprocess.run([str(python), *argv[1:]], check=False).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
