"""The mutation testing tools: `mutation`, `mutants` and `mutant_tests`."""

import ast
import collections
import textwrap
from pathlib import Path
from typing import Final

import pytest

from constricter.source.words import UTF8
from scripts import mutant_tests, mutants, mutation
from scripts.mutants import Change, Module

_ONLY: Final = "only"
_OTHER: Final = "other"

_AVAILABLE: Final = "MemAvailable"
_MISSING: Final = "Missing"
_MODULE: Final = "pkg.mod"
_TESTED: Final = "tested"
_MUTMUT_ENV: Final = Path("mutmut-env")  # mutmut's environment, as `mutation.mutmut_prefix` finds one
_TOTAL: Final = "MemTotal"

_GIB: Final = mutation.GIB // mutation.KIB  # a gibibyte, in `/proc/meminfo`'s kilobytes
_SOURCE: Final = """\
def f(path):
    with open(path, encoding="utf-8") as file:
        return file.read(10)
"""
_MUTANT: Final = """\
def f(path):
    with open(path, encoding=None) as file:
        return file.read(10)
"""


def test_the_workers_are_sized_by_the_cpus_and_the_memory_free(tmp_path: Path) -> None:
    """Two CPUs kept, a tenth of the memory kept, a gibibyte a worker; by the CPUs where memory is unknown."""
    meminfo: Path = tmp_path / "meminfo"
    _ = meminfo.write_text(f"MemTotal: {20 * _GIB} kB\nMemAvailable: {12 * _GIB} kB\n", encoding=UTF8)
    total: int = mutation.memory(_TOTAL, meminfo)
    available: int = mutation.memory(_AVAILABLE, meminfo)
    assert (total, available) == (20 * mutation.GIB, 12 * mutation.GIB)
    assert (mutation.memory(_MISSING, meminfo), mutation.memory(_TOTAL, tmp_path / "none")) == (0, 0)
    sized: tuple[int, ...] = (
        mutation.children(16, total, available),
        mutation.children(4, total, available),
        mutation.children(None, 0, 0),
    )
    assert sized == (10, 2, 1)


def test_a_runs_memory_is_its_processes_and_all_they_started(tmp_path: Path) -> None:
    """Read from `/proc`: each process's parent, and its proportional set size."""
    pid: int
    parent: int
    kilobytes: int
    for pid, parent, kilobytes in ((10, 1, 100), (11, 10, 200), (12, 11, 300)):
        folder: Path = tmp_path / str(pid)
        folder.mkdir()
        _ = (folder / "stat").write_text(f"{pid} (a name) S {parent} 0\n", encoding=UTF8)
        _ = (folder / "smaps_rollup").write_text(f"Pss: {kilobytes} kB\n", encoding=UTF8)
    (tmp_path / "13").mkdir()  # gone as it was read
    found: dict[int, list[int]] = mutation.parents(tmp_path)
    assert (found[1], found[10], found[11]) == ([10], [11], [12])
    held: tuple[int, int] = (mutation.held(10, found, tmp_path), mutation.held(13, found, tmp_path))
    assert held == ((100 + 200 + 300) * mutation.KIB, 0)


def test_mutmuts_settings_take_the_tests_and_the_files_it_cant_mutate() -> None:
    """A list a line, as mutmut reads `setup.cfg`; `only_mutate` only where asked."""
    written: list[str] = mutation.config(["constricter/noqa.py"]).splitlines()
    assert written[:3] == [
        "[mutmut]",
        "source_paths=constricter/",
        "pytest_add_cli_args_test_selection=tests/",
    ]
    assert {
        "do_not_mutate=",
        "    constricter/trace.py",
        "    --deselect=tests/test_trace.py::test_pytest_xdists_workers_are_recorded",
    } <= set(written)
    assert written[-2:] == ["only_mutate=", "    constricter/noqa.py"]
    assert {line for line in mutation.config([]).splitlines() if line.startswith(_ONLY)} == set()


def test_named_mutants_come_from_the_command_and_a_list(tmp_path: Path) -> None:
    """A list's line as `mutmut results` writes it, its ending dropped; a blank line skipped."""
    listed: Path = tmp_path / "names.txt"
    _ = listed.write_text("a.x_f__mutmut_1: survived\n\nb.x_g__mutmut_2\n", encoding=UTF8)
    assert mutation.named(["c.x_h__mutmut_3"], listed) == [
        "c.x_h__mutmut_3",
        "a.x_f__mutmut_1",
        "b.x_g__mutmut_2",
    ]
    assert not mutation.named([], None)


def test_a_rerun_is_sound_only_where_every_mutant_named_is_killed(tmp_path: Path) -> None:
    """A pattern names those it matches; a name with no mutant is reported."""
    results: str = "    a.x_f__mutmut_1: killed\n    a.x_f__mutmut_2: killed\n    b.x_g__mutmut_1: survived\n"
    out: Path = tmp_path / "rerun.txt"
    assert mutation.rerun(results, ["a.x_f__mutmut_*"], out)
    assert out.read_text(encoding=UTF8).splitlines() == [
        "a.x_f__mutmut_1: killed",
        "a.x_f__mutmut_2: killed",
    ]
    assert not mutation.rerun(results, ["b.x_g__mutmut_1"], out)
    assert not mutation.rerun(results, ["a.x_f__mutmut_9"], out)


def test_the_log_keeps_a_count_a_minute_and_each_traceback_once(capsys: pytest.CaptureFixture[str]) -> None:
    """A progress redraw's title once, its counts once a minute; a repeated traceback counted, not shown."""
    log: mutation.Log = mutation.Log()
    traceback: tuple[str, ...] = (
        "Traceback (most recent call last):",
        '  File "a.py", line 1, in f',
        "ValueError: x",
    )
    line: str
    for line in (
        "⠋ Generating mutants",
        "⠋ Generating mutants",
        "⠙ 1/10 done",
        "⠙ 2/10 done",
        *traceback,
        *traceback,
        "Exception ignored in: <function at 0x7f00>",
        "Exception ignored in: <function at 0x7f01>",
        "done",
    ):
        log.part(line)
    log.end()
    assert capsys.readouterr().out.splitlines() == [
        "Generating mutants",
        "1/10 done",
        *traceback,
        "Exception ignored in: <function at 0x7f00>",
        "done",
        "2/10 done",  # the last count, told at the end
        '2 times: ValueError: x | File "a.py", line 1, in f',
        "2 times: Exception ignored in: <function at 0x...>",
    ]


def test_the_sampler_tells_the_heaviest_worker() -> None:
    """Before it samples, what it saw is nothing."""
    sampler: mutation.Sampler = mutation.Sampler(0)
    sampler.worker = mutation.GIB
    assert sampler.told().split(", ")[:2] == ["memory: heaviest worker 1.00 GiB", "the whole run 0.0"]


def test_a_survivors_change_is_named_by_its_kind_and_the_call_its_in() -> None:
    """An `encoding` left to the locale's is settled; the line is the checkout's own."""
    key: str = "x_f__mutmut_1"
    lines: list[str] = [*_SOURCE.replace("def f", "def x_f__mutmut_orig").splitlines()]
    lines += _MUTANT.replace("def f", f"def {key}").splitlines()
    defined: int = 10
    module: Module = Module(
        name=_MODULE,
        path=Path("pkg/mod.py"),
        lines=lines,
        spans={"x_f__mutmut_orig": (0, 3), key: (3, 6)},
        defined={"f": defined},
        totals=collections.Counter({"x_f": 1}),
    )
    change: Change = mutants.change(f"pkg.mod.{key}", module)
    assert (change.kind, change.call, change.argument) == (mutants.NONE, "open", "encoding=")
    assert (change.line, change.number) == (defined + 1, 1)
    settled: tuple[str, str] = (
        mutants.settled(change, at_import=False),
        mutants.settled(change, at_import=True),
    )
    assert settled == ("encoding", mutants.IMPORT)


def test_a_change_is_settled_by_its_rule() -> None:
    """A `cast`'s type, `zip`'s `strict`, a help text, and a positional help left out moving the rest."""

    def changed(kind: str, call: str, argument: str, tokens: str = "a -> b") -> str:
        return mutants.settled(
            Change("m.x_f__mutmut_1", "m", "f", 1, kind, argument, call, tokens, ()),
            at_import=False,
        )

    assert [
        changed(_OTHER, "cast", "0"),
        changed(mutants.DROPPED, "zip", "strict="),
        changed(mutants.STRING, "parser.add_argument", "help="),
        changed(mutants.DROPPED, "Inference", "1"),
        changed(mutants.DROPPED, "f", "", "case _ : pass -> "),
        changed(mutants.STRING, "f", "", "'utf-8' -> 'UTF-8'"),
    ] == ["cast", "strict", "wording", "", "default", "encoding"]


def test_a_names_parts_and_a_calls_argument() -> None:
    """A method's mutant names its class; an argument is its place or its keyword."""
    assert mutants.split("pkg.mod.xǁCǁf__mutmut_3") == ("pkg.mod", "xǁCǁf", "C.f")
    assert mutants.split("pkg.mod.x_g__mutmut_1") == ("pkg.mod", "x_g", "g")
    tree: ast.Module = ast.parse("f(1, key=g(2))")
    assert [mutants.inside(tree, (1, column)) for column in (2, 11, 5, 0)] == [
        ("f", "0"),
        ("g", "0"),
        ("f", "key="),
        ("", ""),
    ]
    kinds: list[str] = [
        mutants.kind_of(mutants.tokens(old), mutants.tokens(new))
        for old, new in (("1", "2"), ("a and b", "a or b"), ("and", "or"))
    ]
    assert kinds == ["number", "other", "operator"]


def test_what_an_import_runs_is_reached(tmp_path: Path) -> None:
    """A decorator's call and what it calls; not a function's body, nor a `lambda` a default holds."""
    package: Path = tmp_path / "constricter"
    package.mkdir()
    source: str = textwrap.dedent("""\
        from constricter.b import made

        def deco():
            return helper(1)

        def helper(f):
            return f

        def unused():
            return made()

        @deco()
        def g(x=(lambda: unused(),)):
            return made()
    """)
    _ = (package / "a.py").write_text(source, encoding=UTF8)
    _ = (package / "b.py").write_text("def made():\n    return 1\n", encoding=UTF8)
    reached: set[mutants.Function] = mutants.Reach(["constricter.a", "constricter.b"], tmp_path).reached
    assert reached == {("constricter.a", "deco"), ("constricter.a", "helper")}


def test_the_survivors_and_their_verdicts_are_read(tmp_path: Path) -> None:
    """A list's survivors alone; a verdict's comment lines skipped."""
    listed: Path = tmp_path / "mutation.txt"
    _ = listed.write_text("    a.x_f__mutmut_1: survived\n    a.x_f__mutmut_2: killed\n", encoding=UTF8)
    assert mutants.survivors(listed) == ["a.x_f__mutmut_1"]
    read: Path = tmp_path / "read.txt"
    _ = read.write_text("# a.x_f__mutmut_1: comment\na.x_f__mutmut_1: equivalent: why\n", encoding=UTF8)
    assert mutants.verdicts(read) == {"a.x_f__mutmut_1": "equivalent: why"}
    assert not mutants.verdicts(tmp_path / "none.txt")


def test_the_tests_mapped_to_a_mutant_are_those_still_there(tmp_path: Path) -> None:
    """By the mutant's function, as `mutmut-stats.json` maps them."""
    (tmp_path / "tests").mkdir()
    _ = (tmp_path / "tests" / "test_a.py").write_text("", encoding=UTF8)
    stats: dict[str, list[str]] = {"a.x_f": ["tests/test_a.py::test_one", "tests/test_gone.py::test_two"]}
    assert mutant_tests.mapped("a.x_f__mutmut_3", stats, tmp_path) == ["tests/test_a.py::test_one"]
    assert not mutant_tests.mapped("a.x_g__mutmut_1", stats, tmp_path)


def test_a_kill_by_tests_that_fail_unmutated_is_unsound(monkeypatch: pytest.MonkeyPatch) -> None:
    """Each set of tests runs unmutated once, however many mutants it kills."""
    ran: list[str] = []

    def tested(name: str, tests: list[str], label: str, prefix: Path) -> str:
        assert label
        assert prefix == _MUTMUT_ENV
        ran.append(name)
        if not name:
            return mutant_tests.KILLED if tests == ["broken"] else mutant_tests.SURVIVED
        return mutant_tests.KILLED

    monkeypatch.setattr(mutant_tests, _TESTED, tested)
    unmutated: mutant_tests.Unmutated = mutant_tests.Unmutated(_MUTMUT_ENV)
    ends: list[str] = [
        mutant_tests.judged(name, tests, unmutated)
        for name, tests in (("m1", ["good"]), ("m2", ["good"]), ("m3", ["broken"]))
    ]
    assert ends == [mutant_tests.KILLED, mutant_tests.KILLED, mutant_tests.UNSOUND]
    assert ran == ["m1", "", "m2", "m3", ""]
    assert sorted(unmutated.ends) == [("broken",), ("good",)]
