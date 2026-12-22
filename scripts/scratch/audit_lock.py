"""Run CI's dependency audit on `uv.lock` here: the export, then pip-audit over it.

  local/.venv/bin/python -m scripts.scratch.audit_lock

As `security.yml`'s audit job runs it, with `--no-config` so the user's uv settings (a global
`exclude-newer`) don't fail `--locked`. The export goes to `local/audit.txt`; exits with pip-audit's
status, or the export's where it fails.
"""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
EXPORTED = ROOT / "local" / "audit.txt"


def main() -> int:
    """Export the lock and audit it.

    Returns:
      The failing step's status, else 0.

    """
    uv = shutil.which("uv") or "uv"
    export = [
        uv,
        "export",
        "--no-config",
        "--locked",
        "--no-emit-project",
        "--format",
        "requirements-txt",
        "--quiet",
        "-o",
        str(EXPORTED),
    ]
    done = subprocess.run(export, cwd=ROOT, check=False, timeout=120)
    if done.returncode:
        return done.returncode
    audit = [
        str(Path(sys.executable).with_name("pip-audit")),
        "--strict",
        "--require-hashes",
        "--disable-pip",
        "-r",
        str(EXPORTED),
    ]
    return subprocess.run(audit, cwd=ROOT, check=False, timeout=300).returncode


if __name__ == "__main__":
    sys.exit(main())
