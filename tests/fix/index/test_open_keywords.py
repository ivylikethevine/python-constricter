"""An installed base's method taking `**kwargs`, called on a checked subclass with another keyword."""

from pathlib import Path
from typing import Final

import pytest

from tests.fix.index import written

_RESPONSE: Final = "Response"  # the declared return the methods below give

# A typed package whose `Session.get` takes its keywords through a `TypedDict` another module
# declares for type checking alone, as `requests` does; `head` through a bare `**kwargs`.
_WEB: Final = {
    "web/py.typed": "",
    "web/__init__.py": "from web.sessions import Response as Response, Session as Session\n",
    "web/_types.py": """
        from typing import TYPE_CHECKING

        if TYPE_CHECKING:
            from typing import TypedDict

            from web.missing import Gone

            class Base(TypedDict, total=False):
                headers: dict[str, str]

            class GetKwargs(Base, total=False):
                stream: bool

            class Lost(Gone, total=False):
                stream: bool
    """,
    "web/sessions.py": """
        from typing import TYPE_CHECKING, Any, overload

        if TYPE_CHECKING:
            from typing_extensions import Unpack

            from . import _types as _t
            from ._types import Lost

        class Response:
            pass

        class Session:
            def get(self, url: str, params: int = 0, **kwargs: Unpack[_t.GetKwargs]) -> Response: ...

            def head(self, url: str, **kwargs: Any) -> Response: ...

            def options(self, url: str, **kwargs: Unpack[Lost]) -> Response: ...

            def put(self, url: str, **kwargs: Unpack[_t.Nowhere]) -> Response: ...

            def patch(self, url: str, **kwargs: dict[str, int]) -> Response: ...

            def send(self, url: str, *, timeout: int = 0) -> Response: ...

            @overload
            def post(self, url: str, **kwargs: Any) -> Response: ...
            @overload
            def post(self, url: bytes, **kwargs: Any) -> Response: ...
            def post(self, url: str | bytes, **kwargs: Any) -> Response: ...
    """,
}
_BASE: Final = """
from typing import Any

from web import Session

class HTTP(Session):
    def request(self, *args: Any, schema: object = None, **kwargs: Any) -> Any:
        return schema
"""
_USE: Final = """
from pkg.base import HTTP

def f(http: HTTP) -> None:
    plain = http.get("u")
    named = http.get("u", params=1, headers={}, stream=True)
    validated = http.get("u", schema=int)
    bare = http.head("u", schema=int)
    lost = http.options("u", stream=True)
    nowhere = http.put("u", stream=True)
    annotated = http.patch("u", schema=1)
    sent = http.send("u", timeout=1)
    unpacked = http.get("u", **{})
    print(plain, named, validated, bare, lost, nowhere, annotated, sent, unpacked)
"""


def test_a_keyword_past_an_installed_base_s_signature_leaves_its_declared_return(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
) -> None:
    """Its named parameters and its `Unpack`ed `TypedDict`'s keys hold the return; another keyword doesn't."""
    written.site(tmp_path, _WEB, monkeypatch)
    checked: Path = tmp_path / "project"
    written.package(checked, (("__init__", ""), ("base", _BASE), ("use", _USE)))
    fixes: dict[str, str | None] = written.fixes(checked, capsys)
    assert fixes["plain"] == fixes["named"] == _RESPONSE  # `params` named, `headers` a base's key
    assert fixes["validated"] is None  # `schema=`, which only `HTTP.request` reads
    assert fixes["bare"] is None  # a bare `**kwargs`
    assert fixes["lost"] is None  # a `TypedDict` over a base the index doesn't read: no key known
    assert fixes["nowhere"] is None  # one it doesn't read at all
    assert fixes["annotated"] is None  # `**kwargs` annotated, not unpacked
    assert fixes["sent"] == _RESPONSE  # no `**kwargs`: a keyword it doesn't name is an error anyway
    assert fixes["unpacked"] == _RESPONSE  # no keyword named
