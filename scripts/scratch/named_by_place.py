"""List the string literals in tests whose place says they're a name, not test data, as `name_literals` rows.

  local/.venv/bin/python -m scripts.scratch.named_by_place FILE... > names.tsv

A literal is a name where it is: the attribute `monkeypatch.setattr` or `delattr` takes (a string
target's too), the variable `monkeypatch.setenv` or `delenv` takes, an `os.environ` key or one its
`get` takes, the attribute `getattr`, `hasattr` or `setattr` takes, an `encoding=`, or a module
`importlib.util.find_spec` or `import_module` takes. Only an identifier-like one (no space): its row
names it `auto`. Prints a row a file and literal.
"""

import ast
import sys
from pathlib import Path

_ATTRIBUTE_CALLS = frozenset({"getattr", "hasattr", "setattr", "delattr"})
_PATCHES = frozenset({"setattr", "delattr"})
_ENVIRONMENT = frozenset({"setenv", "delenv"})
_MODULES = frozenset({"find_spec", "import_module"})


def _name(node: ast.expr) -> str:
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        return node.attr
    return ""


def _strings(nodes: list[ast.expr]) -> list[str]:
    return [node.value for node in nodes if isinstance(node, ast.Constant) and isinstance(node.value, str)]


def found(tree: ast.Module) -> set[str]:
    named: set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            called = _name(node.func)
            owner = _name(node.func.value) if isinstance(node.func, ast.Attribute) else ""
            if owner == "monkeypatch" and called in _PATCHES:
                named.update(_strings(node.args[:2]))
            elif owner == "monkeypatch" and called in _ENVIRONMENT:
                named.update(_strings(node.args[:1]))
            elif called in _ATTRIBUTE_CALLS and not owner:
                named.update(_strings(node.args[1:2]))
            elif called in _MODULES:
                named.update(_strings(node.args[:1]))
            elif called == "get" and owner == "environ":
                named.update(_strings(node.args[:1]))
            named.update(_strings([each.value for each in node.keywords if each.arg == "encoding"]))
        elif isinstance(node, ast.Subscript) and _name(node.value) == "environ":
            named.update(_strings([node.slice]))
    return {text for text in named if text and " " not in text and len(text) <= 40}


def main() -> int:
    for name in sys.argv[1:]:
        for text in sorted(found(ast.parse(Path(name).read_text(encoding="utf-8")))):
            print(f"{name}\t{text!r}\tauto")
    return 0


if __name__ == "__main__":
    sys.exit(main())
