"""The corpus catalog: its sets, the tiers and groups they make, and where a corpus comes from."""

import tomllib
from pathlib import Path
from typing import Final, TypeAlias, cast

import pytest

from constricter.source.words import UTF8
from tests.corpus import __main__ as runner
from tests.corpus import catalog, corpus_sources, corpus_suite, trees
from tests.corpus.corpus_sources import Source
from tests.corpus.run_config import Run, read_command

_CORPUS: Final = "corpus"
_DEPENDENCY_GROUPS: Final = "dependency-groups"
_REL_PREFIX: Final = "rel_"
_TWISTED: Final = "twisted"

_FETCH: Final = "fetch"
_OWN_ENVIRONMENT: Final = "own_environment"

_MATPLOTLIB: Final = "matplotlib"
_PIP: Final = "pip"
_READTHEDOCS: Final = "readthedocs"
_HEALTHCHECKS: Final = "healthchecks"
_STDLIB: Final = "standard library"

_GROUPS: Final = ("fast-small", "fast-large", "slow-small", "slow-large")  # by size and time
_PIN: Final = "=="  # a `corpus` group entry pinned to one version
_Group: TypeAlias = list[str | dict[str, str]]  # a dependency group: pins, and the groups it includes
_Made: TypeAlias = tuple[Path, tuple[str, ...]]  # an environment made: where, and what it requires


def test_the_catalog_expands_sets_and_refuses_a_name_it_hasnt() -> None:
    """A set stands for its corpora, each named once, in order."""
    known: catalog.Catalog = catalog.load()
    assert known.names(["pydantic", catalog.ORIGINAL])[:2] == ["pydantic", "standard library"]
    assert len(known.names([catalog.ORIGINAL, "pip"])) == len(known.sets[catalog.ORIGINAL])
    assert all(name in known.entries for name in known.sets[catalog.ORIGINAL])
    here: catalog.Entry = known.entry(str(Path(__file__).parent))
    assert (here.name, here.suite, known.names([here.path])) == ("corpus", None, [here.path])
    assert known.entry(_PIP) is known.entries[_PIP]
    with pytest.raises(ValueError, match="'numpy' is no directory, and no corpus or set"):
        _ = known.names(["numpy"])


def test_the_tiers_hold_each_other_and_the_groups_split_every_corpus() -> None:
    """`original` within `super` within `mega`, every corpus; each corpus in one group of size and time."""
    known: catalog.Catalog = catalog.load()
    original: list[str] = known.names([catalog.ORIGINAL])
    fast: list[str] = known.names([catalog.SUPER])
    every: list[str] = known.names([catalog.MEGA])
    assert set(original) < set(fast) < set(every) == set(known.entries)
    grouped: list[str] = known.names(list(_GROUPS))
    assert sorted(grouped) == sorted(known.entries)
    assert sum(len(known.names([group])) for group in _GROUPS) == len(grouped)
    assert known.names([catalog.SUPER], [catalog.ORIGINAL]) == [name for name in fast if name not in original]


def test_a_set_that_names_itself_is_refused() -> None:
    """Through another set as well as directly."""
    looped: catalog.Catalog = catalog.Catalog({}, {"a": ["b"], "b": ["a"]})
    with pytest.raises(ValueError, match="names itself, by a > b > a"):
        _ = looped.names(["a"])


def test_a_command_leaves_out_a_corpus_a_set_or_a_run_files(tmp_path: Path) -> None:
    """`--minus NAME`, or `--minus RUN.toml`: that run's corpora."""
    assert runner.commanded(Run(), read_command(["--minus", catalog.ORIGINAL], run_file=False)).minus == (
        catalog.ORIGINAL,
    )
    less: Path = tmp_path / "less.toml"
    _ = less.write_text('[corpora]\ninclude = ["pip", "twisted"]\n', encoding=UTF8)
    run: Run = runner.commanded(
        Run(include=(catalog.SUPER,)),
        read_command(["--minus", str(less)], run_file=False),
    )
    assert run.minus == ("pip", "twisted")
    known: catalog.Catalog = catalog.load()
    left: list[str] = [name for name in known.names([catalog.SUPER]) if name not in run.minus]
    assert known.names(list(run.include), list(run.minus)) == left
    assert len(left) == len(known.names([catalog.SUPER])) - len(run.minus)


def test_the_standard_library_is_cpythons_source(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    """Its `Lib`, fetched as an sdist is: not the running Python's, which may lack its tests."""
    entry: catalog.Entry = catalog.load().entry(_STDLIB)
    source: Source = cast("Source", entry.source)
    assert source.url == f"https://www.python.org/ftp/python/{entry.version}/Python-{entry.version}.tar.xz"
    assert source.package == f"Python-{entry.version}/Lib"
    fetched: list[str] = []

    def fetch(name: str, *, sources: dict[str, Source]) -> Path:
        fetched.append(name)
        return tmp_path / sources[name].package

    made: list[_Made] = []

    def environment(root: Path, requires: tuple[str, ...]) -> Path:
        made.append((root, requires))
        return root / ".venv"

    monkeypatch.setattr(corpus_sources, _FETCH, fetch)
    monkeypatch.setattr(corpus_suite, _OWN_ENVIRONMENT, environment)
    tree: trees.Tree = trees.found(entry)
    assert (tree.root, tree.version, tree.base, fetched) == (
        tmp_path / source.package,
        "3.14.7",
        None,
        [entry.name],
    )
    assert corpus_sources.pinned()[_PIP].url.startswith(corpus_sources.FILES)
    # An environment of its own beside the unpacked source, with what it requires: nothing.
    unpacked: Path = corpus_sources.WORK / f"{entry.name}-{entry.version}"
    assert (tree.environment, made) == (unpacked / ".venv", [(unpacked, ())])
    assert trees.found(entry, install=False).environment is None
    assert len(made) == 1


def test_a_corpus_with_no_checkout_requires_what_its_environment_installs() -> None:
    """Itself, where it installs on this Python, which brings what it depends on; else those alone."""
    pinned: dict[str, Source] = corpus_sources.pinned()
    assert pinned[_MATPLOTLIB].requires == (f"matplotlib=={pinned[_MATPLOTLIB].version}",)
    assert pinned[_TWISTED].requires == ("zope.interface",)
    assert pinned[_PIP].requires == ()
    # An application checked alone: its suite's pinned test requirements, as its tests would have them.
    assert pinned[_READTHEDOCS].requires == ("-r", "readthedocs.org-2026.12.15/requirements/testing.txt")


def test_a_django_suite_run_by_manage_py_is_traced_by_its_script() -> None:
    """`manage.py test` isn't pytest's: its `script` is what a traced run runs."""
    suite: catalog.Suite = cast("catalog.Suite", catalog.load().entries[_HEALTHCHECKS].suite)
    assert suite.script == ("manage.py", "test")
    assert corpus_suite.traceable(suite)
    assert suite.copied == ("CHANGELOG.md",)  # what its settings read: a fix's copy takes it too


def test_an_installed_corpus_is_the_version_the_corpus_group_pins() -> None:
    """`pyproject.toml`'s `corpus` group and the catalog name one version of each, the suite's tag too."""
    project: dict[str, dict[str, _Group]] = tomllib.loads(  # noqa: LVA016
        (Path(__file__).parents[2] / "pyproject.toml").read_text(encoding=UTF8),
    )
    pinned: dict[str, str] = dict(
        cast("tuple[str, str]", tuple(each.split(_PIN)))
        for each in project[_DEPENDENCY_GROUPS][_CORPUS]
        if isinstance(each, str) and _PIN in each
    )
    known: catalog.Catalog = catalog.load()
    checked: dict[str, str] = {name: pin for name, pin in pinned.items() if name in known.entries}
    assert set(checked) == {"django", "pandas", "pydantic", "sqlalchemy"}
    assert {name: known.entries[name].version for name in checked} == checked
    tags: dict[str, str] = {name: cast("catalog.Suite", known.entries[name].suite).tag for name in checked}
    assert {
        name: tag.removeprefix(_REL_PREFIX).removeprefix("v").replace("_", ".") for name, tag in tags.items()
    } == checked
