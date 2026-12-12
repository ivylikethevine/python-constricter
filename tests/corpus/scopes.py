"""What a run's steps used: counted by a control group of their own, else sampled while they run.

Where a user's systemd runs, each step starts in a scope of its own (`scope`), whose control group
the kernel counts whole: its CPU seconds and its peak memory, a fork server's workers and what lives
between two readings too (`counted`). Where its steps start in scopes, a slice holds them to the run's
share of the machine together (`_sliced`), whatever `sizing` sized them to. Elsewhere a step's use is
read by `corpora_cpu`, which needs `psutil`: without it nothing is measured, and every step is sized
as unmeasured.
"""

import importlib
import importlib.util
import re
import shutil
import subprocess  # starts a scope, to see that it's counted
import sys
from pathlib import Path
from typing import Final, NamedTuple, Protocol, cast

from constricter.source.words import ASCII
from tests.corpus.run_config import WHOLE
from tests.corpus.sizing import Plan

SCOPE: Final = "scope"  # in a step's record as it ends: what its control group counted
SCOPED: Final = "CORPUS_SCOPED"  # in a step's environment: it started in a scope of its own
_CGROUPS: Final = Path("/sys/fs/cgroup")
_PROC: Final = Path("/proc")
_UNIFIED: Final = "0::"  # a process's control group in the unified hierarchy, in `/proc/PID/cgroup`
_COUNTS: Final = ("cpu.stat", "memory.peak")  # in a control group's folder
_USAGE: Final = re.compile(r"^usage_usec (\d+)$", re.MULTILINE)  # in `cpu.stat`
_LINUX: Final = "linux"
_PSUTIL: Final = "psutil"
_SYSTEMD_RUN: Final = "systemd-run"
_SYSTEMCTL: Final = "systemctl"
_SLICE: Final = "constricter-corpus.slice"  # a run's steps' scopes, held to its share (`_sliced`)
_SCOPE: Final = (_SYSTEMD_RUN, "--user", "--scope", "--quiet", "--collect")  # then the command, run in it
_PROBE: Final = (  # run in a scope by `scope`: whether its control group counts it
    "import sys; from tests.corpus import scopes; sys.exit(scopes.counted(scopes.group()) is None)"
)


class Used(NamedTuple):
    """What a watched process's tree was seen to use: its CPU seconds, and the most memory at once (bytes)."""

    cpu: float = 0.0
    memory: int = 0


class Watcher(Protocol):
    """What counts a process tree's use while it runs: `corpora_cpu.Sampler`."""

    def watch(self, root: int) -> None:
        """Start counting process `root` and what it starts."""

    def seen(self, root: int) -> Used:
        """Say what its tree has used so far: its CPU seconds, and its most bytes at once."""
        raise NotImplementedError

    def used(self, root: int) -> Used:
        """Stop counting it, and say what its tree used: its CPU seconds, and its most bytes at once."""
        raise NotImplementedError


def group(process: int | None = None) -> Path | None:
    """Find a process's control group: this one's, by default.

    Returns:
      Its folder; `None` where the system has no unified hierarchy.

    """
    try:
        said: str = (_PROC / str(process or "self") / "cgroup").read_text(encoding=ASCII)
    except OSError:
        return None
    line: str
    for line in said.splitlines():
        if line.startswith(_UNIFIED):
            return _CGROUPS / line.removeprefix(_UNIFIED).lstrip("/")
    return None


def counted(folder: Path | None) -> Used | None:
    """Read what every process in a control group used, those that ended too.

    Returns:
      Its CPU seconds (`cpu.stat`) and the most memory it held at once (`memory.peak`); `None` where
      the kernel doesn't count one of them.

    """
    if folder is None:
        return None
    stat: str
    peak: str
    try:
        stat, peak = ((folder / each).read_text(encoding=ASCII).strip() for each in _COUNTS)
    except OSError:
        return None
    usage: re.Match[str] | None = _USAGE.search(stat)
    return Used(int(usage[1]) / 1e6, int(peak)) if usage is not None and peak.isdigit() else None


def scope(root: Path, held: Plan | None = None) -> tuple[str, ...]:
    """Find how to start a step in a scope of its own, which its control group then counts (`counted`).

    `root`: the checkout, where the probe imports this module. `held`: a run's plan, its CPUs and
    memory a share of the machine (`Run.share`), which its steps' scopes are held to together: in a
    slice whose CPU quota and memory ceiling are those, so what else runs has the rest.

    Returns:
      The command a step runs under: `systemd-run`'s, where it starts a scope whose CPU and memory
      the kernel counts, in that slice where one's asked for and systemd takes its limits; else
      nothing.

    """
    if sys.platform != _LINUX or shutil.which(_SYSTEMD_RUN) is None:
        return ()
    probe: list[str] = [*_SCOPE, sys.executable, "-c", _PROBE]
    try:
        done: subprocess.CompletedProcess[bytes] = subprocess.run(
            probe,
            cwd=root,
            capture_output=True,
            check=False,
            timeout=60,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ()
    if done.returncode:
        return ()
    return _SCOPE if held is None else (*_SCOPE, *_sliced(held))


def _sliced(held: Plan) -> tuple[str, ...]:
    """Hold a run's steps to its share of the machine: a slice whose limits are its `Plan`'s CPUs and bytes.

    The memory a ceiling the kernel reclaims down to (`MemoryHigh`), not a limit that kills a step.

    Returns:
      `systemd-run`'s option putting a scope in it; nothing where systemd won't set them, and the
      share is only the steps' sizing.

    """
    limits: list[str] = [f"CPUQuota={held.cpus * WHOLE}%", f"MemoryHigh={held.memory}"]
    try:
        done: subprocess.CompletedProcess[bytes] = subprocess.run(
            [_SYSTEMCTL, "--user", "set-property", "--runtime", _SLICE, *limits],
            capture_output=True,
            check=False,
            timeout=60,
        )
    except (OSError, subprocess.TimeoutExpired):
        return ()
    return () if done.returncode else (f"--slice={_SLICE}",)


class Grouped:
    """Counts a step started in a scope of its own by its control group, as it runs."""

    def __init__(self) -> None:
        """Start with nothing watched."""
        self.own: Path | None = group()  # the runner's: a step's until `systemd-run` moves it
        self.last: dict[int, Used] = {}

    def watch(self, root: int) -> None:
        """Start counting process `root`'s scope."""
        self.last[root] = Used()

    def seen(self, root: int) -> Used:
        """Say what process `root`'s scope has used so far: as last read, if it has ended.

        Returns:
          It.

        """
        folder: Path | None = group(root)
        found: Used | None = None if folder == self.own else counted(folder)
        self.last[root] = found if found is not None else self.last.get(root, Used())
        return self.last[root]

    def used(self, root: int) -> Used:
        """Stop counting process `root`'s scope.

        Returns:
          What it used, as last read: the step itself reads its whole count as it ends (`SCOPE`).

        """
        _ = self.seen(root)
        return self.last.pop(root, Used())


def watcher(*, scoped: bool = False) -> Watcher | None:
    """Find what counts a step's use.

    `scoped`: each step starts in a scope of its own (`scope`).

    Returns:
      The control group's count, for a step in a scope; else `corpora_cpu`'s sampler; `None` where
      `psutil` isn't installed.

    """
    if scoped:
        return Grouped()
    if importlib.util.find_spec(_PSUTIL) is None:
        return None
    return cast("type[Watcher]", importlib.import_module("tests.corpus.corpora_cpu").Sampler)()
