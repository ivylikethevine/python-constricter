"""The stub distributions that would type an untyped package's calls (`distributions`, `stdlib.stub_set`)."""

import json
from pathlib import Path
from typing import Final, cast

import pytest

from constricter.fix.libraries.stdlib import stub_set
from stdlib_tables.distributions import KNOWN, RECORD, main, read, stub_sets


def _file(path: Path, text: str = "") -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    _ = path.write_text(text, encoding="utf-8")


def _typeshed(root: Path) -> Path:
    """Lay out a typeshed of four stub sets under `root`.

    Returns:
      It.

    """
    stubs: Path = root / "stubs"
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
    return root


_GIVEN: Final = "abc"  # a commit `--commit` names
_BUNDLED: Final = "def"  # and one a copy's `commit.txt` holds
_USAGE: Final = 2  # argparse's exit status for a usage error
_SHA1: Final = 40  # a whole commit's hex digits
_COVERED: Final[dict[str, str]] = {
    "yaml": "types-PyYAML",
    "six": "types-six",
    "google.protobuf": "types-protobuf",
    "google._upb": "types-protobuf",
}


def test_each_stub_set_covers_its_modules(tmp_path: Path) -> None:
    """A package, a module, a namespace package's packages; an obsolete set and `@tests` left out."""
    assert read(_typeshed(tmp_path)) == _COVERED


def test_the_record_is_read_at_its_commit_and_known_packages_win(tmp_path: Path) -> None:
    """`--commit`, else the copy's `commit.txt`; one entry a line; `KNOWN` over a set of the same module."""
    typeshed: Path = _typeshed(tmp_path / "typeshed")
    record: Path = tmp_path / "stub_sets.json"
    assert main([str(typeshed), "--commit", _GIVEN], record) == 0
    assert json.loads(record.read_bytes()) == {"typeshed": _GIVEN, "modules": _COVERED}
    assert record.read_text(encoding="utf-8").count("\n") == len(_COVERED) + 5
    _file(typeshed / "commit.txt", f"{_BUNDLED}\n")
    _file(typeshed / "stubs" / "pandas" / "METADATA.toml", 'version = "1.*"\n')
    _file(typeshed / "stubs" / "pandas" / "pandas" / "__init__.pyi")
    assert main([str(typeshed)], record) == 0
    assert json.loads(record.read_bytes())["typeshed"] == _BUNDLED
    assert stub_sets(record) == {**_COVERED, **KNOWN}


def test_a_copy_with_no_commit_is_refused(tmp_path: Path) -> None:
    """Without `--commit` or a `commit.txt`, nothing is written and the usage error says why."""
    record: Path = tmp_path / "stub_sets.json"
    refused: pytest.ExceptionInfo[SystemExit]
    with pytest.raises(SystemExit) as refused:
        _ = main([str(_typeshed(tmp_path))], record)
    assert refused.value.code == _USAGE
    assert not record.exists()


def test_the_tracked_record_has_its_commit() -> None:
    """The record the tables read: a typeshed commit, whole, and the sets' modules."""
    recorded: dict[str, str | dict[str, str]] = cast(
        "dict[str, str | dict[str, str]]",
        json.loads(RECORD.read_bytes()),
    )
    commit: str | dict[str, str] = recorded["typeshed"]
    assert isinstance(commit, str)
    assert len(commit) == _SHA1
    assert all(value.startswith("types-") for value in stub_sets().values() if value not in KNOWN.values())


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
