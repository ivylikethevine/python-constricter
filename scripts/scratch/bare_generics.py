"""Count the fixes that write an installed package's generic class bare, by whether its parameters have defaults.

  local/.venv/bin/python -u -m scripts.scratch.bare_generics corpus-runs/mega-12-19-2026-0325

Reads the run's `guesses.jsonl` (every `fix-unsafe` and `infer-union` fix). For each corpus with a
suite checkout under `local/corpus-suites/` (`<corpus>-<tag>`, the checkout the run's paths are
relative to, its `.venv` the environment), it indexes the files those fixes are in, with the
installed modules they import as a check run there would (`installed.with_installed`), and follows
each name an annotation writes without type arguments (`np.ndarray` in `np.ndarray | None`) through
the file's imports and the installed modules' re-exports to the class. A class an installed module
declares generic is counted as defaulted (every type parameter has a default: a checker reads it
bare as those) or not (a checker reads its parameters as unknown). A hint's fix (`checker`,
`traced`) is counted apart from `--fix`'s own. Corpora with no checkout here are listed as skipped.
Output: a table per category, and the classes with no defaults by count.
"""

import argparse
import ast
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Final

from constricter.fix.core.known import Origin
from constricter.fix.index import modules as indexing
from constricter.fix.index.modules import Index, Module
from constricter.fix.index.project import written_origin
from constricter.fix.index.spelling import canonical_origin
from constricter.fix.index.stubs import installed

ROOT: Final = Path(__file__).resolve().parents[2]
SUITES: Final = ROOT / "local" / "corpus-suites"
STEPS: Final = frozenset({"infer-union", "fix-unsafe"})
HINTS: Final = ("checker", "traced")
_COPIES: Final = ("-run", "-traced", "-types")
DEFAULTED: Final = "installed generic, every parameter defaulted"
UNDEFAULTED: Final = "installed generic, a parameter with no default"


def heads(annotation: str) -> list[str]:
    """Name what an annotation writes without type arguments, dotted (`np.ndarray`), not `list` in `list[int]`."""
    try:
        tree: ast.expr = ast.parse(annotation, mode="eval").body
    except SyntaxError:
        return []
    inner: set[int] = {
        id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Subscript | ast.Attribute)
    }
    return [
        ast.unparse(node)
        for node in ast.walk(tree)
        if isinstance(node, ast.Name | ast.Attribute) and id(node) not in inner
    ]


def checkout(corpus: str) -> Path | None:
    """Find a corpus's suite checkout: `<corpus>-<tag>`, not a copy of it."""
    found: list[Path] = [
        path
        for path in SUITES.glob(f"{corpus}-*")
        if path.is_dir() and not any(copy in path.name[len(corpus) :] for copy in _COPIES)
    ]
    return found[0] if len(found) == 1 else None


def classify(modules: dict[str, Module], target: Module, head: str) -> tuple[str, str] | None:
    """Say whether `head`, as `target` writes it, is an installed generic class, and which.

    Returns:
      The category and the class's dotted path; `None` for anything else.
    """
    origin: Origin | None = written_origin(target, head)
    if origin is None:
        return None
    found: Origin = canonical_origin(modules, origin)
    module: Module | None = modules.get(found[0])
    name: str | None = found[1]
    # `generics` and `defaulted_generics` don't overlap: a class whose every parameter has a default
    # is in the second alone.
    if module is None or name is None or not module.installed:
        return None
    if name not in module.generics and name not in module.defaulted_generics:
        return None
    category: str = DEFAULTED if name in module.defaulted_generics else UNDEFAULTED
    return category, f"{found[0]}.{name}"


def explain(modules: dict[str, Module], target: Module, head: str) -> str:
    """Say each step `classify` takes for `head` in `target`, for `--why`."""
    origin: Origin | None = written_origin(target, head)
    if origin is None:
        return f"{target.name}: {head}: no origin (names: {target.names.get(head.partition('.')[0])})"
    found: Origin = canonical_origin(modules, origin)
    module: Module | None = modules.get(found[0])
    if module is None:
        return f"{target.name}: {head}: {origin} -> {found}: module not indexed"
    name: str = found[1] or ""
    return (
        f"{target.name}: {head}: {origin} -> {found}: installed {module.installed}, "
        f"generic {name in module.generics}, defaulted {name in module.defaulted_generics}, "
        f"class {name in module.classes}, imported as {module.names.get(name)}"
    )


def measure(
    corpus: str,
    rows: list[dict[str, object]],
    root: Path,
    why: str | None = None,
) -> list[tuple[str, str, str]]:
    """Classify each row's bare heads in one corpus.

    Returns:
      Each found: its category, whether a hint wrote it (`hint`, `own`), and the class.
    """
    paths: list[Path] = sorted(
        {root / str(row["path"]) for row in rows if (root / str(row["path"])).is_file()}
    )
    index: Index = indexing.index(paths)
    sites: list[Path] = sorted((root / ".venv").glob("lib/python3*/site-packages"))
    index = installed.with_installed(index, tuple(sites))
    by_path: dict[str, Module] = {}
    path: Path
    for path in paths:
        read: Module | None = indexing.read(path)
        if read is not None and read.name in index.modules:
            by_path[str(path.relative_to(root))] = index.modules[read.name]
    found: list[tuple[str, str, str]] = []
    explained: int = 0
    if why is not None:
        print(f"{corpus}: {len(paths)} files, {len(by_path)} indexed, sites {sites}", file=sys.stderr)
    row: dict[str, object]
    for row in rows:
        target: Module | None = by_path.get(str(row["path"]))
        if why is not None and why in heads(str(row["annotation"])) and explained < 3:
            explained += 1
            print(
                f"  {row['path']}: "
                + ("not indexed" if target is None else explain(index.modules, target, why)),
                file=sys.stderr,
            )
        if target is None:
            continue
        source: str = "hint" if any(kind in str(row["kinds"]) for kind in HINTS) else "own"
        head: str
        for head in heads(str(row["annotation"])):
            classified: tuple[str, str] | None = classify(index.modules, target, head)
            if classified is not None:
                found.append((classified[0], source, classified[1]))
    return found


def main(argv: list[str]) -> int:
    parser: argparse.ArgumentParser = argparse.ArgumentParser(description=__doc__)
    _ = parser.add_argument("run", type=Path)
    _ = parser.add_argument("--only", help="one corpus")
    _ = parser.add_argument("--why", help="say how this head is classified, in up to 3 fixes a corpus")
    said: argparse.Namespace = parser.parse_args(argv)
    by_corpus: dict[str, list[dict[str, object]]] = {}
    line: str
    for line in (said.run / "guesses.jsonl").read_text(encoding="utf-8").splitlines():
        row: dict[str, object] = json.loads(line)
        if row["fix"] in STEPS and row.get("annotation"):
            by_corpus.setdefault(str(row["package"]), []).append(row)
    counted: Counter[tuple[str, str, str]] = Counter()
    classes: Counter[tuple[str, str]] = Counter()
    skipped: list[str] = []
    corpus: str
    rows: list[dict[str, object]]
    for corpus, rows in sorted(by_corpus.items()):
        if said.only is not None and corpus != said.only:
            continue
        root: Path | None = checkout(corpus)
        if root is None:
            skipped.append(corpus)
            continue
        category: str
        source: str
        klass: str
        for category, source, klass in measure(corpus, rows, root, said.why):
            counted[category, source, corpus] += 1
            if category == UNDEFAULTED:
                classes[klass, source] += 1
        print(f"read {corpus}", file=sys.stderr, flush=True)
    for category in (DEFAULTED, UNDEFAULTED):
        print(f"\n{category}")
        print(f"  {'corpus':<22} {'hints':>7} {'own':>7}")
        corpora: list[str] = sorted({each[2] for each in counted if each[0] == category})
        for corpus in corpora:
            print(
                f"  {corpus:<22} {counted[category, 'hint', corpus]:>7} {counted[category, 'own', corpus]:>7}"
            )
        hint_total: int = sum(n for (c, s, _), n in counted.items() if c == category and s == "hint")
        own_total: int = sum(n for (c, s, _), n in counted.items() if c == category and s == "own")
        print(f"  {'total':<22} {hint_total:>7} {own_total:>7}")
    print(f"\n{UNDEFAULTED}, by class")
    print(f"  {'class':<50} {'source':<6} {'fixes':>7}")
    for (klass, source), number in classes.most_common(40):
        print(f"  {klass:<50} {source:<6} {number:>7}")
    print(f"\nskipped, no checkout here: {', '.join(skipped) or 'none'}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
