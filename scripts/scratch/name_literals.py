"""Name the string literals LVA017 reports in some files: each as a constant, written once.

  local/.venv/bin/python -m scripts.scratch.name_literals NAMES [--write] [PATH ...]

NAMES is a Python literal, a dict of each file's names by its path from the checkout's root:
`{"constricter/noqa.py": {"codes": "_CODES", "": "_Text"}}`. A file's dict maps a literal's text to
the constant to write for it; a literal with none takes the module's own constant of that value,
where it has one. Without `--write` it only says what it would do: the literals with no name, the
constants reused and those new. PATHs keep it to those files.

A literal becomes its constant's name, the constant added after the module's imports as
`NAME: Final = "text"` where the module has none of that name (one of another value, or the name
bound otherwise, stops the file). In a `case` pattern a bare name would capture, so the literal
there becomes a member of an enum the file gets before its first function or class
(`class _Text(StrEnum)`, or the name the file's `""` entry gives), each member a constant's:
`TUPLE = _TUPLE`, the member named as the constant less its underscores, or as the second of a
pair (`"var": ("VAR", "VAR_ATOM")`). A name with a dot in it (`_Help.PATHS`) is written as it is,
and what it names is yours to define; one after a module and a colon
(`"constricter.source.words:Word.TUPLE"`) is that module's, imported. A key `"case tuple"` names
the literal `"tuple"` where a pattern matches it, apart from where it's a value. `Final` and
`StrEnum` are imported where they aren't.

Run `ruff check --select I --fix` and `ruff format` over the files after, then the tests.
"""

import argparse
import ast
import sys
from pathlib import Path

from constricter.rules import literals

ROOT = Path(__file__).resolve().parents[2]
ENUM = ""  # a file's key for its enum's name
CASE = "case "  # before a literal's text: its name where a pattern matches it
DEFAULT_ENUM = "_Text"
ENUM_SAYS = '"""The strings this module\'s `case`s match: a pattern reads a bare name as a capture."""'


def offsets(source: bytes) -> list[int]:
    """Give the byte each line starts at."""
    starts = [0]
    for line in source.splitlines(keepends=True):
        starts.append(starts[-1] + len(line))
    return starts


def constants(tree: ast.Module) -> dict[str, tuple[str, int]]:
    """Map each top-level string constant's name to its value and the line its statement ends on."""
    found: dict[str, tuple[str, int]] = {}
    for stmt in tree.body:
        value = getattr(stmt, "value", None)
        target = None
        if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1:
            target = stmt.targets[0]
        elif isinstance(stmt, ast.AnnAssign):
            target = stmt.target
        if isinstance(target, ast.Name) and isinstance(value, ast.Constant) and isinstance(value.value, str):
            found[target.id] = (value.value, stmt.end_lineno or stmt.lineno)
    return found


def bound(tree: ast.Module) -> set[str]:
    """Name everything the module binds or reads, anywhere: a new constant takes none of them."""
    names: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            names.add(node.name)
        elif isinstance(node, ast.alias):
            names.add((node.asname or node.name).partition(".")[0])
        elif isinstance(node, ast.arg):
            names.add(node.arg)
    return names


def imports(tree: ast.Module, module: str, name: str) -> bool:
    return any(
        isinstance(stmt, ast.ImportFrom) and stmt.module == module and any(a.name == name for a in stmt.names)
        for stmt in tree.body
    )


def after_imports(tree: ast.Module) -> int:
    """Find the line the module's leading imports end on (its docstring's, with none)."""
    last = 0
    for place, stmt in enumerate(tree.body):
        docstring = place == 0 and isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Constant)
        guarded = isinstance(stmt, ast.If) and "TYPE_CHECKING" in ast.unparse(stmt.test)
        if not (docstring or guarded or isinstance(stmt, (ast.Import, ast.ImportFrom, ast.Try))):
            break
        last = stmt.end_lineno or stmt.lineno
    return last


def first_statement(tree: ast.Module, lines: list[str]) -> int:
    """Find the line of the first statement past the leading imports, its comments' first."""
    past = after_imports(tree)
    for stmt in tree.body:
        start = min([stmt.lineno, *(each.lineno for each in getattr(stmt, "decorator_list", []))])
        if start > past:
            while start > 1 and lines[start - 2].lstrip().startswith("#"):
                start -= 1
            return start
    return len(lines) + 1


def before_definition(tree: ast.Module, lines: list[str], past: int) -> int:
    """Find the line before which an enum goes: above the first function or class starting after `past`."""
    for stmt in tree.body:
        if isinstance(stmt, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            start = min([stmt.lineno, *(each.lineno for each in stmt.decorator_list)])
            while start > 1 and lines[start - 2].lstrip().startswith("#"):
                start -= 1
            if start > past:
                return start
    return len(lines) + 1


def renamed(path: Path, names: dict[str, str | tuple[str, str]]) -> tuple[str | None, list[str]]:
    """Rewrite one file's source; give it (or `None` where it can't be) and what to say of it."""
    source = path.read_bytes()
    text = source.decode("utf-8")
    lines = text.splitlines()
    tree = ast.parse(text)
    reported = {(o.line, o.col) for o in literals.unnamed(tree)}
    patterns: set[int] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.MatchValue):
            patterns.add(id(node.value))
        elif isinstance(node, ast.MatchMapping):
            patterns.update(id(key) for key in node.keys)
    own = constants(tree)
    by_value: dict[str, str] = {}
    for name, (value, _) in own.items():
        by_value.setdefault(value, name)
    taken = bound(tree)
    said: list[str] = []
    missing: set[str] = set()
    new: dict[str, str] = {}  # a new constant's name, and its literal as first written
    values: dict[str, str] = {}  # and its value
    members: dict[str, str] = {}  # an enum member's name, and its constant
    outside: dict[str, set[str]] = {}  # another module, and what to import from it
    enum = str(names.get(ENUM, DEFAULT_ENUM))
    starts = offsets(source)
    edits: list[tuple[int, int, str]] = []
    for node in ast.walk(tree):
        if not (isinstance(node, ast.Constant) and (node.lineno, node.col_offset) in reported):
            continue
        value = str(node.value)
        named = names.get(f"{CASE}{value}") if id(node) in patterns else None
        named = named or names.get(value, by_value.get(value))
        if named is None:
            missing.add(value)
            continue
        name, member = named if isinstance(named, tuple) else (named, named.strip("_"))
        begin = starts[node.lineno - 1] + node.col_offset
        end = starts[(node.end_lineno or node.lineno) - 1] + (node.end_col_offset or 0)
        if ":" in name:  # another module's: `module:NAME`, or `module:Enum.MEMBER`
            module, _, written = name.partition(":")
            head = written.partition(".")[0]
            if head in taken and not imports(tree, module, head):
                return None, [f"{head}, for {value!r}, is bound there already"]
            outside.setdefault(module, set()).add(head)
            edits.append((begin, end, written))
            continue
        if "." in name:
            edits.append((begin, end, name))
            continue
        if name in own:
            if own[name][0] != value:
                return None, [f"{name} is {own[name][0]!r} there, not {value!r}"]
            if value not in names:
                said.append(f"reused {name} for {value!r}")
        elif name in taken:
            return None, [f"{name}, for {value!r}, is bound there already"]
        elif values.setdefault(name, value) != value:
            return None, [f"{name} would be both {values[name]!r} and {value!r}"]
        else:
            new.setdefault(name, source[begin:end].decode())
        if id(node) in patterns:
            if members.setdefault(member, name) != name:
                return None, [f"{enum}.{member} would be both {members[member]} and {name}"]
            edits.append((begin, end, f"{enum}.{member}"))
        else:
            edits.append((begin, end, name))
    if missing:
        return None, [f"no name for {value!r}" for value in sorted(missing)]
    if members and (enum in taken or any(member == constant for member, constant in members.items())):
        return None, [f"{enum} is bound there already, or a member is named as its constant: {members}"]
    for begin, end, name in sorted(edits, reverse=True):
        source = source[:begin] + name.encode() + source[end:]
    rewritten = source.decode("utf-8").splitlines()
    # The lines to add, each before a line of the original: later lines first, so the numbers hold.
    added: list[tuple[int, list[str]]] = []
    if members:
        past = max([0, *(own[constant][1] for constant in members.values() if constant in own)])
        block = [f"class {enum}(StrEnum):", f"    {ENUM_SAYS}", ""]
        block += [f"    {member} = {constant}" for member, constant in sorted(members.items())]
        added.append((before_definition(tree, lines, past), [*block, "", ""]))
    if new:  # above the module's first statement past its imports, joining its constants
        added.append(
            (first_statement(tree, lines), [f"{name}: Final = {written}" for name, written in new.items()])
        )
    top: list[str] = []
    if new and not imports(tree, "typing", "Final"):
        top.append("from typing import Final")
    if members and not imports(tree, "enum", "StrEnum"):
        top.append("from enum import StrEnum")
    for module, heads in sorted(outside.items()):
        wanted = [head for head in sorted(heads) if not imports(tree, module, head)]
        top += [f"from {module} import {', '.join(wanted)}"] * bool(wanted)
    if top:
        added.append((after_imports(tree) + 1, top))
    for line, block in sorted(added, key=lambda each: each[0], reverse=True):
        rewritten[line - 1 : line - 1] = block
    said += [f"new {name} = {written}" for name, written in new.items()]
    said += [f"{enum}.{member} = {constant}" for member, constant in sorted(members.items())]
    said.append(f"{len(edits)} literals named")
    return "\n".join(rewritten) + "\n", said


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("names", type=Path)
    parser.add_argument("paths", nargs="*")
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    every: dict[str, dict[str, str | tuple[str, str]]] = ast.literal_eval(
        args.names.read_text(encoding="utf-8")
    )
    failed = 0
    for name in args.paths or sorted(every):
        path = ROOT / name
        text, said = renamed(path, every.get(name, {}))
        print(f"=== {name}" + ("" if text is not None else ": NOT DONE"))
        for line in said:
            print(f"  {line}")
        failed += text is None
        if text is not None and args.write:
            path.write_text(text, encoding="utf-8", newline="\n")
    return int(bool(failed))


if __name__ == "__main__":
    sys.exit(main())
