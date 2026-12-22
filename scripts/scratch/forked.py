"""Run the command line with its `--jobs` workers forked, which a sandbox allows.

  local/.venv/bin/python -P scripts/scratch/forked.py OPTIONS... PATH...

Python 3.14 starts workers from a fork server, whose socket a sandbox denies; forked from the main
process, they need none. The options are the command line's own. With `-P` the package is
`PYTHONPATH`'s (as `equivalence.py --fork` runs it), without it the working directory's checkout.
A run's time is close to the fork server's, not the same: compare only runs started the same way.
"""

import multiprocessing
import sys
from pathlib import Path

if not sys.flags.safe_path:
    sys.path.insert(0, str(Path.cwd()))

from constricter.__main__ import run  # noqa: E402  # from the path above

if __name__ == "__main__":
    multiprocessing.set_start_method("fork")
    run()
