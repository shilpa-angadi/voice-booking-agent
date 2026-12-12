"""Rule-based slot filling. No model, no keys — regex + small lexicons.

Fills party_size, day (a weekday or today/tomorrow) and time (canonical 24h).
A bare hour with no am/pm uses an evening heuristic ("at 7" -> 19:00) because
these are dinner reservations; this is a documented source of error, not a fact.
"""

from __future__ import annotations

import re

from vba.model import Booking

_NUMBERS = {
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
    "ten": 10,
    "eleven": 11,
    "twelve": 12,
    "a couple of": 2,
    "a couple": 2,
}
_WEEKDAYS = ("monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday")

_SIZE_NUM = re.compile(r"\b(\d{1,2})\s*(?:people|guests|persons?|pax|of us)\b", re.I)
_SIZE_FOR = re.compile(
    r"\b(?:for|party of|table for|booking for)\s+(\d{1,2}|a couple of|a couple|"
    r"one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",
    re.I,
)
_DAY = re.compile(r"\b(?:next\s+|this\s+)?(today|tonight|tomorrow|" + "|".join(_WEEKDAYS) + r")\b", re.I)
_TIME_AMPM = re.compile(r"\b(\d{1,2})(?::(\d{2}))?\s*([ap])\.?m\.?\b", re.I)
_TIME_WORD = re.compile(r"\b(noon|midday|midnight)\b", re.I)
_TIME_BARE = re.compile(r"\bat\s+(\d{1,2})(?::(\d{2}))?\b", re.I)


def _party_size(text: str) -> int | None:
    m = _SIZE_NUM.search(text)
    if m:
        return int(m.group(1))
    m = _SIZE_FOR.search(text)
    if m:
        tok = m.group(1).lower()
        return int(tok) if tok.isdigit() else _NUMBERS.get(tok)
    return None


def _day(text: str) -> str | None:
    m = _DAY.search(text)
    if not m:
        return None
    word = m.group(1).lower()
    return "today" if word == "tonight" else word


def _to_24h(hour: int, minute: int, ampm: str | None) -> str | None:
    if ampm == "p" and hour != 12:
        hour += 12
    elif ampm == "a" and hour == 12:
        hour = 0
    elif ampm is None and 1 <= hour <= 11:  # bare hour: evening heuristic for a dinner booking
        hour += 12
    if not (0 <= hour <= 23 and 0 <= minute <= 59):
        return None
    return f"{hour:02d}:{minute:02d}"


def _time(text: str) -> str | None:
    m = _TIME_AMPM.search(text)
    if m:
        return _to_24h(int(m.group(1)), int(m.group(2) or 0), m.group(3).lower())
    w = _TIME_WORD.search(text)
    if w:
        return "00:00" if w.group(1).lower() == "midnight" else "12:00"
    b = _TIME_BARE.search(text)
    if b:
        return _to_24h(int(b.group(1)), int(b.group(2) or 0), None)
    return None


def parse_booking(text: str) -> Booking:
    return Booking(party_size=_party_size(text), day=_day(text), time=_time(text))
