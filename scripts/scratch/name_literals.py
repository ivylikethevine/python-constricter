"""Name the string literals LVA017 reports, from a table of names: each module's own constants.

  local/.venv/bin/python -m scripts.scratch.name_literals REPORT NAMES [--dry-run]

REPORT is constricter's listing with LVA017 selected (`path:line:column: ... LVA017 string literal
'TEXT' is written ...`). NAMES is a tab-separated table, a row a rule: `GLOB  TEXT  NAME  [MODULE]`.
GLOB matches a reported file's path (`fnmatch`); TEXT is the literal as Python writes it (`repr`),
or `*` for any literal of the identifier-like kind (no space, 40 characters at most); NAME is the
name, or `auto` to derive one (`--cpus` `_CPUS_OPTION`, `*.py` `_PY_GLOB`, `.fixes.jsonl`
`_FIXES_JSONL_SUFFIX`, `infer-ty` `_INFER_TY`); MODULE, where given, is where NAME is imported
from. The first rule that matches a literal names it; a file's own rules come before `*` ones.

Each literal at a reported place becomes its name. A name is declared once as `NAME: Final = TEXT`
after the file's imports, or imported from MODULE; where the module already declares a constant of
that value, that one is used instead. Left, and counted: a literal in a `case` pattern (a name there
captures), a part of an implicitly joined string, the first argument of `cast`, `TypeVar`,
`NewType`, `NamedTuple` or `TypedDict`, and one whose name the file binds to anything else (an
`auto` name then takes `_2`, `_3`, ...). With `--dry-run` nothing is written. Then
`ruff check --fix --select I` sorts the imports. Prints each file's counts.
"""

import ast
import fnmatch
import io
import re
import sys
import tokenize
from collections import defaultdict
from pathlib import Path

_FOUND = re.compile(r"^(?P<path>[^:]+):(?P<line>\d+):(?P<column>\d+): .*LVA017 string literal")
_IDENTIFIER = re.compile(r"^[\w.*/%:+=@,-]{1,40}$")
_KEPT_CALLS = frozenset(
    {"cast", "TypeVar", "ParamSpec", "TypeVarTuple", "NewType", "NamedTuple", "TypedDict"}
)
_SKIPPED = (tokenize.NL, tokenize.COMMENT, tokenize.NEWLINE, tokenize.INDENT, tokenize.DEDENT)
Rule = tuple[str, str, str, str]  # glob, text (or `*`), name (or `auto`), module


def report(path: Path) -> dict[str, list[tuple[int, int]]]:
    found: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for line in path.read_text(encoding="utf-8").splitlines():
        if match := _FOUND.match(line):
            found[match["path"]].append((int(match["line"]), int(match["column"])))
    return found


def rules(path: Path) -> list[Rule]:
    found: list[Rule] = []
    for row in path.read_text(encoding="utf-8").splitlines():
        if not row.strip() or row.startswith("#"):
            continue
        parts = row.split("\t")
        text = "*" if parts[1] == "*" else ast.literal_eval(parts[1])
        found.append((parts[0], text, parts[2], parts[3] if len(parts) > 3 else ""))
    # A file's own rules first, then a glob's, then `*`'s.
    return sorted(
        found, key=lambda rule: (rule[0] == "*", "*" in rule[0] or "?" in rule[0] or "[" in rule[0])
    )


def derive(text: str) -> str | None:
    """Name an identifier-like literal; `None` for one that isn't."""
    if not _IDENTIFIER.match(text):
        return None
    suffix = ""
    core = text
    if core.startswith("--"):
        core, suffix = core[2:], "_OPTION"
    elif core.startswith("*"):
        suffix = "_GLOB"
    elif core.startswith("."):
        suffix = "_SUFFIX"
    core = re.sub(r"[^A-Za-z0-9]+", "_", core).strip("_").upper()
    if not core:
        return None
    if core[0].isdigit():
        core = f"V{core}"
    return f"_{core}{suffix}"


class _Module:
    """What a module binds, and where its literals are that no name may take."""

    def __init__(self, source: str) -> None:
        self.tree = ast.parse(source)
        self.bound: set[str] = set()
        self.constants: dict[str, str] = {}  # a module-level constant's value to its name
        self.kept: set[tuple[int, int]] = set()  # (line, column from 1) of the literals to leave
        self.imported: dict[str, set[str]] = {}  # each module imported from, its names
        for node in self.tree.body:
            value = node.value if isinstance(node, (ast.Assign, ast.AnnAssign)) else None
            target = (
                node.target
                if isinstance(node, ast.AnnAssign)
                else (node.targets[0] if isinstance(node, ast.Assign) and len(node.targets) == 1 else None)
            )
            if (
                isinstance(target, ast.Name)
                and isinstance(value, ast.Constant)
                and isinstance(value.value, str)
            ):
                self.constants.setdefault(value.value, target.id)
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Store):
                self.bound.add(node.id)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                self.bound.add(node.name)
            elif isinstance(node, ast.arg):
                self.bound.add(node.arg)
            elif isinstance(node, (ast.Import, ast.ImportFrom)):
                self.bound.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
                if isinstance(node, ast.ImportFrom) and node.module:
                    self.imported.setdefault(node.module, set()).update(
                        alias.name for alias in node.names if alias.asname is None
                    )
            elif isinstance(node, ast.match_case):
                self.kept.update(_constants(node.pattern))
            elif isinstance(node, ast.Call) and node.args:
                called = (
                    node.func.id
                    if isinstance(node.func, ast.Name)
                    else node.func.attr
                    if isinstance(node.func, ast.Attribute)
                    else ""
                )
                if called in _KEPT_CALLS:
                    self.kept.update(_constants(node.args[0]))
            elif isinstance(node, ast.MatchAs | ast.MatchStar) and node.name:
                self.bound.add(node.name)


def _constants(node: ast.AST) -> set[tuple[int, int]]:
    return {(each.lineno, each.col_offset + 1) for each in ast.walk(node) if isinstance(each, ast.Constant)}


def _tokens(source: str) -> dict[tuple[int, int], tuple[int, int, str, bool]]:
    """Map each string token's start to its end, its text, and whether it's joined to another."""
    every = [
        token
        for token in tokenize.generate_tokens(io.StringIO(source).readline)
        if token.type not in _SKIPPED
    ]
    found: dict[tuple[int, int], tuple[int, int, str, bool]] = {}
    for index, token in enumerate(every):
        if token.type == tokenize.STRING:
            joined = (index + 1 < len(every) and every[index + 1].type == tokenize.STRING) or (
                index > 0 and every[index - 1].type == tokenize.STRING
            )
            found[token.start[0], token.start[1] + 1] = (token.end[0], token.end[1], token.string, joined)
    return found


def _rule(path: str, text: str, table: list[Rule]) -> tuple[str, str] | None:
    for glob, wanted, name, module in table:
        if not fnmatch.fnmatch(path, glob):
            continue
        if wanted == "*":
            derived = derive(text)
            if derived is not None:
                return derived, ""
        elif wanted == text:
            return (derive(text) if name == "auto" else name) or "", module
    return None


def rewrite(path: Path, at: list[tuple[int, int]], table: list[Rule], *, write: bool) -> tuple[int, int]:
    source = path.read_text(encoding="utf-8")
    module = _Module(source)
    strings = _tokens(source)
    lines = source.splitlines(keepends=True)
    chosen: dict[str, tuple[str, str]] = {}  # a text's name and module
    taken: dict[str, str] = {}  # a new name to its text
    left = named = 0
    for row, column in sorted(at, reverse=True):
        token = strings.get((row, column))
        if token is None or token[0] != row or token[3] or (row, column) in module.kept:
            left += 1
            continue
        text = ast.literal_eval(token[2])
        if not isinstance(text, str):
            continue
        if text not in chosen:
            found = _rule(str(path), text, table)
            if found is None or not found[0]:
                continue
            name, origin = found
            if origin and name in module.bound:
                if name not in module.imported.get(origin, set()):
                    left += 1
                    continue
                origin = ""  # imported already
                module.constants[text] = name
            elif not origin and text in module.constants:
                name = module.constants[text]
            elif name in module.bound or taken.get(name, text) != text:
                base, count = name, 2
                while name in module.bound or taken.get(name, text) != text:
                    name, count = f"{base}_{count}", count + 1
            taken[name] = text
            chosen[text] = (name, origin)
        name = chosen[text][0]
        line = lines[row - 1]
        lines[row - 1] = line[: column - 1] + name + line[token[1] :]
        named += 1
    if not named:
        return 0, left
    added: list[str] = []
    for text, (name, origin) in sorted(chosen.items(), key=lambda item: item[1][0]):
        if origin:
            added.append(f"from {origin} import {name}\n")
        elif module.constants.get(text) != name:
            added.append(f"{name}: Final = {text!r}\n")
    if any(": Final = " in each for each in added) and not re.search(
        r"^from typing import .*\bFinal\b", source, re.MULTILINE
    ):
        added.insert(0, "from typing import Final\n")
    imports = [each for each in added if each.startswith("from ")]
    constants = [each for each in added if not each.startswith("from ")]
    last = max(
        (
            node.end_lineno or node.lineno
            for node in module.tree.body
            if isinstance(node, (ast.Import, ast.ImportFrom))
        ),
        default=0,
    )
    lines[last:last] = imports + (["\n", *constants] if constants else [])
    if write:
        path.write_text("".join(lines), encoding="utf-8")
    return named, left


def main() -> int:
    found = report(Path(sys.argv[1]))
    table = rules(Path(sys.argv[2]))
    write = "--dry-run" not in sys.argv
    total = total_left = 0
    for file, at in sorted(found.items()):
        if not any(fnmatch.fnmatch(file, glob) for glob, _, _, _ in table):
            continue
        named, left = rewrite(Path(file), at, table, write=write)
        total += named
        total_left += left
        if named:
            print(f"{named:4} named  {left:3} left  {file}")
    print(f"{total} named; {total_left} left that no name may take")
    return 0


if __name__ == "__main__":
    sys.exit(main())
