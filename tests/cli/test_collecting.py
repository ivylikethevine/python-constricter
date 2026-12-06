"""The garbage collector, run by hand while the command runs."""

import gc
from typing import Final

import pytest

from constricter.cli import collecting

_COLLECT: Final = "collect"
_FREEZES_2: Final = "_FREEZES"

_RESTORED: Final = "restored"
_YOUNGER_ATTRIBUTE: Final = "_YOUNGER"

_FREEZES: bool = hasattr(gc, "freeze")  # PyPy's collector has no freezing


@pytest.mark.usefixtures(_RESTORED)
def test_by_hand_turns_collection_off_and_back_on() -> None:
    """Off for the run, on again afterwards, with nothing left frozen."""
    gc.enable()
    with collecting.by_hand():
        assert not gc.isenabled()
        collecting.indexed()
        assert not _FREEZES or gc.get_freeze_count() > 0
        collecting.sweep()
    assert gc.isenabled()
    assert not _FREEZES or gc.get_freeze_count() == 0


@pytest.mark.usefixtures(_RESTORED)
def test_by_hand_leaves_collection_off_if_it_was() -> None:
    """A caller that had turned the collector off finds it still off."""
    gc.disable()
    with collecting.by_hand():
        assert not gc.isenabled()
    assert not gc.isenabled()


@pytest.mark.usefixtures(_RESTORED)
def test_by_hand_leaves_the_collector_as_the_run_left_it_for_a_process_leaving() -> None:
    """Off, and what indexing built still frozen: turned on, it would look through all of it at once."""
    gc.enable()
    with collecting.by_hand(leaving=True):
        collecting.indexed()
    assert not gc.isenabled()
    assert not _FREEZES or gc.get_freeze_count() > 0


@pytest.mark.usefixtures(_RESTORED)
def test_by_hand_without_freezing(monkeypatch: pytest.MonkeyPatch) -> None:
    """A collector that can't freeze (PyPy's) is still run by hand, and nothing is frozen."""
    monkeypatch.setattr(collecting, _FREEZES_2, False)
    gc.enable()
    with collecting.by_hand():
        collecting.indexed()
        assert not _FREEZES or gc.get_freeze_count() == 0
        collecting.sweep()
    assert gc.isenabled()


def test_a_collector_without_generations_isnt_run_after_each_file(monkeypatch: pytest.MonkeyPatch) -> None:
    """A free-threaded build's looks through everything each time: a sweep there collects nothing."""
    collected: list[int] = []
    monkeypatch.setattr(gc, _COLLECT, collected.append)
    monkeypatch.setattr(collecting, _YOUNGER_ATTRIBUTE, False)
    collecting.sweep()
    assert not collected
    monkeypatch.setattr(collecting, _YOUNGER_ATTRIBUTE, True)
    collecting.sweep()
    assert collected == [1]
