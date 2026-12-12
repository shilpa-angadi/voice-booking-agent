# Changelog

2026-12-12 | initial build | keyless slot-filling parser for NL reservation requests: party_size (digits + number words), day (weekday/today/tomorrow, strips next/this, tonight->today), time (am/pm, noon/midnight, bare-hour evening heuristic -> 24h). 10 labelled utterances: slot accuracy 0.967 (29/30), exact-match 0.900; 1 documented miss (breakfast bare-hour). Gate floor 0.90. CI: lint / test (3.12+3.13) / eval / attribution / secrets.
