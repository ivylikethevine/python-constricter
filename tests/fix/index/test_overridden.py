"""What a checked class's subclasses in any checked file bind, which `echoed` reads."""

from pathlib import Path
from typing import Final

from constricter.fix.index import overridden, project
from tests.fix.index import written

_BASE: Final = "class Base:\n    def hook(self, value):\n        return value\n"
_UNDER: Final = (
    "from pkg.base import Base\n\nclass Under(Base):\n    def hook(self, value):\n        return [value]\n"
)


def test_an_index_with_no_memo_works_them_out_each_time(tmp_path: Path) -> None:
    """The same, asked again; and nothing for a file the index doesn't have."""
    written.package(tmp_path, (("__init__", ""), ("base", _BASE), ("under", _UNDER)))
    paths: list[Path] = sorted((tmp_path / "pkg").glob("*.py"))
    catalog: project.Index = project.index(paths)._replace(memo=None)
    base: Path = tmp_path / "pkg" / "base.py"
    assert overridden.overridden(catalog, base) == {"Base": frozenset({"hook"})}
    assert overridden.overridden(catalog, base) == {"Base": frozenset({"hook"})}
    assert not overridden.overridden(catalog, tmp_path / "absent.py")
