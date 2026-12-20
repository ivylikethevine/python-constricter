"""What the cross-file tests check a package with: its files written out, then each name's fix."""

import json
import textwrap
from collections.abc import Iterable
from pathlib import Path
from typing import TypeAlias, cast

import pytest

from constricter.cli import command as cli
from constricter.source.words import UTF8

_Json: TypeAlias = dict[str, object]


def package(root: Path, files: Iterable[tuple[str, str]]) -> None:
    """Write each `(name, source)` as `root/pkg/<name>.py`."""
    name: str
    source: str
    for name, source in files:
        path: Path = root / "pkg" / f"{name}.py"
        path.parent.mkdir(parents=True, exist_ok=True)
        _ = path.write_text(textwrap.dedent(source), encoding=UTF8, newline="\n")


def fixes(checked: Path, capsys: pytest.CaptureFixture[str], file: str = "use.py") -> dict[str, str | None]:
    """Check `checked` in one process.

    Returns:
      Each name `file` binds, and its fix's annotation.

    """
    _ = cli.main(["--format=json", "--jobs=1", str(checked)])
    results: list[_Json] = cast("list[_Json]", json.loads(capsys.readouterr().out))
    return {
        str(result["message"]).split("'")[1]: None
        if result["fix"] is None
        else cast("str", cast("_Json", result["fix"])["annotation"])
        for result in results
        if str(result["path"]).endswith(file)
    }
