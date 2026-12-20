"""Why a call has no fix: the reason `--format=json` gives (`unfixed`), for the corpus census."""

import ast
import textwrap

from constricter import Checks, check_source
from constricter.fix.core.known import Known
from constricter.fix.values import refused
from constricter.fix.values.refused import REASONS
from constricter.source.words import EVAL

_SOURCE: str = """
import json
import os

import requests
from typing import Any

def helper(x):
    return x

def vague() -> Any: ...

class Box:
    def sized(self) -> int:
        return 1

def f(param, box: Box, callback) -> None:
    untyped = helper(1)
    receiver = param.load()
    member = box.missing()
    library = json.loads("{}")
    imported = requests.get("url")
    local = callback()
    vaguer = vague()
    other = (lambda: 1)()
    typed = box.sized()
    joined = os.path.join("a", "b")
    listed = [param]
"""


def test_a_call_with_no_fix_says_why() -> None:
    """Each reason, by what the call is; none for a fixed binding, or a value that isn't a call."""
    found: dict[str, str] = {
        o.name: o.unfixed for o in check_source(textwrap.dedent(_SOURCE), checks=Checks())
    }
    assert found == {
        "untyped": "untyped",
        "receiver": "receiver",
        "member": "member",
        "library": "library",
        "imported": "imported",
        "local": "local",
        "vaguer": "vague",
        "other": "other",
        "typed": "",
        "joined": "",
        "listed": "",
    }
    assert set(found.values()) - {""} <= set(REASONS)


def test_a_method_call_with_no_fix_names_what_it_waited_on() -> None:
    """`Class.method` where the receiver's type is known, the method alone where it isn't; else none."""
    waited: dict[str, str] = {
        o.name: o.waited for o in check_source(textwrap.dedent(_SOURCE), checks=Checks())
    }
    assert {name: on for name, on in waited.items() if on} == {
        "member": "Box.missing",
        "receiver": "load",
        "imported": "requests.get",
    }


def test_an_imported_call_with_no_fix_names_its_module() -> None:
    """By what its first name's import binds, however it's imported or renamed."""
    source: str = """
    import yaml as y
    from xmltodict import parse
    from google.protobuf import json_format

    def f() -> None:
        loaded = y.safe_load("")
        parsed = parse("")
        message = json_format.loads("")
    """
    waited: dict[str, str] = {
        o.name: o.waited for o in check_source(textwrap.dedent(source), checks=Checks())
    }
    assert waited == {
        "loaded": "yaml.safe_load",
        "parsed": "xmltodict.parse",
        "message": "google.protobuf.json_format.loads",
    }


def test_an_imported_call_names_nothing_where_its_imports_werent_read() -> None:
    """A module not read for its imports, or a callee that isn't a name: nothing to name it by."""
    nothing: Known = Known({}, frozenset(), {}, {})
    call: ast.expr
    for call in (ast.parse("y.safe_load('')", mode=EVAL).body, ast.parse("make()()", mode=EVAL).body):
        assert not refused.waited(call, nothing, {}, "imported")


def test_an_awaited_method_call_names_what_it_waited_on() -> None:
    """An `await` of a method call is read as the call."""
    source: str = """
    class Box:
        pass

    async def f(box: Box, param) -> None:
        member = await box.fetch()
        receiver = await param.fetch()
    """
    waited: dict[str, str] = {
        o.name: o.waited for o in check_source(textwrap.dedent(source), checks=Checks())
    }
    assert waited == {"member": "Box.fetch", "receiver": "fetch"}
