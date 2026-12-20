"""Print the signatures constricter reads for an installed function: each one's parameters and return template.

  local/.venv/bin/python -u -m scripts.scratch.read_overloads numpy.array [SITE-PACKAGES]

Indexes a one-line file importing the function's module, with the installed packages it imports
(`installed.with_installed`, from SITE-PACKAGES, else this environment's search path), and prints
what `stubbed.overloaded` reads for the call: the signatures `overloads.chosen` picks among.
"""

import sys
import tempfile
from pathlib import Path

from constricter.fix.index import modules as indexing
from constricter.fix.index.modules import Index
from constricter.fix.index.stubs import installed, stubbed


def main(argv: list[str]) -> int:
    dotted: str = argv[0]
    module, _, name = dotted.rpartition(".")
    site: tuple[Path, ...] = (Path(argv[1]),) if len(argv) > 1 else installed.search_path()
    with tempfile.TemporaryDirectory() as folder:
        path: Path = Path(folder) / "probe.py"
        _ = path.write_text(f"import {module}\n\nx = {module}.{name}()\n", encoding="utf-8")
        index: Index = installed.with_installed(indexing.index([path]), site)
        read = stubbed.overloaded(index, path)
        found = index.modules.get(module)
        if found is not None and found.declared is not None:
            print(
                f"declared signatures: {sorted(found.declared.signatures)}; returns {found.returns.get(name)}"
            )
        print(
            f"{module}: {'not indexed' if found is None else f'installed {found.installed}, called {sorted(index.modules[path.stem].called) if path.stem in index.modules else None}'}"
        )
        for key, signatures in read.items():
            print(key)
            for signature in signatures:
                params: str = ", ".join(str(param[:2]) for param in signature.params)
                print(
                    f"  returns {signature.returns}  class {signature.klass}  bounds {signature.bounds}\n    ({params})"
                )
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
