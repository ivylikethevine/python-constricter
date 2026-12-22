"""Count the new type errors readthedocs' `declared` guesses bring, which no corpus run type-checks.

  local/.venv/bin/python -u -m scripts.scratch.declared_errors

readthedocs has no suite (its tests run past a run's 900 seconds), so no run checks its fixes. This
copies its package (`local/corpus-sources/readthedocs-2026.12.15`) three times, into a fresh
`local/scratch/declared-errors/run.*/` (remove it once read): as released, fixed with `--fix --unsafe-fixes --all-scopes`
without the `declared` kind (`--fix-ignore declared`), and with it; each in its sdist's
environment (`VIRTUAL_ENV`), as a corpus run fixes it. basedpyright checks each (standard mode,
that environment), and the errors are compared by file, rule and message, lines left out: what the
last has and the second hasn't is what the `declared` fixes bring. Prints the counts and those
errors, and the number of `declared` fixes made; writes each check's JSON beside its copy.
"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
from collections import Counter
from pathlib import Path
from typing import Final

ROOT: Final = Path(__file__).resolve().parents[2]
SOURCE: Final = ROOT / "local/corpus-sources/readthedocs-2026.12.15"
PACKAGE: Final = SOURCE / "readthedocs.org-2026.12.15/readthedocs"
VENV: Final = SOURCE / ".venv"
WORK: Final = ROOT / "local/scratch/declared-errors"
_Error = tuple[str, str, str]  # file, rule, message


def _copy(work: Path, label: str) -> Path:
    """Copy the package to `work/label/readthedocs`, with a basedpyright config beside it."""
    where: Path = work / label
    _ = shutil.copytree(PACKAGE, where / "readthedocs")
    config: dict[str, object] = {
        "venvPath": str(VENV.parent),
        "venv": VENV.name,
        "typeCheckingMode": "standard",
        "include": ["readthedocs"],
    }
    _ = (where / "pyrightconfig.json").write_text(json.dumps(config), encoding="utf-8")
    return where


def _fix(where: Path, extra: list[str]) -> int:
    """Fix the copy at `where` as a corpus run's `fix-unsafe` does, with `extra`.

    Returns:
      How many `declared` fixes it made.
    """
    environment: dict[str, str] = {**os.environ, "VIRTUAL_ENV": str(VENV)}
    command: list[str] = [
        sys.executable,
        "-m",
        "constricter",
        "--fix",
        "--unsafe-fixes",
        "--show-fixes",
        "--format=json",
        "--all-scopes",
        "--jobs=1",
        "--exit-zero",
        *extra,
        "readthedocs",
    ]
    done: subprocess.CompletedProcess[str] = subprocess.run(
        command, cwd=where, env=environment, capture_output=True, text=True, check=True, timeout=1800
    )
    shown: list[dict[str, object]] = json.loads(done.stdout)
    return sum(
        1
        for each in shown
        if isinstance(each.get("fix"), dict) and "declared" in each["fix"].get("kinds", [])  # type: ignore[union-attr]
    )


def _errors(where: Path) -> Counter[_Error]:
    """Check the copy at `where` with basedpyright.

    Returns:
      Its errors, by file, rule and message.
    """
    done: subprocess.CompletedProcess[str] = subprocess.run(
        [sys.executable, "-m", "basedpyright", "--project", str(where), "--outputjson"],
        cwd=where,
        capture_output=True,
        text=True,
        check=False,
        timeout=1800,
    )
    _ = (where / "basedpyright.json").write_text(done.stdout, encoding="utf-8")
    found: dict[str, object] = json.loads(done.stdout)
    errors: Counter[_Error] = Counter()
    for each in found["generalDiagnostics"]:  # type: ignore[union-attr]
        if each["severity"] == "error":
            path: str = os.path.relpath(each["file"], where)
            errors[path, each.get("rule", ""), each["message"]] += 1
    return errors


def main() -> int:
    """Copy, fix and check the three, and print what the `declared` fixes bring."""
    WORK.mkdir(parents=True, exist_ok=True)
    work: Path = Path(tempfile.mkdtemp(prefix="run.", dir=WORK))  # a fresh one each run, never removed
    print(f"copies in {work.relative_to(ROOT)}", flush=True)
    released: Counter[_Error] = _errors(_copy(work, "released"))
    print(f"released: {sum(released.values())} errors", flush=True)
    without: Path = _copy(work, "without")
    _ = _fix(without, ["--fix-ignore", "declared"])
    others: Counter[_Error] = _errors(without)
    print(f"fixed, without declared: {sum(others.values())} errors", flush=True)
    full: Path = _copy(work, "with")
    made: int = _fix(full, [])
    every: Counter[_Error] = _errors(full)
    print(f"fixed, with declared ({made} declared fixes): {sum(every.values())} errors", flush=True)
    new: Counter[_Error] = every - others
    gone: Counter[_Error] = others - every
    print(f"new with declared: {sum(new.values())}; gone with it: {sum(gone.values())}")
    error: _Error
    count: int
    for error, count in sorted(new.items()):
        print(f"  + {count} {error[0]} [{error[1]}] {error[2][:160]}")
    for error, count in sorted(gone.items()):
        print(f"  - {count} {error[0]} [{error[1]}] {error[2][:160]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
