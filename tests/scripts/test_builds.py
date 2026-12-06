"""The tools that build and compare compiled wheels: `compiled_compare`, `compiled_venv`, `mypyc_trial`."""

import json
import subprocess
from pathlib import Path
from typing import Final

import pytest

from constricter.source.words import UTF8
from scripts import compiled_compare, compiled_venv, mypyc_trial

_COMPILED: Final = "compiled"
_PURE: Final = "pure"
_RAN: Final = "ran"
_RUN: Final = "run"
_TREE: Final = "tree"

_FAILED: Final = 2  # a failed command's status


def test_the_first_differing_finding_is_named() -> None:
    """Both listings' counts, then the first pair that differs."""
    one: str = json.dumps([{"code": "LVA001"}, {"code": "LVA002"}])
    other: str = json.dumps([{"code": "LVA001"}, {"code": "LVA003"}, {"code": "LVA004"}])
    assert compiled_compare.first_difference(one, other).split("; ") == [
        "  2 and 3 findings",
        "first differing: ({'code': 'LVA002'}, {'code': 'LVA003'})",
    ]


def test_both_builds_check_each_tree_and_a_difference_exits_one(
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """The compiled build's site goes first on `PYTHONPATH`; this checkout's runs with none."""
    sites: list[str] = []

    def run(site: str, tree: str, jobs: str, *, fix: bool) -> tuple[float, str]:
        assert (jobs, fix, Path(tree).is_absolute()) == ("4", False, True)
        sites.append(site)
        return 1.0, json.dumps([site])

    monkeypatch.setattr(compiled_compare, _RUN, run)
    assert compiled_compare.main(["SITE", "tree", "--runs", "2", "--jobs", "4"]) == 1
    assert sites == ["", "", "SITE", "SITE"]
    assert capsys.readouterr().out.splitlines() == [
        "tree: interpreted 1.0s, compiled 1.0s (1.00x), OUTPUT DIFFERS",
        "  1 and 1 findings; first differing: ('', 'SITE')",
    ]


def test_a_run_that_fails_stops_the_comparison(monkeypatch: pytest.MonkeyPatch) -> None:
    """An exit past 2 is a crash, not a finding."""

    def crashed(*_: object, **_options: object) -> subprocess.CompletedProcess[str]:
        assert _options
        return subprocess.CompletedProcess([], 3, "", "Traceback")

    monkeypatch.setattr(subprocess, _RUN, crashed)
    with pytest.raises(SystemExit, match="exited 3"):
        _ = compiled_compare.run("", _TREE, "1", fix=True)


def test_each_build_is_made_built_then_synced_then_installed(
    monkeypatch: pytest.MonkeyPatch,
    tmp_path: Path,
) -> None:
    """The compiled build alone asks for mypyc; a build that leaves no wheel fails."""
    ran: list[list[str]] = []

    def recorded(command: list[str], environment: dict[str, str] | None = None) -> int:
        ran.append(command)
        if environment is not None and {"HATCH_BUILD_HOOK_ENABLE_MYPYC"} <= environment.keys():
            ran.append(["mypyc"])
        return 0

    build: compiled_venv.Build = compiled_venv.Build(_COMPILED, tmp_path, tmp_path / "venv", compiled=True)
    monkeypatch.setattr(compiled_venv, _RAN, recorded)
    assert compiled_venv.built(build) == 1
    _ = (tmp_path / "python_constricter-0.4.10-cp314-cp314-linux_x86_64.whl").write_bytes(b"")
    assert compiled_venv.built(build) == 0
    assert ran[1] == ["mypyc"]
    assert ran[-1][:3] == ["uv", "pip", "install"]
    assert compiled_venv.Build(_PURE, tmp_path, tmp_path, compiled=False).pattern.endswith("py3-*.whl")


def test_a_failed_step_stops_the_builds(monkeypatch: pytest.MonkeyPatch) -> None:
    """The pure build's first failed command's status, and nothing after it."""
    ran: list[list[str]] = []

    def failed(command: list[str], environment: dict[str, str] | None = None) -> int:
        assert environment is None or environment
        ran.append(command)
        return _FAILED

    monkeypatch.setattr(compiled_venv, _RAN, failed)
    assert compiled_venv.main() == _FAILED
    assert len(ran) == 1


def test_the_trial_compiles_what_the_hook_compiles(tmp_path: Path) -> None:
    """The hook's packages, less what it excludes, as `pyproject.toml` has them."""
    assert {"constricter/rules"} <= set(mypyc_trial.configured_packages())
    _ = (tmp_path / "pyproject.toml").write_text(
        '[tool.hatch.build.targets.wheel.hooks.mypyc]\ninclude = ["/pkg"]\nexclude = ["/pkg/b.py"]\n',
        encoding=UTF8,
    )
    assert mypyc_trial.configured_packages(tmp_path) == ["pkg"]
    assert mypyc_trial.configured_excludes(tmp_path) == ["pkg/b.py"]
    (tmp_path / "pkg").mkdir()
    name: str
    for name in ("a.py", "b.py", "c.txt"):
        _ = (tmp_path / "pkg" / name).write_text("", encoding=UTF8)
    assert mypyc_trial.compiled(tmp_path, ["pkg"], {"pkg/b.py"}) == ["pkg/a.py"]
    _ = (tmp_path / "pyproject.toml").write_text("[tool]\n", encoding=UTF8)
    assert mypyc_trial.configured_packages(tmp_path) == []
