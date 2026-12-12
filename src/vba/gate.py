"""The eval gate. Floor below the measured slot accuracy to catch regressions; a
rule-based parser with an evening-hour heuristic is not perfect (a breakfast time
is a known miss)."""

from __future__ import annotations

from dataclasses import dataclass

from vba.evaluate import EvalReport

MIN_SLOT_ACCURACY = 0.90


@dataclass(frozen=True)
class GateResult:
    passed: bool
    reason: str


def check_gate(report: EvalReport, *, min_slot_accuracy: float = MIN_SLOT_ACCURACY) -> GateResult:
    passed = report.slot_accuracy >= min_slot_accuracy
    reason = (
        f"slot accuracy {report.slot_accuracy:.3f} ({report.slot_correct}/{report.slot_total}); "
        f"exact-match {report.exact_match:.3f} ({report.exact}/{report.n})"
    )
    return GateResult(passed=passed, reason=reason)
