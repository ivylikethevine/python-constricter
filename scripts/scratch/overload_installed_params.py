"""Count a corpus's checked overloads whose parameters name a class another package defines (item 53).

  local/.venv/bin/python -u scripts/scratch/overload_installed_params.py DIR [DIR ...]

Indexes each DIR's Python files as checked files (no environment), reads every overloaded function's
signatures (`Module.overloads`), and lists each parameter annotation naming an imported name whose
origin is neither the corpus's own package nor the standard library: where an argument of a class
under that package's class (`MyFrame(pd.DataFrame)`) could decide the overload. Prints a count per
corpus, then each such parameter as `path: function(param: annotation) <- origin`.
"""

import ast
import sys
from pathlib import Path

from constricter.fix.index import project
from constricter.fix.index.modules import Module

_STDLIB: frozenset[str] = frozenset(sys.stdlib_module_names) | {"typing_extensions", "builtins"}


def _names(annotation: str) -> set[str]:
    """Name the first parts of an annotation's names (`pd` of `pd.DataFrame`, `DataFrame`).

    Returns:
      Them.

    """
    try:
        tree: ast.expr = ast.parse(annotation.strip("'\""), mode="eval").body
    except SyntaxError:
        return set()
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)}


def main(folders: list[str]) -> int:
    """Index each folder and print what the docstring says.

    Returns:
      0.

    """
    folder: str
    for folder in folders:
        root: Path = Path(folder)
        paths: list[Path] = sorted(
            path
            for path in root.rglob("*.py")
            if ".venv" not in path.parts and "site-packages" not in path.parts
        )
        catalog: project.Index = project.index(paths)
        own: set[str] = {name.partition(".")[0] for name in catalog.modules}
        found: list[str] = []
        module: Module
        for module in catalog.modules.values():
            for function, signatures in module.overloads.items():
                for signature in signatures:
                    for param in signature.params:
                        annotation: str | None = param[3]
                        if annotation is None:
                            continue
                        for name in _names(annotation):
                            origin: tuple[str, str | None] | None = module.names.get(name)
                            top: str = "" if origin is None else origin[0].partition(".")[0]
                            if origin is not None and top and top not in own and top not in _STDLIB:
                                found.append(
                                    f"{module.name}: {function}({param[0]}: {annotation}) <- {origin[0]}.{origin[1]}",
                                )
        print(f"== {root}: {len(found)} parameters", flush=True)
        line: str
        for line in sorted(set(found)):
            print(f"  {line}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
