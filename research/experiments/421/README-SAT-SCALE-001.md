# DW-RNE-SAT-SCALE-001 executable successor prototype

This is a new, transparent benchmark harness for the scale-up track. It is **not**
a recovered copy of the historical TRANSFER-001 or ADAPTIVE-SEARCH-002
implementation.

## What it compares

- `baseline`: deterministic DPLL with unit propagation and a highest-occurrence
  branching rule.
- `retained_state`: the same DPLL procedure plus exact memoization of failed
  residual CNF states.

The retained-state arm is a deliberately narrow test of whether exact failed
states can be reused to avoid repeated work. It is not asserted to be the
historical RNE implementation or the original 421 algorithm.

## Benchmark families currently implemented

- `planted_satisfiable`: generated 3-SAT formulas with a hidden satisfying
  assignment used only by the generator. Returned solver assignments are
  checked clause-by-clause.
- `forced_unsat`: includes all eight possible sign patterns over variables
  1, 2, and 3. Those eight clauses are jointly unsatisfiable by construction;
  additional generated clauses do not make the formula satisfiable.

The current harness does **not** yet implement random-UNSAT or adversarial
families, nor does it reproduce the historical TRANSFER-001 or
ADAPTIVE-SEARCH-002 workloads.

## Run

Requires Python 3.10+ and the standard library only.

```bash
python dw_rne_sat_scale_001.py
python dw_rne_sat_scale_001.py --sizes 20 30 40 60 80 --instances 10 --output results.csv
python -m unittest -v test_dw_rne_sat_scale_001.py
```

The CSV currently records family, size, clause count, instance, seed, solver
arm, SAT result, witness verification, wall time, decisions, propagations,
clause scans, recursive states, and cache hits.

The exhaustive control test checks 163 two-variable CNF formula subsets (up to
four clauses), compares both solver arms with brute-force truth-table
evaluation, and verifies every returned SAT witness. This is a small
correctness control, not a scaling result.

The SHA-256-compatible GitHub Actions workflow passed its exhaustive controls
and small smoke benchmark on 2026-12-23:
[run 51306806108](https://github.com/ashai-glitch/DW-Labs-Research/actions/runs/51306806108).
That run validates the current small test path only; it is not a full-scale
benchmark.

## Current limitations and next gates

1. Add random-UNSAT and adversarial instance families with deterministic seeds.
2. Add cache misses, peak cache entries, peak memory, timeout, and exit-status
   measurements. The current CSV does not yet satisfy the full protocol schema.
3. Preserve generated CNF instances, raw CSV, stdout/stderr, commands, and
   environment metadata for each benchmark run.
4. Independently validate UNSAT outcomes, preferably with a checkable proof
   trace and independent verifier.
5. Compare with a mature independent SAT solver using identical instances.
6. Recover and separately reproduce historical RNE source, formulas,
   configurations, and raw logs.
7. Establish any worst-case complexity bound mathematically before making a
   polynomial-time or P-versus-NP claim.

Memoization can consume substantial memory and may provide no benefit when
residual states do not repeat. Runtime is machine- and environment-dependent;
work counters are more portable. DPLL can still take exponential time in the
worst case.

Research direction and architecture: ASH / DW Labs. This code is an
experimental implementation artifact, not a formal proof.
