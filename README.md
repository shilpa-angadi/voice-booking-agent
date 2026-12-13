# voice-booking-agent

[![CI](https://github.com/shilpa-angadi/voice-booking-agent/actions/workflows/ci.yml/badge.svg)](https://github.com/shilpa-angadi/voice-booking-agent/actions/workflows/ci.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

A **keyless** slot-filling parser that turns a natural-language reservation request into structured
slots — **party size**, **day**, and **time** (canonical 24h). No model, no API — regex and small
lexicons — measured by **per-slot accuracy** on labelled utterances, with the misses written down.

## Demo

<img src="assets/demo.svg" alt="voice-booking-agent demo" width="720">

```console
$ uv run vba parse "table for four this Friday at 7pm"
party_size: 4
day:        friday
time:       19:00
```

A spoken booking request parsed into structured slots (party size, day, 24-hour time).


## What it fills

| slot | examples it handles |
|------|---------------------|
| `party_size` | "table for **four**", "for **2**", "**six** people", "party of **eight**" |
| `day` | "this **Friday**", "**tomorrow**", "**tonight**" → today, "next **Tuesday**" → tuesday |
| `time` | "**7pm**" → 19:00, "**8:30 pm**" → 20:30, "**noon**" → 12:00, bare "at **7**" → 19:00 (evening heuristic) |

A non-booking utterance ("just a question about the menu") fills nothing.

## Results

Labelled utterances, measured with `uv run vba eval`:

| metric | value |
|--------|-------|
| **slot accuracy** | **0.967** (29/30) |
| whole-booking exact match | 0.900 (9/10) |

The single slot error is honest and documented: **"breakfast for 2 on Monday at 9"** — the true time is
09:00, but with no am/pm the evening heuristic reads the bare "9" as **21:00**. That heuristic is right
for dinner bookings and wrong for breakfast, which is exactly the kind of ambiguity a rule-based parser
cannot resolve without more context.

## Run it

```bash
uv sync
uv run vba parse "table for four this Friday at 7pm"
uv run vba eval --check    # the CI gate (slot-accuracy floor)
```

## Scope and honesty

- **Rules, not a model.** Bare hours are genuinely ambiguous; the evening default is a stated heuristic,
  not a fact, and the breakfast case is its documented failure. A model would use context, at the cost
  of keys and non-determinism — out of scope here.
- **Three slots only.** Name, phone, special requests, and cancel/modify intents are not parsed.
- **Days are relative tokens** ("friday", "tomorrow"), not resolved to calendar dates — resolving
  against a reference date is a small, deliberate extension.
