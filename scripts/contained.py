"""Run mutated code where it can reach nothing of the user's: its own PID and network namespace, capped.

  local/.venv/bin/python -m scripts.contained

A mutant may turn a kill's target into -1 or 0 (every process of the user's, or the caller's group),
delete what a path it's handed names, or reach the network. `wrapped` puts a command inside
`bwrap` (bubblewrap) with a PID namespace of its own, so a signal reaches only the processes the run
started; no network but its own loopback; a root built up from the system's folders, read-only, and
those the run reads, with only its copy of the checkout and a fresh `/tmp` writable; the
environment cleared, given only what the command needs; and it dies with the process that started
it. Around that a `systemd-run --user --scope` caps its memory (no swap), its tasks and its share
of the CPUs: a namespace caps none of them.

Run as above, it checks the sandbox on this machine: from inside, its own process id, whether
anything answers on the network, and whether the package's folder, mounted read-only, can be
written; it exits 1 unless each is as `wrapped` makes it. A folder that may hold a live socket (a
daemon's, a server's) is never one it's given: a read-only mount doesn't stop a connection to one.
"""

import subprocess  # the sandbox, and the command inside it
import sys
from collections.abc import Mapping, Sequence
from pathlib import Path
from typing import Final

ROOT: Final = Path(__file__).resolve().parents[1]
VENV: Final = ROOT / "local" / ".venv"
# The system's folders, read-only; and its top-level links into them (`/bin` to `usr/bin`), each as
# it is here, a folder where it isn't a link.
SYSTEM: Final = ("/usr", "/etc")
LINKED: Final = ("/bin", "/sbin", "/lib", "/lib64")
PATH: Final = "/usr/local/bin:/usr/bin:/bin"
TMP: Final = "/tmp"  # ruff: ignore[hardcoded-temp-file]  # the sandbox's own, a fresh tmpfs
_INIT_CHILD: Final = 2  # the highest process id the command has inside: bwrap's init's child
GIB: Final = 1024**3
CPU_WEIGHT: Final = 20  # of systemd's default 100: the user's own programs come first
_HOME: Final = "home"  # `pyvenv.cfg`'s: the folder of the interpreter a venv is made from
_CHECK: Final = """
import os, pathlib, socket, sys
print(os.getpid())
try:
    socket.create_connection(("1.1.1.1", 53), timeout=2).close()
    print("network")
except OSError:
    print("no network")
try:
    (pathlib.Path(sys.argv[1]) / "contained-check").write_text("x")
    print("writable")
except OSError:
    print("read-only")
"""
_EXPECTED: Final = ["no network", "read-only"]  # after its process id, `_INIT_CHILD` at most


def base(venv: Path = VENV) -> Path:
    """Find the installation a venv's interpreter is made from (`pyvenv.cfg`'s `home`, its parent).

    Returns:
      Its folder.

    Raises:
      ValueError: the venv's `pyvenv.cfg` names none.

    """
    line: str
    for line in (venv / "pyvenv.cfg").read_text(encoding="utf-8").splitlines():
        key: str
        value: str
        key, _, value = line.partition("=")
        if key.strip() == _HOME:
            return Path(value.strip()).parent
    message: str = f"{venv}/pyvenv.cfg names no `home`"
    raise ValueError(message)


def _system() -> list[str]:
    """Mount the system's folders read-only, and its top-level links as they are.

    Returns:
      `bwrap`'s arguments.

    """
    found: list[str] = []
    each: str
    for each in SYSTEM:
        found += ["--ro-bind", each, each]
    for each in LINKED:
        path: Path = Path(each)
        if path.is_symlink():
            found += ["--symlink", str(path.readlink()), each]
        elif path.is_dir():
            found += ["--ro-bind", each, each]
    return found


def wrapped(
    command: Sequence[str],
    *,
    cwd: Path,
    places: tuple[Sequence[Path], Sequence[Path]],
    environment: Mapping[str, str],
    caps: tuple[float, int],
) -> list[str]:
    """Wrap `command` to run in a sandbox of its own (see the module's docstring).

    `places`: the folders it reads, mounted read-only, and those it writes, the only writable ones
    but a fresh `/tmp`. `environment`: all it's given, `PATH`, `HOME` and `TMPDIR` set for it unless
    given. `caps`: the most memory, in GiB, and the most tasks (processes and threads) it may hold.

    Returns:
      The command to run instead.

    """
    reads: Sequence[Path]
    writes: Sequence[Path]
    reads, writes = places
    memory: float
    tasks: int
    memory, tasks = caps
    given: dict[str, str] = {"PATH": PATH, "HOME": TMP, "TMPDIR": TMP, **environment}
    scope: list[str] = [
        "systemd-run",
        "--user",
        "--scope",
        "--quiet",
        "--collect",
        f"--property=MemoryMax={int(memory * GIB)}",
        "--property=MemorySwapMax=0",
        f"--property=TasksMax={tasks}",
        f"--property=CPUWeight={CPU_WEIGHT}",
    ]
    sandbox: list[str] = [
        "bwrap",
        "--unshare-pid",
        "--unshare-net",
        "--unshare-ipc",
        "--die-with-parent",
        "--new-session",
        "--clearenv",
        *_system(),
        "--proc",
        "/proc",
        "--dev",
        "/dev",
        "--tmpfs",
        TMP,
    ]
    path: Path
    for path in reads:
        sandbox += ["--ro-bind", str(path), str(path)]
    for path in writes:
        sandbox += ["--bind", str(path), str(path)]
    key: str
    value: str
    for key, value in given.items():
        sandbox += ["--setenv", key, value]
    return [*scope, *sandbox, "--chdir", str(cwd), "--", *command]


def check() -> int:
    """Run `_CHECK` in the sandbox on this machine: the package readable, nothing writable.

    Returns:
      0 where its process id, the network and the checkout are as `wrapped` makes them, else 1.

    """
    python: Path = VENV / "bin" / "python"
    package: Path = ROOT / "constricter"
    command: list[str] = wrapped(
        [str(python), "-c", _CHECK, str(package)],
        cwd=package,
        places=([VENV, base(), package], []),
        environment={},
        caps=(1.0, 64),
    )
    ended: subprocess.CompletedProcess[str] = subprocess.run(
        command,
        capture_output=True,
        text=True,
        check=False,
        timeout=60,
    )
    lines: list[str] = ended.stdout.split()
    print(ended.stdout, ended.stderr, sep="", end="")
    own: bool = bool(lines) and lines[0].isdigit() and int(lines[0]) <= _INIT_CHILD
    found: list[str] = ended.stdout.splitlines()[1:]
    contained: bool = ended.returncode == 0 and own and found == _EXPECTED
    print("contained" if contained else "NOT contained")
    return 0 if contained else 1


if __name__ == "__main__":
    sys.exit(check())
