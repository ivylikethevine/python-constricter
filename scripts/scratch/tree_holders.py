"""Check a tree in this process, then say what still holds the modules' trees after the check.

  local/.venv/bin/python -u scripts/scratch/tree_holders.py PATH [-- OPTIONS...]

Run from the checkout (as `peak_rss.py`). One process; the check is `peak_rss.py`'s. After the run's
check rounds, counts the `ast.Module` objects still alive and, for a few, walks their referrers up
(`gc.get_referrers`) and prints each chain's types: what keeps a checked file's tree alive.
"""

import ast
import gc
import os
import sys
from collections.abc import Callable
from pathlib import Path

sys.path.insert(0, str(Path.cwd()))

from constricter.cli import rounds  # noqa: E402  # from the working directory's checkout
from constricter.cli.command import main  # noqa: E402
from constricter.source import parsed  # noqa: E402

_SHOWN: int = 2  # trees whose referrers are walked
_DEPTH: int = 4  # how far up each chain goes
_FILE: int = 3  # a module of more statements than this is a file's (not an annotation's parse)
held: list[str] = []


def described(thing: object) -> str:
    kind: str = type(thing).__qualname__
    module: str = type(thing).__module__
    if isinstance(thing, dict):
        keys: list[str] = [str(key)[:30] for key in list(thing)[:4]]
        return f"dict keys={keys}"
    return f"{module}.{kind}"


def walk(current: object, ignored: set[int], depth: int) -> None:
    """Print what refers to `current`, and what refers to those, `_DEPTH` levels up (ignoring `ignored`)."""
    ignored.add(id(current))
    referrers: list[object] = [
        each
        for each in gc.get_referrers(current)
        if id(each) not in ignored and not isinstance(each, type(sys._getframe()))  # noqa: SLF001
    ]
    ignored.add(id(referrers))
    each: object
    for each in referrers[:4]:
        held.append(f"{'  ' * depth}<- {described(each)}")
        if depth < _DEPTH:
            walk(each, ignored, depth + 1)


checked: Callable[..., object] = rounds.schedule.checked


def after(*given: object, **named: object) -> object:
    result: object = checked(*given, **named)
    gc.unfreeze()  # what indexing built is frozen (`collecting.indexed`), and `get_objects` skips it
    gc.collect()
    everything: list[object] = gc.get_objects()
    trees: list[ast.Module] = [
        each for each in everything if isinstance(each, ast.Module) and len(each.body) > _FILE
    ]
    kept: set[int] = {id(tree) for tree, _ in parsed._KEPT.trees.values()}  # noqa: SLF001
    loose: list[ast.Module] = [tree for tree in trees if id(tree) not in kept]
    held.append(f"after a round: {len(trees)} files' trees alive, {len(kept)} kept for a resume")
    ignored: set[int] = {id(everything), id(trees), id(held), id(loose)}
    tree: ast.Module
    for tree in loose[:_SHOWN]:
        held.append(f"a tree not kept, of {len(tree.body)} statements")
        walk(tree, ignored, 1)
    return result


rounds.schedule.checked = after
args: list[str] = sys.argv[1:]
extra: list[str] = args[args.index("--") + 1 :] if "--" in args else []
path: str = (args[: args.index("--")] if "--" in args else args)[0]
_ = main(
    [
        "--jobs=1",
        "--level=suffocate",
        "--all-scopes",
        "--exit-zero",
        "-q",
        "--output-file",
        os.devnull,
        *extra,
        path,
    ],
    leaving=True,
)
print("\n".join(held))
