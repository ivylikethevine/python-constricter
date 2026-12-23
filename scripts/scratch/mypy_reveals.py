"""Measure what mypy types of the bindings `--fix` leaves on a corpus, with its plugins and without.

  local/.venv/bin/python -u -m scripts.scratch.mypy_reveals CHECKOUT SOURCE CONFIG WORK [--checker NAME ...]

CHECKOUT: a corpus's checkout with its environment (`local/corpus-suites/healthchecks-v5.1`, whose
`.venv` has mypy and the plugins its CONFIG names); SOURCE: its package's folder there (`hc`);
CONFIG: its mypy settings there (`mypy.ini`, `pyproject.toml`); WORK: a folder under `local/` to
write in. Copies the checkout into WORK (not its environment or `.git`), checks SOURCE at
`suffocate` with `--unsafe-fixes` in one process, each `--checker`'s hints asked too
(`--infer-with`), and after each plain assignment left with no fix writes `reveal_type(NAME)`. mypy
then reads the copy twice, checking unannotated bodies: as CONFIG has it, and with its `plugins`
line left out. Prints how many of those bindings each reading reveals as a type with no `Any` in
it, each reading's seconds, the commonest types, and what only the plugins type. For item 58's mypy
as a hint source and its framework plugins. Minutes, one process.
"""

import argparse
import ast
import json
import os
import re
import shutil
import subprocess
import sys
import time
from collections import Counter
from pathlib import Path

REVEALED = re.compile(r'^(?P<path>[^:]+):(?P<line>\d+): note: Revealed type is "(?P<type>.*)"$')
PLUGINS = re.compile(r"^\s*plugins\s*=")
SKIPPED = shutil.ignore_patterns(".venv", ".git", "node_modules", "__pycache__", "*.sqlite3", "local")


def unfixed(work: Path, source: str, checkers: list[str], venv: Path) -> dict[tuple[str, int], str]:
    """Check the copy: each plain binding with no fix, by its path (relative to `work`) and line.

    In the checkout's environment (`VIRTUAL_ENV`), as a corpus run checks it.
    """
    hinted = [f"--infer-with={checker}" for checker in checkers]
    ran = subprocess.run(
        [
            sys.executable,
            "-m",
            "constricter",
            "--format=json",
            "--unsafe-fixes",
            "--all-scopes",
            "--level=suffocate",
            "--jobs=1",
            *hinted,
            source,
        ],
        cwd=work,
        capture_output=True,
        text=True,
        check=False,
        env={**os.environ, "VIRTUAL_ENV": str(venv)},
    )
    found = {}
    for offence in json.loads(ran.stdout):
        if offence["code"] == "LVA001" and offence["fix"] is None:
            found[offence["path"], offence["line"]] = offence["message"].split("'")[1]
    return found


def revealing(work: Path, bindings: dict[tuple[str, int], str]) -> dict[tuple[str, int], tuple[str, int]]:
    """Write `reveal_type(NAME)` after each plain assignment among `bindings`; say where each landed."""
    placed = {}
    by_path: dict[str, dict[int, str]] = {}
    for (path, line), name in bindings.items():
        by_path.setdefault(path, {})[line] = name
    for path, lines in by_path.items():
        source = (work / path).read_text(encoding="utf-8")
        text = source.splitlines()
        inserts = []
        for node in ast.walk(ast.parse(source)):
            if not isinstance(node, ast.Assign) or len(node.targets) != 1:
                continue
            target = node.targets[0]
            if isinstance(target, ast.Name) and lines.get(node.lineno) == target.id:
                inserts.append((node.end_lineno or node.lineno, node.col_offset, node.lineno, target.id))
        for added, (end, indent, line, name) in enumerate(sorted(inserts)):
            text.insert(end + added, f"{' ' * indent}reveal_type({name})")
            placed[path, end + added + 1] = (name, line)
        (work / path).write_text("\n".join(text) + "\n", encoding="utf-8")
    return placed


def revealed(python: Path, work: Path, source: str, config: Path) -> tuple[dict[tuple[str, int], str], float]:
    """Run mypy over the copy with `config`: each `reveal_type`'s type by path and line, and the seconds."""
    start = time.perf_counter()
    ran = subprocess.run(
        [
            str(python),
            "-m",
            "mypy",
            "--no-incremental",
            "--check-untyped-defs",
            "--config-file",
            config.name,
            source,
        ],
        cwd=work,
        capture_output=True,
        text=True,
        check=False,
    )
    seconds = time.perf_counter() - start
    (work / f"mypy-{config.stem}.txt").write_text(ran.stdout + ran.stderr, encoding="utf-8")
    found = {}
    for line in ran.stdout.splitlines():
        if match := REVEALED.match(line):
            found[match["path"], int(match["line"])] = match["type"]
    return found, seconds


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("checkout", type=Path)
    parser.add_argument("source")
    parser.add_argument("config")
    parser.add_argument("work", type=Path)
    parser.add_argument("--checker", action="append", default=[])
    given = parser.parse_args()
    python = (given.checkout / ".venv" / "bin" / "python").absolute()
    out: Path = given.work
    shutil.rmtree(out, ignore_errors=True)
    shutil.copytree(given.checkout, out, ignore=SKIPPED)
    configured = out / given.config
    bare = out / f"noplugins{configured.suffix}"
    kept = [line for line in configured.read_text(encoding="utf-8").splitlines() if not PLUGINS.match(line)]
    bare.write_text("\n".join(kept) + "\n", encoding="utf-8")
    bindings = unfixed(out, given.source, given.checker, python.parent.parent)
    placed = revealing(out, bindings)
    asked = f" after {', '.join(given.checker)}'s hints" if given.checker else ""
    print(f"{len(bindings)} bindings with no fix{asked}, {len(placed)} of them a plain assignment")
    typed: dict[str, dict[tuple[str, int], str]] = {}
    for reading, config in (("plugins", configured), ("no plugins", bare)):
        got, seconds = revealed(python, out, given.source, config)
        typed[reading] = {key: kind for key, kind in got.items() if key in placed and "Any" not in kind}
        print(f"-- {reading}: {len(got)} revealed, {len(typed[reading])} with no `Any`, {seconds:.0f}s")
    short = re.compile(r"\b\w+(\.\w+)+\.")
    print("commonest with the plugins:")
    for kind, count in Counter(short.sub("", kind) for kind in typed["plugins"].values()).most_common(15):
        print(f"  {count:5}  {kind}")
    only = {key: kind for key, kind in typed["plugins"].items() if key not in typed["no plugins"]}
    lost = {key: kind for key, kind in typed["no plugins"].items() if key not in typed["plugins"]}
    print(f"only with the plugins: {len(only)}; only without: {len(lost)}")
    for kind, count in Counter(short.sub("", kind) for kind in only.values()).most_common(15):
        print(f"  {count:5}  {kind}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
