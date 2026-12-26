"""The codes, their messages and levels, and the `Offence` and `Checks` types every module shares."""

import ast
from dataclasses import dataclass, field
from enum import IntEnum, StrEnum
from typing import Final, NamedTuple

from constricter.source.flow import Narrower

UNANNOTATED: Final = "LVA001"
UNTYPED_TARGET: Final = "LVA002"
COMMENT_TYPED_TARGET: Final = "LVA003"
UNANNOTATED_MEMBER: Final = "LVA004"
VAGUE_TYPE: Final = "LVA005"
NESTED_TYPE: Final = "LVA006"
REDUNDANT_TYPE: Final = "LVA007"
NARROWABLE_TYPE: Final = "LVA008"
MISMATCHED_TYPE: Final = "LVA009"
UNUSED_UNION_MEMBER: Final = "LVA010"
LONG_TUPLE: Final = "LVA011"
CAN_BE_FINAL: Final = "LVA012"
UNANNOTATED_ATTRIBUTE: Final = "LVA013"
UNANNOTATED_RETURN: Final = "LVA014"
UNANNOTATED_PARAMETER: Final = "LVA015"
# An annotation a traced run's value differed from: `python -m constricter.trace --check`'s, no check's.
TRACED: Final = "LVA016"
UNNAMED_LITERAL: Final = "LVA017"
# The guessing mechanisms that type a parameter (LVA015 writes what they give on it).
PARAMETER_KINDS: Final = frozenset({"callers", "reads", "fixture", "named"})
DEFAULT: Final = "default"  # LVA015's certain fix: a parameter by its literal default
# Codes reported only when selected by their full code (`--select LVA012`), never by a prefix.
OPT_IN: Final = frozenset(
    {CAN_BE_FINAL, UNANNOTATED_ATTRIBUTE, UNANNOTATED_RETURN, UNANNOTATED_PARAMETER, UNNAMED_LITERAL},
)
# Each way `--fix` can decide an annotation, by its stable id (`--show-fixes`, `fix-select`).
FIX_KINDS: dict[str, str] = {
    "literal": "a literal, an f-string, `not x`, or `x in y` or `x is y`",
    "container": "a list, set, tuple or dict display whose elements' types agree",
    "joined": "a list, set or dict display whose elements' types differ, as their union (a guess)",
    "copy": "a copy of a local whose type is known",
    "tested": "a read a test around it narrows (`if x is None: return`): what the test leaves of its union",
    "subscript": "a subscript of a known container",
    "attribute": "an attribute of a class the module defines",
    "method": "a method with a fixed or declared return type, on a known local",
    "builtin": "a builtin with a fixed return type (`len`, `str`, ...)",
    "call": "a function that declares its return type (this module's, or another checked file's)",
    "constructor": "a call to a capitalised name, taken to construct one (a guess)",
    "conditional": "both sides of `a if c else b`, or one side and `None`",
    "boolean": "`a or b` or `a and b`, its operands of one type",
    "arithmetic": "arithmetic on builtin scalars",
    "compare": "a comparison of builtin values (`n < 3`), always a `bool`",
    "comprehension": "a list, set or dict comprehension's elements",
    "builder": "`sorted`, `list`, `set`, `frozenset` or `tuple` of known elements",
    "await": "`await` of a checked file's `async def`, a function or a method",
    "cast": "`typing.cast(T, x)`: its `T`",
    "stdlib": "a standard-library function with a builtin result or class (`time.time`, `uuid4`)",
    "optional": "`x = None`, then only ever a value of one known type `T`: `T | None`",
    "rebound": "a name later bound to a wider type: the type every value fits (`int`, then `float`)",
    "filled": "an empty container, then only what the function adds to it (a guess)",
    "returned": "an unannotated function's own `return`s (a method's: a guess)",
    "documented": "an unannotated function's docstring's named return type (a guess)",
    "echoed": "a method that returns one of its parameters as given: what its call passes it (a guess)",
    "assigned": "an unannotated instance attribute's every `self.x = value` in its class (a guess)",
    "callers": "an unannotated parameter every call in the checked files passes one type (a guess)",
    "reads": "an unannotated parameter: the one class with every member read of it (a guess)",
    "member": "a plain class's variable, by its value in the class's body (a guess)",
    "fixture": "a test's parameter, by its pytest fixture's value or its `parametrize` literals (a guess)",
    "named": "a bare parameter, by the one type the checked files annotate its name with (a guess)",
    "default": "a bare parameter no guess types, by its literal default (`x=0`: `int`)",
    "framework": "a Django manager's or Flask-SQLAlchemy query's call (`Book.objects.get()`: `Book`)",
    "classed": "an installed function's call, by the class each signature it may match returns (a guess)",
    "declared": "an installed package's own annotation, with no `py.typed` to vouch for it (a guess)",
    "public": "an installed package's private class, as its nearest public base, nothing else read (a guess)",
    "alias": "a module's type alias, a subscript or a union of types: `TypeAlias`",
    "callable": "a function or a bound method bound to a name, by what its call gives",
    "final": "LVA012's `Final`: around its annotation, or with LVA001's type (`Final[int]`)",
    "checker": "a type checker's inferred type, as it hints or reveals it (`--infer-with`; a guess)",
    "traced": "what a traced run bound the name to (`--infer-from`; a guess)",
    "agreed": "with `checker`: a later type checker's hint gives the same type (a guess)",
    "unseen": "with `checker`: the value rests on a call of a checked function declaring no return (a guess)",
    "open": "`open(path, mode)`'s file object, by its literal mode (`io.TextIOWrapper`, ...)",
    "text": "a function overloaded on `str` against `bytes` alone: its `str` signature's (a guess)",
    "operand": "a `str`'s or `bytes`'s `+` or `*` with a value of no known type: the text's (a guess)",
    "loop": "what a loop (or `sorted`, `list`, ...) iterates over",
    "unpack": "an unpacking, split over its names",
    "narrow": "LVA008's or LVA010's narrower annotation (a guess)",
    "comment": "the statement's own `# type:` comment: LVA003's loop, LVA001's with `type-comments` off",
    "redundant": "LVA007: the repeated annotation, dropped",
    "untyped-parameters": "what comes of a parameter no annotation types: `Any`, marked (`fix-widen`)",
    "unions": "a name bound to values of two or three types: their union, marked (`fix-widen`; a guess)",
    "vague": "a type vaguer than `vague` allows, written anyway, marked (`fix-widen`; a guess)",
    "empty-containers": "an empty container nothing in sight fills: `list[Any]`, marked (`fix-widen`)",
    "mixed-containers": "a display of mixed or unknown elements: `list[Any]`, marked (`fix-widen`)",
    "untyped-calls": "a call of a checked file's function declaring no return: `Any`, marked (`fix-widen`)",
    "unknown-calls": "any other call of no known type: `Any`, marked (`fix-widen`)",
}
UNSEEN: Final = "unseen"
UNTYPED_PARAMETERS: Final = "untyped-parameters"
UNIONS: Final = "unions"
VAGUE_KIND: Final = "vague"
EMPTY_CONTAINERS: Final = "empty-containers"
MIXED_CONTAINERS: Final = "mixed-containers"
UNTYPED_CALLS: Final = "untyped-calls"
UNKNOWN_CALLS: Final = "unknown-calls"
# The kinds that write a wider type than the value's own, each offered only where `fix-widen` names it.
WIDEN_KINDS: Final = frozenset(
    {
        UNTYPED_PARAMETERS,
        UNIONS,
        VAGUE_KIND,
        EMPTY_CONTAINERS,
        MIXED_CONTAINERS,
        UNTYPED_CALLS,
        UNKNOWN_CALLS,
    },
)
# What ends a line a widening wrote: its annotation is `--fix`'s to replace, and isn't LVA005.
MARK: Final = "# constricter: auto"
CONSTRUCTOR: Final = "constructor"
MEMBER: Final = "member"
NARROW: Final = "narrow"
PUBLIC: Final = "public"
NESTING: Final = 3  # LVA006's default depth
MAX_LENGTH: Final = 4  # LVA011's default: the longest fixed-length tuple an annotation may list
VAGUE: Final = -1  # LVA005's default level: no vague part at all (see `annotations.vague_fits`)
STARRED_SUBSCRIPTS: Final = (3, 11)  # the first Python to parse `tuple[int, *Ts]`
# The guesses `--likely` applies: each a whole set of mechanisms, measured (see docs/LIKELY.md).
LIKELY: Final = frozenset(
    {
        frozenset({"agreed", "checker"}),
        frozenset({"arithmetic", "copy"}),
        frozenset({"arithmetic", "copy", "literal"}),
        frozenset({"arithmetic", "literal"}),
        frozenset({"arithmetic", "literal", "stdlib"}),
        frozenset({"assigned"}),
        frozenset({"assigned", "attribute", "method"}),
        frozenset({"assigned", "loop"}),
        frozenset({"assigned", "loop", "method"}),
        frozenset({"assigned", "method"}),
        frozenset({"assigned", "method", "unpack"}),
        frozenset({"assigned", "stdlib"}),
        frozenset({"assigned", "subscript"}),
        frozenset({"attribute"}),
        frozenset({"attribute", "constructor"}),
        frozenset({"attribute", "loop"}),
        frozenset({"attribute", "method"}),
        frozenset({"attribute", "rebound"}),
        frozenset({"attribute", "subscript"}),
        frozenset({"attribute", "unpack"}),
        frozenset({"builtin", "copy"}),
        frozenset({"builtin", "rebound"}),
        frozenset({"call"}),
        frozenset({"call", "constructor"}),
        frozenset({"call", "constructor", "container", "copy"}),
        frozenset({"call", "constructor", "container", "literal"}),
        frozenset({"call", "constructor", "copy", "unpack"}),
        frozenset({"call", "container", "copy"}),
        frozenset({"call", "container", "literal"}),
        frozenset({"call", "copy"}),
        frozenset({"call", "method"}),
        frozenset({"call", "rebound"}),
        frozenset({"call", "rebound", "unpack"}),
        frozenset({"comprehension", "constructor", "copy", "loop"}),
        frozenset({"conditional", "literal"}),
        frozenset({"constructor"}),
        frozenset({"constructor", "container"}),
        frozenset({"constructor", "container", "literal"}),
        frozenset({"constructor", "copy"}),
        frozenset({"constructor", "declared", "returned"}),
        frozenset({"constructor", "filled"}),
        frozenset({"constructor", "fixture"}),
        frozenset({"constructor", "fixture", "method"}),
        frozenset({"constructor", "joined"}),
        frozenset({"constructor", "joined", "method"}),
        frozenset({"constructor", "method"}),
        frozenset({"constructor", "method", "rebound"}),
        frozenset({"constructor", "method", "unpack"}),
        frozenset({"constructor", "optional"}),
        frozenset({"constructor", "reads"}),
        frozenset({"constructor", "rebound"}),
        frozenset({"constructor", "returned"}),
        frozenset({"constructor", "unpack"}),
        frozenset({"container", "copy", "literal"}),
        frozenset({"container", "copy", "loop"}),
        frozenset({"container", "joined", "literal"}),
        frozenset({"container", "joined", "literal", "loop"}),
        frozenset({"container", "literal", "rebound"}),
        frozenset({"copy"}),
        frozenset({"copy", "filled"}),
        frozenset({"copy", "filled", "loop"}),
        frozenset({"copy", "literal"}),
        frozenset({"copy", "stdlib"}),
        frozenset({"copy", "unpack"}),
        frozenset({"declared", "returned"}),
        frozenset({"declared", "returned", "unpack"}),
        frozenset({"documented", "reads", "returned"}),
        frozenset({"documented", "returned"}),
        frozenset({"filled", "literal"}),
        frozenset({"filled", "method"}),
        frozenset({"fixture", "method"}),
        frozenset({"literal", "operand"}),
        frozenset({"literal", "rebound"}),
        frozenset({"literal", "rebound", "unpack"}),
        frozenset({"loop", "member"}),
        frozenset({"loop", "rebound"}),
        frozenset({"member"}),
        frozenset({"method"}),
        frozenset({"method", "reads"}),
        frozenset({"method", "rebound"}),
        frozenset({"method", "rebound", "unpack"}),
        frozenset({"method", "unpack"}),
        frozenset({"reads", "returned"}),
        frozenset({"rebound", "returned"}),
        frozenset({"rebound", "stdlib"}),
        frozenset({"returned", "unpack"}),
        frozenset({"stdlib", "text"}),
        frozenset({"stdlib", "text", "unpack"}),
    },
)
UNION_SYNTAX: Final = (3, 10)  # the first Python where `int | None` is a type
BUILTIN_GENERICS: Final = (3, 9)  # and where `list[int]` is


class Level(IntEnum):
    """How strict: each level makes one more code an error rather than a warning."""

    RELAXED = 0
    STRICT = 1
    CONSTRICT = 2
    SUFFOCATE = 3


# Each level by name and by number, as the options take it.
LEVELS: dict[str, Level] = {key: level for level in Level for key in (level.name.lower(), str(level.value))}


class Code(NamedTuple):
    """A code's message, the level it's an error from, and the level it's reported from at all."""

    message: str
    error_from: Level
    reported_from: Level = Level.RELAXED  # most are reported at every level


CODES: Final[dict[str, Code]] = {
    UNANNOTATED: Code(
        "local variable {name} is not annotated where it's first bound",
        Level.STRICT,
    ),
    UNTYPED_TARGET: Code(
        "for/match variable {name} is untyped; declare it before the statement",
        Level.CONSTRICT,
    ),
    COMMENT_TYPED_TARGET: Code(
        "for variable {name} is typed only by a type comment; declare it before the loop",
        Level.SUFFOCATE,
    ),
    UNANNOTATED_MEMBER: Code(
        "module or class variable {name} is not annotated where it's first bound",
        Level.STRICT,
    ),
    VAGUE_TYPE: Code(
        "the annotation of {name} is vague: Any, object, or a generic without its parameters",
        Level.SUFFOCATE,
        Level.STRICT,
    ),
    NESTED_TYPE: Code(
        "the annotation of {name} nests too deeply; name a part of it with a `type` alias",
        Level.SUFFOCATE,
        Level.STRICT,
    ),
    REDUNDANT_TYPE: Code(
        "{name} is annotated again with the type it already has, in the same block",
        Level.SUFFOCATE,
    ),
    NARROWABLE_TYPE: Code(
        "{name} only ever holds `{detail}`; its annotation could narrow to that",
        Level.SUFFOCATE,
        Level.CONSTRICT,
    ),
    MISMATCHED_TYPE: Code(
        "{name} is bound to `{detail}` here, which doesn't fit its annotation",
        Level.CONSTRICT,
    ),
    UNUSED_UNION_MEMBER: Code(
        "{name}'s annotation allows `{detail}`, which no value it's bound to ever is",
        Level.SUFFOCATE,
        Level.CONSTRICT,
    ),
    LONG_TUPLE: Code(
        "the annotation of {name} lists a tuple of {detail} elements; name them (a NamedTuple)",
        Level.SUFFOCATE,
        Level.STRICT,
    ),
    CAN_BE_FINAL: Code(
        "{name} is bound once and never rebound; it could be `Final`",
        Level.SUFFOCATE,
    ),
    UNANNOTATED_ATTRIBUTE: Code(
        "instance attribute {name} is not annotated where it's first stored",
        Level.STRICT,
    ),
    UNANNOTATED_RETURN: Code(
        "function {name} declares no return type",
        Level.STRICT,
    ),
    UNANNOTATED_PARAMETER: Code(
        "parameter {name} is not annotated",
        Level.STRICT,
    ),
    UNNAMED_LITERAL: Code(
        "string literal {name} is written where it's used; name it once (a `Final` constant, an enum member)",
        Level.SUFFOCATE,
    ),
}
MESSAGES: Final = {code: each.message for code, each in CODES.items()}


class Edit(StrEnum):
    """Where a `Fix` writes its annotation."""

    ANNOTATE = "annotate"  # `: T` after the offence's name
    REPLACE = "replace"  # over an annotation already there (`Fix.span`: its start and end column)
    DECLARE = "declare"  # `name: T` on a line of its own before a statement (`Fix.span`: its line and column)
    SIGNATURE = "signature"  # ` -> T` ending a `def`'s header (`Fix.span`: its `:`'s line and column)


class Fix(NamedTuple):
    """The annotation `--fix` would write for an offence, how its value decided it, and where."""

    annotation: str
    reason: str = ""  # `--show-fixes`
    unsafe: bool = False  # a guess, applied only with `--unsafe-fixes`
    edit: Edit = Edit.ANNOTATE
    span: tuple[int, int] = (0, 0)  # see `Edit`; columns count UTF-8 bytes, as `ast`'s do
    kinds: frozenset[str] = frozenset()  # every `FIX_KINDS` mechanism that decided it
    # The columns to delete too: with `Edit.DECLARE`, on the statement's line (the type comment it
    # replaces); with `Edit.REPLACE`, on line `mark` (the `MARK` of the widening it replaces).
    drop: tuple[int, int] | None = None
    imports: tuple[str, ...] = ()  # statements the annotation needs added (`from io import BytesIO`)
    after: int = 0  # the line they go after (see `fix.core.imports.plan`)
    guarded: tuple[str, ...] = ()  # statements the annotation needs added under `if TYPE_CHECKING:`
    guard: str = ""  # how the module names `TYPE_CHECKING`, for a new such block
    block: tuple[int, int] = (0, 0)  # the first and last line of the body of one there is (see `ImportPlan`)
    # The line whose end a widening's `MARK` goes at (see `WIDEN_KINDS`), or its replacement's is
    # dropped from: its statement's last, where that isn't the offence's own (0).
    mark: int = 0


class Tier(StrEnum):
    """How far a fix is trusted: what `--fix` applies it with."""

    CERTAIN = "certain"  # always
    LIKELY = "likely"  # a guess `--likely` applies too
    GUESS = "guess"  # one only `--unsafe-fixes` does

    @classmethod
    def of(cls, *, unsafe: bool, likely: bool) -> "Tier":
        """Name the tier of a fix that's a guess or not (`unsafe`), of a likely set or not.

        Returns:
          It.

        """
        return cls.CERTAIN if not unsafe else cls.LIKELY if likely else cls.GUESS


class FixPolicy(NamedTuple):
    """Which `FIX_KINDS` `--fix` offers (`select`, empty for all, less `ignore`), and which guesses it trusts.

    A guess is certain when every guessing mechanism it rests on (`constructor`, `narrow`, through
    any guessed local it copies) is in `unsafe_select`, as ruff's `extend-safe-fixes` does. A
    widening (see `WIDEN_KINDS`) is offered only if it's in `widen`.
    """

    select: frozenset[str] = frozenset()
    ignore: frozenset[str] = frozenset()
    unsafe_select: frozenset[str] = frozenset()
    widen: frozenset[str] = frozenset()

    def allows(self, kinds: frozenset[str]) -> bool:
        """Check whether a fix decided by `kinds` is offered.

        Returns:
          Whether every one is selected, none ignored, and each widening asked for.

        """
        return (
            (not self.select or kinds <= self.select)
            and not kinds & self.ignore
            and kinds & WIDEN_KINDS <= self.widen
        )

    def trusts(self, origins: frozenset[str]) -> bool:
        """Check whether a guess resting on `origins` is promoted to certain.

        Returns:
          Whether it rests on something, and all of it is in `unsafe_select`.

        """
        return bool(origins) and origins <= self.unsafe_select


@dataclass(frozen=True, order=True)
class Offence:
    """One untyped first binding; `col` is 0-based."""

    line: int
    col: int
    name: str
    code: str = UNANNOTATED
    # What `--fix` would write, where the value makes it unambiguous (or, if `unsafe`, a guess).
    edit: Fix | None = field(default=None, compare=False)
    # In a notebook, the cell (from 1); `line` is then the line in that cell.
    cell: int | None = field(default=None, compare=False)
    # What the message names besides the variable: LVA008's to LVA010's type, LVA011's length.
    detail: str = field(default="", compare=False)
    # Why a binding of a call has no fix, where it hasn't one (see `fix.values.refused.REASONS`).
    unfixed: str = field(default="", compare=False)
    # For a `member` or `receiver` reason, the method the call waited on: `Class.method`, or `method`.
    waited: str = field(default="", compare=False)

    @property
    def fix(self) -> str | None:
        """The annotation `--fix` would write, if any."""
        return None if self.edit is None else self.edit.annotation

    @property
    def unsafe(self) -> bool:
        """Whether the fix is a guess, applied only with `--unsafe-fixes` (or `--likely`, if `likely`)."""
        return self.edit is not None and self.edit.unsafe

    @property
    def tier(self) -> Tier | None:
        """The fix's tier, a guess likely where its mechanisms are a set of `LIKELY`; `None` with no fix."""
        if self.edit is None:
            return None
        return Tier.of(unsafe=self.edit.unsafe, likely=self.edit.kinds in LIKELY)

    @property
    def likely(self) -> bool:
        """Whether the fix is a guess `--likely` applies."""
        return self.tier is Tier.LIKELY

    @property
    def reason(self) -> str:
        """How the value decided the fix (`--show-fixes`)."""
        return "" if self.edit is None else self.edit.reason

    @property
    def message(self) -> str:
        """The report text."""
        return MESSAGES[self.code].format(name=repr(self.name), detail=self.detail)

    def is_error(self, level: Level) -> bool:
        """Check this offence's severity at `level`.

        Returns:
          Whether it's an error rather than a warning.

        """
        return errs(self.code, level)

    def is_reported(self, level: Level) -> bool:
        """Check whether `level` reports this offence.

        Returns:
          Whether it does at all.

        """
        return reports(self.code, level)


def errs(code: str, level: Level) -> bool:
    """Check whether an offence of `code` is an error at `level`.

    Returns:
      Whether it is: a warning otherwise.

    """
    return level >= CODES[code].error_from


def reports(code: str, level: Level) -> bool:
    """Check whether `level` reports an offence of `code`.

    Returns:
      Whether it does at all.

    """
    return code not in CODES or level >= CODES[code].reported_from


# Bases whose class bodies `--fix` annotates as a plain class's (`fix-plain-bases` adds to them): a
# class, or a package for every class in it; `!` leaves one out. Django reads no annotation in a class
# body, but its `Choices` are enums, whose members a type checker won't have annotated.
PLAIN_BASES: Final = (
    "django",
    "!django.db.models.Choices",
    "!django.db.models.IntegerChoices",
    "!django.db.models.TextChoices",
    "!django.db.models.enums",
)


class Checks(NamedTuple):
    """What to check, beyond the defaults.

    With `type_comments`, `x = 1  # type: int` counts as annotated; with `all_scopes`, module and
    class bodies are checked too (LVA004); an annotation nested `nesting` deep is LVA006, and one
    listing a fixed-length tuple longer than `max_length` is LVA011. `min_python`: the oldest Python
    the code runs on (`None`: not known), whose syntax a fix is written in. `vague`: how vague an
    annotation may be before it's LVA005, and a fix isn't offered (see `annotations.vague_fits`).
    `plain_bases`: the bases a plain class may have besides the builtin ones (see `PLAIN_BASES`).
    """

    type_comments: bool = False
    all_scopes: bool = False
    nesting: int = NESTING
    max_length: int = MAX_LENGTH
    # A project's own type hierarchy, for LVA008-LVA010: each type and the types it's narrower than.
    narrower: tuple[Narrower, ...] = ()
    fixes: FixPolicy = FixPolicy()  # which fixes `--fix` offers; it never changes what's reported
    final: bool = False  # look for LVA012 (opt-in: see `OPT_IN`)
    attributes: bool = False  # look for LVA013 (opt-in)
    returns: bool = False  # look for LVA014 (opt-in)
    parameters: bool = False  # look for LVA015 (opt-in)
    literals: bool = False  # look for LVA017 (opt-in)
    min_python: tuple[int, int] | None = None
    vague: int = VAGUE
    plain_bases: tuple[str, ...] = PLAIN_BASES


DEFAULT_CHECKS: Final = Checks()


def at(node: ast.expr | ast.pattern | ast.stmt) -> tuple[int, int]:
    """Find where `node` starts, as an offence is placed.

    Returns:
      Its line and (0-based) column.

    """
    return node.lineno, node.col_offset
