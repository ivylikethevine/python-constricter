"""Measure item 24: unfixed calls into scientific libraries whose stub overloads agree on a returned class.

  local/.venv/bin/python -u -m scripts.scratch.overload_agreement corpus-runs/mega-12-19-2026-0325

Reads every corpus's `census.rows.jsonl` for the bindings with no fix whose callee (`dotted`) is
numpy's, pandas's, xarray's, dask's or scipy's, and the run's union fixes. For each callee, in the
corpus's suite checkout's environment (`local/corpus-suites/<corpus>-<tag>/.venv`), it follows the
name through the installed package's re-exports (`installed.cached`, `Module.names`) to the stub
defining it, and reads that function's `@overload`s (or its one `def`): their declared returns'
heads, a subscript's class (`NDArray[Any]` is `NDArray`), a type variable written as itself. A
callee whose overloads all return one head is `agree`; several, `differ`; one `def`, `single`;
a class (its constructor), `class`; not found, `unread`. Where the union step's hint types the same
binding, its head is compared with the agreed one. Output: bindings per category and library, the
callees most bound in each, and for `agree` how many a hint types, and how many alike.
"""

import argparse
import ast
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Final

from constricter.fix.core.known import Origin
from constricter.fix.index.modules import Module
from constricter.fix.index.stubs import installed

ROOT: Final = Path(__file__).resolve().parents[2]
SUITES: Final = ROOT / "local" / "corpus-suites"
LIBRARIES: Final = ("numpy", "pandas", "xarray", "dask", "scipy")
_COPIES: Final = ("-run", "-traced", "-types")
_HOPS: Final = 12
_OVERLOAD: Final = "overload"
_HINTS: Final = ("checker",)


def checkout(corpus: str) -> Path | None:
    """Find a corpus's suite checkout: `<corpus>-<tag>`, not a copy of it."""
    found: list[Path] = [
        path
        for path in SUITES.glob(f"{corpus}-*")
        if path.is_dir() and not any(copy in path.name[len(corpus) :] for copy in _COPIES)
    ]
    return found[0] if len(found) == 1 else None


def head(annotation: ast.expr | None) -> str:
    """Name a declared return's head: a subscript's class, else the annotation as written."""
    if annotation is None:
        return "(none)"
    node: ast.expr = annotation
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        try:
            node = ast.parse(node.value, mode="eval").body
        except SyntaxError:
            return node.value
    if isinstance(node, ast.Subscript):
        node = node.value
    text: str = ast.unparse(node)
    return text.rpartition(".")[2]


class Reader:
    """An environment's installed modules, read as constricter's index reads them."""

    def __init__(self, site: tuple[Path, ...]) -> None:
        self.site: tuple[Path, ...] = site
        self.modules: dict[str, tuple[Module, Path] | None] = {}
        self.trees: dict[Path, ast.Module | None] = {}
        self.names: dict[Path, str] = {}  # each file read, by its module's name

    def tree(self, path: Path) -> ast.Module | None:
        """Parse a stub or module, once."""
        if path not in self.trees:
            try:
                self.trees[path] = ast.parse(path.read_text(encoding="utf-8"))
            except (OSError, SyntaxError, ValueError):
                self.trees[path] = None
        return self.trees[path]

    def module(self, name: str) -> tuple[Module, Path] | None:
        """Read an installed module, once."""
        if name not in self.modules:
            path: Path | None = installed.locate(name, self.site)
            read: Module | None = None if path is None else installed.cached(path, name)
            self.modules[name] = None if read is None or path is None else (read, path)
            if path is not None:
                self.names[path] = name
        return self.modules[name]

    def absolute(self, path: Path, module: str | None, level: int) -> str | None:
        """Spell an import's module from the file `path` (`from .multiarray import x` in `numpy._core`)."""
        if not level:
            return module
        own: str | None = self.names.get(path)
        if own is None:
            return None
        parts: list[str] = own.split(".")
        package: list[str] = parts if path.stem == "__init__" else parts[:-1]
        kept: list[str] = package[: len(package) - (level - 1)] if level > 1 else package
        return ".".join([*kept, *([module] if module else [])])

    def defining(self, dotted: str) -> tuple[Path, str] | None:
        """Follow a dotted callee through re-exports to the file defining it, and its name there."""
        module: str
        name: str
        module, _, name = dotted.rpartition(".")
        hop: int
        for hop in range(_HOPS):
            found: tuple[Module, Path] | None = self.module(module)
            if found is None:
                # `numpy.random.randn`: a module's attribute of a submodule, `numpy.random` itself.
                return None if hop else self._submodule(dotted)
            read: Module
            path: Path
            read, path = found
            origin: Origin | None = read.names.get(name)
            if origin is None or origin[1] is None or origin[0] == module:
                return path, name
            module, name = origin[0], origin[1]
        return None

    def _submodule(self, dotted: str) -> tuple[Path, str] | None:
        parts: list[str] = dotted.split(".")
        for cut in range(len(parts) - 1, 0, -1):
            if self.module(".".join(parts[:cut])) is not None and cut == len(parts) - 1:
                return self.defining(".".join(parts))
        return None


def resolved(reader: Reader, path: Path, name: str, depth: int = 0) -> str:
    """Follow a head through the stub's aliases and type variables to a class (`_Array1D` to `ndarray`).

    An alias (`X = C[...]`, `X: TypeAlias = ...`, `type X = ...`) is its value's head, a type
    variable its bound's, an import the name where it's defined; anything else is itself.
    """
    if depth > _HOPS:
        return name
    tree: ast.Module | None = reader.tree(path)
    if tree is None:
        return name
    node: ast.stmt
    for node in tree.body:
        value: ast.expr | None = None
        match node:
            case ast.Assign(targets=[ast.Name(id=target)], value=value) if target == name:
                pass
            case ast.AnnAssign(target=ast.Name(id=target), value=value) if target == name:
                pass
            case ast.TypeAlias(name=ast.Name(id=target), value=value) if target == name:
                pass
            case ast.ImportFrom(module=module, names=aliases, level=level):
                for alias in aliases:
                    if (alias.asname or alias.name) == name:
                        base: str | None = reader.absolute(path, module, level)
                        found: tuple[Path, str] | None = (
                            None if base is None else reader.defining(f"{base}.{alias.name}")
                        )
                        return name if found is None else resolved(reader, found[0], found[1], depth + 1)
                continue
            case _:
                continue
        if value is None:
            return name
        if isinstance(value, ast.Call) and head(value.func) == "TypeVar":
            bound: ast.expr | None = next((k.value for k in value.keywords if k.arg == "bound"), None)
            return name if bound is None else resolved(reader, path, head(bound), depth + 1)
        return resolved(reader, path, head(value), depth + 1)
    return name


def classify(reader: Reader, dotted: str) -> tuple[str, tuple[str, ...]]:
    """Read a callee's overloads' returns.

    Returns:
      Its category, and the distinct heads its returns have.
    """
    found: tuple[Path, str] | None = reader.defining(dotted)
    if found is None:
        return "unread", ()
    path: Path
    name: str
    path, name = found
    tree: ast.Module | None = reader.tree(path)
    if tree is None:
        return "unread", ()
    defs: list[ast.FunctionDef | ast.AsyncFunctionDef] = [
        node
        for node in tree.body
        if isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) and node.name == name
    ]
    if any(isinstance(node, ast.ClassDef) and node.name == name for node in tree.body):
        return "class", ()
    if not defs:
        return "unread", ()
    overloads: list[ast.FunctionDef | ast.AsyncFunctionDef] = [
        node for node in defs if any(ast.unparse(each).endswith(_OVERLOAD) for each in node.decorator_list)
    ]
    if not overloads:
        return "single", (returned(reader, path, defs[-1]),)
    heads: tuple[str, ...] = tuple(sorted({returned(reader, path, node) for node in overloads}))
    return ("agree" if len(heads) == 1 else "differ"), heads


def returned(reader: Reader, path: Path, function: ast.FunctionDef | ast.AsyncFunctionDef) -> str:
    """Resolve a function's declared return's head, its own type parameters (`def f[T: C]`) by their bounds."""
    named: str = head(function.returns)
    param: ast.type_param
    for param in getattr(function, "type_params", ()):
        if isinstance(param, ast.TypeVar) and param.name == named:
            return named if param.bound is None else resolved(reader, path, head(param.bound))
    return resolved(reader, path, named)


def main(argv: list[str]) -> int:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("run", type=Path)
    said: argparse.Namespace = parser.parse_args(argv)
    categories: Counter[tuple[str, str]] = Counter()
    callees: Counter[tuple[str, str, tuple[str, ...]]] = Counter()
    hinted: Counter[str] = Counter()
    skipped: Counter[str] = Counter()
    folder: Path
    for folder in sorted((said.run / "records").iterdir()):
        rows_path: Path = folder / "mega+dev" / "census.rows.jsonl"
        if not rows_path.is_file():
            continue
        rows: list[dict[str, object]] = [
            row
            for row in map(json.loads, rows_path.read_text(encoding="utf-8").splitlines())
            if not row["fixed"] and str(row["dotted"]).split(".")[0] in LIBRARIES
        ]
        if not rows:
            continue
        root: Path | None = checkout(folder.name)
        if root is None:
            skipped[folder.name] += len(rows)
            continue
        reader: Reader = Reader(tuple(sorted((root / ".venv").glob("lib/python3*/site-packages"))))
        hints: dict[tuple[str, int, str], str] = {}
        union: Path = folder / "mega+dev" / "infer-union.fixes.jsonl"
        if union.is_file():
            for fix in map(json.loads, union.read_text(encoding="utf-8").splitlines()):
                if any(kind in fix["kinds"] for kind in _HINTS):
                    hints[str(fix["path"]), int(fix["line"]), str(fix["name"])] = str(fix["annotation"])
        known: dict[str, tuple[str, tuple[str, ...]]] = {}
        row: dict[str, object]
        for row in rows:
            dotted: str = str(row["dotted"])
            if dotted not in known:
                known[dotted] = classify(reader, dotted)
            category: str
            heads: tuple[str, ...]
            category, heads = known[dotted]
            library: str = dotted.split(".")[0]
            categories[category, library] += 1
            callees[category, dotted, heads] += 1
            hint: str | None = hints.get((str(row["path"]), int(str(row["line"])), str(row["name"])))
            if category == "agree":
                hinted["agree"] += 1
                if hint is not None:
                    hinted["agree, hinted"] += 1
                    try:
                        hint_head: str = head(ast.parse(hint, mode="eval").body)
                    except SyntaxError:
                        continue
                    where: tuple[Path, str] | None = reader.defining(f"{library}.{hint_head}")
                    if where is not None:
                        hint_head = resolved(reader, where[0], where[1])
                    hinted["agree, hint alike"] += hint_head == heads[0]
        print(f"read {folder.name}", file=sys.stderr, flush=True)
    order: tuple[str, ...] = ("agree", "differ", "single", "class", "unread")
    print(f"{'category':<8} " + " ".join(f"{lib:>8}" for lib in LIBRARIES) + f" {'total':>8}")
    category: str
    for category in order:
        counts: list[int] = [categories[category, lib] for lib in LIBRARIES]
        print(f"{category:<8} " + " ".join(f"{n:>8}" for n in counts) + f" {sum(counts):>8}")
    print(
        f"\nagree: {hinted['agree']} bindings, {hinted['agree, hinted']} typed by a hint, "
        f"{hinted['agree, hint alike']} of those with the same head"
    )
    for category in ("agree", "differ"):
        print(f"\n{category}, by callee")
        for (each, dotted, heads), number in callees.most_common():
            if each == category and number >= 20:
                print(f"  {number:>6}  {dotted:<40} {' | '.join(heads)}")
    print(f"\nskipped, no checkout here: {dict(skipped)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
