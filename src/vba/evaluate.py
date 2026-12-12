"""Score slot filling: per-slot accuracy and whole-booking exact match."""

from __future__ import annotations

from dataclasses import dataclass

from vba.data import CASES
from vba.model import SLOTS, Booking
from vba.parse import parse_booking


@dataclass(frozen=True)
class SlotMiss:
    text: str
    slot: str
    gold: object
    predicted: object


@dataclass(frozen=True)
class EvalReport:
    slot_total: int
    slot_correct: int
    exact: int
    n: int
    misses: tuple[SlotMiss, ...]

    @property
    def slot_accuracy(self) -> float:
        return self.slot_correct / self.slot_total if self.slot_total else 0.0

    @property
    def exact_match(self) -> float:
        return self.exact / self.n if self.n else 0.0


def run_eval() -> EvalReport:
    slot_total = slot_correct = exact = 0
    misses: list[SlotMiss] = []
    for case in CASES:
        pred = parse_booking(case.text)
        all_ok = True
        for slot in SLOTS:
            slot_total += 1
            g = getattr(case.gold, slot)
            p = getattr(pred, slot)
            if g == p:
                slot_correct += 1
            else:
                all_ok = False
                misses.append(SlotMiss(case.text, slot, g, p))
        if all_ok:
            exact += 1
    return EvalReport(slot_total, slot_correct, exact, len(CASES), tuple(misses))


def predicted(text: str) -> Booking:
    return parse_booking(text)
