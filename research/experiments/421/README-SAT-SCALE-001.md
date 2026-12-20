# DW-RNE-SAT-SCALE-001 executable successor prototype

This is the first runnable benchmark harness for the scale-up track. It is a
**new, transparent successor prototype**, not a recovered copy of the historical
TRANSFER-001 or ADAPTIVE-SEARCH-002 implementation.

## What it compares

- `baseline`: deterministic DPLL with unit propagation and a highest-occurrence
  branching rule.
- `retained_state`: the same DPLL procedure plus exact memoization of failed
  residual CNF states.

The retained-state arm is an intentionally simple test of whether retaining
previously explored state can avoid repeated work. It is not asserted to be the
original RNE architecture or its 421 implementation.

## Run

Requires Python 3.10+ and the standard library only.

```bash
python dw_rne_sat_scale_001.py
python dw_rne_sat_scale_001.py --sizes 20 30 40 60 80 --instances 10 --output results.csv
python -m unittest -v test_dw_rne_sat_scale_001.py
```

The current generator creates planted satisfiable 3-SAT instances at a fixed
clause-to-variable ratio (default 4.2). Every returned assignment is checked
against every clause before the run is accepted. CSV output records decisions,
propagations, clause scans, recursive states, memoization hits, and wall time.

The exhaustive control test enumerates 163 two-variable CNF formula subsets
(up to four clauses), compares both solver arms with brute-force truth-table
evaluation, and verifies every returned witness. This is a small correctness
control, not a scaling result.

## Interpretation limits

1. The benchmark generator currently covers planted satisfiable instances only.
2. It does not yet cover random unsatisfiable, adversarial, or historical inputs.
3. A memoization cache can consume substantial memory; current CSV does not yet
   measure peak memory.
4. Runtime is machine- and environment-dependent. Decisions, scans, and states
   are more portable work counters.
5. Memoization may provide no benefit when residual states do not repeat.
6. This prototype is not a polynomial-time algorithm and does not establish
   `P = NP`. DPLL can still take exponential time in the worst case.

## Next validation gates

- Run the committed test file in the target Python environment.
- Add random UNSAT and adversarial families with reproducible seeds.
- Add memory accounting and timeout handling.
- Compare with a mature independent SAT solver when one is available.
- Recover and separately reproduce historical RNE source, formulas, and logs.
- Prove a worst-case polynomial bound before making any P-versus-NP claim.

Research direction and architecture: ASH / DW Labs. This code is an experimental
implementation artifact and should not be mistaken for a formal proof.
