"""Count what `reads` decides for each parameter of a corpus, and what could part the ones it leaves.

  local/.venv/bin/python -u -m scripts.scratch.reads_census SOURCE_DIR [--option=FLAG ...]

`SOURCE_DIR`: a package's directory (`local/corpus-suites/pandas-v3.0.6/pandas`), checked in this
process as the corpus runs check it (`--show-fixes --unsafe-fixes --exit-zero --jobs=1`, with the
signature code and `--all-scopes`), writing nothing to it. Three functions are wrapped for the
run: `reads.typed`, to record each parameter it's asked about (what the function reads of it, the
classes that have all of it by the tables as they are, and those that have it through every
base); `callers.parameters`, to keep what each call passes a parameter, before it's held to one
type; and the CLI's per-file check, for the file's path.

Prints how each parameter ended, and for those two or more classes fit, how those classes are
related (one above the others by their method resolution orders, the others the tests' own
subclasses or the library's) and what else a rule could part them by: a class the file itself
defines or subclasses, the classes the calls pass, a test's fixture or parametrization. Every
such parameter is listed in `local/scratch/reads-census/<package>.txt`, to read, with the orders
of two or three classes that fit. Where a file is checked more than once, its last check counts.
About six minutes for pandas, one worker on 16CPU/60GB.
"""

import argparse
import ast
import contextlib
import io
import os
import sys
from collections import Counter
from pathlib import Path

from constricter.cli import command
from constricter.fix.index import callers, classmembers, crossed
from constricter.fix.index.modules import module_at
from constricter.fix.index.project import type_definition
from constricter.fix.values import reads

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "local" / "scratch" / "reads-census"

_current: list[Path] = [Path()]
_targets: dict[str, tuple[object, object]] = {}  # each file's module and the index's modules
_shown: dict[tuple[str, tuple[str, ...]], dict[str, tuple[str, ...]]] = {}  # two or three classes' orders
_records: dict[tuple[str, int, str], dict[str, object]] = {}
_passed: dict[tuple[str, str], dict[str, Counter[str]]] = {}


def _module(path: Path) -> str:
    return ".".join(path.with_suffix("").parts).removesuffix(".__init__")


def _typed(nodes, names, classes):  # noqa: ANN001, ANN202  reads.typed's own signature
    nodes = list(nodes)
    found = _original_typed(nodes, names, classes)
    frame = sys._getframe(2)  # noqa: SLF001  `calls.seed_parameters`, which has the function
    func = frame.f_locals.get("func")
    read: dict[str, set[str]] = {name: set() for name in names}
    probed: set[str] = set()
    for node in nodes:
        match node:
            case ast.Attribute(value=ast.Name(id=name), attr=attr) if name in read and not attr.startswith(
                "__"
            ):
                read[name].add(attr)
            case ast.Call(func=ast.Name(id=probe), args=[ast.Name(id=name), *_]) if probe in reads._PROBES:  # noqa: SLF001
                probed.add(name)
            case _:
                pass
    for name, each in read.items():
        if len(each) < 2 or name in probed or any(each <= has for has in reads._BUILTIN_MEMBERS):  # noqa: SLF001
            continue
        matched = [c for c, has in classes.items() if each <= has.names]
        root = [c for c in matched if all(o == c or c in classes[o].ancestors for o in matched)]
        library = bool(reads._library(each))  # noqa: SLF001
        whole: list[str] = []
        unseen = 0
        if isinstance(classes, reads.Read):
            for c in classes:
                has = classes.whole(c)
                if has is None:
                    unseen += 1
                elif each <= has:
                    whole.append(c)
        own = set(classes.own) if isinstance(classes, reads.Read) else set()
        bases = {
            ast.unparse(base.value if isinstance(base, ast.Subscript) else base)
            for node in (classes.own.values() if isinstance(classes, reads.Read) else ())
            for base in node.bases
        }
        decorators = [ast.unparse(d) for d in getattr(func, "decorator_list", [])]
        # what `seed_parameters` takes before a read: pytest's value for the name, then every call's
        first = (
            "its fixture or parametrization"
            if name in frame.f_locals.get("injected", {})
            else "its callers"
            if name in frame.f_locals.get("typed", {})
            else ""
        )
        _records[str(_current[0]), getattr(func, "lineno", 0), name] = {
            "function": getattr(func, "name", "?"),
            "first": first,
            "kin": _kin(matched or whole, str(Path(_current[0]).resolve())),
            "read": sorted(each),
            "matched": matched,
            "root": root,
            "library": library,
            "whole": whole,
            "unseen": unseen,
            "typed": found.get(name, ""),
            "own": sorted(own),
            "bases": sorted(bases),
            "decorators": decorators,
        }
    return found


def _whole_members(catalog, path):  # noqa: ANN001, ANN202  classmembers.whole_members' own signature
    found = _original_whole_members(catalog, path)
    target = module_at(catalog, path)
    if target is not None:
        _targets[str(Path(path).resolve())] = (target, catalog.modules)
    return found


_defined: dict[int, dict[str, list[str]]] = {}


def _homes(modules) -> dict[str, list[str]]:  # noqa: ANN001
    """Find where the checked files define each class name, the tests' own classes apart."""
    if id(modules) not in _defined:
        found: dict[str, list[str]] = {}
        for module in modules.values():
            if not module.installed and ".tests." not in module.name:
                for name in module.bases:
                    found.setdefault(name, []).append(f"{module.name}.{name}")
        _defined.clear()
        _defined[id(modules)] = found
    return _defined[id(modules)]


def _order(key: str, target, modules) -> tuple[str, ...]:  # noqa: ANN001
    """Give the method resolution order of the class a file spells `key`: dotted paths, its own first."""
    head, _, rest = key.partition(".")
    if key in target.bases:
        path_of = f"{target.name}.{key}"
    else:
        # A spelling the file doesn't import itself is the index's own for the class: `pd.` for the
        # package checked, a bare name for a class of one module alone.
        origin = target.names.get(head) or target.guarded.get(head)
        if origin is None and rest:
            origin = (target.name.partition(".")[0], None)
        if origin is not None and rest:  # `pd.core.frame.DataFrame`: a class of a module under `pd`'s
            under = origin[0] if origin[1] is None else f"{origin[0]}.{origin[1]}"
            module, _, name = f"{under}.{rest}".rpartition(".")
            origin = (module, name)
        defined = None if origin is None else type_definition(modules, origin)
        if defined is None:
            homes = _homes(modules).get(key.rpartition(".")[2], [])
            if len(homes) != 1:
                return (key,)
            path_of = homes[0]
        else:
            path_of = f"{defined[0].name}.{defined[1]}"
    return tuple(
        line.lstrip(crossed.OUT + crossed.BUILTIN)
        for line in crossed.resolution(modules, path_of, frozenset())
    )


def _kin(candidates: list[str], where: str) -> str:
    """Say how the classes that fit one parameter are related, by their method resolution orders."""
    target, modules = _targets.get(where, (None, None))
    if target is None and len(candidates) > 1:
        return "not known: no module for the file"
    lines = {c: (c,) if target is None else _order(c, target, modules) for c in candidates}
    if 1 < len(candidates) <= 3:
        _shown[where, tuple(candidates)] = {c: lines[c][:4] for c in candidates}
    paths = {c: lines[c][0] for c in candidates}
    if len(set(paths.values())) == 1:
        return "one class, spelled twice"
    roots = [c for c in candidates if all(paths[c] in lines[other] for other in candidates)]
    if not roots:
        return "classes under no one of them"
    under = [paths[other] for other in candidates if paths[other] != paths[roots[0]]]
    if all(".tests." in path or "._testing" in path for path in under):
        return "a class, and tests' subclasses of it"
    return "a base, and its subclasses"


def _parameters(observations, catalog):  # noqa: ANN001, ANN202  callers.parameters' own signature
    observations = list(observations)
    calls: dict[tuple[str, str], list[object]] = {}
    for observed in observations:
        for callee, found in observed.calls.items():
            calls.setdefault(callee, []).extend(found)
    _passed.clear()
    for callee, each in calls.items():
        module, function = callee
        params = catalog.modules[module].open.get(function) if module in catalog.modules else None
        if params is None:
            continue
        for call in each:
            bound = callers._bound(params, call)  # noqa: SLF001
            for param in params:
                given = None if bound is None else bound.get(param[0])
                kind = "?" if given is None else given[0]
                _passed.setdefault(callee, {}).setdefault(param[0], Counter())[kind] += 1
    return _original_parameters(observations, catalog)


def _check_path(path, outside, options):  # noqa: ANN001, ANN202  the CLI's own signature
    _current[0] = path
    return _original_check_path(path, outside, options)


_original_typed = reads.typed
_original_whole_members = classmembers.whole_members
_original_parameters = callers.parameters
_original_check_path = command._check_path  # noqa: SLF001


def _stage(record: dict[str, object]) -> str:
    matched, root, whole = record["matched"], record["root"], record["whole"]
    if record["first"]:
        return f"typed before a read, by {record['first']}"
    if matched and record["library"]:
        return "left: a class fits, and a standard-library class too"
    if matched:
        return "typed, by the tables as they are" if len(root) == 1 else "several fit"
    if record["library"]:
        return "typed or left, by the standard library's"
    if len(whole) == 1:
        return "typed, by the one class through its bases"
    return "several fit, through their bases" if whole else "none fits"


def _parting(key: tuple[str, int, str], record: dict[str, object]) -> list[str]:
    """Name what could part the classes that fit this parameter."""
    candidates: list[str] = record["matched"] or record["whole"]  # type: ignore[assignment]
    path, _, name = key
    found: list[str] = []
    here = [c for c in candidates if c in record["own"] or c in record["bases"]]  # type: ignore[operator]
    if len(here) == 1:
        found.append("one the file defines or subclasses")
    passed = _passed.get((_module(Path(path)), str(record["function"])), {}).get(name)
    if passed:
        known = {kind.rpartition(".")[2] for kind in passed if kind not in {"?", ""}}
        fit = [c for c in candidates if c.rpartition(".")[2] in known]
        if len(fit) == 1 and len(known) == 1:
            found.append("one its callers pass")
        elif known:
            found.append("callers pass other or several")
        else:
            found.append("called, no argument's type known")
    function = str(record["function"])
    if function.startswith("test") or "/tests/" in path or Path(path).name.startswith(("test_", "conftest")):
        marked = any("parametrize" in d and name in d for d in record["decorators"])  # type: ignore[union-attr]
        found.append("a test's parametrization" if marked else "a test's fixture or helper")
    return found or ["nothing"]


def main() -> int:
    """Check the corpus with the wrappers in, then print the counts.

    Returns:
      0.

    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("source", type=Path)
    parser.add_argument("--option", action="append", default=["--extend-select=LVA015", "--all-scopes"])
    options = parser.parse_args()
    source: Path = options.source.resolve()
    reads.typed = _typed
    classmembers.whole_members = _whole_members
    callers.parameters = _parameters
    command._check_path = _check_path  # noqa: SLF001
    os.chdir(source.parent)
    with contextlib.redirect_stdout(io.StringIO()):
        _ = command.main(
            ["--show-fixes", "--unsafe-fixes", "--exit-zero", "--jobs=1", *options.option, source.name]
        )
    stages: Counter[str] = Counter(_stage(record) for record in _records.values())
    print(f"{len(_records)} parameters `reads` was asked about, of {source.name}:")
    for stage, count in stages.most_common():
        print(f"  {count:6,}  {stage}")
    OUT.mkdir(parents=True, exist_ok=True)
    listing = OUT / f"{source.name}.txt"
    lines: list[str] = []
    for wanted in ("several fit", "several fit, through their bases"):
        parted: Counter[str] = Counter()
        sizes: Counter[int] = Counter()
        kin: Counter[str] = Counter()
        for key, record in sorted(_records.items()):
            if _stage(record) != wanted:
                continue
            by = _parting(key, record)
            parted.update(by)
            where = "the tests" if "/tests/" in key[0] else "the library"
            kin[f"{record['kin']}, in {where}"] += 1
            candidates = record["matched"] or record["whole"]
            sizes[min(len(candidates), 5)] += 1  # type: ignore[arg-type]
            lines.append(
                f"{key[0]}:{key[1]}: {record['function']}({key[2]}) reads {record['read']}\n"
                f"    {wanted}: {candidates}\n    {record['kin']}; parted by: {by}\n",
            )
        print(f"\n{wanted}, by how the classes are related:")
        for related, count in kin.most_common():
            print(f"  {count:6,}  {related}")
        print(f"\n{wanted}, by what could part them (a parameter may have several):")
        for by, count in parted.most_common():
            print(f"  {count:6,}  {by}")
        print(
            "  by how many classes fit: "
            + ", ".join(f"{n}{'+' if n == 5 else ''}: {c}" for n, c in sorted(sizes.items()))
        )
    lines.append("The method resolution orders of two or three classes that fit, by file:\n")
    lines += [f"{where}: {orders}" for (where, _), orders in sorted(_shown.items())]
    _ = listing.write_text("\n".join(lines), encoding="utf-8")
    print(f"\nEach one: {listing.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
