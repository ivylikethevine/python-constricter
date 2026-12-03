"""Show what each surviving mutant of a mutation run changes, and sort the changes by kind.

  python3 scripts/scratch/mutants.py [--list FILE] [--read FILE] [--tree DIR] [--out DIR]

Reads a run's list (`docs/runs/mutation-*.txt`, the latest by default: a mutant's name and how it
ended a line) and the kept tree's `mutants/` folder, which `scripts/scratch/mutation.py NAME --keep`
makes (`local/mutation/tree`): each mutant there is a copy of its function, found by the line spans
mutmut writes beside the file. Seconds, one process, no test run.

For each survivor it compares the mutant's tokens with the original's and names the change's kind
(`string`, `number`, `none` for a value replaced by `None`, `dropped` for an argument left out,
`operator`, `other`), the call it's inside, which argument of it (`0`, `key=`) and the line of
`constricter/` it's on. A survivor is settled where a rule covers it (`settled`: a `cast`'s type,
`zip`'s `strict`, a `case _: pass`, an encoding, a help text's wording, a function run only as its
module is imported) or where the list's `-read.txt` beside it (`--read`) gives its verdict, a
mutant's name, `: ` and the verdict a line.

It writes, under `local/mutation/triage/`: `<module>.diff`, each survivor still to read with its
change after a header line; `survivors.tsv`, every survivor a row, with what settled it; `open.txt`,
the names still to read. It prints the counts settled by each rule and each verdict, those left by
kind, call and module, and the functions whose every mutant survived, marked `import` where the
module's top level reaches them (through a decorator, a default or a constant's value): mutmut
forks each test run from a process that imported the package unmutated, so no test can kill those.
"""

import argparse
import ast
import collections
import dataclasses
import difflib
import io
import itertools
import json
import keyword
import sys
import textwrap
import tokenize
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TREE = ROOT / "local" / "mutation" / "tree"
OUT = ROOT / "local" / "mutation" / "triage"
PACKAGE = "constricter"
SURVIVED = "survived"
SKIPPED = (
    tokenize.NL,
    tokenize.NEWLINE,
    tokenize.INDENT,
    tokenize.DEDENT,
    tokenize.COMMENT,
    tokenize.ENDMARKER,
)


@dataclasses.dataclass(frozen=True)
class Change:
    """A surviving mutant: where it is, and what it changes."""

    name: str
    module: str
    function: str
    line: int
    kind: str
    argument: str
    call: str
    tokens: str  # those taken out, ` -> `, those put in
    diff: tuple[str, ...]

    @property
    def number(self) -> int:
        return int(self.name.rpartition("_")[2])


@dataclasses.dataclass
class Module:
    """A module's mutants, as mutmut wrote them, beside its own source."""

    name: str
    path: Path
    lines: list[str]
    spans: dict[str, tuple[int, int]]
    defined: dict[str, int]  # `f` or `Class.method` to the line of its `def`
    totals: collections.Counter[str]  # mutants by function key


def survivors(listed: Path) -> list[str]:
    """Read the names of the mutants that survived."""
    names: list[str] = []
    for line in listed.read_text(encoding="utf-8").splitlines():
        name, _, ended = line.strip().partition(": ")
        if ended == SURVIVED:
            names.append(name)
    return names


def split(name: str) -> tuple[str, str, str]:
    """Split a mutant's name into its module, its function's key and the function as written."""
    module, _, key = name.rpartition(".")
    function_key: str = key.rpartition("__mutmut_")[0]
    parts: list[str] = function_key.split("ǁ")
    function: str = ".".join(parts[1:]) if len(parts) > 1 else function_key.removeprefix("x_")
    return module, function_key, function


def source_of(module: str, under: Path) -> Path:
    plain: Path = under.joinpath(*module.split(".")).with_suffix(".py")
    return plain if plain.exists() else under.joinpath(*module.split("."), "__init__.py")


def definitions(tree: ast.Module) -> dict[str, int]:
    """Map each function, and each class's method, to the line of its `def`."""
    found: dict[str, int] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            found[node.name] = node.lineno
        elif isinstance(node, ast.ClassDef):
            for member in node.body:
                if isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    found[f"{node.name}.{member.name}"] = member.lineno
    return found


def load(module: str, tree: Path) -> Module:
    path: Path = source_of(module, tree / "mutants")
    spans: dict[str, list[int]] = json.loads(Path(f"{path}.spans").read_text(encoding="utf-8"))["spans"]
    meta: dict[str, object] = json.loads(Path(f"{path}.meta").read_text(encoding="utf-8"))["exit_code_by_key"]
    own: Path = source_of(module, ROOT)
    return Module(
        name=module,
        path=own,
        lines=path.read_text(encoding="utf-8").splitlines(),
        spans={key: (span[0], span[1]) for key, span in spans.items()},
        defined=definitions(ast.parse(own.read_text(encoding="utf-8"))),
        totals=collections.Counter(split(key)[1] for key in meta),
    )


def tokens(source: str) -> list[tokenize.TokenInfo]:
    read = tokenize.generate_tokens(io.StringIO(source).readline)
    return [token for token in read if token.type not in SKIPPED]


def kind_of(old: list[tokenize.TokenInfo], new: list[tokenize.TokenInfo]) -> str:
    """Name a change by the tokens it takes out and puts in."""
    if not new:
        return "dropped"
    if [token.string for token in new] == ["None"]:
        return "none"
    both: list[tokenize.TokenInfo] = old + new
    if old and all(tokenize.tok_name[token.type] in ("STRING", "FSTRING_MIDDLE") for token in both):
        return "string"
    if old and all(token.type == tokenize.NUMBER for token in both):
        return "number"
    if all(token.type == tokenize.OP or keyword.iskeyword(token.string) for token in both):
        return "operator"
    return "other"


def _holds(node: ast.expr | ast.keyword, at: tuple[int, int]) -> bool:
    end: tuple[int, int] = (node.end_lineno or node.lineno, node.end_col_offset or 0)
    return (node.lineno, node.col_offset) <= at < end


def inside(function: ast.AST, at: tuple[int, int]) -> tuple[str, str]:
    """Name the innermost call whose arguments hold a position, and which argument does.

    Returns:
      The call's function as written and the argument, its place (`0`) or its keyword (`key=`);
      two empty strings outside any call.

    """
    best: tuple[int, ast.Call] | None = None
    for node in ast.walk(function):
        if not isinstance(node, ast.Call) or node.end_lineno is None or node.end_col_offset is None:
            continue
        after: tuple[int, int] = (node.func.end_lineno or node.lineno, node.func.end_col_offset or 0)
        if after <= at < (node.end_lineno, node.end_col_offset):
            size: int = (node.end_lineno - node.lineno) * 1000 + node.end_col_offset - node.col_offset
            if best is None or size < best[0]:
                best = (size, node)
    if best is None:
        return "", ""
    call: ast.Call = best[1]
    argument: str = ""
    for place, positional in enumerate(call.args):
        if _holds(positional, at):
            argument = str(place)
    for named in call.keywords:
        if _holds(named, at):
            argument = f"{named.arg or '**'}="
    return ast.unparse(call.func), argument


def change(name: str, module: Module) -> Change:
    """Compare a mutant with its function."""
    _, function_key, function = split(name)
    key: str = name.rpartition(".")[2]
    original_key: str = f"{function_key}__mutmut_orig"

    def text(of: str) -> str:
        start, end = module.spans[of]
        whole: str = "\n".join(module.lines[start:end]).replace(of, "f", 1)
        return textwrap.dedent(whole).strip("\n") + "\n"  # a method's is indented

    original, mutant = text(original_key), text(key)
    old, new = tokens(original), tokens(mutant)
    matcher = difflib.SequenceMatcher(
        a=[token.string for token in old], b=[token.string for token in new], autojunk=False
    )
    out: list[tokenize.TokenInfo] = []
    put: list[tokenize.TokenInfo] = []
    first: int | None = None
    for tag, i1, i2, j1, j2 in matcher.get_opcodes():
        if tag != "equal":
            first = i1 if first is None else first
            out += old[i1:i2]
            put += new[j1:j2]
    at: tokenize.TokenInfo = old[min(first or 0, len(old) - 1)]
    call, argument = inside(ast.parse(original), at.start)
    if call and not argument and not put:  # an argument left out with the comma before it
        named: list[str] = [
            token.string for token, after in itertools.pairwise(out) if after.string == "=" and token.type == tokenize.NAME
        ]  # fmt: skip
        argument = f"{named[0]}=" if named else ""
    diff: list[str] = [
        line
        for line in difflib.unified_diff(original.splitlines(), mutant.splitlines(), n=0, lineterm="")
        if not line.startswith(("---", "+++", "@@"))
    ]
    def_row: int = next(
        row for row, line in enumerate(original.splitlines(), 1) if line.startswith(("def ", "async def "))
    )
    return Change(
        name=name,
        module=module.name,
        function=function,
        line=module.defined.get(function, 0) + at.start[0] - def_row,
        kind=kind_of(out, put),
        argument=argument,
        call=call,
        tokens=" ".join(token.string for token in out) + " -> " + " ".join(token.string for token in put),
        diff=tuple(diff),
    )


class Reach:
    """The functions a module's import runs: those its top level calls, and those they call."""

    def __init__(self, modules: list[str]) -> None:
        self.trees: dict[str, ast.Module] = {
            module: ast.parse(source_of(module, ROOT).read_text(encoding="utf-8")) for module in modules
        }
        self.reached: set[tuple[str, str]] = set()
        for module, tree in self.trees.items():
            for node in tree.body:
                self._top(module, node)

    def _names(self, module: str) -> dict[str, tuple[str, str]]:
        """Map a module's names to the function each is: its own, or one imported from the package."""
        tree: ast.Module = self.trees[module]
        names: dict[str, tuple[str, str]] = {}
        for node in tree.body:
            if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith(PACKAGE):
                for alias in node.names:
                    names[alias.asname or alias.name] = (node.module, alias.name)
            elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                names[node.name] = (module, node.name)
        return names

    def _called(self, module: str, node: ast.AST, *, now: bool = False) -> None:
        """Take the functions `node` calls: with `now`, not those a `lambda` it holds would."""
        names: dict[str, tuple[str, str]] = self._names(module)
        waiting: list[ast.AST] = [node]
        while waiting:
            inner: ast.AST = waiting.pop()
            waiting += [
                child for child in ast.iter_child_nodes(inner) if not (now and isinstance(child, ast.Lambda))
            ]
            if not isinstance(inner, ast.Call):
                continue
            target: tuple[str, str] | None = None
            if isinstance(inner.func, ast.Name):
                target = names.get(inner.func.id)
            elif isinstance(inner.func, ast.Attribute) and isinstance(inner.func.value, ast.Name):
                base: tuple[str, str] | None = names.get(inner.func.value.id)
                if base and f"{base[0]}.{base[1]}" in self.trees:  # a module imported from the package
                    target = (f"{base[0]}.{base[1]}", inner.func.attr)
                elif base:  # a class's method, called on the class
                    target = (base[0], f"{base[1]}.{inner.func.attr}")
            if target and target not in self.reached and target[0] in self.trees:
                self.reached.add(target)
                self._body(*target)

    def _body(self, module: str, function: str) -> None:
        """Follow a reached function's own calls; a class called is its `__init__` and `__post_init__`."""
        for node in self.trees[module].body:
            if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name == function:
                self._called(module, node)
            elif isinstance(node, ast.ClassDef) and node.name == function.partition(".")[0]:
                wanted: tuple[str, ...] = (
                    (function.partition(".")[2],) if "." in function else ("__init__", "__post_init__")
                )
                for member in node.body:
                    if isinstance(member, (ast.FunctionDef, ast.AsyncFunctionDef)) and member.name in wanted:
                        self.reached.add((module, f"{node.name}.{member.name}"))
                        self._called(module, member)

    def _top(self, module: str, node: ast.stmt) -> None:
        """Take what a top-level statement runs as it's imported: not a function's body."""
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            for part in [*node.decorator_list, *node.args.defaults, *node.args.kw_defaults]:
                if part is not None:
                    self._called(module, part, now=True)
        elif isinstance(node, ast.ClassDef):
            for part in [*node.decorator_list, *node.bases, *node.keywords]:
                self._called(module, part, now=True)
            for member in node.body:
                self._top(module, member)
        else:
            self._called(module, node, now=True)


# The changes no test can tell from the original, by the call and the argument they're in.
SETTLED: dict[tuple[str, str], str] = {
    ("cast", "0"): "cast",  # a `cast`'s type, which nothing reads at run time
    ("zip", "strict="): "strict",  # raises only on lengths the caller rules out
}
CODECS: frozenset[str] = frozenset({"utf-8", "utf-8-sig", "ascii", "latin-1"})
ENCODED: tuple[str, ...] = (
    "read_text",
    "write_text",
    "open",
)  # the calls whose `encoding` is the locale's by default
IMPORT = "import"  # a function run only as its module is imported, before mutmut forks a test run
# The text a person reads, which the tests don't hold word for word: not equivalent, a decision.
WORDING: frozenset[tuple[str, str]] = frozenset({
    ("parser.add_argument", "help="),
    ("parser.add_argument", "metavar="),
    ("parser.add_option", "help="),
    ("parser.add_option", "metavar="),
    ("argparse.ArgumentParser", "description="),
    ("argparse.ArgumentParser", "epilog="),
    ("Inference", "1"),
})  # fmt: skip


def settled(each: Change, *, at_import: bool) -> str:
    """Name the rule that settles a survivor, or nothing: it's still to read."""
    if at_import:
        return IMPORT
    taken, _, put = each.tokens.partition(" -> ")
    if taken == "case _ : pass" and not put:
        return "default"  # a `match`'s last case that does nothing, left out
    if each.kind == "string" and taken.lower() == put.lower() and taken.strip("'\"").lower() in CODECS:
        return "encoding"  # a codec's name in other case
    opened: bool = each.call.rpartition(".")[2] in ENCODED and each.argument == "encoding="
    if opened and each.kind in ("none", "dropped"):
        return "encoding"  # the locale's, UTF-8 wherever the tests run
    place: tuple[str, str] = (each.call, each.argument)
    # A positional argument left out moves those after it: not the wording alone.
    if place in WORDING and each.kind in (
        "string",
        "none",
        *(() if each.argument.isdigit() else ("dropped",)),
    ):
        return "wording"
    return SETTLED.get(place, "")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--list", dest="listed", type=Path)
    parser.add_argument("--read", type=Path)
    parser.add_argument("--tree", type=Path, default=TREE)
    parser.add_argument("--out", type=Path, default=OUT)
    args = parser.parse_args()
    lists: list[Path] = [
        path for path in (ROOT / "docs" / "runs").glob("mutation-*.txt") if not path.stem.endswith("-read")
    ]
    listed: Path = args.listed or max(lists)
    names: list[str] = survivors(listed)
    if not (args.tree / "mutants").is_dir():
        print(f"no {args.tree / 'mutants'}: make it with `scripts/scratch/mutation.py NAME --keep`")
        return 1
    modules: dict[str, Module] = {}
    changes: list[Change] = []
    for name in names:
        module: str = split(name)[0]
        if module not in modules:
            modules[module] = load(module, args.tree)
        changes.append(change(name, modules[module]))
    reach = Reach(sorted(modules))
    survived: collections.Counter[tuple[str, str]] = collections.Counter(
        (c.module, c.function) for c in changes
    )
    keys: dict[tuple[str, str], str] = {(split(c.name)[0], c.function): split(c.name)[1] for c in changes}
    whole: set[tuple[str, str]] = {
        function
        for function, count in survived.items()
        if count == modules[function[0]].totals[keys[function]]
    }

    args.out.mkdir(parents=True, exist_ok=True)
    rows: list[str] = ["name\tfile\tline\tfunction\tkind\targument\tcall\tall survived\tsettled\ttokens"]
    by_module: dict[str, list[Change]] = collections.defaultdict(list)
    for each in changes:
        by_module[each.module].append(each)
    rules: collections.Counter[str] = collections.Counter()
    read: collections.Counter[str] = collections.Counter()
    recorded: Path = args.read or listed.with_name(f"{listed.stem}-read.txt")
    verdicts: dict[str, str] = {}
    if recorded.exists():
        for line in recorded.read_text(encoding="utf-8").splitlines():
            name, _, verdict = line.strip().partition(": ")
            if verdict and not name.startswith("#"):
                verdicts[name] = verdict
    left: list[Change] = []
    for stale in args.out.glob("*.diff"):
        stale.unlink()
    for module, its in sorted(by_module.items()):
        path: str = modules[module].path.relative_to(ROOT).as_posix()
        text: list[str] = []
        for each in sorted(its, key=lambda c: (c.line, c.function, c.number)):
            function: tuple[str, str] = (module, each.function)
            rule: str = settled(each, at_import=function in whole and function in reach.reached)
            where: str = f"{each.call}({each.argument})" if each.call else ""
            context: str = " ".join(part for part in (each.kind, where, "all" * (function in whole)) if part)
            if rule:
                rules[rule] += 1
            elif verdict := verdicts.get(each.name, ""):
                rule = verdict
                read[verdict.partition(":")[0].split()[0]] += 1
            else:
                left.append(each)
                text += [f"## {each.name}  {path}:{each.line} {each.function}  [{context}]", *each.diff, ""]
            rows.append(
                "\t".join([
                    each.name, path, str(each.line), each.function, each.kind, each.argument, each.call,
                    "all" if function in whole else "", rule, each.tokens.replace("\t", " ").replace("\n", " "),
                ])
            )  # fmt: skip
        if text:
            (args.out / f"{module}.diff").write_text("\n".join(text), encoding="utf-8")
    (args.out / "survivors.tsv").write_text("\n".join(rows) + "\n", encoding="utf-8")
    (args.out / "open.txt").write_text("".join(f"{each.name}\n" for each in left), encoding="utf-8")

    print(f"{len(changes)} survivors of {listed.name} in {len(by_module)} modules, written to {args.out}")
    print(f"\nsettled by a rule, {sum(rules.values())}:")
    for rule, count in rules.most_common():
        print(f"{count:6}  {rule}")
    print(f"\nrecorded in {recorded.name}, {sum(read.values())}:")
    for verdict, count in read.most_common():
        print(f"{count:6}  {verdict}")
    print(f"\nleft to read, {len(left)}:")
    for title, counted in (
        ("kind", collections.Counter(c.kind for c in left)),
        ("call and argument", collections.Counter(f"{c.call}({c.argument})" for c in left if c.call)),
        ("module", collections.Counter(c.module for c in left)),
    ):
        print(f"\nby {title}:")
        for label, count in counted.most_common(150 if title == "module" else 40):
            print(f"{count:6}  {label}")
    print("\nfunctions whose every mutant survived:")
    for function in sorted(whole, key=lambda f: (-survived[f], f)):
        mark: str = "import" if function in reach.reached else ""
        print(f"{survived[function]:6}  {mark:6}  {function[0]}.{function[1]}")
    partly: collections.Counter[tuple[str, str]] = collections.Counter({
        function: count for function, count in survived.items() if function in reach.reached and function not in whole
    })  # fmt: skip
    print("\nreached at import, some mutants killed:")
    for function, count in partly.most_common():
        print(f"{count:6}  of {modules[function[0]].totals[keys[function]]:4}  {function[0]}.{function[1]}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
