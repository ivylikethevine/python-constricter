"""Check a tree with this checkout and with a compiled wheel's install: the same findings, and each's time.

  local/.venv/bin/python -m scripts.compiled_compare SITE TREE [TREE ...] [--runs N] [--jobs N] [--fix]

SITE is the `site-packages` the compiled wheel is installed in (`uv venv local/.venv-compiled`, then
`uv pip install --python local/.venv-compiled --no-deps dist/python_constricter-*-cp3*.whl`), put
first on `PYTHONPATH` for this checkout's interpreter, so both see the same installed packages (whose
types `--fix` reads). Each runs `python -m constricter --level=suffocate
--all-scopes --format=json --exit-zero --jobs=N` (1 unless given) on each TREE from `$TMPDIR` (so
neither imports the checkout by the working directory), `--runs` times (3), and prints the median
seconds of each and whether their findings are the same, the first that differs if not. With
`--fix`, `--diff --unsafe-fixes` instead, its output compared. Writes nothing. Outside a sandbox
for `--jobs` above 1.
"""

import json
import os
import statistics
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

_COMPILED: Final = "compiled"
_INTERPRETED: Final = "interpreted"
_OPTION: Final = "--"

if TYPE_CHECKING:
    from collections.abc import Iterator

    from constricter.cli.lsp.protocol import Json

ROOT: Final = Path(__file__).resolve().parents[1]
INTERPRETED: Final = ROOT / "local" / ".venv" / "bin" / "python"
_FAILED: Final = 2  # constricter's exits above it: 0-2 are clean, found, or a file that doesn't parse
_TAIL: Final = 2000  # characters of a failed run's error output shown
_RUNS: Final = "--runs"
_JOBS: Final = "--jobs"
_FIX: Final = "--fix"
_NAMES: Final = ("interpreted", "compiled")


def run(site: str, tree: str, jobs: str, *, fix: bool) -> tuple[float, str]:
    """Check (or fix) `tree`, with the constricter in `site` if given.

    Returns:
      The seconds it took, and its output.

    """
    mode: list[str] = ["--diff", "--unsafe-fixes"] if fix else ["--format=json", "--exit-zero"]
    command: list[str] = [
        str(INTERPRETED),
        "-m",
        "constricter",
        "--level=suffocate",
        "--all-scopes",
        *mode,
        f"--jobs={jobs}",
        tree,
    ]
    start: float = time.perf_counter()
    env: dict[str, str] = {**os.environ, "PYTHONPATH": site} if site else dict(os.environ)
    done: subprocess.CompletedProcess[str] = subprocess.run(
        command,
        capture_output=True,
        text=True,
        cwd=tempfile.gettempdir(),
        env=env,
        check=False,
    )
    seconds: float = time.perf_counter() - start
    if done.returncode > _FAILED:
        sys.exit(f"{site or 'this checkout'} on {tree} exited {done.returncode}:\n{done.stderr[-_TAIL:]}")
    return seconds, done.stdout


def first_difference(interpreted: str, compiled: str) -> str:
    """Name the first finding two JSON listings differ in.

    Returns:
      Both counts and the first pair that differs.

    """
    left: list[Json] = cast("list[Json]", json.loads(interpreted))
    right: list[Json] = cast("list[Json]", json.loads(compiled))
    pairs: Iterator[tuple[Json, Json]] = zip(left, right, strict=False)
    first: tuple[Json, Json] | None = next(((a, b) for a, b in pairs if a != b), None)
    return f"  {len(left)} and {len(right)} findings; first differing: {first}"


def compare(compiled: str, tree: str, *, runs: int, jobs: str, fix: bool) -> tuple[str, bool]:
    """Run both builds on `tree` `runs` times each.

    Returns:
      What to print, and whether their outputs are the same.

    """
    seconds: dict[str, list[float]] = {name: [] for name in _NAMES}
    outputs: dict[str, str] = dict.fromkeys(_NAMES, "")
    name: str
    site: str
    for name, site in zip(_NAMES, ("", compiled), strict=True):
        for _ in range(runs):
            took: float
            took, outputs[name] = run(site, str(Path(tree).absolute()), jobs, fix=fix)
            seconds[name].append(took)
    same: bool = outputs[_NAMES[0]] == outputs[_NAMES[1]]
    medians: dict[str, float] = {name: statistics.median(each) for name, each in seconds.items()}
    told: str = "same output" if same else "OUTPUT DIFFERS"
    said: str = (
        f"{tree}: interpreted {medians[_INTERPRETED]:.1f}s, compiled {medians[_COMPILED]:.1f}s "
        f"({medians[_INTERPRETED] / medians[_COMPILED]:.2f}x), {told}"
    )
    if not same and not fix:
        said += "\n" + first_difference(outputs[_NAMES[0]], outputs[_NAMES[1]])
    return said, same


def main(argv: list[str]) -> int:
    """Compare the builds on each tree.

    Returns:
      1 if any tree's output differs, else 0.

    """
    runs: int = int(argv[argv.index(_RUNS) + 1]) if _RUNS in argv else 3
    jobs: str = argv[argv.index(_JOBS) + 1] if _JOBS in argv else "1"
    fix: bool = _FIX in argv
    values: set[str] = {argv[i + 1] for i, arg in enumerate(argv) if arg in {_RUNS, _JOBS}}
    compiled: str
    trees: list[str]
    compiled, *trees = [arg for arg in argv if not arg.startswith(_OPTION) and arg not in values]
    differs: int = 0
    tree: str
    for tree in trees:
        said: str
        same: bool
        said, same = compare(compiled, tree, runs=runs, jobs=jobs, fix=fix)
        print(said, flush=True)
        differs += not same
    return 1 if differs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
