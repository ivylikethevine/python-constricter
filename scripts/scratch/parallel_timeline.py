"""Time a check with workers by phase, and each worker's busy and idle time in each round.

  local/.venv/bin/python -u scripts/scratch/parallel_timeline.py PATH [--jobs N] [--fork] [--code DIR]
      [-- OPTIONS...]

Run from the checkout (as `peak_rss.py`; `--code DIR` times the `constricter` in DIR, another
commit's as `equivalence.py` leaves one in its `OUT/ref`), outside a sandbox (workers need the forkserver's socket)
or with `--fork`, which forks the workers as a sandbox allows (compare only runs started the same
way), on a quiet machine; for pandas, with `VIRTUAL_ENV` set to its suite's environment. The check is
`peak_rss.py`'s, `--jobs` 0 (every CPU) unless given. The main process's phases are marked as
`peak_phases.py` marks them: the workers' index (`Workers.read`), the index settled
(`plain.settled`), each round of checks (`schedule.checked`), and in each the wait for the workers
to have taken the index (`told`: `Workers.wait`, once the order is planned) and what they're told
after (`Workers.tell`). A worker's files are asked of it in batches (`Workers.ask`), one process
each, so a batch runs from when it's asked, or the worker's last ends, till its answer: a worker is
busy then. Prints each phase's seconds; and for each round its seconds, its workers' busy share, the
seconds no worker was busy (the main process, or the order's waits), the most one worker was busy,
its longest batch, the workers asked anything in it (whose share the busy one is) and its batches.
With `--batches N` (after PATH, before any `--`), each round's N longest batches and its last N to
end too: when each was asked, from the round's start, its seconds, its worker and its files; and
with `--ending FROM-TO`, the first round's batches of 0.05s or more that end between those seconds.
"""

import multiprocessing
import os
import sys
import threading
import time
from collections.abc import Callable
from concurrent.futures import Future
from pathlib import Path

# The working directory's checkout, or with `--code DIR` (after PATH) the `constricter` in DIR.
sys.path.insert(
    0, str(Path(sys.argv[sys.argv.index("--code") + 1]).resolve() if "--code" in sys.argv else Path.cwd())
)

from constricter.cli import rounds, workers  # noqa: E402  # from that checkout
from constricter.cli.command import main  # noqa: E402

phases: list[tuple[str, float, float]] = []  # each phase's name, start and end
asks: list[tuple[int, float, list[float]]] = []  # each batch: its worker, when asked, when answered
named: list[str] = []  # each batch's files, by their names
_LONG: float = 0.05  # seconds of a batch `--ending` lists
lock: threading.Lock = threading.Lock()


def marked(name: str, function: Callable[..., object]) -> Callable[..., object]:
    """Wrap `function` to record when each call starts and ends, as phase `name`."""

    def wrapper(*args: object, **kwargs: object) -> object:
        start: float = time.perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            phases.append((name, start, time.perf_counter()))

    return wrapper


asked: Callable[..., Future[object]] = workers.Workers.ask


def ask(self: workers.Workers, worker: int, *rest: object) -> Future[object]:
    """Ask a worker for a batch, recording when, and when it answers."""
    answered: list[float] = []
    given: object = rest[2] if len(rest) > 2 else ()  # `Asked`: its files first, each with its hints
    with lock:
        asks.append((worker, time.perf_counter(), answered))
        named.append(" ".join(str(each[0].name) for each in given[0]) if given else "")  # type: ignore[index]
    future: Future[object] = asked(self, worker, *rest)
    future.add_done_callback(lambda _: answered.append(time.perf_counter()))
    return future


def checked() -> tuple[float, float]:
    """Check the path the command line names, its phases and the workers' batches recorded.

    Returns:
      When it started and ended.

    """
    workers.Workers.ask = ask  # type: ignore[method-assign]
    workers.Workers.read = marked("index", workers.Workers.read)  # type: ignore[method-assign]
    workers.Workers.tell = marked("tell", workers.Workers.tell)  # type: ignore[method-assign]
    if hasattr(workers.Workers, "wait"):  # not in a `--code` from before the workers were told early
        workers.Workers.wait = staticmethod(marked("told", workers.Workers.wait))  # type: ignore[assignment]
    rounds.plain.settled = marked("settled", rounds.plain.settled)
    rounds.schedule.checked = marked("check", rounds.schedule.checked)
    args: list[str] = sys.argv[1:]
    if "--fork" in args:
        args.remove("--fork")
        multiprocessing.set_start_method("fork")
    extra: list[str] = args[args.index("--") + 1 :] if "--" in args else []
    args = args[: args.index("--")] if "--" in args else args
    jobs: str = args[args.index("--jobs") + 1] if "--jobs" in args else "0"
    begin: float = time.perf_counter()
    _ = main(
        [
            f"--jobs={jobs}",
            "--level=suffocate",
            "--all-scopes",
            "--exit-zero",
            "-q",
            "--output-file",
            os.devnull,
            *extra,
            args[0],
        ],
        leaving=True,
    )
    return begin, time.perf_counter()


def busy(begin: float, finish: float) -> dict[int, list[tuple[float, float]]]:
    """Find each worker's busy spans within `[begin, finish]`: a batch runs once the one before it ends."""
    found: dict[int, list[tuple[float, float]]] = {}
    worker: int
    when: float
    answered: list[float]
    for worker, when, answered in sorted(asks, key=lambda each: each[1]):
        if not begin <= when <= finish or not answered:
            continue
        spans: list[tuple[float, float]] = found.setdefault(worker, [])
        started: float = max(when, spans[-1][1]) if spans else when
        spans.append((started, answered[0]))
    return found


def idle(spans: list[tuple[float, float]], begin: float, finish: float) -> float:
    """Sum the seconds within `[begin, finish]` no span covers."""
    covered: float = 0.0
    reached: float = begin
    left: float
    right: float
    for left, right in sorted(spans):
        if right > reached:
            covered += right - max(left, reached)
            reached = right
    return (finish - begin) - covered


def report(start: float, end: float) -> None:
    """Print each phase, and each round's workers' time (see the module docstring)."""
    print(f"{'phase':8} {'from':>6} {'seconds':>8}")
    name: str
    begin: float
    finish: float
    for name, begin, finish in sorted(phases, key=lambda each: each[1]):
        print(f"{name:8} {begin - start:6.1f} {finish - begin:8.1f}")
    print(f"{'all':8} {0:6.1f} {end - start:8.1f}")
    print(
        f"\n{'round':5} {'seconds':>8} {'busy %':>7} {'none busy':>10} {'most busy':>10} {'longest batch':>14}"
        f" {'workers':>8} {'batches':>8}"
    )
    at: int
    for at, (name, begin, finish) in enumerate(phase for phase in phases if phase[0] == "check"):
        spans: dict[int, list[tuple[float, float]]] = busy(begin, finish)
        every: list[tuple[float, float]] = [span for each in spans.values() for span in each]
        workers_busy: list[float] = [sum(right - left for left, right in each) for each in spans.values()]
        count: int = max(len(spans), 1)
        print(
            f"{at:5} {finish - begin:8.1f} {100 * sum(workers_busy) / (count * (finish - begin)):7.0f}"
            f" {idle(every, begin, finish):10.1f} {max(workers_busy, default=0):10.1f}"
            f" {max((right - left for left, right in every), default=0):14.1f}"
            f" {len(spans):8} {len(every):8}",
        )
    shown: int = int(sys.argv[sys.argv.index("--batches") + 1]) if "--batches" in sys.argv else 0
    for at, (name, begin, finish) in enumerate(phase for phase in phases if phase[0] == "check"):
        ran: list[tuple[float, float, int, str]] = [
            (when - begin, answered[0] - when, worker, files)
            for (worker, when, answered), files in zip(asks, named, strict=True)
            if begin <= when <= finish and answered
        ]
        if shown:
            print(f"\nround {at}: its {shown} longest batches, then the last {shown} to end")
            for when, took, worker, files in sorted(ran, key=lambda each: -each[1])[:shown]:
                print(f"  {when:6.2f} +{took:5.2f}  worker {worker:2}  {files}")
            print("  --")
            for when, took, worker, files in sorted(ran, key=lambda each: each[0] + each[1])[-shown:]:
                print(f"  {when:6.2f} +{took:5.2f}  worker {worker:2}  {files}")
        if "--ending" in sys.argv and not at:
            low, high = (float(each) for each in sys.argv[sys.argv.index("--ending") + 1].split("-"))
            print(f"\nround {at}: the batches of {_LONG}s or more ending between {low} and {high}")
            for when, took, worker, files in sorted(ran, key=lambda each: each[0] + each[1]):
                if low <= when + took <= high and took >= _LONG:
                    print(f"  {when:6.2f} +{took:5.2f}  worker {worker:2}  {files}")


if __name__ == "__main__":  # a worker the fork server starts imports this module too
    report(*checked())
