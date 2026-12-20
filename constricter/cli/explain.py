"""Each code's rationale and fix, for `constricter --explain`."""

from typing import Final

from constricter.offences import (
    CAN_BE_FINAL,
    COMMENT_TYPED_TARGET,
    LONG_TUPLE,
    MESSAGES,
    MISMATCHED_TYPE,
    NARROWABLE_TYPE,
    NESTED_TYPE,
    OPT_IN,
    REDUNDANT_TYPE,
    TRACED,
    UNANNOTATED,
    UNANNOTATED_ATTRIBUTE,
    UNANNOTATED_MEMBER,
    UNANNOTATED_PARAMETER,
    UNANNOTATED_RETURN,
    UNNAMED_LITERAL,
    UNTYPED_TARGET,
    UNUSED_UNION_MEMBER,
    VAGUE_TYPE,
    Level,
    Offence,
)

_NAME: Final = "name"
_NAMED: Final = "`name`"
_WHY: Final = {
    UNANNOTATED: (
        "A local's type should be written where it's first bound, not left to inference.\n"
        "Annotate the binding (`count: int = 0`), or declare it first (`first: int`) when unpacking,\n"
        "`:=` or `with ... as` binds it. `--fix` adds the annotation when the value decides it."
    ),
    UNTYPED_TARGET: (
        "A `for` target or `match` capture binds a local with no annotation. Declare it before the\n"
        "statement (`item: str`, then `for item in items:`)."
    ),
    COMMENT_TYPED_TARGET: (
        "A `# type:` comment is the old, Python 2 form of an annotation, which some tools ignore.\n"
        "Declare the variable before the loop instead."
    ),
    UNANNOTATED_MEMBER: (
        "With `all-scopes`, module and class variables need annotating too (`LIMIT: int = 3`). In a\n"
        "dataclass, use `ClassVar[T]`: a plain annotation there makes a field. Dunder names and enum\n"
        "members are exempt."
    ),
    VAGUE_TYPE: (
        "`Any`, `object` and generics without their parameters (`list`, `dict`, an installed package's\n"
        "with one of no default, `npt.NDArray`) say almost nothing about the value. Name the real type:\n"
        "`list[str]`, a `TypedDict`, a union. `vague` lets some\n"
        "through: at 0 one inside a type that says the rest (`tuple[str, Any]`), at N N+1 or one alone."
    ),
    NESTED_TYPE: (
        "An annotation nested `nesting` deep (3 by default) is hard to read and to change. Name a part\n"
        "of it with an alias (`Row: TypeAlias = tuple[int, set[str]]`, then `dict[str, list[Row]]`)."
    ),
    REDUNDANT_TYPE: (
        "A name annotated the same way twice in one straight-line block says nothing a type checker\n"
        "doesn't already know from the first one. Drop the second annotation (`x = 2`, not `x: int = 2`);\n"
        "branches that never run together (an `if`'s two arms, a `try`'s body and its `except`) aren't\n"
        "compared, since typing the same name the same way in each is normal, not redundant."
    ),
    MISMATCHED_TYPE: (
        "Every value a name is bound to, over its whole lifetime in the scope, should fit its\n"
        'annotation: `count: int = 0` then `count = "done"` makes `count` mean two things. Only a\n'
        "value whose type is certain is checked, against types whose every subclass is known\n"
        "(builtins, and classes the module defines on such bases), so an imported class never is."
    ),
    NARROWABLE_TYPE: (
        "An annotation wider than anything the name ever holds hides what the code really does:\n"
        "`total: float = 0` only ever given `int`s is an `int`. Narrow it, or widen the values if the\n"
        "annotation is the intent. Claimed only for a function's own names, when every value the name\n"
        "is bound to has a certain type and no other scope writes it (`nonlocal`): a module or class\n"
        "variable is state other code rebinds out of sight (`mod.X = ...`, `self.x = ...`)."
    ),
    UNUSED_UNION_MEMBER: (
        "A union member no value ever is (`label: int | str = 3`, never a `str`) is dead weight every\n"
        "reader has to consider. Drop it. Claimed under the same conditions as LVA008."
    ),
    LONG_TUPLE: (
        "A fixed-length tuple listing more than `max-length` types (4 by default) leaves every reader\n"
        "counting positions: what's `row[3]`? Name the fields instead, with a `NamedTuple` or a\n"
        "dataclass. `tuple[int, ...]` (any length) isn't a list of positions, so it's never counted."
    ),
    CAN_BE_FINAL: (
        "A local bound exactly once, by a plain `name = value` outside any loop, and never rebound\n"
        "(not from a nested function either) could say so: `limit: Final = 10`. Off unless selected\n"
        "by its full code (`--extend-select LVA012`): most locals are bound once."
    ),
    UNANNOTATED_ATTRIBUTE: (
        "An instance attribute a plain class's method first stores (`self.count = 0`), declared\n"
        "nowhere in the class, is typed by whatever a type checker infers from that store. Annotate\n"
        "it there: `self.count: int = 0`. Off unless selected by its full code (`--extend-select LVA013`)."
    ),
    UNANNOTATED_RETURN: (
        "A plain function with no return annotation leaves its callers to whatever a type checker\n"
        "infers. `--fix` writes what its own `return`s give (`-> int`), or `-> None` for one that\n"
        "returns nothing. Off unless selected by its full code (`--extend-select LVA014`): ruff's ANN201\n"
        "reports it too; this is for the fix."
    ),
    UNANNOTATED_PARAMETER: (
        "A parameter with no annotation leaves the function's body to whatever a type checker\n"
        "infers of it. `--fix` writes what typed it from outside, a guess: what every call passes it,\n"
        "the one class with every member the function reads of it, its pytest fixture's value, or\n"
        "the one type the checked files annotate its name with; else, certain, its literal default's\n"
        "(`x=0` an `int`). Off unless selected by its full code (`--extend-select LVA015`): ruff's\n"
        "ANN001 reports it too; this is for the fix."
    ),
    UNNAMED_LITERAL: (
        "A string literal written where it's used (compared by `==` or `in`, matched by a `case`,\n"
        "passed to a call, subscripted with, returned, or joined by `+` or `%`) is a value with no\n"
        "name: each copy is typed again by hand, and no type checker holds them to each other. Name\n"
        "it once, as a `Final` constant, an enum's member or a module's constant (an upper-case name\n"
        "bound once), and use the name. Left alone: annotations' strings, what makes a type\n"
        '(`TypeVar("T")`), dunder names, a `%` format\'s template, and a string of one character or\n'
        "none. Off unless selected by its full code (`--extend-select LVA017`). It has no `--fix`,\n"
        "which would have to name the constant."
    ),
}


# What a traced run reports (`python -m constricter.trace --check`), which no check does.
_TRACED_MESSAGE: Final = "an annotation a traced run's value differed from"
_TRACED_WHY: Final = (
    "A run of the code (its tests, say) held each annotated parameter, local and return to what\n"
    "it was bound to, and one value wasn't what the annotation says: `count: int` given a `str`.\n"
    "Fix the annotation or the value. A cast narrowing a value on purpose to the part the code uses\n"
    "(a JSON document read as a `TypedDict`) can say so: `# noqa: LVA016` on its line."
)
_TRACED_BY: Final = "reported by `python -m constricter.trace --check` alone"


def explain(code: str) -> str:
    """Explain `code`.

    Returns:
      Its message, rationale and the levels that report it; for `TRACED`, what reports it.

    """
    if code == TRACED:
        return f"{code}: {_TRACED_MESSAGE}\n\n{_TRACED_WHY}\n\n{_TRACED_BY}\n"
    offence: Offence = Offence(1, 0, _NAME, code)
    levels: list[str] = [
        f"{level.name.lower()}: {'error' if offence.is_error(level) else 'warning'}"
        for level in Level
        if offence.is_reported(level)
    ]
    message: str = MESSAGES[code].format(name=_NAMED, detail="T")
    selected: str = " (only when selected)" if code in OPT_IN else ""
    return f"{code}: {message}\n\n{_WHY[code]}\n\n{', '.join(levels)}{selected}\n"
