"""Stop tracking the run folders past `corpus-runs/`'s rule, leaving them on this machine's disk.

  local/.venv/bin/python -m scripts.retire_runs [--apply]

Kept tracked: each release's folder (`0.4.3-...`, no `-rc`), the latest `mega-*` and the latest
`super-*` by the time in their names. For every other folder with tracked files it prints the folder
and its size; `--apply` adds it to `corpus-runs/.gitignore` and takes its files out of the index
(`git rm --cached`), for the next commit to record. Run it after a mega or super run is kept. The
folders stay on disk, where later runs read them, and in git's history.
"""

import argparse
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Final, cast

from constricter.source.words import UTF8

_APPLY: Final = "--apply"
_STAMP: Final = "%m-%d-%Y-%H%M"
_STORE_TRUE: Final = "store_true"

ROOT: Final = Path(__file__).resolve().parents[1]
RUNS: Final = "corpus-runs"
_RELEASE: Final = re.compile(r"^\d+\.\d+\.\d+-\d\d-\d\d-\d{4}-\d{4}$")
_NAMED: Final = re.compile(r"^(mega|super)-(\d\d-\d\d-\d{4}-\d{4})$")
_MB: Final = 1e6
_FOLDER: Final = 1  # a tracked path's part that names its run's folder, under `corpus-runs/`


def latest(folders: set[str]) -> set[str]:
    """Find the latest `mega-*` and `super-*` folder by the time in their names.

    Returns:
      Them.

    """
    newest: dict[str, tuple[datetime, str]] = {}
    folder: str
    for folder in folders:
        match: re.Match[str] | None
        if (match := _NAMED.match(folder)) is not None:
            when: datetime = datetime.strptime(match[2], _STAMP).replace(tzinfo=UTC)
            if match[1] not in newest or when > newest[match[1]][0]:
                newest[match[1]] = (when, folder)
    return {folder for _, folder in newest.values()}


def tracked(root: Path) -> tuple[dict[str, int], dict[str, list[str]]]:
    """Read the run folders git tracks under `root`'s `corpus-runs/`.

    Returns:
      Each folder's bytes, and its tracked files.

    """
    listed: list[str] = subprocess.run(
        ["git", "ls-files", "--format=%(objectsize) %(path)", RUNS],
        cwd=root,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.splitlines()
    sizes: dict[str, int] = {}
    files: dict[str, list[str]] = {}
    line: str
    for line in listed:
        size: str
        path: str
        size, path = line.split(" ", 1)
        parts: list[str] = path.split("/")
        if len(parts) > _FOLDER + 1:
            sizes[parts[_FOLDER]] = sizes.get(parts[_FOLDER], 0) + int(size)
            files.setdefault(parts[_FOLDER], []).append(path)
    return sizes, files


def retire(root: Path, folders: list[str], files: dict[str, list[str]]) -> None:
    """Add each folder to `corpus-runs/.gitignore`, once, and take its files out of the index."""
    ignore: Path = root / RUNS / ".gitignore"
    written: str = ignore.read_text(encoding=UTF8)
    added: str = "".join(f"/{folder}/\n" for folder in folders if f"/{folder}/\n" not in written)
    _ = ignore.write_text(written + added, encoding=UTF8)
    _ = subprocess.run(
        ["git", "rm", "--cached", "--quiet", "--", *(path for each in folders for path in files[each])],
        cwd=root,
        check=True,
    )


def main(argv: list[str], root: Path = ROOT) -> int:
    """Print the folders kept and those retired; with `--apply`, retire them.

    Returns:
      0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument(_APPLY, action=_STORE_TRUE)
    apply: bool = cast("bool", parser.parse_args(argv).apply)
    sizes: dict[str, int]
    files: dict[str, list[str]]
    sizes, files = tracked(root)
    kept: set[str] = latest(set(sizes)) | {folder for folder in sizes if _RELEASE.match(folder)}
    retired: list[str] = sorted(set(sizes) - kept)
    print(f"kept {sum(sizes[each] for each in kept) / _MB:.1f} MB: {', '.join(sorted(kept))}")
    folder: str
    for folder in retired:
        print(f"retired {sizes[folder] / _MB:>6.1f} MB {folder}")
    if apply and retired:
        retire(root, retired, files)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
