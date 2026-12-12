"""The structured booking filled from an utterance."""

from __future__ import annotations

from dataclasses import dataclass

SLOTS = ("party_size", "day", "time")


@dataclass(frozen=True)
class Booking:
    party_size: int | None = None
    day: str | None = None  # canonical: a weekday, or "today"/"tomorrow"
    time: str | None = None  # canonical 24h "HH:MM"

    def as_dict(self) -> dict[str, object]:
        return {"party_size": self.party_size, "day": self.day, "time": self.time}
