"""Time a check of the standard library and of pandas at several worker counts, with its memory.

  local/.venv/bin/python -u scripts/scratch/parallel_timings.py [--jobs 0,1,2,4,8] [--runs 2] [--only NAME]
      [--against DIR]

Run from the checkout, outside a sandbox (workers need the forkserver's socket), on a quiet
machine. Each check is `peak_rss.py`'s (`--level=suffocate --all-scopes`, output dropped), run as
`python -m constricter` from here, pandas in its suite's environment. Its memory is the most the
whole process tree held at once (the main process and its workers, `/proc` sampled each quarter
second). Prints a row a corpus and worker count: each run's seconds, the best, and the peak; and
writes them to `local/scratch/parallel-<date>.txt`. With `--against DIR` each run follows one by
DIR's `constricter` (another commit's, as `equivalence.py` leaves one in its `OUT/ref`), whose rows
are marked `*`.
"""

import argparse
import os
import subprocess
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

_HERE: Path = Path.cwd()
_PAGE: int = os.sysconf("SC_PAGE_SIZE")
_GIB: int = 1 << 30
_CORPORA: dict[str, tuple[Path, Path | None]] = {
    "stdlib": (_HERE / "local/corpus-sources/standard library-3.14.7/Python-3.14.7/Lib", None),
    "pandas": (
        _HERE / "local/corpus-suites/pandas-v3.0.6/pandas",
        _HERE / "local/corpus-suites/pandas-v3.0.6/.venv",
    ),
}
_CHECK: tuple[str, ...] = (
    "--level=suffocate",
    "--all-scopes",
    "--exit-zero",
    "-q",
    "--output-file",
    os.devnull,
)


def tree_rss(pid: int) -> int:
    """Sum the resident memory of a process and every process under it, from `/proc`."""
    total: int = 0
    todo: list[int] = [pid]
    while todo:
        each: int = todo.pop()
        try:
            total += int(Path(f"/proc/{each}/statm").read_text(encoding="ascii").split()[1]) * _PAGE
            for task in Path(f"/proc/{each}/task").iterdir():
                todo.extend(int(child) for child in (task / "children").read_text(encoding="ascii").split())
        except (OSError, ValueError):  # it ended between the listing and the read
            continue
    return total


def timed(path: Path, venv: Path | None, jobs: int, code: Path | None = None) -> tuple[float, int]:
    """Check `path` with `jobs` workers, sampling its process tree's memory.

    `code`: a folder whose `constricter` checks, not this checkout's (see `--against`).

    Returns:
      Its seconds, and the most memory the tree held at once.

    """
    env: dict[str, str] = dict(os.environ)
    if venv is not None:
        env["VIRTUAL_ENV"] = str(venv)
    if code is not None:
        env["PYTHONPATH"] = str(code.resolve())
    start: float = time.perf_counter()
    process: subprocess.Popen[bytes] = subprocess.Popen(
        [
            sys.executable,
            *(["-P"] if code else []),
            "-m",
            "constricter",
            f"--jobs={jobs}",
            *_CHECK,
            str(path),
        ],
        cwd=_HERE,
        env=env,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    peak: list[int] = [0]
    done: threading.Event = threading.Event()

    def sample() -> None:
        while not done.wait(0.25):
            peak[0] = max(peak[0], tree_rss(process.pid))

    sampler: threading.Thread = threading.Thread(target=sample, daemon=True)
    sampler.start()
    _ = process.wait()
    seconds: float = time.perf_counter() - start
    done.set()
    sampler.join()
    return seconds, peak[0]


def main() -> None:
    """Time each corpus at each worker count (see the module docstring)."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument("--jobs", default="0,1,2,4,8")
    _ = parser.add_argument("--runs", type=int, default=2)
    _ = parser.add_argument("--only", default=",".join(_CORPORA))
    _ = parser.add_argument("--against", type=Path)
    given: argparse.Namespace = parser.parse_args()
    out: Path = _HERE / "local/scratch" / f"parallel-{datetime.now().astimezone():%m-%d-%H%M}.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    lines: list[str] = [f"{'corpus':8} {'jobs':>4}  {'seconds':24} {'best':>6}  {'peak GiB':>8}"]
    print(lines[0])
    name: str
    for name in given.only.split(","):
        path: Path
        venv: Path | None
        path, venv = _CORPORA[name]
        jobs: int
        for jobs in (int(each) for each in given.jobs.split(",")):
            # With `--against`, a run of its code before each of this checkout's: the machine's drift is both's.
            sides: dict[str, list[tuple[float, int]]] = {}
            for _ in range(given.runs):
                if given.against is not None:
                    sides.setdefault(f"{name}*", []).append(timed(path, venv, jobs, given.against))
                sides.setdefault(name, []).append(timed(path, venv, jobs))
            for label, found in sides.items():
                seconds: str = " ".join(f"{each:6.1f}" for each, _ in found)
                line: str = (
                    f"{label:8} {jobs:>4}  {seconds:24} {min(each for each, _ in found):6.1f}"
                    f"  {max(peak for _, peak in found) / _GIB:8.2f}"
                )
                lines.append(line)
                print(line)
    _ = out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"written to {out.relative_to(_HERE)}")


if __name__ == "__main__":
    main()
