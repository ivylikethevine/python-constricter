"""A class's members through every base, across checked files: what `rebound.misread` asks of it."""

from pathlib import Path
from typing import Final

import pytest

from tests.fix.index import written

# Declares its types: its tables hold what `Row` has.
_SITE: Final = {
    "typedrows/__init__.py": """
        class Row:
            def __getitem__(self, key: str) -> int:
                return 0

        class Cell:
            pk: int = 0
    """,
    "typedrows/py.typed": "",
}
_BASES: Final = """
from typedrows import Cell, Row

class Index:
    def __getitem__(self, key: int) -> int:
        return key

class Plain:
    pk: int = 0

class Table(dict):
    pass

class Record(Row):
    pass

class Field(Cell):
    pass
"""
_UNDER: Final = """
from pkg.bases import Index, Plain

class DatetimeIndex(Index):
    pass

class Model(Plain):
    pass
"""
_USE: Final = """
import abc

from pkg.bases import Field, Index, Plain, Record, Table
from pkg.under import DatetimeIndex, Model

class Local(Index):
    pass

class LocalPlain(Plain):
    pass

class Keyed(metaclass=abc.ABCMeta):
    pk: int = 0

def g(resp) -> None:
    dates = DatetimeIndex()
    dates = resp.dates
    print(dates[0])
    build = Model()
    build = resp.data
    print(build["state"])
    local = Local()
    local = resp.local
    print(local[0])
    plain = LocalPlain()
    plain = resp.plain
    print(plain[0])
    keyed = Keyed()
    keyed = resp.keyed
    print(keyed[0])
    table = Table()
    table = resp.table
    print(table["a"])
    record = Record()
    record = resp.record
    print(record["a"])
    field = Field()
    field = resp.field
    print(field["a"])
"""


# Declares no types: a type checker reads its code, a metaclass adding nothing it finds.
_UNTYPED_SITE: Final = {
    "loosemodels/__init__.py": """
        from loosemodels.base import Bag, Model
    """,
    "loosemodels/base.py": """
        from collections import OrderedDict

        class Saved(object):
            def save(self):
                return None

        class Mixin(Saved):
            pass

        class Model(Mixin, Saved, metaclass=type):
            pk = 0

        class Bag(Saved):
            def __getitem__(self, key):
                return key

        class Table(Saved, dict):
            pass

        class Far(OrderedDict):
            pass
    """,
}
_MODELS: Final = """
from loosemodels.base import Bag, Far, Model, Table

class Build(Model):
    state = ""

class Kept(Bag):
    pass

class Listed(Table):
    pass

class Lost(Far):
    pass
"""
_READ: Final = """
from pkg.models import Build, Kept, Listed, Lost

def g(resp) -> None:
    build = Build()
    build = resp.data
    print(build["state"])
    kept = Kept()
    kept = resp.kept
    print(kept[0])
    listed = Listed()
    listed = resp.listed
    print(listed["a"])
    lost = Lost()
    lost = resp.lost
    print(lost["a"])
"""


def test_a_class_under_an_untyped_packages_class_takes_what_its_bodies_bind(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`Build` under an untyped package's `Model` has no `__getitem__`, as a type checker reads it.

    `Kept` has `Bag`'s and `Listed` has `dict`'s, through the package's bodies; `Lost`'s line leaves
    them for a standard-library class, which may have anything.
    """
    written.site(tmp_path, _UNTYPED_SITE, monkeypatch)
    written.package(tmp_path, [("__init__", ""), ("models", _MODELS), ("use", _READ)])
    assert written.fixes(tmp_path / "pkg", capsys) == {
        "build": None,
        "kept": "Kept",
        "listed": "Listed",
        "lost": "Lost",
    }


def test_a_class_under_another_files_base_takes_its_subscript(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """`DatetimeIndex` under `Index` in another file has `__getitem__`; `Model` under `Plain` hasn't.

    So for the file's own classes under them, one under `dict`, and one under a typed installed
    class, whose tables say; a metaclass may give its class anything.
    """
    written.site(tmp_path, _SITE, monkeypatch)
    written.package(tmp_path, [("__init__", ""), ("bases", _BASES), ("under", _UNDER), ("use", _USE)])
    assert written.fixes(tmp_path / "pkg", capsys) == {
        "dates": "DatetimeIndex",
        "build": None,
        "local": "Local",
        "plain": None,
        "keyed": "Keyed",
        "table": "Table",
        "record": "Record",
        "field": None,
    }
