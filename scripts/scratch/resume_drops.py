"""Simulate dropping a module's kept check once it can't resume: how many are kept at once, at most.

  local/.venv/bin/python -u scripts/scratch/resume_drops.py PATH

Run from the checkout (as `peak_rss.py`). Checks PATH in one process, recording the order the first
round checks its files in, and which modules the second round resumes (`callers.parameters`). A
module's check is kept for a resume where a checked file calls its open functions
(`callers.calling`); this replays the order and drops each kept module that doesn't resume once
every file calling it (by the index, as `calling` reads it) has been checked. Prints the most
kept at once, as modules and as bytes of their source, with every check kept and with the drops.
"""

import os
import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from constricter.cli import rounds  # noqa: E402  # from the working directory's checkout
from constricter.cli.command import main  # noqa: E402
from constricter.fix.index import callers, project  # noqa: E402

order: list[Path] = []
seen: list[project.Index] = []
resumed: list[frozenset[str]] = []
checked: Callable[..., object] = rounds.schedule.checked
typed: Callable[..., object] = rounds.callers.parameters


def first(paths: object, check: Callable[..., object], *rest: object) -> object:
    """Record the first round's order and index."""
    if order or seen:
        return checked(paths, check, *rest)

    def recorded(path: Path, *given: object) -> object:
        order.append(path)
        return check(path, *given)

    seen.append(rest[1][0])  # type: ignore[index]
    return checked(paths, recorded, *rest)


def parameters(*given: object) -> object:
    """Record which modules the second round resumes: the most any call finds (the check asks of one module too)."""
    found: object = typed(*given)
    names: frozenset[str] = frozenset(found)  # type: ignore[arg-type]
    if not resumed or len(names) > len(resumed[0]):
        resumed[:] = [names]
    return found


rounds.schedule.checked = first
rounds.callers.parameters = parameters
_ = main(
    [
        "--jobs=1",
        "--level=suffocate",
        "--all-scopes",
        "--exit-zero",
        "-q",
        "--output-file",
        os.devnull,
        sys.argv[1],
    ],
    leaving=True,
)
catalog: project.Index = seen[0]
calling: dict[str, frozenset[str]] = callers.calling(catalog)
kept: frozenset[str] = frozenset(calling)
position: dict[str, int] = {}
for at, path in enumerate(order):
    _ = position.setdefault(project.module_name(path), at)
paths: dict[str, Path] = {project.module_name(path): path for path in order}
size: dict[str, int] = {name: paths[name].stat().st_size for name in kept if name in paths}
# Each kept module's span: from its check to the last of its callers' (to the round's end where it resumes).
end: int = len(order)
spans: dict[str, tuple[int, int]] = {}
for name in size:
    last: int = max([position.get(caller, end) for caller in calling.get(name, ())] + [position[name]])
    spans[name] = (position[name], end if name in resumed[0] else last)


def most(drops: bool) -> tuple[int, int]:
    """Find the most modules, and bytes of source, kept at once."""
    best: tuple[int, int] = (0, 0)
    at: int
    for at in range(end):
        alive: list[str] = [
            name for name, (start, stop) in spans.items() if start <= at and (not drops or at <= stop)
        ]
        best = max(best, (len(alive), sum(size[name] for name in alive)), key=lambda pair: pair[1])
    return best


print(
    f"{len(order)} files checked in the first round, {len(size)} kept, {len(resumed[0] & size.keys())} resume"
)
resuming: int = sum(size[name] for name in resumed[0] & size.keys())
every: int = sum(path.stat().st_size for path in set(order))
print(
    f"source: {every / 2**20:.1f} MiB checked, {sum(size.values()) / 2**20:.1f} kept, {resuming / 2**20:.1f} resumed"
)
for label, drops in (("every check kept", False), ("dropped once no caller is left", True)):
    count, total = most(drops)
    print(f"{label:32} at most {count} modules, {total / 2**20:.1f} MiB of source")
