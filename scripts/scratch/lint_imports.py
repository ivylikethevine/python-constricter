"""Check the package's import contracts (`[tool.importlinter]`), as `lint-imports` does.

    local/.venv/bin/python -m scripts.scratch.lint_imports

For a session that can run this Python and not the `lint-imports` executable. Seconds; exits as it does.
"""

import sys

from importlinter.cli import lint_imports_command

if __name__ == "__main__":
    sys.exit(lint_imports_command())
