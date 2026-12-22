"""Size roadmap items 52 to 56: the gaps `FIXES.md` states, on a mega run's census and the checkouts.

  local/.venv/bin/python -u -m scripts.scratch.fixes_gaps corpus-runs/mega-12-21-2026-1347 [CORPUS...]

Reads each corpus's `census.rows.jsonl` (the bindings with no fix; every corpus with records when
none is named), its union step's fixes (`infer-union.fixes.jsonl`, for what a checker's hint types),
and its checkout (`local/corpus-suites/<corpus>-<tag>`, see `returns_by_arguments.checkout`):

- 52, `generic`: bindings with no fix to a call of a checked function or method whose declared
  return names a type variable the module defines or imports (`T`, `AnyStr`), not overloaded and with
  no `type[...]` parameter (those are typed), by the callee's last name; and how many of them the union
  step's checker hint types.
- 53, `under-installed`: the checked classes with a base imported from outside the corpus's own
  package and the standard library (an installed package's class), typed or not.
- 54, `untyped-pandas`: on dask and xarray, bindings with no fix whose reason is `member` or `receiver`
  and whose value names a pandas class (`DataFrame`, `Series`, `Index`, `pd.`).
- 55, `managers`: bindings with no fix to `Model.objects.<method>(...)`, by whether the method is one
  of a query set's own (`framework` types those) or a custom one.
- 56, `deque`: bindings with no fix to an empty `deque()`.

Output: a row per corpus, then the total, and the commonest callees and methods.
"""

import argparse
import ast
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Final

from scripts.scratch.returns_by_arguments import checkout

_COLUMNS: Final = (
    "generic",
    "hinted",
    "under-installed",
    "untyped-pandas",
    "managers",
    "custom",
    "deque",
)
_QUERYSET: Final = frozenset(
    {
        "all",
        "filter",
        "exclude",
        "get",
        "create",
        "get_or_create",
        "update_or_create",
        "first",
        "last",
        "latest",
        "earliest",
        "count",
        "exists",
        "update",
        "delete",
        "order_by",
        "select_related",
        "prefetch_related",
        "values",
        "values_list",
        "annotate",
        "aggregate",
        "distinct",
        "only",
        "defer",
        "none",
        "in_bulk",
        "bulk_create",
        "bulk_update",
        "iterator",
        "using",
        "select_for_update",
        "raw",
        "dates",
        "datetimes",
        "reverse",
        "extra",
        "alias",
        "union",
        "intersection",
        "difference",
        "acreate",
        "aget",
        "afirst",
        "alast",
        "acount",  # Django's async `count()`  # spellchecker: disable-line
        "aexists",
        "aupdate",
        "adelete",
    },
)
_MANAGER: Final = re.compile(r"^(?:await\s+)?[\w.]*\.objects\.(\w+)\(")
_CALLEE: Final = re.compile(r"^(?:await\s+)?(?:[\w.]+\.)?(\w+)\(")
_PANDAS: Final = re.compile(r"\b(?:pd\.|DataFrame|Series|Index|MultiIndex|DatetimeIndex)")
_DEQUE: Final = re.compile(r"^(?:collections\.)?deque\(\)$")
_STDLIB: Final = frozenset(sys.stdlib_module_names)
_TYPE_OF: Final = frozenset({"type", "Type"})


def _trees(root: Path) -> list[tuple[Path, ast.Module]]:
    """Parse every module of the checkout, not its environment's."""
    found: list[tuple[Path, ast.Module]] = []
    for path in root.rglob("*.py"):
        if ".venv" in path.parts:
            continue
        try:
            found.append((path, ast.parse(path.read_text(encoding="utf-8", errors="replace"))))
        except (SyntaxError, ValueError):
            continue
    return found


def _type_vars(tree: ast.Module) -> set[str]:
    """Name the type variables a module defines or imports (by a `T`-like name or `AnyStr`)."""
    found: set[str] = {"AnyStr"}
    for node in tree.body:
        if isinstance(node, ast.Assign) and isinstance(node.value, ast.Call):
            func: ast.expr = node.value.func
            name: str = (
                func.id
                if isinstance(func, ast.Name)
                else func.attr
                if isinstance(func, ast.Attribute)
                else ""
            )
            if name == "TypeVar":
                found.update(t.id for t in node.targets if isinstance(t, ast.Name))
        elif isinstance(node, ast.ImportFrom):
            found.update(
                alias.asname or alias.name
                for alias in node.names
                if re.fullmatch(r"_?[A-Z][A-Za-z_]*T(_co|_contra)?|_?T\w*", alias.asname or alias.name)
            )
    return found


def _generic(trees: list[tuple[Path, ast.Module]]) -> set[str]:
    """Name the functions and methods whose declared return names a type variable (see the module docstring)."""
    found: set[str] = set()
    overloaded: set[str] = set()
    for _, tree in trees:
        variables: set[str] = _type_vars(tree)
        for node in ast.walk(tree):
            if not isinstance(node, ast.FunctionDef | ast.AsyncFunctionDef) or node.returns is None:
                continue
            if any(
                isinstance(d, ast.Name | ast.Attribute)
                and (getattr(d, "id", "") or getattr(d, "attr", "")) == "overload"
                for d in node.decorator_list
            ):
                overloaded.add(node.name)
                continue
            names: set[str] = {each.id for each in ast.walk(node.returns) if isinstance(each, ast.Name)}
            classed: bool = any(
                isinstance(each, ast.Subscript)
                and isinstance(each.value, ast.Name | ast.Attribute)
                and (getattr(each.value, "id", "") or getattr(each.value, "attr", "")) in _TYPE_OF
                for arg in (*node.args.args, *node.args.kwonlyargs, *node.args.posonlyargs)
                if arg.annotation is not None
                for each in ast.walk(arg.annotation)
            )
            if names & variables and not classed:
                found.add(node.name)
    return found - overloaded


def _under_installed(trees: list[tuple[Path, ast.Module]], package: str) -> set[str]:
    """Name the classes with a base imported from an installed package (see the module docstring)."""
    found: set[str] = set()
    for _, tree in trees:
        imported: dict[str, str] = {}
        for node in tree.body:
            if isinstance(node, ast.ImportFrom) and node.module and not node.level:
                imported.update(
                    (alias.asname or alias.name, node.module.partition(".")[0]) for alias in node.names
                )
            elif isinstance(node, ast.Import):
                imported.update(
                    ((alias.asname or alias.name).partition(".")[0], alias.name.partition(".")[0])
                    for alias in node.names
                )
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for base in node.bases:
                    head: ast.expr = base.value if isinstance(base, ast.Subscript) else base
                    root: ast.expr = head
                    while isinstance(root, ast.Attribute):
                        root = root.value
                    top: str = imported.get(root.id, "") if isinstance(root, ast.Name) else ""
                    if top and top != package and top not in _STDLIB:
                        found.add(node.name)
    return found


def measure(run: Path, corpus: str) -> tuple[Counter[str], Counter[str], Counter[str]] | None:
    """Count one corpus's columns (see the module docstring), with its generic callees and custom methods."""
    root: Path | None = checkout(corpus)
    records: Path = run / "records" / corpus / "mega+dev"
    if root is None or not (records / "census.rows.jsonl").is_file():
        return None
    trees: list[tuple[Path, ast.Module]] = _trees(root)
    generic: set[str] = _generic(trees)
    package: str = corpus.replace("-", "_")
    under: set[str] = _under_installed(trees, package)
    hinted: set[tuple[str, int, str]] = set()
    union: Path = records / "infer-union.fixes.jsonl"
    if union.is_file():
        for fix in map(json.loads, union.read_text(encoding="utf-8").splitlines()):
            if "checker" in fix["kinds"]:
                hinted.add((str(fix["path"]), int(fix["line"]), str(fix["name"])))
    counted: Counter[str] = Counter({"under-installed": len(under)})
    callees: Counter[str] = Counter()
    custom: Counter[str] = Counter()
    for row in map(json.loads, (records / "census.rows.jsonl").read_text(encoding="utf-8").splitlines()):
        if row["fixed"]:
            continue
        source: str = str(row["source"])
        called: re.Match[str] | None = _CALLEE.match(source)
        if called is not None and called.group(1) in generic:
            counted["generic"] += 1
            callees[called.group(1)] += 1
            counted["hinted"] += (str(row["path"]), int(str(row["line"])), str(row["name"])) in hinted
        if (
            corpus in {"dask", "xarray"}
            and row["unfixed"] in {"member", "receiver"}
            and _PANDAS.search(str(row["waited"]) + " " + source)
        ):
            counted["untyped-pandas"] += 1
        managed: re.Match[str] | None = _MANAGER.match(source)
        if managed is not None:
            counted["managers"] += 1
            if managed.group(1) not in _QUERYSET:
                counted["custom"] += 1
                custom[managed.group(1)] += 1
        if _DEQUE.match(source):
            counted["deque"] += 1
    return counted, callees, custom


def main(argv: list[str]) -> int:
    """Measure each corpus named, or every one with records, and print a row each."""
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("run", type=Path)
    _ = parser.add_argument("corpora", nargs="*")
    said: argparse.Namespace = parser.parse_args(argv)
    corpora: list[str] = said.corpora or sorted(path.name for path in (said.run / "records").iterdir())
    total: Counter[str] = Counter()
    callees: Counter[str] = Counter()
    custom: Counter[str] = Counter()
    print(f"{'corpus':<22} " + " ".join(f"{name:>15}" for name in _COLUMNS))
    for corpus in corpora:
        found: tuple[Counter[str], Counter[str], Counter[str]] | None = measure(said.run, corpus)
        if found is None:
            print(f"{corpus}: no checkout or records", file=sys.stderr)
            continue
        total.update(found[0])
        callees.update({f"{corpus}:{name}": count for name, count in found[1].items()})
        custom.update({f"{corpus}:{name}": count for name, count in found[2].items()})
        print(f"{corpus:<22} " + " ".join(f"{found[0][name]:>15}" for name in _COLUMNS), flush=True)
    print(f"{'total':<22} " + " ".join(f"{total[name]:>15}" for name in _COLUMNS))
    print("generic callees:", ", ".join(f"{name} {count}" for name, count in callees.most_common(20)))
    print("custom manager methods:", ", ".join(f"{name} {count}" for name, count in custom.most_common(20)))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
