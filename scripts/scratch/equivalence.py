"""Compare the working tree's check and `--fix` outputs with a commit's, byte for byte.

  local/.venv/bin/python -u scripts/scratch/equivalence.py OUT [--ref REF] [--jobs N] [--ref-jobs N]
      [--only NAME,...] [--fork]

For a change meant to keep every output the same. REF's `constricter` (HEAD by default) is taken
from git into OUT/ref; each output is written by it and by the working tree's, both run from here
(the working directory's `pyproject.toml` is the check's config: its `min-python` changes fixes'
safety), into OUT/ref and OUT/tree. The outputs: a check of the standard library, pydantic and pandas
with `--show-fixes`, and pydantic's `--unsafe-fixes` with LVA013 (`--only` names some). pandas is
checked in its suite's environment (`VIRTUAL_ENV`). `--jobs` is the check's, 0 (every CPU) unless
given, and `--ref-jobs` REF's where it's another (1, to hold the workers' output to one process's);
`--fork` runs both through `forked.py`, whose workers a sandbox allows. Prints each output as
`same` or `differs`, and exits 1 if any differs.
"""

import argparse
import io
import os
import subprocess
import sys
import tarfile
from pathlib import Path

_HERE: Path = Path.cwd()
_PYTHON: str = sys.executable
_CORPORA: Path = _HERE / "local"
_LIB: Path = _CORPORA / "corpus-sources/standard library-3.14.7/Python-3.14.7/Lib"
_PYDANTIC: Path = _CORPORA / "corpus-suites/pydantic-v2.14.0/pydantic"
_PANDAS: Path = _CORPORA / "corpus-suites/pandas-v3.0.6/pandas"
_PANDAS_ENV: Path = _CORPORA / "corpus-suites/pandas-v3.0.6/.venv"
_CHECK: tuple[str, ...] = (
    "--level=suffocate",
    "--all-scopes",
    "--exit-zero",
    "--format=json",
    "--show-fixes",
)
_UNSAFE: tuple[str, ...] = (
    "--unsafe-fixes",
    "--extend-select",
    "LVA013",
    "--format=json",
    "--show-fixes",
    "--exit-zero",
)
# Each output: its options, the tree it checks, and its environment, if not the run's own.
_OUTPUTS: dict[str, tuple[tuple[str, ...], Path, Path | None]] = {
    "stdlib": (_CHECK, _LIB, None),
    "pydantic": (_CHECK, _PYDANTIC, None),
    "pydantic-unsafe": (_UNSAFE, _PYDANTIC, None),
    "pandas": (_CHECK, _PANDAS, _PANDAS_ENV),
}
_UNPARSED: int = 2  # the standard library's exit whatever `--exit-zero` says: some of its tests don't parse


def extracted(ref: str, into: Path) -> None:
    """Write `ref`'s `constricter` package under `into`, with the working tree's generated files.

    Those git ignores (`_version.py`, the standard library's tables) are the build's, not a commit's.
    """
    archive: bytes = subprocess.run(
        ["git", "archive", "--format=tar", ref, "constricter"],
        check=True,
        capture_output=True,
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(into, filter="data")
    generated: list[str] = subprocess.run(
        ["git", "ls-files", "--others", "--ignored", "--exclude-standard", "constricter"],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.split()
    name: str
    for name in generated:
        if "__pycache__" not in name:
            (into / name).parent.mkdir(parents=True, exist_ok=True)
            _ = (into / name).write_bytes((_HERE / name).read_bytes())


def written(code: Path, name: str, jobs: int, out: Path, *, fork: bool = False) -> None:
    """Write output `name` as the package under `code` finds it, into `out`; `fork`: by `forked.py`."""
    options: tuple[str, ...]
    tree: Path
    venv: Path | None
    options, tree, venv = _OUTPUTS[name]
    env: dict[str, str] = {**os.environ, "PYTHONPATH": str(code)}
    if venv is not None:
        env["VIRTUAL_ENV"] = str(venv)
    run: list[str] = [str(_HERE / "scripts/scratch/forked.py")] if fork else ["-m", "constricter"]
    with (out / f"{name}.json").open("wb") as stdout, (out / f"{name}.err").open("wb") as stderr:
        done: subprocess.CompletedProcess[bytes] = subprocess.run(
            # `-P`: the working directory isn't put first, so `PYTHONPATH` alone says which package runs.
            [_PYTHON, "-P", *run, f"--jobs={jobs}", *options, str(tree)],
            stdout=stdout,
            stderr=stderr,
            env=env,
            cwd=_HERE,
            check=False,
        )
    if done.returncode not in {0, _UNPARSED if name == "stdlib" else 0}:
        raise SystemExit(f"{name} by {code}: exit {done.returncode}, see {out / name}.err")


def main() -> int:
    """Write and compare every asked output (see the module docstring).

    Returns:
      1 if any differs, else 0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument("out", type=Path)
    _ = parser.add_argument("--ref", default="HEAD")
    _ = parser.add_argument("--jobs", type=int, default=0)
    _ = parser.add_argument("--only", default=",".join(_OUTPUTS))
    _ = parser.add_argument("--fork", action="store_true")
    _ = parser.add_argument("--ref-jobs", type=int)
    given: argparse.Namespace = parser.parse_args()
    out: Path = given.out
    names: list[str] = given.only.split(",")
    ref: Path = out / "ref"
    tree: Path = out / "tree"
    ref.mkdir(parents=True)
    tree.mkdir()
    extracted(given.ref, ref)
    differs: bool = False
    name: str
    for name in names:
        ref_jobs: int = given.jobs if given.ref_jobs is None else given.ref_jobs
        written(ref, name, ref_jobs, ref, fork=given.fork)
        written(_HERE, name, given.jobs, tree, fork=given.fork)
        same: bool = (ref / f"{name}.json").read_bytes() == (tree / f"{name}.json").read_bytes()
        differs = differs or not same
        print(f"{name:16} {'same' if same else 'differs'}")
    return int(differs)


if __name__ == "__main__":
    raise SystemExit(main())
