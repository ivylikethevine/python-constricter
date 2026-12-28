"""Ask the witness whether a value holds to a protocol, with typeguard and by members' names alone.

  local/.venv/bin/python -m scripts.scratch.protocol_holds

Holds an in-memory `sqlite3` cursor to SQLAlchemy's `DBAPICursor` protocol, which item 69's
contradicted fixes name: `witness.holds`'s verdict, typeguard's refusal where it refuses, and
whether the cursor has every member the protocol names (`witness._membered`).
"""

import sqlite3
import sys

from sqlalchemy.engine.interfaces import DBAPICursor

from constricter import witness


def main() -> int:
    cursor: sqlite3.Cursor = sqlite3.connect(":memory:").cursor()
    print("holds:", witness.holds(cursor, DBAPICursor))
    print("members:", witness._membered(cursor, DBAPICursor))  # pylint: disable=protected-access  # noqa: SLF001
    if witness._CHECK is not None:  # pylint: disable=protected-access  # noqa: SLF001
        check, refused = witness._CHECK  # pylint: disable=protected-access  # noqa: SLF001
        try:
            check(cursor, DBAPICursor)
        except refused as error:
            print("typeguard:", error)
    return 0


if __name__ == "__main__":
    sys.exit(main())
