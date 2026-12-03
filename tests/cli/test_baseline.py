"""Baseline files, as they're written and matched (constricter.cli.baseline)."""

from pathlib import Path

from constricter.cli import baseline
from constricter.offences import Offence


def test_a_baseline_is_indented_json_ending_each_line_in_lf(tmp_path: Path) -> None:
    """The file is JSON indented by two, its files and entries sorted, with LF on every platform."""
    file: Path = tmp_path / "baseline.json"
    found: dict[str, list[Offence]] = {
        "b.py": [Offence(1, 0, "x"), Offence(2, 0, "x")],
        "a.py": [Offence(1, 0, "y")],
        "c.py": [],
    }
    assert baseline.write(file, found) == len(found["a.py"]) + len(found["b.py"])
    expected: bytes = (
        b'{\n  "version": 1,\n  "offences": {\n'
        b'    "a.py": {\n      "LVA001 y": 1\n    },\n'
        b'    "b.py": {\n      "LVA001 x": 2\n    }\n'
        b"  }\n}\n"
    )
    assert file.read_bytes() == expected


def test_an_entry_covers_as_many_offences_as_it_counts() -> None:
    """A count of two covers the first two of a name's offences: the third is kept, and what has no entry."""
    offences: list[Offence] = [Offence(1, 0, "x"), Offence(2, 0, "x"), Offence(3, 0, "x"), Offence(4, 0, "y")]
    assert baseline.remaining(offences, {"LVA001 x": 2}) == ([Offence(3, 0, "x"), Offence(4, 0, "y")], 2)
