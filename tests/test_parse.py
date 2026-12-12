"""Slot extraction: party size, day, time, heuristics, and non-bookings."""

from __future__ import annotations

from vba.parse import parse_booking


def test_full_booking() -> None:
    b = parse_booking("Table for four this Friday at 7pm")
    assert (b.party_size, b.day, b.time) == (4, "friday", "19:00")


def test_word_number_and_tonight() -> None:
    b = parse_booking("We'd like a table for three tonight")
    assert b.party_size == 3
    assert b.day == "today"  # tonight -> today
    assert b.time is None


def test_noon_and_people_count() -> None:
    b = parse_booking("Reservation for six people on Saturday at noon")
    assert b.party_size == 6
    assert b.time == "12:00"


def test_next_weekday_is_stripped() -> None:
    assert parse_booking("Booking for two next Tuesday at 6 pm").day == "tuesday"


def test_bare_hour_uses_evening_heuristic() -> None:
    assert parse_booking("A table for 5 at 7").time == "19:00"


def test_breakfast_bare_hour_is_a_known_miss() -> None:
    # documented limitation: the dinner heuristic reads bare "9" as 21:00, not 09:00
    assert parse_booking("breakfast for 2 on Monday at 9").time == "21:00"


def test_non_booking_fills_nothing() -> None:
    b = parse_booking("Just a quick question about the menu")
    assert (b.party_size, b.day, b.time) == (None, None, None)
