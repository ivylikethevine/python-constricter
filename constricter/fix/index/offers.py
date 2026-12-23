"""`--infer-with`: what a hint may name that the file doesn't bind where its annotations run.

A hint is text, and a name in it may not be a type: basedpyright shows a value that is a module by
the module's name, and a generic class without its arguments when it doesn't know them. So a name
is taken only for a class or a type alias the index of checked files and installed packages
defines: `own`, for what the file imports under `if TYPE_CHECKING:`; `vetted`, for what a hint's
edits would import (the standard library's are `hinted`'s to judge, by its tables).
"""

import ast
import re
from collections.abc import Mapping
from pathlib import Path
from typing import Final, NamedTuple, TypeAlias, cast

from constricter.empty import Empty
from constricter.fix.core.known import Guarded, Hints, Offered, Origin
from constricter.fix.index import project
from constricter.fix.index.modules import PACKAGE, module_at
from constricter.fix.index.origins import absolute
from constricter.fix.index.stubs.atoms import private_name
from constricter.fix.libraries import stdlib
from constricter.fix.values.called import ENUM_FACTORIES, TYPING_FACTORIES
from constricter.source.words import EVAL

_Defined: TypeAlias = tuple[str, str]  # where the index defines a class: its module, and its name there
_DOT: Final = "."
_BUILTINS: Final = "builtins"
# The standard library's classes the tables leave out, as they make classes rather than instances.
_UNTABLED: Final = {
    "enum": frozenset(ENUM_FACTORIES),
    "typing": frozenset(TYPING_FACTORIES),
    "typing_extensions": frozenset(TYPING_FACTORIES),
}


class Own(NamedTuple):
    """The classes and aliases a file imports for type checking alone (`guarded`), and the generic ones."""

    # A plain `dict`, not a `MappingProxyType`: the CLI's worker processes are sent it, pickled.
    guarded: Mapping[str, Guarded] = Empty()
    generics: frozenset[str] = frozenset()


def own(catalog: project.Index, path: Path) -> Own:
    """Find the classes the file at `path` imports under a top-level `if` (`if TYPE_CHECKING:`) alone.

    Returns:
      Those the index or the standard library's tables define; none for a file `catalog` doesn't have.

    """
    target: project.Module | None
    if (target := module_at(catalog, path)) is None:
        return Own()
    found: dict[str, Guarded] = {}
    generics: set[str] = set()
    name: str
    origin: Origin
    for name, origin in target.guarded.items():
        generic: bool | None = _class(catalog, origin)
        if generic is not None and name not in target.names and name not in target.stub_names:
            found[name] = Guarded(origin, None)
            if generic:
                generics.add(name)
    return Own(found, frozenset(generics))


def vetted(catalog: project.Index, path: Path, hints: tuple[Hints, ...]) -> tuple[Hints, ...]:
    """Drop the edits of the file at `path`'s hints that import what isn't a class, or a generic one bare.

    And those writing a name the file binds that a module it imports whole has a class of too (see
    `_ambiguous`); a hint showing such a name is dropped whole, since what it shows is taken first.
    So is a hint writing bare a name the file binds to a module, or one its edits say is another
    class than the file's (see `_misbound`, `_own_named`), or naming a type through a stub that
    doesn't re-export it (see `_unexported`), or two classes by one name (see `_repeats`).

    Returns:
      The hints, without them: a hint without its edit is judged by what it shows alone.

    """
    if not any(found.offered for found in hints):
        return hints
    module: tuple[str, bool] = (project.module_name(path), path.stem == PACKAGE)
    target: project.Module | None = catalog.modules.get(module[0])
    checking: Mapping[str, Origin] = Empty() if target is None else target.guarded
    found: dict[str, _Defined | None] = {name: _defined(catalog, origin) for name, origin in checking.items()}
    guarded: dict[str, _Defined] = {name: defined for name, defined in found.items() if defined is not None}
    bound: dict[str, Origin] = {} if target is None else {**target.guarded, **target.names}
    file: _File = _File(catalog, module, target, bound)
    return tuple(_shared(catalog, module, _kept(file, found), guarded) for found in hints)


class _File(NamedTuple):
    """The hinted file, as `vetted` reads it.

    `module`: its module's name, and whether it's a package's `__init__`; `target`: its module, where
    the index has it; `bound`: what each name it binds at its top level by an import is, an
    `if TYPE_CHECKING:` import's too.
    """

    catalog: project.Index
    module: tuple[str, bool]
    target: project.Module | None
    bound: Mapping[str, Origin]


def _kept(file: _File, found: Hints) -> Hints:
    """Keep the hints `vetted` keeps of one checker's, and the edits it keeps of them.

    Returns:
      Them.

    """
    types: dict[tuple[int, int], str] = {}
    misbound: set[tuple[int, int]] = set()
    where: tuple[int, int]
    shown: str
    for where, shown in found.types.items():
        edit: Offered | None = found.offered.get(where)
        said: Offered = Offered(shown) if edit is None else edit
        text: str = shown
        if _misnamed(file, shown, said):
            if edit is None or _misnamed(file, edit.text, said):
                misbound.add(where)
                continue
            text = edit.text  # `datetime.datetime`, where the hint shows the module `datetime`
        if not _ambiguous(file.catalog, file.target, text, ()):
            types[where] = text
    return found._replace(
        types=types,
        offered={
            where: offered
            for where, offered in found.offered.items()
            if where not in misbound
            and not _unexported(file.catalog, file.bound, offered.text)
            and _sound(file.catalog, file.module, offered, types.get(where, ""))
            and not _ambiguous(file.catalog, file.target, offered.text, offered.imports)
            and not _ambiguous(file.catalog, file.target, found.types.get(where, ""), ())
        },
    )


def _misnamed(file: _File, text: str, edit: Offered) -> bool:
    """Check whether a hint's `text` names something other than what the file would read it as.

    Returns:
      Whether it does: by `_misbound`, `_own_named`, `_unexported` or `_repeats`.

    """
    return (
        _misbound(file.catalog, file.module, file.bound, text, edit)
        or _own_named(file, text, edit)
        or _unexported(file.catalog, file.bound, text)
        or _repeats(text)
    )


def _own_named(file: _File, text: str, edit: Offered) -> bool:
    """Check whether a hint's `text` writes bare a name the file binds itself, which its `edit` imports.

    basedpyright shows marshmallow's `validator` a `URL`, importing `marshmallow.validate`'s, where
    `fields.py` ends with `URL = Url`: the file's `URL` is its own class, alias or value, and the
    edit's another, unless the index defines both as one.

    Returns:
      Whether it does.

    """
    if file.target is None:
        return False
    mine: set[str] = _bare(text) & {*file.target.bases, *file.target.aliases, *file.target.assigned}
    name: str
    origin: Origin
    for name, origin in _meant(file.module, edit.imports, mine, whole=False).items():
        defined: _Defined | None = _defined(file.catalog, origin)
        if origin[0] != file.module[0] and (
            defined is None or defined != _defined(file.catalog, (file.module[0], name))
        ):
            return True
    return False


def _repeats(text: str) -> bool:
    """Check whether a hint's `text` has a union with one member twice: two classes of one name.

    pyrefly shows langchain's `base_model_class` a `type[BaseModel] | type[BaseModel]`, pydantic's
    and pydantic.v1's: a checker joins what is one type, so these are two, and the name says one.

    Returns:
      Whether it has; not for a text that doesn't parse.

    """
    try:
        tree: ast.Expression = ast.parse(text, mode=EVAL)
    except SyntaxError:
        return False
    node: ast.AST
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
            members: list[str] = [ast.unparse(part) for part in _united(node)]
            if len(set(members)) != len(members):
                return True
    return False


def _united(node: ast.expr) -> list[ast.expr]:
    """List a union's members, as written with `|`.

    Returns:
      Them, in order; `node` itself where it's no union.

    """
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.BitOr):
        return [*_united(node.left), *_united(node.right)]
    return [node]


def _shared(
    catalog: project.Index,
    module: tuple[str, bool],
    found: Hints,
    guarded: Mapping[str, _Defined],
) -> Hints:
    """Import one class by one statement in all of a file's hints' edits, the first's, as it's written once.

    A checker's edits may import a class by any module that re-exports it (`pint`'s `Unit`, then
    `pint.registry`'s): the first made the second's an import of a name taken, and its fix waited
    for a second pass, which reads the name as the file's. A hint whose edits import another class
    by a name the file imports for type checking (`guarded`, each where it's defined) is
    dropped: judged by what it shows, it would be taken for that one. Only a class the index
    defines: it doesn't follow the standard library's re-exports (`typing`'s `Callable`).

    Returns:
      The hints so.

    """
    first: dict[str, tuple[_Defined, str]] = {}  # each name's class, and its statement
    types: dict[tuple[int, int], str] = dict(found.types)
    offered: dict[tuple[int, int], Offered] = {}
    where: tuple[int, int]
    each: Offered
    for where, each in sorted(found.offered.items()):
        statements: list[str] = []
        statement: str
        for statement in each.imports:
            name: str
            origin: Origin
            name, origin = _bound(module, statement)
            defined: _Defined | None
            if (defined := _defined(catalog, origin)) is None:
                statements.append(statement)
                continue
            if name in guarded and guarded[name] != defined:
                break
            was: tuple[_Defined, str] = first.setdefault(name, (defined, statement))
            statements.append(was[1] if was[0] == defined else statement)
        else:
            offered[where] = each._replace(imports=tuple(statements))
            continue
        _ = types.pop(where, None)
    return found._replace(types=types, offered=offered)


def imported(path: Path, hints: tuple[Hints, ...]) -> dict[str, Guarded]:
    """Find what the file at `path`'s vetted hints' edits import for type checking alone.

    For `linked.same`: a class an edit imports (`DataFrame`, from `pandas.core.frame`) is a spelling
    of it beside the file's own (`pd.DataFrame`) in the pass that writes the import, as in the next.

    Returns:
      Each name one statement binds in every edit, with it.

    """
    module: tuple[str, bool] = (project.module_name(path), path.stem == PACKAGE)
    found: dict[str, Guarded] = {}
    clashing: set[str] = set()
    statement: str
    for statement in {
        statement for each in hints for offered in each.offered.values() for statement in offered.imports
    }:
        name: str
        origin: Origin
        name, origin = _bound(module, statement)
        if name in found:
            clashing.add(name)
        found[name] = Guarded(origin, statement)
    return {name: guarded for name, guarded in found.items() if name not in clashing}


def _bound(module: tuple[str, bool], statement: str) -> tuple[str, Origin]:
    """Read what a `from` import of a hint's edits binds, from the hinted file's `module`.

    Returns:
      The name it binds, and what that is.

    """
    node: ast.ImportFrom = cast("ast.ImportFrom", ast.parse(statement).body[0])
    alias: ast.alias = node.names[0]
    return alias.asname or alias.name, (
        absolute(module[0], node.module, node.level, is_package=module[1]),
        alias.name,
    )


def _defined(catalog: project.Index, origin: Origin) -> _Defined | None:
    """Find where the index defines a class or a type alias, through re-exports.

    Returns:
      Its module and its name there; `None` where it doesn't.

    """
    found: tuple[project.Module, str] | None = project.type_definition(catalog.modules, origin)
    return None if found is None else (found[0].name, found[1])


def _sound(catalog: project.Index, module: tuple[str, bool], offered: Offered, shown: str) -> bool:
    """Check that each import of a hint's edits names a class, and no generic one written bare.

    `module`: the hinted file's module name, and whether it's a package's `__init__`; `shown`: what
    the hint shows, which may write a class bare that its edit's spelling doesn't.

    Returns:
      Whether they do; an `import m`, which names no class, never does, nor an import from an
      installed package's private module (`numpy._core`), which its next release may move.

    """
    statement: str
    for statement in offered.imports:
        try:
            node: ast.stmt = ast.parse(statement).body[0]
        except SyntaxError:  # from a file no import can name (`v3.0.0.c.py`)
            return False
        if not isinstance(node, ast.ImportFrom):
            return False
        alias: ast.alias = node.names[0]
        origin: Origin = (absolute(module[0], node.module, node.level, is_package=module[1]), alias.name)
        if origin[0].partition(".")[0] in project.STDLIB:
            continue
        lone: re.Pattern[str] = re.compile(rf"(?<![\w.]){re.escape(alias.asname or alias.name)}(?![\w\[])")
        generic: bool | None = _class(catalog, origin)
        bare: bool = bool(generic and (lone.search(offered.text) or lone.search(shown)))
        if generic is None or bare or _private(catalog, origin[0]):
            return False
    return True


def _ambiguous(
    catalog: project.Index,
    target: project.Module | None,
    text: str,
    imports: tuple[str, ...],
) -> bool:
    """Check whether a hint's `text` names what the file binds and a module it imports whole has a class of.

    basedpyright shows `enum.Enum` as `Enum`, and its edit writes it so, where the file defines an
    `Enum` of its own (sqlalchemy's `sqltypes.py`, importing `enum`): which the checker meant can't
    be told. `imports`: the edit's, where `text` is its; a name they import themselves is the edit's.

    Returns:
      Whether one is.

    """
    if target is None:
        return False
    try:
        tree: ast.Expression = ast.parse(text, mode=EVAL)
    except SyntaxError:
        return False
    added: set[str] = set()
    statement: str
    for statement in imports:  # each parses: `vetted` asks `_sound` first
        added.update(
            (alias.asname or alias.name).partition(".")[0]
            for node in ast.parse(statement).body
            if isinstance(node, ast.Import | ast.ImportFrom)
            for alias in node.names
        )
    wholes: list[str] = [origin[0] for origin in target.names.values() if origin[1] is None]
    written: set[str] = {node.id for node in ast.walk(tree) if isinstance(node, ast.Name)} - added
    return any(
        name in target.names and any(_another(catalog, (whole, name), target.names[name]) for whole in wholes)
        for name in written
    )


def _another(catalog: project.Index, other: Origin, bound: Origin) -> bool:
    """Check whether `other`, a whole-imported module's name, is a class and not the one `bound` names.

    `pandas.Index` is `pandas.core.indexes.base.Index` re-exported: the one class, however the file
    binds it. A typing form's factory (`enum.Enum`'s, `typing.NamedTuple`) counts as a class.

    Returns:
      Whether it is.

    """
    if other == bound:
        return False
    if _class(catalog, other) is None and other[1] not in _UNTABLED.get(other[0], ()):
        return False
    defined: _Defined | None = _defined(catalog, other)
    return defined is None or defined != _defined(catalog, bound)


def _misbound(
    catalog: project.Index,
    module: tuple[str, bool],
    bound: Mapping[str, Origin],
    text: str,
    edit: Offered,
) -> bool:
    """Check whether a hint's `text` writes bare a name the file binds to a module, or to another class.

    A checker names a class by its bare name, whatever the file binds that name to: sphinx's
    `img: Image`, `PIL.Image.Image` where the file's `Image` is the module (`from PIL import Image`),
    and httpx's `resp: Response`, httpcore's class where the file's `Response` is httpx's own. Which
    class it means is what its `edit` says (see `_meant`): another than the file's, by where the
    index defines each, is another class. So is a builtin's name the file doesn't bind, where the
    edit says it's another module's class: numpy's `bool`, which pyrefly labels `bool`, placing it
    in numpy's stub or writing `np.bool`. `bound`: what each name the file binds is.

    Returns:
      Whether it does.

    """
    bare: set[str] = _bare(text)
    written: set[str] = bare & bound.keys()
    if any(_whole(catalog, bound[name]) for name in written):
        return True
    meant: dict[str, Origin] = _meant(module, edit.imports, written)
    meant.update(
        (name, origin) for name, origin in _dotted(edit.text, written, bound).items() if name not in meant
    )
    if any(_differs(catalog, bound[name], origin) for name, origin in meant.items()):
        return True
    builtin: set[str] = (bare - bound.keys()) & project.BUILTINS
    named: dict[str, Origin] = {
        **_meant(module, edit.imports, builtin, whole=False),
        **_dotted(edit.text, builtin, bound),
    }
    return any(origin[0] != _BUILTINS for origin in named.values())


def _dotted(text: str, written: set[str], bound: Mapping[str, Origin]) -> dict[str, Origin]:
    """Read which class each of `written` is, where a hint's edit writes it dotted instead of bare.

    ty and pyrefly label hypercorn's `events` a `list[Event]` and write `list[h2.events.Event]`,
    through the module the file imports (`import h2.events`): h2's `Event`, not the file's own. Only
    through a module the file binds by its first part (`np` for numpy, `h2` for `h2.events`).

    Returns:
      Each such name, and its class.

    """
    try:
        tree: ast.Expression = ast.parse(text, mode=EVAL)
    except SyntaxError:
        return {}
    found: dict[str, Origin] = {}
    node: ast.AST
    for node in ast.walk(tree):
        if not isinstance(node, ast.Attribute) or node.attr not in written or node.attr in found:
            continue
        parts: list[str] = ast.unparse(node.value).split(_DOT)
        if not all(part.isidentifier() for part in parts):
            continue
        root: Origin | None = bound.get(parts[0])
        if root is not None and root[1] is None:
            found[node.attr] = (_DOT.join([root[0], *parts[1:]]), node.attr)
    return found


def _unexported(catalog: project.Index, bound: Mapping[str, Origin], text: str) -> bool:
    """Check whether a hint's `text` names a type through a stub that imports it without re-exporting it.

    pyrefly writes pandas's `maybe_datetime` a `list[lib.ArrayLike]`, through the module the file
    imports (`from pandas._libs import lib`), whose stub has `from pandas._typing import ArrayLike`:
    no attribute of `lib` to a type checker reading the stub (see `Declarations.unexported`). Only
    a dotted name's last part, through a module the file binds by its first (`bound`).

    Returns:
      Whether it does.

    """
    try:
        tree: ast.Expression = ast.parse(text, mode=EVAL)
    except SyntaxError:
        return False
    nodes: list[ast.AST] = list(ast.walk(tree))
    roots: set[int] = {id(node.value) for node in nodes if isinstance(node, ast.Attribute)}
    node: ast.AST
    for node in nodes:
        if not isinstance(node, ast.Attribute) or id(node) in roots:
            continue
        parts: list[str] = ast.unparse(node.value).split(_DOT)
        root: Origin | None
        if (root := bound.get(parts[0])) is None:
            continue
        through: project.Module | None = catalog.modules.get(
            _DOT.join(part for part in (*root, *parts[1:]) if part is not None),
        )
        if through is not None and through.declared is not None and node.attr in through.declared.unexported:
            return True
    return False


def _bare(text: str) -> set[str]:
    """Name the names a hint's `text` writes bare: not a dotted name's root (`np` in `np.ndarray`).

    Returns:
      Them; none for a text that doesn't parse.

    """
    try:
        tree: ast.Expression = ast.parse(text, mode=EVAL)
    except SyntaxError:
        return set()
    roots: set[int] = {id(node.value) for node in ast.walk(tree) if isinstance(node, ast.Attribute)}
    return {node.id for node in ast.walk(tree) if isinstance(node, ast.Name) and id(node) not in roots}


def _whole(catalog: project.Index, origin: Origin) -> bool:
    """Check whether `origin`, what a file's name is bound to, is a module: `import m`, or one the index has.

    Returns:
      Whether it is.

    """
    return origin[1] is None or f"{origin[0]}.{origin[1]}" in catalog.modules


def _meant(
    module: tuple[str, bool],
    imports: tuple[str, ...],
    written: set[str],
    *,
    whole: bool = True,
) -> dict[str, Origin]:
    """Read which class each of `written` is, by a hint's edits' `imports`.

    A `from` import binding the name says where it's from; an `import m` says `m`'s class of the
    name, whether the edit writes it through `m` or bare (`Response`, with `import httpcore._models`),
    unless `whole` is off: a builtin's name beside one says nothing (`list[numpy.ndarray]`).

    Returns:
      Each name the edits say, and its class: relative to `module`, the hinted file's, made absolute.

    """
    if not written:
        return {}
    found: dict[str, Origin] = {}
    statement: str
    for statement in imports:
        try:
            node: ast.stmt = ast.parse(statement).body[0]
        except SyntaxError:  # from a file no import can name (`v3.0.0.c.py`)
            continue
        alias: ast.alias
        match node:
            case ast.ImportFrom(names=[alias]) if (alias.asname or alias.name) in written:
                origin: str = absolute(module[0], node.module, node.level, is_package=module[1])
                found[alias.asname or alias.name] = (origin, alias.name)
            case ast.Import(names=[alias]) if alias.asname is None and whole:
                found.update({name: (alias.name, name) for name in written if name not in found})
            case _:
                pass
    return found


def _differs(catalog: project.Index, bound: Origin, meant: Origin) -> bool:
    """Check whether `meant`, the class a hint's edits import, isn't `bound`, what the file's name is.

    It isn't where the file's name is the module that defines it, or where the index defines each
    elsewhere. A class the index doesn't have isn't told from the file's, unless the file's is a
    checked file's own and `meant` is from a module no checked file is: the standard library's
    (`pathlib.Path`, where the file has a `Path`), or an installed package's the index didn't read
    (h2's `Event`, where hypercorn's file binds its own), which can't define a checked file's class.

    Returns:
      Whether it isn't.

    """
    if bound == meant:
        return False
    if f"{bound[0]}.{bound[1]}" == meant[0]:
        return True
    found: tuple[project.Module, str] | None
    if (found := project.type_definition(catalog.modules, bound)) is None:
        return False
    defined: _Defined | None
    if (defined := _defined(catalog, meant)) is not None:
        return defined != (found[0].name, found[1])
    return not found[0].installed and not _checked(catalog, meant[0])


def _checked(catalog: project.Index, name: str) -> bool:
    """Check whether module `name` is, or is under a package that is, a checked file's.

    Returns:
      Whether it is: a module of the project's own packages, even one the index doesn't have.

    """
    module: project.Module | None = catalog.modules.get(name) or catalog.modules.get(name.partition(_DOT)[0])
    return module is not None and not module.installed


def _private(catalog: project.Index, name: str) -> bool:
    """Check whether module `name` is an installed package's private one.

    Returns:
      Whether it is.

    """
    module: project.Module | None = catalog.modules.get(name)
    return module is not None and module.installed and private_name(name)


def _class(catalog: project.Index, origin: Origin) -> bool | None:
    """Find whether `origin` is a class or a type alias: an indexed module's (through re-exports).

    Or a class of the standard library's.

    Returns:
      Whether it's generic, missing its arguments written bare; `None` if it's neither, to anyone's
      knowledge.

    """
    defined: tuple[project.Module, str] | None
    if (defined := project.definition(catalog.modules, origin, project.CLASS)) is not None:
        return defined[1] in defined[0].generics
    if (defined := project.definition(catalog.modules, origin, project.ALIAS)) is not None:
        return defined[0].aliases[defined[1]]
    path: str = f"{origin[0]}.{origin[1]}"
    return stdlib.needs_arguments(path) if stdlib.defines_class(path) else None
