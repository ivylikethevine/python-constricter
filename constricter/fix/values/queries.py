"""What a framework's queries give, by its convention: Django's managers, Flask-SQLAlchemy's `query`.

`Book.objects.get(...)`, on a class `index.frameworks` finds a Django model, is a `Book`; through
any of the query set's own methods first (`Book.objects.filter(...).first()`, a `Book | None`).
`Book.query.filter_by(...).first()`, on a Flask-SQLAlchemy model, the same. Each is a guess, as a
custom manager or query class may give something else, unless what's installed types the call by
its own rule (`qs.get()` on a parameter `QuerySet[Book]`, with django-stubs). A Django query set is
written `QuerySet[Book]` only where the module imports Django's `QuerySet`, as it names it then.
"""

import ast
from collections.abc import Mapping
from typing import Final, NamedTuple

from constricter.fix.core.known import Guarded, ImportPlan, Inference, Known
from constricter.source.annotations import dotted

DJANGO: Final = "django"
FLASK: Final = "flask-sqlalchemy"
FRAMEWORK: Final = "framework"  # the fix kind
_QUERY_SET: Final = "QuerySet"
_DJANGO_QUERY_SETS: Final = frozenset({"django.db.models.QuerySet", "django.db.models.query.QuerySet"})


class _Convention(NamedTuple):
    """A framework's queries: what reaches a model's, what gives one back, and what each other gives.

    `roots`: the model's attributes that are its managers or its query. `same`: the methods giving
    the same query back, narrowed or ordered. `gives`: each method giving one model, perhaps none, or
    a fixed type, `{}` the model.
    """

    roots: frozenset[str]
    same: frozenset[str]
    gives: Mapping[str, str]


QUERY_SET_OF: Final = f"{_QUERY_SET}[{{}}]"  # a Django query set of a model, the model as `{}`


_CONVENTIONS: Final = {
    DJANGO: _Convention(
        frozenset({"objects", "_default_manager"}),
        frozenset(
            {
                "all",
                "filter",
                "exclude",
                "order_by",
                "select_related",
                "prefetch_related",
                "only",
                "defer",
                "distinct",
                "none",
                "using",
                "reverse",
                "annotate",
                "alias",
                "select_for_update",
            },
        ),
        {
            "get": "{}",
            "create": "{}",
            "latest": "{}",
            "earliest": "{}",
            "first": "{} | None",
            "last": "{} | None",
            "count": "int",
            "exists": "bool",
            "update": "int",
        },
    ),
    FLASK: _Convention(
        frozenset({"query"}),
        frozenset(
            {
                "filter",
                "filter_by",
                "order_by",
                "limit",
                "offset",
                "join",
                "outerjoin",
                "options",
                "distinct",
            },
        ),
        {
            "one": "{}",
            "first_or_404": "{}",
            "get_or_404": "{}",
            "one_or_404": "{}",
            "first": "{} | None",
            "one_or_none": "{} | None",
            "get": "{} | None",
            "all": "list[{}]",
            "count": "int",
        },
    ),
}
DJANGO_SAME: Final = _CONVENTIONS[DJANGO].same  # a Django query set's methods giving one back
DJANGO_GIVES: Final = _CONVENTIONS[DJANGO].gives  # and those giving the model, or a fixed type


def chained(value: ast.expr, known: Known, declared: Mapping[str, str]) -> Inference | None:
    """Type a call on a model's manager or query, by its framework's convention (see the docstring).

    `declared`: what the scope's names are typed as (a local `QuerySet[Book]`).

    Returns:
      The inference, a guess; `None` for any other value, or a method the convention doesn't type.

    """
    if not known.frameworks or not (isinstance(value, ast.Call) and isinstance(value.func, ast.Attribute)):
        return None
    source: tuple[str, str] | None
    if (source := _source(value.func.value, known, declared)) is None:
        return None
    framework: str
    model: str
    framework, model = source
    method: str = value.func.attr
    convention: _Convention = _CONVENTIONS[framework]
    text: str | None = convention.gives.get(method)
    if text is None and framework == DJANGO and isinstance(value.func.value, ast.Attribute):
        # A custom manager's or query set's own method, by what its body returns (`Module.queries`).
        text = known.queries.get(model, {}).get(method)
    if text is None and method in convention.same and framework == DJANGO:
        text = QUERY_SET_OF
    if text == QUERY_SET_OF and not _query_set_named(known):
        return None
    if text is None:
        return None
    reason: str = f"{framework}'s `{model}` query's `{method}()`"
    return Inference(text.format(model), reason, frozenset({FRAMEWORK}))


def _source(receiver: ast.expr, known: Known, declared: Mapping[str, str]) -> tuple[str, str] | None:
    """Find the model whose manager or query `receiver` is, and its framework.

    `Book.objects`, `Book.query`; a call of its query's own methods on one; a local typed
    `QuerySet[Book]`.

    Returns:
      The framework and the model as the module spells it, or `None`.

    """
    model: ast.expr
    attr: str
    name: str
    inner: ast.expr
    match receiver:
        case ast.Attribute(value=model, attr=attr):
            return _rooted(model, attr, known)
        case ast.Call(func=ast.Attribute(value=inner, attr=attr)):
            found: tuple[str, str] | None = _source(inner, known, declared)
            return found if found is not None and attr in _CONVENTIONS[found[0]].same else None
        case ast.Name(id=name) if name in declared:
            return _typed_query_set(declared[name], known)
        case _:
            return None


def _rooted(model: ast.expr, attr: str, known: Known) -> tuple[str, str] | None:
    """Read `model.attr` as a framework's model's manager or query: `Book.objects`, `Book.query`.

    Returns:
      The framework and the model as the module spells it, or `None`.

    """
    spelled: str | None = dotted(model)
    framework: str | None = None if spelled is None else known.frameworks.get(spelled)
    if spelled is None or framework is None or attr not in _CONVENTIONS[framework].roots:
        return None
    return framework, spelled


def _typed_query_set(annotation: str, known: Known) -> tuple[str, str] | None:
    """Read a local's annotation as a Django query set of a model: `QuerySet[Book]`.

    Returns:
      Django and the model; `None` for any other annotation.

    """
    if not annotation.startswith(f"{_QUERY_SET}[") or not annotation.endswith("]"):
        return None
    model: str = annotation[len(_QUERY_SET) + 1 : -1]
    return (DJANGO, model) if known.frameworks.get(model) == DJANGO and _query_set_named(known) else None


def _query_set_named(known: Known) -> bool:
    """Check whether the module names Django's `QuerySet` as `QuerySet`, by its import or one to add.

    The index offers one for type checking where django-stubs makes the class generic
    (`across._query_set`).

    Returns:
      Whether it does.

    """
    plan: ImportPlan | None = known.names.plan
    return plan is not None and _plan_names_query_set(plan)


def _plan_names_query_set(plan: ImportPlan) -> bool:
    """Check whether an import plan binds `QuerySet` to Django's, or offers that import for type checking.

    Returns:
      Whether it does.

    """
    guarded: Guarded | None = plan.guarded.get(_QUERY_SET)
    offered: str | None = None if guarded is None else ".".join(part for part in guarded.origin if part)
    return plan.bound.get(_QUERY_SET) in _DJANGO_QUERY_SETS or offered in _DJANGO_QUERY_SETS
