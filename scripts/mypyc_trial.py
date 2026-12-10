"""Compile a copy of constricter with mypyc, as the compiled wheel is, and run the tests against it.

  local/.venv-mypyc/bin/python -m scripts.mypyc_trial [--opt 0] [--exclude PATH ...] [-- PYTEST_ARGS]

`local/.venv-mypyc` needs mypy (the version `uv.lock` pins) and setuptools, on this checkout's
Python. The copy goes in `local/scratch/mypyc/` (made fresh): `constricter/`, the packages
the hook includes compiled but for each `--exclude`d file (`constricter/fix/core/known.py`), as the
`[tool.hatch.build.targets.wheel.hooks.mypyc]` table of `pyproject.toml` lists them, split into a
C file per module and built on every CPU, at `--opt` (0, for a quick check; the wheel's is 3). Then
`local/.venv/bin/pytest` runs this checkout's tests on the copy (`--import-mode=append`, from the
repository's root, with the copy first on `PYTHONPATH`), with PYTEST_ARGS; it first checks that
the compiled modules are the ones imported. Outside a sandbox for the `--jobs` tests.
"""

import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path
from typing import TYPE_CHECKING, Final, cast

from constricter.source.words import UTF8

_EXCLUDED: Final = "exclude"
_INCLUDED: Final = "include"
_PY_FILES: Final = "*.py"

if TYPE_CHECKING:
    from constricter.cli.lsp.protocol import Json

ROOT: Final = Path(__file__).resolve().parents[1]
COPY: Final = ROOT / "local" / "scratch" / "mypyc"
PYTEST: Final = ROOT / "local" / ".venv" / "bin" / "pytest"
_SETUP: Final = """
from setuptools import setup
from mypyc.build import mypycify

setup(
    name="constricter_trial",
    ext_modules=mypycify({files!r}, opt_level={opt!r}, debug_level="0", multi_file=True),
)
"""
_PROBE: Final = """
import constricter.rules.checker as checker
assert checker.__file__.endswith((".so", ".pyd")), checker.__file__
print("compiled:", checker.__file__)
"""
_TAIL: Final = 4000  # characters of a failed build's output shown
_SEPARATOR: Final = "--"
_OPT: Final = "--opt"
_EXCLUDE: Final = "--exclude"


def _hook(root: Path) -> dict[str, list[str]]:
    table: Json = cast("Json", tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8")))
    key: str
    for key in ("tool", "hatch", "build", "targets", "wheel", "hooks", "mypyc"):
        table = table.get(key, {}) if isinstance(table, dict) else {}
    return cast("dict[str, list[str]]", table)


def configured_excludes(root: Path = ROOT) -> list[str]:
    """List the files `pyproject.toml`'s mypyc hook leaves interpreted.

    Returns:
      Their paths from the root.

    """
    return [pattern.lstrip("/") for pattern in _hook(root).get(_EXCLUDED, [])]


def configured_packages(root: Path = ROOT) -> list[str]:
    """List the directories `pyproject.toml`'s mypyc hook compiles.

    Returns:
      Their paths from the root.

    """
    return [pattern.strip("/") for pattern in _hook(root).get(_INCLUDED, [])]


def compiled(copy: Path, packages: list[str], excluded: set[str]) -> list[str]:
    """List the modules to compile: every file of the packages in `copy` but those excluded.

    Returns:
      Their paths from `copy`, sorted.

    """
    return sorted(
        path.relative_to(copy).as_posix()
        for package in packages
        for path in (copy / package).rglob(_PY_FILES)
        if path.relative_to(copy).as_posix() not in excluded
    )


def main(argv: list[str]) -> int:
    """Copy, compile and test.

    Returns:
      The first failed step's status, or the tests'.

    """
    pytest_args: list[str] = argv[argv.index(_SEPARATOR) + 1 :] if _SEPARATOR in argv else []
    argv = argv[: argv.index(_SEPARATOR)] if _SEPARATOR in argv else argv
    opt: str = argv[argv.index(_OPT) + 1] if _OPT in argv else "0"
    excluded: set[str] = {argv[i + 1] for i, arg in enumerate(argv) if arg == _EXCLUDE} or set(
        configured_excludes(),
    )
    if COPY.is_dir():  # `local/scratch/mypyc`, made by this script alone
        shutil.rmtree(COPY)
    COPY.mkdir(parents=True)
    _ = shutil.copytree(
        ROOT / "constricter",
        COPY / "constricter",
        ignore=shutil.ignore_patterns("__pycache__"),
    )
    files: list[str] = compiled(COPY, configured_packages(), excluded)
    _ = (COPY / "setup.py").write_text(_SETUP.format(files=files, opt=opt), encoding=UTF8)
    print(f"compiling {len(files)} modules, leaving {sorted(excluded)}", flush=True)
    jobs: str = str(os.cpu_count() or 1)
    built: subprocess.CompletedProcess[str] = subprocess.run(
        [sys.executable, "setup.py", "build_ext", "--inplace", "-j", jobs],
        cwd=COPY,
        capture_output=True,
        text=True,
        check=False,
    )
    _ = (COPY / "build.log").write_text(built.stdout + built.stderr, encoding=UTF8)
    if built.returncode:
        print((built.stdout + built.stderr)[-_TAIL:])
        return built.returncode
    env: dict[str, str] = {**os.environ, "PYTHONPATH": str(COPY)}
    probe: subprocess.CompletedProcess[bytes] = subprocess.run(
        [sys.executable, "-c", _PROBE],
        cwd=COPY.parent,
        env=env,
        check=False,
    )
    if probe.returncode:
        return probe.returncode
    return subprocess.run(
        [str(PYTEST), "--import-mode=append", *pytest_args],
        cwd=ROOT,
        env=env,
        check=False,
    ).returncode


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
