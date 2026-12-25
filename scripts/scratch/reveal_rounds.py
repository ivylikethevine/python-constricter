"""Probe: what mypy says of one file each time `--fix --infer-with=mypy` reads it, on the lines holding a word.

  local/.venv/bin/python -u scripts/scratch/reveal_rounds.py PACKAGE_DIR FILE_SUFFIX WORD [VENV]

Copies PACKAGE_DIR into a folder of its own under `local/` with an empty `mypy.ini`, as a corpus
run's copy of an sdist has, and fixes it from there, in VENV as its `VIRTUAL_ENV` (this Python's,
without it), with the CLI in this process (`--fix
--unsafe-fixes --all-scopes --level=suffocate --jobs=1 --infer-fresh --infer-with=mypy`), with
`reveal._read` wrapped. For the file whose path ends FILE_SUFFIX, each time mypy's output is read:
each line of it on a line of the file's shadow that holds WORD, with that line, then the hints
kept for such lines. Last, the file's lines holding WORD as the fixes left them. The copy is
removed after. One process: pip, 321 files asked in its first round, took about half a minute on
16CPU/60GB.
"""

import contextlib
import io
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

from constricter.cli import command
from constricter.cli.lsp import reveal

_LOCAL = Path(__file__).resolve().parents[2] / "local"
_PREFIX = "reveal-rounds."
_SAID = re.compile(r"^(?P<path>.+?):(?P<line>\d+)(?::\d+)*: (?P<rest>.*)$")
_SHOWN = 220  # characters of a line of mypy's


def main(package: Path, suffix: str, word: str, venv: str = sys.prefix) -> int:
    """Print what the docstring says.

    Returns:
      The CLI's exit status.

    """
    root: Path = Path(tempfile.mkdtemp(prefix=_PREFIX, dir=_LOCAL))
    shutil.copytree(package, root / package.name, ignore=shutil.ignore_patterns("__pycache__"))
    (root / "mypy.ini").write_text("[mypy]\n", encoding="utf-8")
    read: Any = reveal._read
    log: list[str] = []

    def logged(lines: Any, asked: Any, hints: Any) -> None:
        said: list[str] = [line.rstrip("\r\n") for line in lines]
        mine: list[str] = [name for name in asked if name.endswith(suffix)]
        shadows: dict[str, list[str]] = {
            name: asked[name].shadow.text.decode("utf-8", "replace").split("\n") for name in mine
        }
        if mine:
            log.append(f"mypy read: {len(asked)} files asked")
        line: str
        for line in said:
            match: re.Match[str] | None = _SAID.match(line)
            if match is None or match["path"] not in shadows:
                continue
            shadow: list[str] = shadows[match["path"]]
            at: int = int(match["line"])
            text: str = shadow[at - 1] if 0 < at <= len(shadow) else ""
            if word in text:
                log.append(f"  shadow {at}: {text.strip()}  ->  {match['rest'][:_SHOWN]}")
        read(said, asked, hints)
        name: str
        for name in mine:
            texts: list[str] = shadows[name]
            where: tuple[int, int]
            for where, hint in sorted(hints[asked[name].path].items()):
                # A hint's line is the file's own: found again in the shadow by the reveal's place.
                for at, place in asked[name].shadow.places.items():
                    if place == where and word in texts[at - 1]:
                        log.append(f"  kept for line {where[0]}: {hint[0]}")

    reveal._read = logged
    back: str = os.getcwd()
    os.environ["VIRTUAL_ENV"] = venv
    os.chdir(root)
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            status: int = command.main(
                [
                    "--fix",
                    "--unsafe-fixes",
                    "--all-scopes",
                    "--level=suffocate",
                    "--jobs=1",
                    "--infer-fresh",
                    "--infer-with=mypy",
                    "--exit-zero",
                    "--quiet",
                    package.name,
                ]
            )
        print("\n".join(log))
        fixed: Path
        for fixed in sorted((root / package.name).rglob("*.py")):
            if str(fixed).endswith(suffix):
                number: int
                text: str
                for number, text in enumerate(fixed.read_text(encoding="utf-8").splitlines(), 1):
                    if word in text:
                        print(f"left {number}: {text.strip()}")
    finally:
        os.chdir(back)
        if root.parent == _LOCAL and root.name.startswith(_PREFIX):
            shutil.rmtree(root)
    return status


if __name__ == "__main__":
    sys.exit(
        main(
            Path(sys.argv[1]).resolve(),
            sys.argv[2],
            sys.argv[3],
            *(str(Path(each).resolve()) for each in sys.argv[4:5]),
        )
    )
