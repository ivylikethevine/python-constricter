"""Probe: which rounds of `--fix` check a file again, and what each fixes in it.

  local/.venv/bin/python -u scripts/scratch/probe_rounds.py FILE_NAME [CLI ARGUMENTS...]

Runs the CLI in this process (pass `--jobs=1`) with `rounds._round` and `rounds._imports_read`
wrapped: prints, for the file named FILE_NAME, whether each asks of it and what a round fixed there.
The CLI's own output goes to `local/scratch/probe-rounds.out`.
"""

import contextlib
import sys
from pathlib import Path
from typing import Any

from constricter.cli import command, rounds

_OUT: Path = Path("local/scratch/probe-rounds.out")


def main(name: str, arguments: list[str]) -> None:
    """Run the CLI with the rounds logged for the file named `name`."""
    round_: Any = rounds._round  # noqa: SLF001
    imports_read: Any = rounds._imports_read  # noqa: SLF001
    log: list[str] = []

    def logged_round(paths: Any, runs: Any, todo: Any, how: Any, modules: Any) -> Any:
        mine: list[int] = [at for at, path in enumerate(paths) if path.name == name]
        log.append(f"round: again {[at in todo[0] for at in mine]}, held {[at in todo[1] for at in mine]}")
        fresh: Any
        latest: Any
        fresh, latest = round_(paths, runs, todo, how, modules)
        for index, run in fresh:
            if index in mine:
                log.append(f"  checked: fixed {[made.offence.message for made in run.made]}")
        return fresh, latest

    def logged_imports(modules: Any, path: Path, run: Any) -> bool:
        answer: bool = imports_read(modules, path, run)
        if path.name == name:
            log.append(f"imports read: {answer}; fixed {bool(run.fixed)}; made {len(run.made)}")
        return answer

    rounds._round = logged_round  # noqa: SLF001
    rounds._imports_read = logged_imports  # noqa: SLF001
    with _OUT.open("w", encoding="utf-8") as out, contextlib.redirect_stdout(out):
        status: int = command.main(arguments)
    print("\n".join(log))
    print("exit", status)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
