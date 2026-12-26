"""Count the returns a tool's stubs give the functions a package leaves without one.

  local/.venv/bin/python scripts/scratch/stub_returns.py SOURCE STUBS [--flat]

SOURCE is a package's folder; STUBS a folder of `.pyi` files laid out as the package is (docstub's
`-o`, pyrefly's `stubgen -o`), or with `--flat` one named by each module (`pydantic.main.pyi`,
MonkeyType's stubs as `measure_tools.sh` saves them). A function is matched by its file and
qualified name, the n-th of that name for one defined twice. Prints the functions SOURCE defines,
those with no return annotation, how many of those the stubs hold, and of them how many are given
a return, vague (`Any`, `Incomplete`, `object`, alone or inside) or not, with the commonest. Seconds.
"""

import argparse
import ast
import re
from collections import Counter
from pathlib import Path

_VAGUE = re.compile(r"\b(Any|Incomplete|object|Unknown)\b")
_SHOWN = 15

_Key = tuple[str, str, int]  # module path, qualified name, which of that name


def _functions(path: Path, module: str, found: dict[_Key, str | None]) -> None:
    """Add each function of the file at `path`: its return annotation as written, or None."""
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return
    seen: Counter[str] = Counter()

    def walk(node: ast.AST, prefix: str) -> None:
        for child in ast.iter_child_nodes(node):
            if isinstance(child, ast.ClassDef):
                walk(child, f"{prefix}{child.name}.")
            elif isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef)):
                name = f"{prefix}{child.name}"
                found[module, name, seen[name]] = (
                    None if child.returns is None else ast.unparse(child.returns)
                )
                seen[name] += 1
            else:
                walk(child, prefix)

    walk(tree, "")


def _read(root: Path, suffix: str, *, flat: bool, package: str) -> dict[_Key, str | None]:
    found: dict[_Key, str | None] = {}
    for path in sorted(root.rglob(f"*{suffix}")):
        if flat:
            module = path.name.removesuffix(suffix).replace(".", "/")
            if module != package and not module.startswith(f"{package}/"):
                continue
            module = module.removeprefix(package).lstrip("/") or "__init__"
        else:
            module = str(path.relative_to(root)).removesuffix(suffix)
        _functions(path, module, found)
    if flat:  # a package's own module is `pkg.pyi` there, a module's `pkg.mod.pyi`: try both
        for (module, name, nth), returns in list(found.items()):
            found.setdefault((f"{module}/__init__", name, nth), returns)
    return found


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("source", type=Path)
    parser.add_argument("stubs", type=Path)
    parser.add_argument("--flat", action="store_true")
    options = parser.parse_args()
    source = _read(options.source, ".py", flat=False, package="")
    stubs = _read(options.stubs, ".pyi", flat=options.flat, package=options.source.name)
    bare = [key for key, returns in source.items() if returns is None]
    held = [key for key in bare if key in stubs]
    given = [stubs[key] for key in held if stubs[key] is not None]
    concrete = [text for text in given if text is not None and not _VAGUE.search(text)]
    print(f"{len(source)} functions, {len(bare)} with no return annotation")
    print(
        f"stubs hold {len(held)} of those and give {len(given)} a return, {len(concrete)} of them not vague"
    )
    for text, count in Counter(concrete).most_common(_SHOWN):
        print(f"  {count:6}  {text}")
    declared = [key for key, returns in source.items() if returns is not None and stubs.get(key) is not None]
    same = sum(1 for key in declared if source[key] == stubs[key])
    print(f"of {len(declared)} the source declares and the stubs give, {same} are written the same")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
