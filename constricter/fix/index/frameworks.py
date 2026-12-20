"""Which checked classes a framework's query convention types: Django's models, Flask-SQLAlchemy's.

A class is a Django model where a line of its bases, followed through the checked files, reaches a
class whose path is under `django.db.models` or `django.contrib` (`models.Model`, `AbstractUser`):
in sight (an installed Django) or not. It's a Flask-SQLAlchemy model where one reaches a
`<handle>.Model` whose handle its module, or the module it's imported from, binds to a
`flask_sqlalchemy.SQLAlchemy()` (`Module.flask_handles`). `values.queries` types the calls on
their managers and queries.
"""

from collections.abc import Mapping
from typing import Final

from constricter.fix.index import plain
from constricter.fix.index.modules import Module
from constricter.fix.index.project import DEPTH
from constricter.fix.values import classvars
from constricter.fix.values.queries import DJANGO, FLASK

_DJANGO_PATHS: Final = ("django.db.models.", "django.contrib.")
_MODEL: Final = ".Model"
_DOT: Final = "."


def framework(modules: Mapping[str, Module], defined: tuple[Module, str], depth: int = DEPTH) -> str | None:
    """Name the framework whose models a class is one of, by its bases (see the module's docstring).

    Returns:
      `queries.DJANGO`, `queries.FLASK`, or `None`.

    """
    module: Module
    name: str
    module, name = defined
    if depth <= 0 or name not in module.bases:
        return None
    base: str
    for base in module.bases[name]:
        if base == classvars.SPECIAL:
            continue
        path: str = plain.resolved(modules, module, base)
        if path.startswith(_DJANGO_PATHS):
            return DJANGO
        if _flask_model(modules, module, path):
            return FLASK
        where: str
        called: str
        where, _, called = path.rpartition(_DOT)
        onward: Module | None = modules.get(where)
        found: str | None = (
            None
            if onward is None or onward.installed or called not in onward.bases
            else framework(modules, (onward, called), depth - 1)
        )
        if found is not None:
            return found
    return None


def _flask_model(modules: Mapping[str, Module], module: Module, path: str) -> bool:
    """Check whether a base's path is a Flask-SQLAlchemy instance's `Model`: `db.Model`, `pkg.db.Model`.

    Returns:
      Whether it is: its handle bound to `SQLAlchemy()` in the module it's from, or `module` itself.

    """
    if not path.endswith(_MODEL):
        return False
    handle: str = path.removesuffix(_MODEL)
    where: str
    bound: str
    where, _, bound = handle.rpartition(_DOT)
    holder: Module | None = modules.get(where) if where else module
    return holder is not None and bound in holder.flask_handles
