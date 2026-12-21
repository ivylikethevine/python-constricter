"""Check a corpus with the late order or a cycle's resumes turned off, to compare their findings.

  local/.venv/bin/python -u scripts/scratch/late_order.py [--late] [--no-resume] [--venv DIR] -- CONSTRICTER-ARGS...

`--late`: the order without the edges by a method's name, then the late rounds
(`schedule.BY_NAME` off, which the command leaves on). `--no-resume`: a check knowing other files'
functions return anew starts over, as it did before such a check resumed (`checker._resumed`).
`--venv`: the corpus's environment (`local/corpus-suites/pandas-v3.0.6/.venv`), as `VIRTUAL_ENV`.
`--why NAME`: for the module defining a function `NAME`, print to standard error whether each
check resumed, which of what it knows from outside changed, and the callees returning anew.
Neither: the command as it is. Run the same corpus each way with `--jobs=1 --format=json
--output-file local/NAME.json`, then compare the files (`cmp`): the same findings give the same
bytes. Prints the check's seconds to standard error. Time it with workers only outside a sandbox.
"""

import ast
import os
import sys
import time
from collections.abc import Callable
from dataclasses import fields, replace

from constricter.cli import command, schedule
from constricter.fix.core.known import Outside, Returns
from constricter.fix.values import returned
from constricter.rules import checker

_LATE = "--late"
_WHY = "--why"
_VENV = "--venv"
_NO_RESUME = "--no-resume"
_SEPARATOR = "--"


def _starting_over(resumed: Callable[..., object]) -> Callable[..., object]:
    """Wrap `checker._resumed` so a check whose imports' returns are new starts over.

    Returns:
      The wrapper.

    """

    def wrapped(tree: object, checks: object, outside: Outside | None) -> object:
        kept: object = checker._kept(tree)  # noqa: SLF001
        if (
            kept is not None
            and outside is not None
            and kept.outside is not None  # type: ignore[attr-defined]
            and replace(outside, parameters={}) != replace(kept.outside, parameters={})  # type: ignore[attr-defined]
        ):
            return None
        return resumed(tree, checks, outside)

    return wrapped


def _traced(resumed: Callable[..., object], name: str) -> Callable[..., object]:
    """Wrap `checker._resumed` to print, for a module defining a function `name`, what each resume knew.

    Returns:
      The wrapper.

    """

    def wrapped(tree: ast.Module, checks: object, outside: Outside | None) -> object:
        mine: bool = any(isinstance(node, ast.FunctionDef) and node.name == name for node in ast.walk(tree))
        kept: object = checker._kept(tree)  # noqa: SLF001
        found: object = resumed(tree, checks, outside)
        if mine and kept is not None and outside is not None and kept.outside is not None:  # type: ignore[attr-defined]
            before: Returns = kept.outside.returned  # type: ignore[attr-defined]
            others: list[str] = [
                field.name
                for field in fields(outside)
                if field.name not in {"parameters", "returned"}
                and getattr(outside, field.name) != getattr(kept.outside, field.name)  # type: ignore[attr-defined]
            ]
            print(
                f"why: resumed={found is not None} differ={others} anew={sorted(returned.changed(before, outside.returned))}",
                file=sys.stderr,
            )
        return found

    return wrapped


def main(argv: list[str]) -> int:
    """Set the switches before `--`, then run the command with what follows.

    Returns:
      Its exit status.

    """
    switches: list[str] = argv[: argv.index(_SEPARATOR)] if _SEPARATOR in argv else []
    args: list[str] = argv[len(switches) + 1 :] if _SEPARATOR in argv else argv
    if _VENV in switches:  # the corpus's environment, whose packages its calls are typed by
        os.environ["VIRTUAL_ENV"] = switches[switches.index(_VENV) + 1]
    if _LATE in switches:
        schedule.BY_NAME = False  # type: ignore[misc]
    if _NO_RESUME in switches:
        checker._resumed = _starting_over(checker._resumed)  # type: ignore[assignment] # noqa: SLF001
    if _WHY in switches:  # what each resume of the module defining this function knew
        checker._resumed = _traced(checker._resumed, switches[switches.index(_WHY) + 1])  # type: ignore[assignment] # noqa: SLF001
    start: float = time.perf_counter()
    status: int = command.main(args)
    print(f"check: {time.perf_counter() - start:.2f}s ({' '.join(switches) or 'as is'})", file=sys.stderr)
    return status


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
