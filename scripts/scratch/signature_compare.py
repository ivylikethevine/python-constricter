"""Count the signature annotations each tool added to its copy of a package, beside the others'.

  local/.venv/bin/python scripts/scratch/signature_compare.py local/compare.XXXXXX

Reads `compare_tools.sh`'s folder: `orig/` and each tool's copy (`constricter/`, `autotyping/`,
`infer-types/`, those there). Each function is found in every copy by its file and qualified name
(`Model.copy`), the n-th of that name for one defined twice, so lines an added import moves don't
matter. For each tool: the functions it gave a return annotation the original lacked, by kind
(`None`, a builtin, anything else), and the parameters it annotated; then, for each pair of tools,
the returns both added, how many agree as written, and the first that don't. Seconds.
"""

import ast
import builtins
import sys
from collections import Counter
from itertools import combinations
from pathlib import Path

_TOOLS = ("constricter", "autotyping", "infer-types")
_SHOWN = 8  # disagreements printed per pair
_BUILTINS = frozenset(name for name in dir(builtins) if isinstance(getattr(builtins, name), type))

_Key = tuple[str, str, int]  # file, qualified name, which of that name
_Signature = tuple[str | None, tuple[str | None, ...]]  # the return, and each parameter's annotation


def _signatures(root: Path) -> dict[_Key, _Signature]:
    """Read every function's signature under `root`, by `_Key`."""
    found: dict[_Key, _Signature] = {}
    path: Path
    for path in sorted(root.rglob("*.py")):
        try:
            tree: ast.Module = ast.parse(path.read_text(encoding="utf-8"))
        except (SyntaxError, UnicodeDecodeError):
            continue
        seen: Counter[str] = Counter()
        _walk(tree, "", str(path.relative_to(root)), seen, found)
    return found


def _walk(node: ast.AST, prefix: str, file: str, seen: Counter[str], found: dict[_Key, _Signature]) -> None:
    child: ast.AST
    for child in ast.iter_child_nodes(node):
        if isinstance(child, ast.FunctionDef | ast.AsyncFunctionDef):
            name: str = f"{prefix}{child.name}"
            seen[name] += 1
            args: ast.arguments = child.args
            params: list[ast.arg] = [
                *args.posonlyargs,
                *args.args,
                *args.kwonlyargs,
                *(arg for arg in (args.vararg, args.kwarg) if arg is not None),
            ]
            found[file, name, seen[name]] = (
                None if child.returns is None else ast.unparse(child.returns),
                tuple(None if arg.annotation is None else ast.unparse(arg.annotation) for arg in params),
            )
            _walk(child, f"{name}.", file, seen, found)
        elif isinstance(child, ast.ClassDef):
            _walk(child, f"{prefix}{child.name}.", file, seen, found)
        else:
            _walk(child, prefix, file, seen, found)


def _open(signature: _Signature) -> bool:
    """Whether a function's original signature leaves a parameter bare, past a first `self` or `cls`."""
    taken: tuple[str | None, ...] = signature[1]
    return any(annotation is None for annotation in taken[1:]) or (
        bool(taken) and taken[0] is None and len(taken) == 1
    )


def _kind(annotation: str) -> str:
    if annotation == "None":
        return "None"
    return "builtin" if annotation in _BUILTINS else "other"


def main(argv: list[str]) -> int:
    """Print the counts (see the module's docstring).

    Returns:
      The exit status.

    """
    work: Path = Path(argv[0])
    orig: dict[_Key, _Signature] = _signatures(work / "orig")
    added: dict[str, dict[_Key, str]] = {}
    print(f"functions in the original: {len(orig):,}")
    tool: str
    for tool in _TOOLS:
        if not (work / tool).is_dir():
            continue
        side: dict[_Key, _Signature] = _signatures(work / tool)
        returns: dict[_Key, str] = {}
        params: int = 0
        typed: Counter[str] = Counter()
        key: _Key
        for key, (back, taken) in orig.items():
            if key not in side:
                continue
            new_back, new_taken = side[key]
            if back is None and new_back is not None:
                returns[key] = new_back
            fresh: list[str] = [
                after
                for before, after in zip(taken, new_taken, strict=False)
                if before is None and after is not None
            ]
            params += len(fresh)
            typed.update(fresh)
        added[tool] = returns
        kinds: Counter[str] = Counter(_kind(each) for each in returns.values())
        print(
            f"{tool:<12} returns {len(returns):>5,} (None {kinds['None']:,}, builtin {kinds['builtin']:,},"
            f" other {kinds['other']:,}), parameters {params:>5,}",
        )
        if typed:
            print("  parameters as: " + ", ".join(f"{text} {n:,}" for text, n in typed.most_common(_SHOWN)))
    first: str
    second: str
    for first, second in combinations(added, 2):
        both: list[_Key] = sorted(added[first].keys() & added[second].keys())
        differ: list[_Key] = [key for key in both if added[first][key] != added[second][key]]
        only: tuple[int, int] = (
            len(added[first].keys() - added[second].keys()),
            len(added[second].keys() - added[first].keys()),
        )
        print(
            f"{first} and {second}: both {len(both):,}, differ {len(differ):,};"
            f" only {first} {only[0]:,}, only {second} {only[1]:,}",
        )
        for tool, other in ((first, second), (second, first)):
            alone: set[_Key] = added[tool].keys() - added[other].keys()
            bare: int = sum(_open(orig[key]) for key in alone)
            print(f"  only {tool}: {bare:,} of {len(alone):,} on a function with a parameter left bare")
        for key in differ[:_SHOWN]:
            print(f"  {key[0]} {key[1]}: {added[first][key]} / {added[second][key]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
