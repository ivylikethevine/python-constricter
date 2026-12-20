"""The stub distributions that would type an untyped package's calls (`stub_sets`, `stdlib.stub_set`)."""

from pathlib import Path

from constricter.fix.libraries.stdlib import stub_set
from stdlib_tables.distributions import KNOWN, stub_sets


def _file(path: Path, text: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(text, encoding="utf-8")


def test_each_stub_set_covers_its_modules(tmp_path: Path) -> None:
    """A package, a module, a namespace package's packages; an obsolete set and `@tests` left out."""
    stubs: Path = tmp_path / "stubs"
    _file(stubs / "PyYAML" / "METADATA.toml", 'version = "6.0.*"\n')
    _file(stubs / "PyYAML" / "yaml" / "__init__.pyi")
    _file(stubs / "PyYAML" / "@tests" / "stubtest_allowlist.txt")
    _file(stubs / "six" / "METADATA.toml", 'version = "1.17.*"\n')
    _file(stubs / "six" / "six.pyi")
    _file(stubs / "protobuf" / "METADATA.toml", 'version = "6.*"\n')
    _file(stubs / "protobuf" / "google" / "protobuf" / "__init__.pyi")
    _file(stubs / "protobuf" / "google" / "_upb" / "__init__.pyi")
    _file(stubs / "requests" / "METADATA.toml", 'version = "2.*"\nobsolete-since = "2.34.0"\n')
    _file(stubs / "requests" / "requests" / "__init__.pyi")
    assert stub_sets(tmp_path) == {
        **KNOWN,
        "yaml": "types-PyYAML",
        "six": "types-six",
        "google.protobuf": "types-protobuf",
        "google._upb": "types-protobuf",
    }


def test_a_call_is_matched_by_its_longest_covered_module() -> None:
    """From the generated table: the call's module or a package above it; nothing for one none covers."""
    called: tuple[str, ...] = (
        "yaml.safe_load",
        "google.protobuf.json_format.loads",
        "pandas.read_csv",
        "google",
        "zz_no_stubs_anywhere.load",
    )
    assert {name: stub_set(name) for name in called} == {
        "yaml.safe_load": "types-PyYAML",
        "google.protobuf.json_format.loads": "types-protobuf",
        "pandas.read_csv": "pandas-stubs",
        "google": None,
        "zz_no_stubs_anywhere.load": None,
    }
