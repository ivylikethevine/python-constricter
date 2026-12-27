"""Print a class's method resolution order across checked files, and which base gives each member.

  local/.venv/bin/python -u scripts/scratch/order_probe.py FILE CLASS [NAME ...] -- PATH ...

Indexes the `.py` and `.pyi` files under each PATH as `--fix` does, then prints, for CLASS of the
module at FILE: its order (`crossed.resolution`, a base out of sight as `?` and its path), the
module's name, and what `beyond.owners` gives for each NAME (every member where none is named).
Reads only; seconds for a package's directory.
"""

import sys
from pathlib import Path

from constricter.fix.index import beyond, crossed, project
from constricter.fix.index.modules import module_at


def main(argv: list[str]) -> int:
    """Print the order and the givers.

    Returns:
      The exit status: 2 for a FILE the index doesn't have.

    """
    split: int = argv.index("--")
    file: Path = Path(argv[0])
    klass: str = argv[1]
    names: list[str] = argv[2:split]
    paths: list[Path] = [
        found
        for root in argv[split + 1 :]
        for found in ([Path(root)] if Path(root).is_file() else sorted(Path(root).rglob("*.py*")))
        if found.suffix in {".py", ".pyi"}
    ]
    catalog: project.Index = project.index(paths)
    target: project.Module | None = module_at(catalog, file)
    if target is None:
        print(f"{file}: not indexed")
        return 2
    print(f"module: {target.name}")
    print(f"indexed: {len(catalog.modules)} modules, of them {sorted(catalog.modules)[:8]} ...")
    print("order:", *crossed.resolution(catalog.modules, f"{target.name}.{klass}", frozenset()), sep="\n  ")
    given: dict[str, str] = beyond.owners(catalog, file).get(klass, {})
    print("givers:")
    name: str
    for name in names or sorted(given):
        print(f"  {name}: {given.get(name)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
