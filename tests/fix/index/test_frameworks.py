"""A framework's query convention: Django's managers, Flask-SQLAlchemy's `Model.query`."""

import json
import textwrap
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8
from tests.fix.index import written

_Json: TypeAlias = dict[str, object]

_MODELS: Final = """
from django.db import models


class Base(models.Model):
    pass


class Check(Base):
    pass


class Plain:
    objects = None
"""
_VIEWS: Final = """
from django.db.models import QuerySet

from pkg.models import Check, Plain


def view(code: str) -> None:
    got = Check.objects.get(code=code)
    made = Check.objects.create(code=code)
    first = Check.objects.filter(code=code).order_by("code").first()
    counted = Check.objects.filter(code=code).count()
    there = Check.objects.exists()
    narrowed = Check.objects.filter(code=code)
    later = narrowed.last()
    custom = Check.objects.for_user(code)
    listed = Check.objects.values_list("code")
    other = Plain.objects.get(code=code)
    kept: QuerySet[Check] = Check.objects.all()
    kept_count = kept.count()
    kept_first = kept.first()
    print(got, made, first, counted, there, narrowed, later, custom, listed, other, kept_count, kept_first)


def action(rows: QuerySet[Check], code: str) -> None:
    picked = rows.get()
    changed = rows.update(code="")
    upper = code.upper()
    initial = code[0].upper()
    print(picked, changed, upper, initial)
"""
_UNNAMED: Final = """
from pkg.models import Check


def view(code: str) -> None:
    narrowed = Check.objects.filter(code=code)
    print(narrowed)
"""
_DB: Final = """
from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()
picked = [SQLAlchemy][0]()  # a callee that isn't a name: not read as one
other = Elsewhere()  # one the module doesn't import
"""
_TABLES: Final = """
from pkg.db import db


class User(db.Model):
    pass
"""
_ROUTES: Final = """
from pkg.tables import User


def route(name: str) -> None:
    found = User.query.filter_by(name=name).first()
    one = User.query.filter_by(name=name).one()
    every = User.query.order_by(User.name).all()
    counted = User.query.count()
    print(found, one, every, counted)
"""


def _write(path: Path, source: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")


def _fixes(root: Path, capsys: pytest.CaptureFixture[str], file: str) -> dict[str, tuple[str | None, bool]]:
    """Check `root` in one process, with guesses.

    Returns:
      Each name `file` binds, its fix's annotation, and whether it's a guess.

    """
    _ = cli.main(["--format=json", "--jobs=1", "--unsafe-fixes", str(root)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    found: dict[str, tuple[str | None, bool]] = {}
    result: _Json
    for result in results:
        if str(result["path"]).endswith(file):
            fix: _Json | None = cast("_Json | None", result["fix"])
            found[str(result["message"]).split("'")[1]] = (
                None if fix is None else cast("str", fix["annotation"]),
                fix is not None and bool(fix["unsafe"]),
            )
    return found


def test_a_django_managers_queries_are_typed_by_the_model(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Through the model's bases, as guesses; a query set only where `QuerySet` is imported."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("models", _MODELS), ("views", _VIEWS), ("unnamed", _UNNAMED)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys, "views.py") == {
        "got": ("Check", True),
        "made": ("Check", True),
        "first": ("Check | None", True),
        "counted": ("int", True),
        "there": ("bool", True),
        "narrowed": ("QuerySet[Check]", True),
        "later": ("Check | None", True),
        "custom": (None, False),  # a custom manager's method
        "listed": (None, False),  # rows, not models
        "other": (None, False),  # no model
        "kept_count": ("int", True),  # on a local annotated by hand, still the convention's guess
        "kept_first": ("Check | None", True),
        "picked": ("Check", True),  # and on a parameter
        "changed": ("int", True),
        "upper": ("str", False),  # a local of no query set's: the method's own type
        "initial": ("str", False),  # nor a subscript's
    }
    assert _fixes(tmp_path, capsys, "unnamed.py") == {"narrowed": (None, False)}


# django-stubs, as much as a query set needs: `QuerySet` generic, re-exported by `django.db.models`.
_STUBS: Final = {
    "django-stubs/__init__.pyi": "",
    "django-stubs/db/__init__.pyi": "",
    "django-stubs/db/models/__init__.pyi": (
        "from .base import Model as Model\nfrom .query import QuerySet as QuerySet\n"
    ),
    "django-stubs/db/models/base.pyi": "class Model: ...\n",
    "django-stubs/db/models/query.pyi": """
        from typing import Generic, TypeVar

        _T = TypeVar("_T")

        class QuerySet(Generic[_T]):
            def first(self) -> _T | None: ...
    """,
    "django-stubs/db/models/manager.pyi": """
        from typing import Generic, TypeVar

        from django.db.models.query import QuerySet

        _T = TypeVar("_T")

        class Manager(QuerySet[_T]): ...
    """,
    "django-stubs/shortcuts.pyi": """
        from typing import Any, TypeVar

        from django.db.models.base import Model
        from django.db.models.manager import Manager
        from django.db.models.query import QuerySet

        _T = TypeVar("_T", bound=Model)

        def get_object_or_404(
            klass: type[_T] | Manager[_T] | QuerySet[_T], *args: Any, **kwargs: Any
        ) -> _T: ...
    """,
}
_FOUND: Final = """
from django.shortcuts import get_object_or_404

from pkg.models import Check


def view(code: str) -> None:
    found = get_object_or_404(Check.objects.filter(code=code))
    print(found)
"""


def test_a_query_set_is_imported_for_type_checking_where_django_stubs_make_it_generic(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """With django-stubs installed, a module that imports no `QuerySet` gets one for type checking."""
    written.site(tmp_path, _STUBS, monkeypatch)
    name: str
    source: str
    for name, source in (("__init__", ""), ("models", _MODELS), ("unnamed", _UNNAMED)):
        _write(tmp_path / "project" / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path / "project", capsys, "unnamed.py") == {"narrowed": ("QuerySet[Check]", True)}


def test_a_query_set_passed_binds_its_model(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`get_object_or_404(Check.objects.filter(...))`: its `QuerySet[_T]` parameter binds `_T` to `Check`."""
    written.site(tmp_path, _STUBS, monkeypatch)
    name: str
    source: str
    for name, source in (("__init__", ""), ("models", _MODELS), ("found", _FOUND)):
        _write(tmp_path / "project" / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path / "project", capsys, "found.py") == {"found": ("Check", True)}


def test_a_flask_sqlalchemy_models_query_is_typed_by_the_model(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Under a `db.Model` whose `db` is a `SQLAlchemy()`, imported from another file."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("db", _DB), ("tables", _TABLES), ("routes", _ROUTES)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys, "routes.py") == {
        "found": ("User | None", True),
        "one": ("User", True),
        "every": ("list[User]", True),
        "counted": ("int", True),
    }
