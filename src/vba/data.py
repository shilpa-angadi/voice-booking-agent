"""Labelled booking utterances and their true slots.

Synthetic, realistic phrasings. Includes a non-booking ("question about the menu")
whose gold is all-empty, and a breakfast request ("...at 9") the evening-hour
heuristic is expected to misread as 21:00 — a documented slot error.
"""

from __future__ import annotations

from dataclasses import dataclass

from vba.model import Booking


@dataclass(frozen=True)
class Utterance:
    text: str
    gold: Booking


CASES: tuple[Utterance, ...] = (
    Utterance("Table for four this Friday at 7pm", Booking(4, "friday", "19:00")),
    Utterance("Can I book a table for 2 tomorrow at 8:30 pm", Booking(2, "tomorrow", "20:30")),
    Utterance("Reservation for six people on Saturday at noon", Booking(6, "saturday", "12:00")),
    Utterance("We'd like a table for three tonight", Booking(3, "today", None)),
    Utterance("Booking for two next Tuesday at 6 pm", Booking(2, "tuesday", "18:00")),
    Utterance("Party of eight on Sunday", Booking(8, "sunday", None)),
    Utterance("A table for 5 at 7", Booking(5, None, "19:00")),
    # breakfast: the true time is 09:00, but the dinner heuristic reads bare "9" as 21:00
    Utterance("breakfast for 2 on Monday at 9", Booking(2, "monday", "09:00")),
    Utterance("Dinner at 7:45 pm for four on Thursday", Booking(4, "thursday", "19:45")),
    Utterance("Just a quick question about the menu", Booking(None, None, None)),
)
