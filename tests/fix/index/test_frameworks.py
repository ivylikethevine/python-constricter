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


_CUSTOM: Final = """
from django.db import models


class BookQuerySet(models.QuerySet):
    def public(self, user=None):
        queryset = self.filter(public=True)
        if user:
            queryset = self.all()
        return queryset.distinct()

    def newest(self):
        return self.public().order_by("-id").first()

    def joined(self, other):
        return self.public() | self.filter(id=other)

    def counted(self):
        return self.public().count()

    def mixed(self, flag):
        if flag:
            return self.public()
        return []

    def given(self, queryset):
        return queryset.filter(id=1)

    def looped(self):
        found = self.all()
        for found in self.all():
            pass
        return found

    def made(self):
        yield from self.all()

    def bare(self):
        return

    @property
    def decorated(self):
        return self.all()

    def keyed(self):
        key = lambda row: row.id
        return self.all()


class BookManager(models.Manager):
    def live(self):
        return self.get_queryset().filter(live=True)

    def via_super(self):
        return super().get_queryset()

    def outside(self):
        return other().filter()

    def declared(self, code: str) -> "Shelf":
        return self.get(code=code)

    def nothing(self) -> None:
        return None

    def unwritable(self) -> "Nowhere":
        return self.get()


class Book(models.Model):
    objects = BookQuerySet.as_manager()


class Base(models.Model):
    objects = BookManager.from_queryset(BookQuerySet)()

    class Meta:
        abstract = True


class Shelf(Base):
    pass


class Other(BookQuerySet):
    def public(self):
        return 1


class Paper(models.Model):
    objects = Other.as_manager()


class Plain(models.Model):
    objects = make_manager


class Made(models.Model):
    objects = BookManager()


class Stock(models.Model):
    objects = models.Manager()
"""
_CUSTOM_USE: Final = """
from django.db.models import QuerySet

from pkg.models import Book, Made, Paper, Plain, Shelf, Stock


def view(flag: bool) -> None:
    keyed = Book.objects.keyed()
    made_live = Made.objects.live()
    stock = Stock.objects.public()
    declared = Shelf.objects.declared("a")
    nothing = Shelf.objects.nothing()
    unwritable = Shelf.objects.unwritable()
    print(keyed, made_live, stock, declared, nothing, unwritable)
    public = Book.objects.public()
    newest = Book.objects.newest()
    joined = Book.objects.joined(1)
    counted = Book.objects.counted()
    mixed = Book.objects.mixed(flag)
    given = Book.objects.given(None)
    looped = Book.objects.looped()
    made = Book.objects.made()
    bare = Book.objects.bare()
    live = Shelf.objects.live()
    shelved = Shelf.objects.public()
    via_super = Shelf.objects.via_super()
    outside = Shelf.objects.outside()
    paper = Paper.objects.public()
    plain = Plain.objects.public()
    print(public, newest, joined, counted, mixed, given, looped, made, bare)
    print(live, shelved, via_super, outside, paper, plain)
"""


def test_a_custom_managers_methods_are_typed_by_their_returns(
    tmp_path: Path,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Each `return` a query of `self`'s, or what one gives; by `as_manager`, `from_queryset`, a base."""
    name: str
    source: str
    for name, source in (("__init__", ""), ("models", _CUSTOM), ("use", _CUSTOM_USE)):
        _write(tmp_path / "pkg" / f"{name}.py", source)
    assert _fixes(tmp_path, capsys, "use.py") == {
        "keyed": ("QuerySet[Book]", True),  # a lambda's body isn't the method's
        "made_live": ("QuerySet[Made]", True),
        "stock": (None, False),  # Django's own manager
        "declared": ("Shelf", True),  # by its declared return, as this file writes it
        "nothing": (None, False),
        "unwritable": (None, False),  # a name its module doesn't bind
        "public": ("QuerySet[Book]", True),
        "newest": ("Book | None", True),
        "joined": ("QuerySet[Book]", True),
        "counted": ("int", True),
        "mixed": (None, False),  # a list too
        "given": (None, False),  # a parameter's
        "looped": (None, False),  # a loop's target
        "made": (None, False),  # a generator
        "bare": (None, False),
        "live": ("QuerySet[Shelf]", True),  # the manager's, an abstract base's
        "shelved": ("QuerySet[Shelf]", True),  # and its query set's
        "via_super": ("QuerySet[Shelf]", True),
        "outside": (None, False),
        "paper": (None, False),  # defined again, giving something else
        "plain": (None, False),  # no manager made of a class
    }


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
