"""Check a tree in this process, and print its memory over time by the check's phases.

  python scripts/scratch/peak_phases.py PATH [--curve] [--trees-only] [--collect-forgets]
      [--trace-check [--dump FILE]] [--trim] [--collect] [-- OPTIONS...]
  PYTHONMALLOC=malloc python scripts/scratch/peak_phases.py PATH --trim   (from the checkout, as `peak_rss.py`)

A thread samples the process's resident memory (`/proc/self/statm`) every quarter second; the
phases are marked where they start and end: the index (`project.index`), the index settled with the
installed packages' and the plain bases' (`plain.settled`), and the check of every file in its
rounds (`schedule.checked`). Prints each phase's seconds, its memory at its start and end, and the
most it held, then the run's peak (`ru_maxrss`). One process (`--jobs=1`): Linux only.
"""

import ctypes
import gc
import os
import resource
import sys
import threading
import time
import tracemalloc
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from constricter.cli import collecting, command, rounds  # noqa: E402  # from the working directory's checkout
from constricter.cli.command import main  # noqa: E402
from constricter.rules import checker  # noqa: E402
from constricter.source import parsed  # noqa: E402

_PAGE: int = os.sysconf("SC_PAGE_SIZE")
_GIB: int = 1 << 30
samples: list[tuple[float, int]] = []
marks: list[tuple[str, float]] = []
done: threading.Event = threading.Event()


def resident() -> int:
    return int(Path("/proc/self/statm").read_text(encoding="ascii").split()[1]) * _PAGE


curve: list[tuple[float, int, int]] = []  # `--curve`: each 5s, the memory and how many trees are kept


def sample() -> None:
    while not done.wait(0.25):
        samples.append((time.perf_counter(), resident()))
        if curving and (not curve or samples[-1][0] - curve[-1][0] >= 5):  # noqa: PLR2004
            curve.append((samples[-1][0], samples[-1][1], len(parsed._KEPT.trees)))  # noqa: SLF001


def marked(name: str, function: Callable[..., object]) -> Callable[..., object]:
    def wrapper(*args: object, **kwargs: object) -> object:
        marks.append((f"{name} starts", time.perf_counter()))
        samples.append((time.perf_counter(), resident()))
        try:
            return function(*args, **kwargs)
        finally:
            samples.append((time.perf_counter(), resident()))
            marks.append((f"{name} ends", time.perf_counter()))
            print(f"{name} ends, {len(parsed._KEPT.trees)} trees kept", file=sys.stderr)  # noqa: SLF001

    return wrapper


args: list[str] = sys.argv[1:]
curving: bool = "--curve" in args
if curving:
    args.remove("--curve")
# `--trees-only`: a resumable module keeps its tree but not its check (`checker._KEPT`): what the
# kept checks hold, against a run without it. No file resumes then: each starts over, on the tree.
if "--trees-only" in args:
    args.remove("--trees-only")
    whole: Callable[..., object] = checker.checked_source

    def tree_only(source: str | bytes, *given: object, **named: object) -> object:
        found: object = whole(source, *given, **named)
        held: parsed.Kept | None = parsed._KEPT.trees.get(source) if isinstance(source, str) else None  # noqa: SLF001
        if held is not None:
            _ = vars(held[0]).pop(checker._KEPT, None)  # noqa: SLF001
        return found

    checker.checked_source = tree_only
    command.checked_source = tree_only


# `--collect-forgets`: a full collection after each 20 kept checks forgotten (`schedule.forget_kept`):
# whether what they held is cyclic, which the run's sweeps (the young generations alone) leave.
if "--collect-forgets" in args:
    args.remove("--collect-forgets")
    forgetting: Callable[[Path], None] = rounds.schedule.forget_kept
    forgets: list[int] = [0]

    def forget_kept(path: Path) -> None:
        forgetting(path)
        forgets[0] += 1
        if not forgets[0] % 20:  # noqa: PLR2004
            _ = gc.collect()

    rounds.schedule.forget_kept = forget_kept


# `--trim`: after each file's check, glibc's `malloc_trim(0)`, which gives back the free pages
# anywhere in its heap. With `PYTHONMALLOC=malloc` in the environment, Python's objects are there
# too, not in pymalloc's arenas: what a freed tree leaves is then returned, not held.
if "--trim" in args:
    args.remove("--trim")
    trim: Callable[[int], int] = ctypes.CDLL("libc.so.6").malloc_trim
    swept: Callable[[], None] = collecting.sweep

    def sweep() -> None:
        swept()
        _ = trim(0)

    collecting.sweep = sweep

# `--trace-check`: what the first check's rounds allocate and still hold as they end, by line.
tracing: list[bool] = ["--trace-check" in args]
# `--dump FILE`: the traced snapshot written there too, for `snapshot_diff.py` to compare.
dump: list[str] = []
if "--dump" in args:
    dump.append(args.pop(args.index("--dump") + 1))
    args.remove("--dump")
if tracing[0]:
    args.remove("--trace-check")
    checked: Callable[..., object] = rounds.schedule.checked

    def traced(*given: object, **named: object) -> object:
        if tracemalloc.is_tracing() or not tracing[0]:
            return checked(*given, **named)
        tracing[0] = False  # the first round alone
        tracemalloc.start(8)
        try:
            return checked(*given, **named)
        finally:
            snapshot: tracemalloc.Snapshot = tracemalloc.take_snapshot()
            tracemalloc.stop()
            if dump:
                snapshot.dump(dump[0])
            stat: tracemalloc.Statistic
            for stat in snapshot.statistics("traceback")[:20]:
                print(f"{stat.size / _GIB:6.3f} GiB {stat.count:9} blocks", file=sys.stderr)
                print("\n".join(f"    {line}" for line in stat.traceback.format(limit=6)), file=sys.stderr)
            print(
                f"{sum(each.size for each in snapshot.statistics('filename')) / _GIB:.3f} GiB held in all",
                file=sys.stderr,
            )

    rounds.schedule.checked = traced

# `--collect`: after each check round, a full collection (the run collects only the young
# generations, `collecting.sweep`): how many unreachable objects it found, and what it gave back.
if "--collect" in args:
    args.remove("--collect")
    rounded: Callable[..., object] = rounds.schedule.checked

    def collected(*given: object, **named: object) -> object:
        try:
            return rounded(*given, **named)
        finally:
            before: int = resident()
            gc.unfreeze()
            unreachable: int = gc.collect()
            gc.freeze()
            print(
                f"collected {unreachable} unreachable objects: {before / _GIB:.2f} -> {resident() / _GIB:.2f} GiB",
                file=sys.stderr,
            )

    rounds.schedule.checked = collected

rounds.project.index = marked("index", rounds.project.index)
rounds.plain.settled = marked("settled", rounds.plain.settled)
rounds.schedule.checked = marked("check", rounds.schedule.checked)

extra: list[str] = args[args.index("--") + 1 :] if "--" in args else []
path: str = (args[: args.index("--")] if "--" in args else args)[0]
start: float = time.perf_counter()
threading.Thread(target=sample, daemon=True).start()
_ = main(
    [
        "--jobs=1",
        "--level=suffocate",
        "--all-scopes",
        "--exit-zero",
        "-q",
        "--output-file",
        os.devnull,
        *extra,
        path,
    ],
    leaving=True,
)
done.set()
end: float = time.perf_counter()


def held(begin: float, finish: float) -> tuple[int, int, int]:
    inside: list[int] = [rss for when, rss in samples if begin <= when <= finish] or [0]
    return inside[0], inside[-1], max(inside)


bounds: list[tuple[str, float]] = [("start", start), *marks, ("end", end)]
for (name, begin), (_, finish) in zip(bounds, bounds[1:], strict=False):
    first, last, most = held(begin, finish)
    print(
        f"{name:16} {finish - begin:7.1f}s  {first / _GIB:5.2f} -> {last / _GIB:5.2f} GiB, at most {most / _GIB:5.2f}",
    )
peak: int = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss * 1024
print(f"{end - start:.1f}s, peak {peak / _GIB:.2f} GiB")
when: float
rss: int
count: int
for when, rss, count in curve:
    print(f"{when - start:6.1f}s {rss / _GIB:5.2f} GiB {count:5} trees kept")
