# research-variety — necessity/requisite variety line (C02)

This directory holds the C02 line after C02a's design in [C02A-VARIETY-LATTICE.md](../research-self-governance/C02A-VARIETY-LATTICE.md).

- [C02B0-VO-CORRECTION.md](C02B0-VO-CORRECTION.md): erratum for C02a v0.1's `V_O` definition, with finite-table counterexamples. `law.mjs` / `law.test.mjs` are the reproducible audit.
- [variety.mjs](variety.mjs): deterministic four-arm fault-triage task and checker. Four effective response classes; two aliases per class; `NONE` is allowed when no menu action covers a ticket's required effect.
- [variety.test.mjs](variety.test.mjs): offline checks for effective-vs-nominal variety, arm coverage, and scoring.
- [c02b/C02B-PREREG.md](c02b/C02B-PREREG.md): frozen prompt-only baseline preregistration.
- `c02b/run-baseline.mjs`: runs the 4 × 3 headless sessions and writes `c02b/results.json`, prompts, cards and raw JSONL evidence.

Current correction in one paragraph: Ashby 11/5–11/7 bounds the variety of the **outcome set selected by a strategy**; it is not the observer's count of disturbance classes. If every selected outcome must be acceptable and columns are outcome-distinct, then `K_A >= K_D/K_R` is necessary (not sufficient). C02b uses `K_A=1` and counts effective response effects, so the D4R2 arm cannot repair more than 6 of 12 tickets regardless of model skill. See the erratum for the exact counterexample and the repeated-count caveat.
