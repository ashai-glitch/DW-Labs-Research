# DW Labs RNE/3-SAT Research Track — Draft Snapshot

**Research owner:** Anthony Stephano Hart (ASH), DW Labs LLC  
**Status:** Draft; not merged  
**Snapshot age at preparation:** Described by the research owner as three days old

## Purpose
Scale the RNE/3-SAT research track with a reproducible protocol and executable successor prototype.

## Included
- DPLL baseline versus the same solver with exact failed-state memoization.
- Planted satisfiable and forced-unsatisfiable 3-SAT benchmark families.
- Deterministic seeds and CSV work counters: decisions, propagations, clause scans, states, cache hits, and runtime.
- Exhaustive small-CNF test suite and GitHub Actions correctness/smoke workflow.

## Evidence status
This is a transparent successor prototype, not the recovered historical RNE implementation. The forced-UNSAT family contains all eight sign patterns over three variables, making unsatisfiability constructionally guaranteed. Returned SAT witnesses are checked clause-by-clause; expected SAT/UNSAT outcomes are gated.

The full scale benchmark and CI run are pending. Historical TRANSFER-001 and ADAPTIVE-SEARCH-002 figures remain preliminary pending recovery of source, formulas, configurations, and raw logs. No polynomial-time or P=NP claim is made.

## Next gates
1. Pass CI.
2. Expand to adversarial and random-UNSAT families.
3. Measure memory and timeouts.
4. Compare with an independent solver.
5. Recover and reproduce historical artifacts.

**Provenance note:** This file preserves the supplied draft snapshot as a separate historical record. It is not a claim that the described tests, benchmarks, or CI have since passed.
