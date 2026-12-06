"""Build this checkout's pure and compiled wheels, each in a venv of its own with the same packages.

  local/.venv/bin/python -m scripts.compiled_venv

Builds the sdist and, from it, the wheel (`python -m build --no-isolation`, with `local/.venv`'s dev
group, which has the `mypyc` group) twice: as it is, into `local/dist-pure/`, and compiled by mypyc
(`HATCH_BUILD_HOOK_ENABLE_MYPYC=1`), into `local/dist-compiled/`. Each goes in a venv on
`local/.venv`'s Python, `local/.venv-pure` and `local/.venv-compiled`, beside the `corpus` group's
packages and nothing else (`uv sync --frozen`): `--fix` reads the types of what's installed beside
it, so the two differ by the build alone, and a compiled build compared with `dev` (whose venv has
the dev group's packages too) differs by those. `tests/corpus/runs/compiled.toml` runs them as
`pure` and `compiled`. The compiled build takes every CPU for some minutes: run it with nothing else
measuring. Needs the network for the corpus group's packages the first time.
"""

import os
import subprocess
import sys
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias

ROOT: Final = Path(__file__).resolve().parents[1]
DEV: Final = ROOT / "local" / ".venv"
Step: TypeAlias = tuple[list[str], dict[str, str] | None]  # a command, and its environment if not ours


class Build(NamedTuple):
    """A wheel's build: its name, the folder it goes in, its venv, and whether mypyc compiles it."""

    name: str
    dist: Path
    venv: Path
    compiled: bool

    @property
    def pattern(self) -> str:
        """Match the build's wheel by its name.

        Returns:
          A glob.

        """
        return "python_constricter-*-cp3*.whl" if self.compiled else "python_constricter-*-py3-*.whl"


BUILDS: Final = (
    Build("pure", ROOT / "local" / "dist-pure", ROOT / "local" / ".venv-pure", compiled=False),
    Build("compiled", ROOT / "local" / "dist-compiled", ROOT / "local" / ".venv-compiled", compiled=True),
)


def ran(command: list[str], environment: dict[str, str] | None = None) -> int:
    """Run a command from the root, echoing it first.

    Returns:
      Its status.

    """
    print("$", " ".join(command), flush=True)
    return subprocess.run(command, cwd=ROOT, env=environment, check=False).returncode


def steps(build: Build) -> list[Step]:
    """List the commands that build one wheel and make its venv, beside the `corpus` group's packages.

    Returns:
      Them, in order.

    """
    base: Path = Path(os.path.realpath(DEV / "bin" / "python"))  # the interpreter the dev venv is made from
    compiling: dict[str, str] | None = (
        {**os.environ, "HATCH_BUILD_HOOK_ENABLE_MYPYC": "1"} if build.compiled else None
    )  # as the hook's settings say
    synced: dict[str, str] = {**os.environ, "UV_PROJECT_ENVIRONMENT": str(build.venv)}
    return [
        (
            [str(DEV / "bin" / "python"), "-m", "build", "--no-isolation", "--outdir", str(build.dist)],
            compiling,
        ),
        (
            [
                "uv",
                "venv",
                "--clear",
                "--prompt",
                f"constricter-{build.name}",
                "--python",
                str(base),
                str(build.venv),
            ],
            None,
        ),
        (["uv", "sync", "--frozen", "--no-install-project", "--only-group", "corpus"], synced),
    ]


def built(build: Build) -> int:
    """Build one wheel and install it in its venv, beside the `corpus` group's packages.

    Returns:
      0, or the failed command's status.

    """
    command: list[str]
    environment: dict[str, str] | None
    status: int
    for command, environment in steps(build):
        if status := ran(command, environment):
            return status
    wheels: list[Path]
    if not (wheels := sorted(build.dist.glob(build.pattern))):
        print(f"no {build.name} wheel in {build.dist}", file=sys.stderr)
        return 1
    return ran(
        ["uv", "pip", "install", "--python", str(build.venv), "--no-deps", "--reinstall", str(wheels[-1])],
    )


def main() -> int:
    """Build the pure wheel, then the compiled one; stop at the first command that fails.

    Returns:
      0, or the failed command's status.

    """
    build: Build
    status: int
    for build in BUILDS:
        if status := built(build):
            return status
    return 0


if __name__ == "__main__":
    sys.exit(main())
