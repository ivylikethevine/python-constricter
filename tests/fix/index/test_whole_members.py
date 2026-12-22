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
