"""A fake mypy for `--infer-with=mypy`'s tests: it reveals what a shadow's comments say.

  python tests/cli/fake_mypy.py [BEHAVIOUR ...] [FLAG ...] @ARGUMENTS

ARGUMENTS is the file `reveal` writes: `--shadow-file`, a file and its shadow, for each file, then
the files. In a shadow, a `reveal_type(name)` is answered by the comment ending the line before it:
`# reveals: T` reveals `T`, `# reveals: T ;; U` first `T` then `U` (a function checked twice), and
no such comment `Any`. A line with `# errors` has an error, an `[assignment]` one, `# errors: CODE`
one of that code, and `# errors: -` one printed with none. One is always printed for line 1 too,
and a type revealed in a file nobody asked about. With `FAKE_MYPY_LOG` set, its arguments (`argv`),
its working directory (`cwd`, a list of the one), the files named to it (`sources`) and those whose
shadow is empty (`empty`) are written there as JSON.

Behaviours: `columns` (each note has its column, as `show_column_numbers` prints it), `fail` (it
says why on standard error and exits 2), `block` (it prints an error and exits 2), `crash` (it
reveals a type, prints a traceback, says it's an internal error on standard error and exits 2),
`hang` (it never finishes).
"""

import json
import os
import re
import sys
import time
from pathlib import Path
from typing import Final

_COLUMNS: Final = "columns"
_FAIL: Final = "fail"
_BLOCK: Final = "block"
_CRASH: Final = "crash"
_HANG: Final = "hang"
_LOG: Final = "FAKE_MYPY_LOG"
_SHADOW: Final = "--shadow-file"
_UTF8: Final = "utf-8"
_REVEAL: Final = re.compile(r"\s*reveal_type\((\w+)\)")
_REVEALS: Final = re.compile(r"#\s*reveals:\s*(.+?)(?:\s+#.*)?$")  # up to any comment after it
_ERRORS: Final = re.compile(r"# errors(?::\s*(\S+))?")  # with its code, where one is named
_BARE: Final = "-"  # the code of an error printed with none
_BLOCKED: Final = 2  # mypy's exit status for a run it couldn't finish
_FOREVER: Final = 60.0


def main(argv: list[str]) -> int:
    """Answer one run.

    Returns:
      mypy's exit status: 1 for a finished run (it always finds an error), 2 for one it couldn't.

    """
    listed: str = next(each for each in argv if each.startswith("@"))[1:]
    arguments: list[str] = Path(listed).read_text(encoding=_UTF8).split("\n")
    shadows: list[int] = [place for place, each in enumerate(arguments) if each == _SHADOW]
    log: str | None
    if log := os.environ.get(_LOG):
        logged: dict[str, list[str]] = {
            "argv": argv,
            "cwd": [str(Path.cwd())],
            "sources": arguments[3 * len(shadows) :],
            "empty": [
                arguments[place + 1] for place in shadows if not Path(arguments[place + 2]).read_bytes()
            ],
        }
        _ = Path(log).write_text(json.dumps(logged), encoding=_UTF8)
    if _HANG in argv:
        time.sleep(_FOREVER)
    if _FAIL in argv:
        _ = sys.stderr.write('pyproject.toml: error: Error importing plugin "nowhere"\n\n')
        return _BLOCKED
    if _BLOCK in argv:
        _ = sys.stdout.write("broken.py:1: error: invalid syntax  [syntax]\n")
        return _BLOCKED
    if _CRASH in argv:
        _ = sys.stdout.write('user.py:2: note: Revealed type is "builtins.int"\n')
        _ = sys.stdout.write("Traceback (most recent call last):\nAssertionError: no such node\n")
        _ = sys.stderr.write("user.py:1: error: INTERNAL ERROR -- Please try using mypy master\n")
        return _BLOCKED
    index: int
    for index in shadows:
        _answer(arguments[index + 1], Path(arguments[index + 2]), ":5" if _COLUMNS in argv else "")
    _ = sys.stdout.write('elsewhere.py:1: note: Revealed type is "int"\n')
    return 1


def _answer(name: str, shadow: Path, column: str) -> None:
    """Print what a file's `shadow` says of it: its errors and its revealed types, then one more error."""
    lines: list[str] = shadow.read_text(encoding=_UTF8).split("\n")
    number: int
    line: str
    for number, line in enumerate(lines, 1):
        failed: re.Match[str] | None
        if (failed := _ERRORS.search(line)) is not None:
            code: str = {None: "  [assignment]", _BARE: ""}.get(failed[1], f"  [{failed[1]}]")
            _ = sys.stdout.write(f"{name}:{number}{column}: error: Incompatible types{code}\n")
        if _REVEAL.fullmatch(line) is None:
            continue
        said: re.Match[str] | None = _REVEALS.search(lines[number - 2])
        kind: str
        for kind in (said[1] if said is not None else "Any").split(" ;; "):
            _ = sys.stdout.write(f'{name}:{number}{column}: note: Revealed type is "{kind.strip()}"\n')
    _ = sys.stdout.write(f'{name}:1: error: Name "nothing" is not defined  [name-defined]\n')


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
