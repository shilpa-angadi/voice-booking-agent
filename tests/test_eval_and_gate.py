"""Eval numbers are stable and the gate enforces a floor."""

from __future__ import annotations

from vba.evaluate import EvalReport, run_eval
from vba.gate import check_gate


def test_eval_numbers() -> None:
    r = run_eval()
    assert r.slot_total == 30
    assert r.slot_correct == 29
    assert r.exact == 9
    assert len(r.misses) == 1
    assert r.misses[0].slot == "time"


def test_gate_passes_on_measured() -> None:
    assert check_gate(run_eval()).passed


def test_gate_fails_below_floor() -> None:
    weak = EvalReport(slot_total=30, slot_correct=20, exact=5, n=10, misses=())
    assert not check_gate(weak).passed
