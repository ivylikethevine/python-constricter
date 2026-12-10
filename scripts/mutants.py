"""Show what each surviving mutant of a mutation run changes, and sort the changes by kind.

  local/.venv/bin/python -m scripts.mutants [--list FILE] [--read FILE] [--tree DIR] [--out DIR]

Reads a run's list (`docs/runs/mutation-*.txt`, the latest by default: a mutant's name and how it
ended a line) and the kept tree's `mutants/` folder, which `scripts/mutation.py NAME --keep`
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
from collections.abc import Iterator
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.source.words import UTF8

_BY_CALL: Final = "by call and argument:"
_BY_KIND: Final = "by kind:"
_BY_MODULE: Final = "by module:"
_DEFAULT: Final = "default"
_DIFFS: Final = "*.diff"
_EXIT_CODES: Final = "exit_code_by_key"
_INIT: Final = "__init__.py"
_LISTED: Final = "listed"
_LISTS: Final = "mutation-*.txt"
_LIST_OPTION: Final = "--list"
_NUMBER: Final = "number"
_OPERATOR: Final = "operator"
_OTHER: Final = "other"
_OUT_OPTION: Final = "--out"
_PARTLY_TITLE: Final = "\nreached at import, some mutants killed:"
_PLAIN: Final = "x_"
_PY: Final = ".py"
_QUOTES: Final = "'\""
_READ_OPTION: Final = "--read"
_READ_SUFFIX: Final = "-read"
_SPANS: Final = "spans"
_TREE_OPTION: Final = "--tree"
_WORDING: Final = "wording"

ROOT: Final = Path(__file__).resolve().parents[1]
TREE: Final = ROOT / "local" / "mutation" / "tree"
OUT: Final = ROOT / "local" / "mutation" / "triage"
PACKAGE: Final = "constricter"
SURVIVED: Final = "survived"
SKIPPED: Final = frozenset(
    {
        tokenize.NL,
        tokenize.NEWLINE,
        tokenize.INDENT,
        tokenize.DEDENT,
        tokenize.COMMENT,
        tokenize.ENDMARKER,
    },
)
_ENDED: Final = ": "  # between a mutant's name and how it ended, or its verdict
_MUTANT: Final = "__mutmut_"  # between a mutant's function and its number
_CLASS: Final = "ǁ"  # between the parts of a method's key, in mutmut's names
_ROW: Final = 1000  # a call's lines, over any line's columns, when sizing it
_ARROW: Final = " -> "  # between the tokens a change takes out and those it puts in
_STRINGS: Final = frozenset({"STRING", "FSTRING_MIDDLE"})
_FUNCTIONS: Final = (ast.FunctionDef, ast.AsyncFunctionDef)
STRING: Final = "string"  # a change's kinds
NONE: Final = "none"
DROPPED: Final = "dropped"
_ENCODING: Final = "encoding"
_PASSED: Final = "case _ : pass"  # a `match`'s last case, doing nothing, as its tokens
_SAME: Final = "equal"  # a `SequenceMatcher` opcode's tag where nothing changed
_EQUALS: Final = "="
_DOT: Final = "."
_SHOWN: Final = 40  # the most of each count shown, but by module
_MODULES: Final = 150  # the most modules shown
Function: TypeAlias = tuple[str, str]  # a module, and a function in it as written (`Class.method`)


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
        """Give the mutant's number in its function.

        Returns:
          It.

        """
        return int(self.name.rpartition("_")[2])

    @property
    def place(self) -> Function:
        """Give the mutant's function, by its module.

        Returns:
          It.

        """
        return (self.module, self.function)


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
    """Read the names of the mutants that survived.

    Returns:
      Them.

    """
    names: list[str] = []
    line: str
    for line in listed.read_text(encoding=UTF8).splitlines():
        name: str
        ended: str
        name, _, ended = line.strip().partition(_ENDED)
        if ended == SURVIVED:
            names.append(name)
    return names


def split(name: str) -> tuple[str, str, str]:
    """Split a mutant's name into its module, its function's key and the function as written.

    Returns:
      The three.

    """
    module: str = name.rpartition(".")[0]
    function_key: str = name.rpartition(".")[2].rpartition(_MUTANT)[0]
    parts: list[str] = function_key.split(_CLASS)
    function: str = ".".join(parts[1:]) if len(parts) > 1 else function_key.removeprefix(_PLAIN)
    return module, function_key, function


def source_of(module: str, under: Path) -> Path:
    """Find a module's file under a folder: its own, or its package's `__init__.py`.

    Returns:
      Its path.

    """
    plain: Path = under.joinpath(*module.split(".")).with_suffix(_PY)
    return plain if plain.exists() else under.joinpath(*module.split("."), _INIT)


def definitions(tree: ast.Module) -> dict[str, int]:
    """Map each function, and each class's method, to the line of its `def`.

    Returns:
      Each one's line, by its name as written.

    """
    found: dict[str, int] = {}
    node: ast.stmt
    for node in tree.body:
        if isinstance(node, _FUNCTIONS):
            found[node.name] = node.lineno
        elif isinstance(node, ast.ClassDef):
            found |= {
                f"{node.name}.{member.name}": member.lineno
                for member in node.body
                if isinstance(member, _FUNCTIONS)
            }
    return found


def load(module: str, tree: Path, root: Path = ROOT) -> Module:
    """Read a module's mutants in the kept tree, beside its source in the checkout.

    Returns:
      It.

    """
    path: Path = source_of(module, tree / "mutants")
    spans: dict[str, list[int]] = cast(
        "dict[str, dict[str, list[int]]]",
        json.loads(Path(f"{path}.spans").read_text(encoding="utf-8")),
    )[_SPANS]
    meta: dict[str, int] = cast(
        "dict[str, dict[str, int]]",
        json.loads(Path(f"{path}.meta").read_text(encoding="utf-8")),
    )[_EXIT_CODES]
    own: Path = source_of(module, root)
    return Module(
        name=module,
        path=own,
        lines=path.read_text(encoding=UTF8).splitlines(),
        spans={key: (span[0], span[1]) for key, span in spans.items()},
        defined=definitions(ast.parse(own.read_text(encoding=UTF8))),
        totals=collections.Counter(split(key)[1] for key in meta),
    )


def tokens(source: str) -> list[tokenize.TokenInfo]:
    """Tokenize source, less its layout and comments.

    Returns:
      The tokens left.

    """
    read: list[tokenize.TokenInfo] = list(tokenize.generate_tokens(io.StringIO(source).readline))
    return [token for token in read if token.type not in SKIPPED]


def kind_of(old: list[tokenize.TokenInfo], new: list[tokenize.TokenInfo]) -> str:
    """Name a change by the tokens it takes out and puts in.

    Returns:
      Its kind.

    """
    if not new:
        return DROPPED
    if [token.string for token in new] == ["None"]:
        return NONE
    both: list[tokenize.TokenInfo] = old + new
    if old and all(tokenize.tok_name[token.type] in _STRINGS for token in both):
        return STRING
    if old and all(token.type == tokenize.NUMBER for token in both):
        return _NUMBER
    if all(token.type == tokenize.OP or keyword.iskeyword(token.string) for token in both):
        return _OPERATOR
    return _OTHER


def _holds(node: ast.expr | ast.keyword, at: tuple[int, int]) -> bool:
    end: tuple[int, int] = (node.end_lineno or node.lineno, node.end_col_offset or 0)
    return (node.lineno, node.col_offset) <= at < end


def _innermost(function: ast.AST, at: tuple[int, int]) -> ast.Call | None:
    """Find the innermost call whose arguments hold a position.

    Returns:
      It; `None` outside any call.

    """
    best: ast.Call | None = None
    least: int = sys.maxsize
    node: ast.AST
    for node in ast.walk(function):
        if not isinstance(node, ast.Call) or node.end_lineno is None or node.end_col_offset is None:
            continue
        after: tuple[int, int] = (node.func.end_lineno or node.lineno, node.func.end_col_offset or 0)
        if after <= at < (node.end_lineno, node.end_col_offset):
            size: int = (node.end_lineno - node.lineno) * _ROW + node.end_col_offset - node.col_offset
            if size < least:
                best, least = node, size
    return best


def inside(function: ast.AST, at: tuple[int, int]) -> tuple[str, str]:
    """Name the innermost call whose arguments hold a position, and which argument does.

    Returns:
      The call's function as written and the argument, its place (`0`) or its keyword (`key=`);
      two empty strings outside any call.

    """
    call: ast.Call | None
    if (call := _innermost(function, at)) is None:
        return "", ""
    places: list[str] = [str(place) for place, positional in enumerate(call.args) if _holds(positional, at)]
    keys: list[str] = [f"{named.arg or '**'}=" for named in call.keywords if _holds(named, at)]
    found: list[str] = places + keys
    return ast.unparse(call.func), found[-1] if found else ""


def _text(module: Module, key: str) -> str:
    """Give a function's text as mutmut wrote it under `key`, named `f` and dedented.

    Returns:
      It.

    """
    start: int
    end: int
    start, end = module.spans[key]
    whole: str = "\n".join(module.lines[start:end]).replace(key, "f", 1)
    return textwrap.dedent(whole).strip("\n") + "\n"  # a method's is indented


def _changed(
    old: list[tokenize.TokenInfo],
    new: list[tokenize.TokenInfo],
) -> tuple[list[tokenize.TokenInfo], list[tokenize.TokenInfo], tokenize.TokenInfo]:
    """Find the tokens a mutant takes out and puts in.

    Returns:
      Those taken out, those put in, and the original's token where the change starts.

    """
    matcher: difflib.SequenceMatcher[str] = difflib.SequenceMatcher(
        a=[token.string for token in old],
        b=[token.string for token in new],
        autojunk=False,
    )
    changes: list[_Opcode] = [_Opcode(*each) for each in matcher.get_opcodes() if each[0] != _SAME]
    out: list[tokenize.TokenInfo] = [token for each in changes for token in old[each.start : each.end]]
    put: list[tokenize.TokenInfo] = [token for each in changes for token in new[each.put : each.put_end]]
    first: int = changes[0].start if changes else 0
    return out, put, old[min(first, len(old) - 1)]


class _Opcode(NamedTuple):
    """A change as `SequenceMatcher` gives it: its tag, then where it is in the old and in the new."""

    tag: str
    start: int
    end: int
    put: int
    put_end: int


def _dropped_keyword(out: list[tokenize.TokenInfo]) -> str:
    """Name the keyword argument a change left out with the comma before it.

    Returns:
      `key=`; empty where none was.

    """
    named: list[str] = [
        token.string
        for token, after in itertools.pairwise(out)
        if after.string == _EQUALS and token.type == tokenize.NAME
    ]
    return f"{named[0]}=" if named else ""


def change(name: str, module: Module) -> Change:
    """Compare a mutant with its function.

    Returns:
      What it changes.

    """
    function: str = split(name)[2]
    original: str = _text(module, f"{split(name)[1]}{_MUTANT}orig")
    mutant: str = _text(module, name.rpartition(".")[2])
    out: list[tokenize.TokenInfo]
    put: list[tokenize.TokenInfo]
    at: tokenize.TokenInfo
    out, put, at = _changed(tokens(original), tokens(mutant))
    call: str
    argument: str
    call, argument = inside(ast.parse(original), at.start)
    if call and not argument and not put:  # an argument left out with the comma before it
        argument = _dropped_keyword(out)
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
        tokens=" ".join(token.string for token in out) + _ARROW + " ".join(token.string for token in put),
        diff=tuple(diff),
    )


class Reach:
    """The functions a module's import runs: those its top level calls, and those they call."""

    def __init__(self, modules: list[str], root: Path = ROOT) -> None:
        """Follow what each module's top level calls, within the package."""
        self.trees: dict[str, ast.Module] = {
            module: ast.parse(source_of(module, root).read_text(encoding=UTF8)) for module in modules
        }
        self.reached: set[Function] = set()
        module: str
        tree: ast.Module
        for module, tree in self.trees.items():
            node: ast.stmt
            for node in tree.body:
                self.top(module, node)

    def _names(self, module: str) -> dict[str, Function]:
        """Map a module's names to the function each is: its own, or one imported from the package.

        Returns:
          Each one's module and name, by the name it has in `module`.

        """
        names: dict[str, Function] = {}
        node: ast.stmt
        for node in self.trees[module].body:
            if isinstance(node, ast.ImportFrom) and node.module and node.module.startswith(PACKAGE):
                imported: str = node.module
                names |= {alias.asname or alias.name: (imported, alias.name) for alias in node.names}
            elif isinstance(node, (*_FUNCTIONS, ast.ClassDef)):
                names[node.name] = (module, node.name)
        return names

    def _target(self, call: ast.Call, names: dict[str, Function]) -> Function | None:
        """Find the function a call calls, by the names its module binds.

        Returns:
          It; `None` where the call names nothing the package defines.

        """
        if isinstance(call.func, ast.Name):
            return names.get(call.func.id)
        if not (isinstance(call.func, ast.Attribute) and isinstance(call.func.value, ast.Name)):
            return None
        base: Function | None
        if (base := names.get(call.func.value.id)) is None:
            return None
        if f"{base[0]}.{base[1]}" in self.trees:  # a module imported from the package
            return (f"{base[0]}.{base[1]}", call.func.attr)
        return (base[0], f"{base[1]}.{call.func.attr}")  # a class's method, called on the class

    def called(self, module: str, node: ast.AST, *, now: bool = False) -> None:
        """Take the functions `node` calls: with `now`, not those a `lambda` it holds would."""
        names: dict[str, Function] = self._names(module)
        inner: ast.AST
        for inner in _walked(node, now=now):
            if not isinstance(inner, ast.Call):
                continue
            target: Function | None = self._target(inner, names)
            if target and target not in self.reached and target[0] in self.trees:
                self.reached.add(target)
                self._body(*target)

    def _body(self, module: str, function: str) -> None:
        """Follow a reached function's own calls; a class called is its `__init__` and `__post_init__`."""
        node: ast.stmt
        for node in self.trees[module].body:
            if isinstance(node, _FUNCTIONS) and node.name == function:
                self.called(module, node)
            elif isinstance(node, ast.ClassDef) and node.name == function.partition(_DOT)[0]:
                wanted: tuple[str, ...] = (
                    (function.partition(_DOT)[2],) if _DOT in function else ("__init__", "__post_init__")
                )
                member: ast.stmt
                for member in node.body:
                    if isinstance(member, _FUNCTIONS) and member.name in wanted:
                        self.reached.add((module, f"{node.name}.{member.name}"))
                        self.called(module, member)

    def top(self, module: str, node: ast.stmt) -> None:
        """Take what a top-level statement runs as it's imported: not a function's body."""
        if isinstance(node, _FUNCTIONS):
            part: ast.expr | None
            for part in (*node.decorator_list, *node.args.defaults, *node.args.kw_defaults):
                if part is not None:
                    self.called(module, part, now=True)
        elif isinstance(node, ast.ClassDef):
            each: ast.AST
            for each in (*node.decorator_list, *node.bases, *node.keywords):
                self.called(module, each, now=True)
            member: ast.stmt
            for member in node.body:
                self.top(module, member)
        else:
            self.called(module, node, now=True)


def _walked(node: ast.AST, *, now: bool) -> Iterator[ast.AST]:
    """Walk a node and all it holds: with `now`, not into a `lambda`, which doesn't run yet.

    Yields:
      Each node, the node itself first.

    """
    yield node
    child: ast.AST
    for child in ast.iter_child_nodes(node):
        if not (now and isinstance(child, ast.Lambda)):
            yield from _walked(child, now=now)


# The changes no test can tell from the original, by the call and the argument they're in.
SETTLED: Final = {
    ("cast", "0"): "cast",  # a `cast`'s type, which nothing reads at run time
    ("zip", "strict="): "strict",  # raises only on lengths the caller rules out
}
CODECS: Final = frozenset({"utf-8", "utf-8-sig", "ascii", "latin-1"})
ENCODED: Final = frozenset({"read_text", "write_text", "open"})  # the calls whose `encoding` is the locale's
IMPORT: Final = "import"  # a function run only as its module is imported, before mutmut forks a test run
# The text a person reads, which the tests don't hold word for word: not equivalent, a decision.
WORDING: Final = frozenset(
    {
        ("parser.add_argument", "help="),
        ("parser.add_argument", "metavar="),
        ("parser.add_option", "help="),
        ("parser.add_option", "metavar="),
        ("argparse.ArgumentParser", "description="),
        ("argparse.ArgumentParser", "epilog="),
        ("Inference", "1"),
    },
)


def settled(each: Change, *, at_import: bool) -> str:
    """Name the rule that settles a survivor.

    Returns:
      Its name; empty where it's still to read.

    """
    if at_import:
        return IMPORT
    taken: str
    put: str
    taken, _, put = each.tokens.partition(_ARROW)
    if taken == _PASSED and not put:
        return _DEFAULT  # a `match`'s last case that does nothing, left out
    if each.kind == STRING and taken.lower() == put.lower() and taken.strip(_QUOTES).lower() in CODECS:
        return _ENCODING  # a codec's name in other case
    opened: bool = each.call.rpartition(_DOT)[2] in ENCODED and each.argument == f"{_ENCODING}="
    if opened and each.kind in {NONE, DROPPED}:
        return _ENCODING  # the locale's, UTF-8 wherever the tests run
    place: tuple[str, str] = (each.call, each.argument)
    # A positional argument left out moves those after it: not the wording alone.
    wording: set[str] = {STRING, NONE} if each.argument.isdigit() else {STRING, NONE, DROPPED}
    if place in WORDING and each.kind in wording:
        return _WORDING
    return SETTLED.get(place, "")


def verdicts(recorded: Path) -> dict[str, str]:
    """Read the verdicts recorded on mutants read one by one.

    Returns:
      Each one's, by the mutant's name.

    """
    if not recorded.exists():
        return {}
    found: dict[str, str] = {}
    line: str
    for line in recorded.read_text(encoding=UTF8).splitlines():
        name: str
        verdict: str
        name, _, verdict = line.strip().partition(_ENDED)
        if verdict and not name.startswith("#"):
            found[name] = verdict
    return found


@dataclasses.dataclass
class Triage:
    """The survivors read: their changes, what settled each, and what's left."""

    modules: dict[str, Module]
    changes: list[Change]
    whole: set[Function]  # the functions whose every mutant survived
    reached: set[Function]  # the functions an import runs
    rules: collections.Counter[str] = dataclasses.field(default_factory=collections.Counter[str])
    read: collections.Counter[str] = dataclasses.field(default_factory=collections.Counter[str])
    left: list[Change] = dataclasses.field(default_factory=list[Change])
    rows: list[str] = dataclasses.field(
        default_factory=lambda: [
            "name\tfile\tline\tfunction\tkind\targument\tcall\tall survived\tsettled\ttokens",
        ],
    )

    @property
    def survived(self) -> collections.Counter[Function]:
        """Count the survivors of each function.

        Returns:
          Them.

        """
        return collections.Counter(each.place for each in self.changes)

    def total(self, function: Function) -> int:
        """Count a function's mutants, survivors or not.

        Returns:
          It.

        """
        named: str = next(each.name for each in self.changes if each.place == function)
        return self.modules[function[0]].totals[split(named)[1]]

    def judged(self, each: Change, recorded: dict[str, str]) -> str:
        """Settle a survivor by a rule or a recorded verdict, else leave it to read.

        Returns:
          What settled it; empty where nothing did.

        """
        rule: str
        if rule := settled(each, at_import=each.place in self.whole and each.place in self.reached):
            self.rules[rule] += 1
            return rule
        verdict: str
        if verdict := recorded.get(each.name, ""):
            self.read[verdict.partition(":")[0].split()[0]] += 1
            return verdict
        self.left.append(each)
        return ""

    def module(self, module: str, its: list[Change], recorded: dict[str, str]) -> list[str]:
        """Judge a module's survivors, adding a row for each.

        Returns:
          The diff of those left to read, a header line each.

        """
        path: str = self.modules[module].path.relative_to(ROOT).as_posix()
        text: list[str] = []
        each: Change
        for each in sorted(its, key=lambda change: (change.line, change.function, change.number)):
            rule: str = self.judged(each, recorded)
            every: str = "all" if each.place in self.whole else ""
            if not rule:
                where: str = f"{each.call}({each.argument})" if each.call else ""
                context: str = " ".join(part for part in (each.kind, where, every) if part)
                text += [f"## {each.name}  {path}:{each.line} {each.function}  [{context}]", *each.diff, ""]
            flat: str = each.tokens.replace("\t", " ").replace("\n", " ")
            fields: tuple[str, ...] = (each.name, path, str(each.line), each.function, each.kind)
            self.rows.append("\t".join((*fields, each.argument, each.call, every, rule, flat)))
        return text


def triaged(names: list[str], tree: Path) -> Triage:
    """Read each survivor's change, and which functions lost every mutant and run at import.

    Returns:
      The survivors read, not yet judged.

    """
    modules: dict[str, Module] = {}
    changes: list[Change] = []
    name: str
    for name in names:
        module: str
        if (module := split(name)[0]) not in modules:
            modules[module] = load(module, tree)
        changes.append(change(name, modules[module]))
    found: Triage = Triage(modules, changes, set(), Reach(sorted(modules)).reached)
    found.whole = {function for function, count in found.survived.items() if count == found.total(function)}
    return found


def written(found: Triage, recorded: dict[str, str], out: Path) -> None:
    """Judge every survivor, and write the diffs left to read, the rows and the names left."""
    out.mkdir(parents=True, exist_ok=True)
    stale: Path
    for stale in out.glob(_DIFFS):
        stale.unlink()
    by_module: dict[str, list[Change]] = collections.defaultdict(list)
    each: Change
    for each in found.changes:
        by_module[each.module].append(each)
    module: str
    its: list[Change]
    for module, its in sorted(by_module.items()):
        text: list[str]
        if text := found.module(module, its, recorded):
            _ = (out / f"{module}.diff").write_text("\n".join(text), encoding=UTF8)
    _ = (out / "survivors.tsv").write_text("\n".join(found.rows) + "\n", encoding=UTF8)
    _ = (out / "open.txt").write_text("".join(f"{each.name}\n" for each in found.left), encoding=UTF8)


def _counted(title: str, counts: collections.Counter[str], shown: int) -> list[str]:
    return [f"\n{title}", *(f"{count:6}  {label}" for label, count in counts.most_common(shown))]


def summary(found: Triage, listed: str, recorded: str, out: Path) -> list[str]:
    """Say what settled the survivors, what's left by kind, call and module, and the functions lost whole.

    Returns:
      The lines to print.

    """
    left: list[Change] = found.left
    said: list[str] = [
        f"{len(found.changes)} survivors of {listed} in {len(found.modules)} modules, written to {out}",
        *_counted(f"settled by a rule, {found.rules.total()}:", found.rules, len(found.rules)),
        *_counted(f"recorded in {recorded}, {found.read.total()}:", found.read, len(found.read)),
        f"\nleft to read, {len(left)}:",
        *_counted(_BY_KIND, collections.Counter(each.kind for each in left), _SHOWN),
        *_counted(
            _BY_CALL,
            collections.Counter(f"{each.call}({each.argument})" for each in left if each.call),
            _SHOWN,
        ),
        *_counted(_BY_MODULE, collections.Counter(each.module for each in left), _MODULES),
        "\nfunctions whose every mutant survived:",
    ]
    survived: collections.Counter[Function] = found.survived
    function: Function
    for function in sorted(found.whole, key=lambda each: (-survived[each], each)):
        mark: str = IMPORT if function in found.reached else ""
        said.append(f"{survived[function]:6}  {mark:6}  {function[0]}.{function[1]}")
    said.append(_PARTLY_TITLE)
    partly: collections.Counter[Function] = collections.Counter(
        {
            each: count
            for each, count in survived.items()
            if each in found.reached and each not in found.whole
        },
    )
    count: int
    for function, count in partly.most_common():
        said.append(f"{count:6}  of {found.total(function):4}  {function[0]}.{function[1]}")
    return said


def main(argv: list[str]) -> int:
    """Read the survivors' changes, judge them, write what's left, and print the counts.

    Returns:
      1 where the kept tree isn't there, else 0.

    """
    parser: argparse.ArgumentParser = argparse.ArgumentParser()
    _ = parser.add_argument(_LIST_OPTION, dest=_LISTED, type=Path)
    _ = parser.add_argument(_READ_OPTION, type=Path)
    _ = parser.add_argument(_TREE_OPTION, type=Path, default=TREE)
    _ = parser.add_argument(_OUT_OPTION, type=Path, default=OUT)
    args: argparse.Namespace = parser.parse_args(argv)
    tree: Path = cast("Path", args.tree)
    out: Path = cast("Path", args.out)
    lists: list[Path] = [
        path for path in (ROOT / "docs" / "runs").glob(_LISTS) if not path.stem.endswith(_READ_SUFFIX)
    ]
    listed: Path = cast("Path | None", args.listed) or max(lists)
    if not (tree / "mutants").is_dir():
        print(f"no {tree / 'mutants'}: make it with `scripts/mutation.py NAME --keep`")
        return 1
    found: Triage = triaged(survivors(listed), tree)
    recorded: Path = cast("Path | None", args.read) or listed.with_name(f"{listed.stem}-read.txt")
    written(found, verdicts(recorded), out)
    line: str
    for line in summary(found, listed.name, recorded.name, out):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
