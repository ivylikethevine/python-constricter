"""Compare two tracemalloc snapshots `peak_phases.py --trace-check --dump` wrote: what the second holds more of.

  local/.venv/bin/python scripts/scratch/snapshot_diff.py BEFORE.snap AFTER.snap [--top N] [--frames N]

Groups the allocations still held by their traceback's innermost frames inside constricter (the
interpreter's own and the standard library's frames above them skipped), and prints the sites whose
held memory grew most, with the total difference.
"""

import argparse
import tracemalloc
from collections import Counter

_GIB: int = 1 << 30
_OWN: str = "/constricter/"


def site(trace: tracemalloc.Traceback, frames: int) -> str:
    """Name an allocation by the innermost frames that are constricter's (all of them if none is)."""
    # A traceback's frames run from the oldest to the newest.
    own: list[tracemalloc.Frame] = [frame for frame in reversed(trace) if _OWN in frame.filename]
    chosen: list[tracemalloc.Frame] = (own or list(trace))[:frames]
    return " <- ".join(
        f"{frame.filename.rpartition(_OWN)[2] or frame.filename}:{frame.lineno}" for frame in chosen
    )


def held(path: str, frames: int) -> Counter[str]:
    """Sum a snapshot's held memory by site."""
    snapshot: tracemalloc.Snapshot = tracemalloc.Snapshot.load(path)
    found: Counter[str] = Counter()
    stat: tracemalloc.Statistic
    for stat in snapshot.statistics("traceback"):
        found[site(stat.traceback, frames)] += stat.size
    return found


def main() -> None:
    """Print the sites the second snapshot holds more at (see the module docstring)."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument("before")
    _ = parser.add_argument("after")
    _ = parser.add_argument("--top", type=int, default=25)
    _ = parser.add_argument("--frames", type=int, default=2)
    given: argparse.Namespace = parser.parse_args()
    before: Counter[str] = held(given.before, given.frames)
    after: Counter[str] = held(given.after, given.frames)
    grown: Counter[str] = Counter({name: after[name] - before[name] for name in after.keys() | before.keys()})
    print(f"{(sum(after.values()) - sum(before.values())) / _GIB:.3f} GiB more in all")
    name: str
    size: int
    for name, size in grown.most_common(given.top):
        print(f"{size / _GIB:7.3f} GiB  {name}")


if __name__ == "__main__":
    main()
