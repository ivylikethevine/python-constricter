"""Profile each worker's first batch of a check: what a worker works out before its first file is checked.

  local/.venv/bin/python -u scripts/scratch/first_check_profile.py PATH [--jobs N] [--top N]

Run from the checkout. Checks PATH as `parallel_timeline.py --fork` does (the workers forked, as a
sandbox allows, so each has this process's wrapper), with `schedule.check_asked` profiled the first
time each worker runs it; every later batch runs as it is. Each worker's profile is written to
`local/scratch/first-check/<pid>.prof`, and the one of the longest first batch is printed: its files,
its seconds and its `--top` functions (25) by cumulative time. A check's seconds: the standard
library took 20 on 16CPU/60GB.
"""

import cProfile
import multiprocessing
import os
import pstats
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from constricter.cli import schedule  # noqa: E402  # from the working directory's checkout
from constricter.cli.command import main  # noqa: E402

_OUT: Path = Path("local/scratch/first-check")
_asked = schedule.check_asked
_seen: set[int] = set()


def profiled(check: object, asked: object) -> object:
    """Run a worker's batch, its first one under the profiler."""
    if os.getpid() in _seen:
        return _asked(check, asked)  # type: ignore[arg-type]
    _seen.add(os.getpid())
    profile: cProfile.Profile = cProfile.Profile()
    start: float = time.perf_counter()
    try:
        return profile.runcall(_asked, check, asked)
    finally:
        took: float = time.perf_counter() - start
        names: str = " ".join(each[0].name for each in asked[0])  # type: ignore[index]
        profile.dump_stats(_OUT / f"{os.getpid()}.prof")
        (_OUT / f"{os.getpid()}.txt").write_text(f"{took:.3f} {names}\n", encoding="utf-8")


def run() -> None:
    """Check the path the command line names, then print the longest first batch's profile."""
    args: list[str] = sys.argv[1:]
    jobs: str = args[args.index("--jobs") + 1] if "--jobs" in args else "0"
    top: int = int(args[args.index("--top") + 1]) if "--top" in args else 25
    _OUT.mkdir(parents=True, exist_ok=True)
    old: Path
    for old in _OUT.glob("*.*"):
        old.unlink()
    multiprocessing.set_start_method("fork")
    schedule.check_asked = profiled  # type: ignore[assignment]
    _ = main(
        [
            f"--jobs={jobs}",
            "--level=suffocate",
            "--all-scopes",
            "--exit-zero",
            "-q",
            "--output-file",
            os.devnull,
            args[0],
        ],
        leaving=True,
    )
    firsts: list[tuple[float, str, Path]] = []
    said: Path
    for said in _OUT.glob("*.txt"):
        took, _, names = said.read_text(encoding="utf-8").strip().partition(" ")
        firsts.append((float(took), names, said.with_suffix(".prof")))
    for took_each, names, _ in sorted(firsts):
        print(f"{took_each:6.3f}  {names}")
    longest: tuple[float, str, Path] = max(firsts)
    print(f"\nthe longest, {longest[1]}:")
    pstats.Stats(str(longest[2])).sort_stats("cumulative").print_stats(top)


if __name__ == "__main__":
    run()
