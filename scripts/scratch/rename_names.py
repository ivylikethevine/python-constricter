"""Rename whole identifiers in files: each OLD where it stands alone as a word, not inside another.

    local/.venv/bin/python -m scripts.scratch.rename_names FILE [FILE ...] --as OLD=NEW [OLD=NEW ...]

A match is OLD with no word character on either side (so `_TY` leaves `_TYPE` alone). With
`--qualified`, `obj.OLD` is renamed too; by default an attribute keeps its name. Prints each
file's count of renames.
"""

import argparse
import re
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("files", nargs="+", type=Path)
    parser.add_argument("--as", dest="pairs", nargs="+", required=True)
    parser.add_argument("--qualified", action="store_true")
    args = parser.parse_args()
    before = r"(?<!\w)" if args.qualified else r"(?<![\w.])"
    pairs = [pair.split("=", 1) for pair in args.pairs]
    for path in args.files:
        text = path.read_text()
        total = 0
        for old, new in pairs:
            text, count = re.subn(before + re.escape(old) + r"(?!\w)", new, text)
            total += count
        path.write_text(text)
        print(f"{total:>4}  {path}")


if __name__ == "__main__":
    main()
