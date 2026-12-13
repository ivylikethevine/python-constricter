"""Show each string literal LVA017 reports beside the source lines it's written on, a file at a time.

  local/.venv/bin/python -m scripts.scratch.literal_context REPORT [GLOB...] > local/scratch/context.txt

REPORT is constricter's listing with LVA017 selected, as `name_literals` reads it. GLOB keeps the
files whose path matches one (`fnmatch`); a GLOB starting with `!` leaves its files out. For each
file, each literal as Python writes it (`repr`), how often it's reported, and the lines, numbered,
so a reader can tell a name from test data before writing `name_literals`' rows.
"""

import fnmatch
import re
import sys
from collections import defaultdict
from pathlib import Path

_FOUND = re.compile(
    r"^(?P<path>[^:]+):(?P<line>\d+):(?P<column>\d+): .*LVA017 string literal (?P<text>.*) is written where"
)


def main() -> int:
    kept = [glob for glob in sys.argv[2:] if not glob.startswith("!")]
    dropped = [glob[1:] for glob in sys.argv[2:] if glob.startswith("!")]
    found: dict[str, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    for row in Path(sys.argv[1]).read_text(encoding="utf-8").splitlines():
        if match := _FOUND.match(row):
            path = match["path"]
            if kept and not any(fnmatch.fnmatch(path, glob) for glob in kept):
                continue
            if any(fnmatch.fnmatch(path, glob) for glob in dropped):
                continue
            found[path][match["text"]].append(int(match["line"]))
    for path, texts in sorted(found.items()):
        lines = Path(path).read_text(encoding="utf-8").splitlines()
        print(f"== {path} ({sum(len(at) for at in texts.values())})")
        for text, at in sorted(texts.items(), key=lambda item: item[1][0]):
            print(f"{text}  x{len(at)}")
            for line in sorted(set(at)):
                print(f"  {line:5}: {lines[line - 1].strip()[:150]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
