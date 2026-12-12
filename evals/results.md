# Results — booking slot filling

**Parser:** `vba.parse.parse_booking` (regex + lexicons, keyless). **Data:** 10 labelled utterances
(`vba.data.CASES`), including a non-booking and a breakfast ambiguity. **Scored** per slot (party_size,
day, time) and as whole-booking exact match. Deterministic.

| metric | value |
|--------|-------|
| slot accuracy | 0.967 (29/30) |
| whole-booking exact match | 0.900 (9/10) |

## The one miss

"breakfast for 2 on Monday at 9" — gold time 09:00; the evening heuristic reads bare "9" as 21:00.
A bare hour with no am/pm is genuinely ambiguous; the dinner default is right most of the time and
wrong here. Every other slot across all utterances is correct, including the non-booking (all empty).

## Gate

`vba eval --check` requires slot accuracy >= 0.90 (below the measured 0.967, to catch regressions).
Current: PASS.
